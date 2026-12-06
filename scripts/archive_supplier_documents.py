"""Archive supplier PDF originals; never overwrite existing document versions."""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen, HTTPRedirectHandler, build_opener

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
    # Separate evidence for each source URL; repeated runs are idempotent.
    source_digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
    meta = directory / (digest + "-" + source_digest + ".json")
    if not meta.exists():
        record = {
            "material_id": material_id,
            "document_type": kind,
            "source_url": url,
            "resolved_url": resolved,
            "catalog_declared_date_at_download": str(declared_date) if declared_date else None,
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

def main():
    failures = 0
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
                data, resolved = download(url)
                save_pdf(ROOT, material_id, kind, url, item.get(date_field), data, resolved)
            except Exception as exc:
                print(f"{material_id} {kind}: {exc}", file=sys.stderr)
                failures += 1
    print(f"Checked {count} source(s); {failures} failure(s)")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
