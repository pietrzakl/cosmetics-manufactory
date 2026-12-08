"""Archive supplier PDF originals; never overwrite existing document versions."""
import argparse
import hashlib
import json
import re
import sys
import time
from urllib.error import HTTPError, URLError
from http.client import IncompleteRead
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, HTTPRedirectHandler, build_opener

import yaml

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 20 * 1024 * 1024
FIELDS = {
    "sds_url": ("sds", "sds_date"),
    "ifra_url": ("ifra", "ifra_document_date"),
    "coa_url": ("coa", "coa_date"),
    "allergen_declaration_url": ("allergens", "allergen_declaration_date"),
    "tds_url": ("tds", "tds_date"),
    "specification_url": ("specification", "specification_date"),
}

def require_https(url):
    p = urlsplit(url)
    if p.scheme != "https" or not p.hostname or p.username or p.password:
        raise ValueError("Only HTTPS URLs without embedded credentials are supported")

class HTTPSRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        require_https(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def download(url):
    require_https(url)
    opener = build_opener(HTTPSRedirect())
    req = Request(url, headers={"User-Agent": "Cosmetics-Manufactory-Document-Archive/1.0", "Accept": "application/pdf, application/octet-stream"})
    with opener.open(req, timeout=30) as response:
        resolved = response.geturl()
        require_https(resolved)
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Document exceeds 20 MiB limit")
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-2048:]:
        raise ValueError("Response does not have expected PDF header and trailer")
    return data, resolved

def date_value(value):
    return str(value) if value is not None else None


def matching_archive(root, material_id, kind, url, declared_date):
    """Match exact source and declared date, verifying archived bytes."""
    directory = root / "materials" / "documents" / material_id / kind
    matches = set()
    for meta in sorted(directory.glob("*.json")):
        record = json.loads(meta.read_text(encoding="utf-8"))
        if record.get("source_url") != url or record.get("catalog_declared_date_at_download") != date_value(declared_date):
            continue
        digest = record["sha256"]
        if (record.get("material_id") != material_id or record.get("document_type") != kind
                or not re.fullmatch(r"[a-f0-9]{64}", digest)
                or record["file"] != digest + ".pdf"):
            raise ValueError(f"Invalid archive metadata: {meta.name}")
        pdf = directory / record["file"]
        data = pdf.read_bytes()
        if (len(data) != record["bytes"] or len(data) > MAX_BYTES
                or hashlib.sha256(data).hexdigest() != digest
                or not data.startswith(b"%PDF-") or b"%%EOF" not in data[-2048:]):
            raise ValueError(f"Archive integrity check failed: {pdf.name}")
        matches.add(digest)
    return matches


def download_with_retry(url):
    for attempt in range(3):
        try:
            return download(url)
        except (URLError, TimeoutError, ConnectionError, IncompleteRead) as exc:
            if isinstance(exc, HTTPError) and exc.code not in {408, 429, 500, 502, 503, 504}:
                raise
            if attempt == 2:
                raise
            delay = 2 ** (attempt + 1)
            print(f"Download attempt {attempt + 1}/3 failed: {exc}; retry in {delay}s", file=sys.stderr)
            time.sleep(delay)


def save_pdf(root, material_id, kind, url, declared_date, data, resolved):
    if not re.fullmatch(r"RM-\d{4}", material_id):
        raise ValueError("Invalid material ID")
    digest = hashlib.sha256(data).hexdigest()
    directory = root / "materials" / "documents" / material_id / kind
    directory.mkdir(parents=True, exist_ok=True)
    pdf = directory / (digest + ".pdf")
    if pdf.exists():
        if hashlib.sha256(pdf.read_bytes()).hexdigest() != digest:
            raise ValueError("Archived PDF checksum mismatch; refusing overwrite")
    else:
        with pdf.open("xb") as f:
            f.write(data)
    # Reuse matching legacy metadata. A changed declared date needs its own record.
    if digest in matching_archive(root, material_id, kind, url, declared_date):
        print(f"{material_id} {kind}: unchanged {pdf.relative_to(root)}")
        return
    source_digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
    date_digest = hashlib.sha256(json.dumps(date_value(declared_date)).encode("utf-8")).hexdigest()
    meta = directory / (digest + "-" + source_digest + "-" + date_digest + ".json")
    if not meta.exists():
        record = {
            "material_id": material_id,
            "document_type": kind,
            "source_url": url,
            "resolved_url": resolved,
            "catalog_declared_date_at_download": date_value(declared_date),
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
            "sha256": digest,
            "bytes": len(data),
            "file": pdf.name,
            "supplier_lot": None,
        }
        with meta.open("x", encoding="utf-8") as f:
            json.dump(record, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print(f"{material_id} {kind}: {pdf.relative_to(root)}")

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Recheck archived sources for new content")
    args = parser.parse_args(argv)
    failures = 0
    warnings = 0
    skipped = 0
    count = 0
    for path in sorted((ROOT / "materials" / "catalog").glob("RM-*.yaml")):
        try:
            item = yaml.safe_load(path.read_text(encoding="utf-8"))
            material_id = item["material_id"]
            if material_id != path.stem or not re.fullmatch(r"RM-\d{4}", material_id):
                raise ValueError("Material ID and filename mismatch")
        except Exception as exc:
            print(f"{path.name}: {exc}", file=sys.stderr)
            failures += 1
            continue
        for field, (kind, date_field) in FIELDS.items():
            url = item.get(field)
            if not url:
                continue
            count += 1
            try:
                require_https(url)
                date = item.get(date_field)
                existing = matching_archive(ROOT, material_id, kind, url, date)
                if existing and not args.refresh:
                    print(f"{material_id} {kind}: verified archive; skip download")
                    skipped += 1
                    continue
                try:
                    data, resolved = download_with_retry(url)
                except (URLError, TimeoutError, ConnectionError, IncompleteRead) as exc:
                    if not existing:
                        raise
                    # Only network failures of an already verified exact source
                    # may be warnings. Integrity or invalid PDF errors stay fatal.
                    print(f"::warning::{material_id} {kind}: refresh unavailable; retained verified archive: {exc}")
                    warnings += 1
                    continue
                save_pdf(ROOT, material_id, kind, url, date, data, resolved)
            except Exception as exc:
                print(f"{material_id} {kind}: {exc}", file=sys.stderr)
                failures += 1
    print(f"Checked {count} source(s); {skipped} skipped; {warnings} warning(s); {failures} failure(s)")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
