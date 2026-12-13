#!/usr/bin/env python3
"""Read-only verification of the two published evidence collections."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPLICATION = "replication/2026-12-11"


def verify_root_manifest(root: Path, expected_paths: set[str] | None = None) -> int:
    """Verify exact published bytes, not a newly generated archive or manifest."""
    root = root.resolve()
    manifest = json.loads((root / "MANIFEST.json").read_text(encoding="utf-8"))
    rows = manifest["files"]
    if not isinstance(rows, list) or manifest["file_count"] != len(rows):
        raise ValueError("Root manifest file count does not match its entries")
    listed = set()
    total_bytes = 0
    for row in rows:
        name = row["path"]
        rel = PurePosixPath(name)
        if (rel.is_absolute() or ".." in rel.parts or rel.as_posix() != name
                or name in (".", "MANIFEST.json") or not rel.parts
                or rel.parts[0] == "replication"):
            raise ValueError(f"Invalid root manifest path: {name}")
        if name in listed:
            raise ValueError(f"Duplicate root manifest path: {name}")
        listed.add(name)
        path = root / name
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f"Missing or non-regular published file: {name}")
        content = path.read_bytes()
        if len(content) != row["bytes"]:
            raise ValueError(f"Published file size mismatch: {name}")
        if not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) or hashlib.sha256(content).hexdigest() != row["sha256"]:
            raise ValueError(f"Published file SHA-256 mismatch: {name}")
        total_bytes += len(content)
    if total_bytes != manifest["total_uncompressed_bytes"]:
        raise ValueError("Root manifest total size does not match its entries")
    if expected_paths is not None and expected_paths != listed:
        raise ValueError(f"Root inventory mismatch: unlisted={sorted(expected_paths-listed)}, missing={sorted(listed-expected_paths)}")
    return len(listed)


def tracked_root_paths(root: Path) -> set[str] | None:
    """Use the Git inventory in a clone; exported archives still get byte checks."""
    if not (root / ".git").exists():
        return None
    output = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
    return {p for p in output.decode("utf-8").split("\0")
            if p and p != "MANIFEST.json" and not p.startswith(REPLICATION + "/")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="Public checkout or exported repository root")
    root = parser.parse_args().root.resolve()
    try:
        count = verify_root_manifest(root, tracked_root_paths(root))
        print(f"Verified {count} published root manifest entries (SHA-256 and size).", flush=True)
        if not (root / ".git").exists():
            print("Exported tree: checked listed files; exact Git inventory requires a clone.", flush=True)
        extension = root / REPLICATION
        subprocess.run([sys.executable, str(extension / "scripts/verify_southeastcon_evidence.py")],
                       cwd=extension, check=True)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"Public evidence verification failed: {exc}", file=sys.stderr)
        return 1
    print("Both published evidence collections verified. No Java tests or LLM generations were rerun.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
