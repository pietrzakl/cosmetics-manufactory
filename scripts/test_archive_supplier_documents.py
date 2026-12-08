"""Offline regression tests for archive decisions and integrity."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError

import yaml
import archive_supplier_documents as archive


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.catalog = self.root / "materials/catalog"
        self.catalog.mkdir(parents=True)
        self.url = "https://example.com/sds.pdf"
        self.date = "2026-01-01"
        self.pdf = b"%PDF-1.4\nexample\n%%EOF\n"
        self.write_catalog()
        p = patch.object(archive, "ROOT", self.root)
        p.start()
        self.addCleanup(p.stop)

    def write_catalog(self, date=None, url=None):
        (self.catalog / "RM-0001.yaml").write_text(yaml.safe_dump({
            "material_id": "RM-0001",
            "sds_url": url or self.url,
            "sds_date": date or self.date,
        }), encoding="utf-8")

    def save(self):
        archive.save_pdf(self.root, "RM-0001", "sds", self.url, self.date, self.pdf, self.url)

    @patch.object(archive, "download_with_retry")
    def test_incremental_skip(self, download):
        self.save()
        self.assertEqual(archive.main([]), 0)
        download.assert_not_called()

    @patch.object(archive, "download_with_retry")
    def test_legacy_metadata(self, download):
        self.save()
        meta = next(self.root.rglob("*.json"))
        legacy = meta.with_name("-".join(meta.stem.split("-")[:2]) + ".json")
        meta.rename(legacy)
        self.assertEqual(archive.main([]), 0)
        download.assert_not_called()

    @patch.object(archive, "download_with_retry")
    def test_changed_date_same_bytes(self, download):
        self.save()
        self.write_catalog(date="2026-02-01")
        download.return_value = (self.pdf, self.url)
        self.assertEqual(archive.main([]), 0)
        self.assertEqual(len(list(self.root.rglob("*.pdf"))), 1)
        self.assertEqual(len(list(self.root.rglob("*.json"))), 2)
        download.reset_mock()
        self.assertEqual(archive.main([]), 0)
        download.assert_not_called()

    @patch.object(archive, "download_with_retry")
    def test_changed_url_fetch(self, download):
        self.save()
        new_url = "https://example.com/new.pdf"
        self.write_catalog(url=new_url)
        download.return_value = (self.pdf, new_url)
        self.assertEqual(archive.main([]), 0)
        download.assert_called_once_with(new_url)

    @patch.object(archive, "download_with_retry", side_effect=URLError("timeout"))
    def test_existing_refresh_network_warning(self, download):
        self.save()
        self.assertEqual(archive.main(["--refresh"]), 0)
        download.assert_called_once_with(self.url)

    @patch.object(archive, "download_with_retry", side_effect=URLError("timeout"))
    def test_missing_is_failure(self, download):
        self.assertEqual(archive.main([]), 1)
        self.save()
        self.write_catalog(date="2026-02-01")
        self.assertEqual(archive.main([]), 1)

    @patch.object(archive, "download_with_retry")
    def test_corrupted_archive_fails(self, download):
        self.save()
        next(self.root.rglob("*.pdf")).write_bytes(b"corrupted")
        self.assertEqual(archive.main([]), 1)
        download.assert_not_called()

    @patch.object(archive, "download_with_retry", side_effect=ValueError("not a PDF"))
    def test_invalid_refresh_fails(self, download):
        self.save()
        self.assertEqual(archive.main(["--refresh"]), 1)

    @patch.object(archive, "download_with_retry")
    def test_refresh_new_version_retained(self, download):
        self.save()
        download.return_value = (b"%PDF-1.4\nnew\n%%EOF\n", self.url)
        self.assertEqual(archive.main(["--refresh"]), 0)
        self.assertEqual(len(list(self.root.rglob("*.pdf"))), 2)
        self.assertEqual(len(list(self.root.rglob("*.json"))), 2)

    @patch.object(archive.time, "sleep")
    @patch.object(archive, "download")
    def test_retry(self, download, sleep):
        download.side_effect = [URLError("timeout"), TimeoutError(), (self.pdf, self.url)]
        self.assertEqual(archive.download_with_retry(self.url), (self.pdf, self.url))
        self.assertEqual(download.call_count, 3)
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [2, 4])

    @patch.object(archive.time, "sleep")
    @patch.object(archive, "download")
    def test_permanent_http_error_no_retry(self, download, sleep):
        download.side_effect = HTTPError(self.url, 404, "Not Found", {}, None)
        with self.assertRaises(HTTPError):
            archive.download_with_retry(self.url)
        download.assert_called_once()
        sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()
