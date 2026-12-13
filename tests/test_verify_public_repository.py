import hashlib
import sys
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.verify_public_repository import verify_root_manifest


REPLICATION_SCRIPTS = Path(__file__).resolve().parents[1] / "replication/2026-12-11/scripts"
if REPLICATION_SCRIPTS.is_dir():
    sys.path.insert(0, str(REPLICATION_SCRIPTS))
    from verify_southeastcon_evidence import same_statistics
else:
    same_statistics = None


class PublishedManifestTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        (self.root / "sample.txt").write_bytes(b"published evidence\n")
        self.row = {"path": "sample.txt", "bytes": (self.root / "sample.txt").stat().st_size,
                    "sha256": hashlib.sha256(b"published evidence\n").hexdigest()}

    def manifest(self, rows):
        (self.root / "MANIFEST.json").write_text(json.dumps({
            "files": rows, "file_count": len(rows),
            "total_uncompressed_bytes": sum(row["bytes"] for row in rows),
        }))

    def test_valid_inventory(self):
        self.manifest([self.row])
        self.assertEqual(verify_root_manifest(self.root, {"sample.txt"}), 1)

    def test_changed_bytes_same_size(self):
        self.manifest([self.row])
        (self.root / "sample.txt").write_bytes(b"X" * self.row["bytes"])
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            verify_root_manifest(self.root)

    def test_missing_file(self):
        self.manifest([self.row])
        (self.root / "sample.txt").unlink()
        with self.assertRaisesRegex(ValueError, "Missing"):
            verify_root_manifest(self.root)

    def test_unlisted_tracked_file(self):
        self.manifest([self.row])
        with self.assertRaisesRegex(ValueError, "inventory mismatch"):
            verify_root_manifest(self.root, {"sample.txt", "unexpected.txt"})

    def test_duplicate_path(self):
        self.manifest([self.row, self.row])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            verify_root_manifest(self.root)

    @unittest.skipIf(same_statistics is None, "requires December extension")
    def test_statistics_roundoff_only(self):
        self.assertTrue(same_statistics({"sd": 0.5773502691896257, "n": 3},
                                        {"sd": 0.5773502691896258, "n": 3}))
        self.assertFalse(same_statistics({"sd": 0.57735, "n": 3},
                                         {"sd": 0.5773502691896258, "n": 3}))
        self.assertFalse(same_statistics({"n": 3}, {"n": 4}))
        self.assertFalse(same_statistics({"n": 3}, {"n": 3.0}))
        self.assertFalse(same_statistics([1, 2], [1, 2, 3]))

    def test_path_escape(self):
        self.manifest([dict(self.row, path="../outside.txt")])
        with self.assertRaisesRegex(ValueError, "Invalid root manifest path"):
            verify_root_manifest(self.root)


if __name__ == "__main__":
    unittest.main()
