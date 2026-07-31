#!/usr/bin/env python3
"""Build a deterministic SHA-256 data snapshot hash for a research dossier."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def canonical_json_bytes(path: Path) -> bytes:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return path.read_bytes()
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def iter_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(item for item in path.rglob("*") if item.is_file())
        elif path.is_file():
            files.append(path)
        else:
            raise FileNotFoundError(path)
    return sorted(files, key=lambda item: str(item).lower())


def build_snapshot(paths: list[Path]) -> dict[str, Any]:
    files = iter_files(paths)
    digest = hashlib.sha256()
    entries: list[dict[str, Any]] = []
    roots = [path.resolve() for path in paths]

    for file_path in files:
        resolved = file_path.resolve()
        rel = relative_name(resolved, roots)
        payload = canonical_json_bytes(resolved)
        file_hash = hashlib.sha256(payload).hexdigest()
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(file_hash.encode("ascii"))
        digest.update(b"\0")
        entries.append({
            "path": rel,
            "bytes": len(payload),
            "sha256": file_hash,
        })

    return {
        "dataSnapshotHash": digest.hexdigest(),
        "generatedAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "fileCount": len(entries),
        "files": entries,
    }


def relative_name(path: Path, roots: list[Path]) -> str:
    for root in roots:
        try:
            if root.is_dir():
                return path.relative_to(root).as_posix()
            return path.name
        except ValueError:
            continue
    return path.name


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Files or directories to include.")
    parser.add_argument("--write", type=Path, help="Optional JSON trace output path.")
    args = parser.parse_args()

    snapshot = build_snapshot(args.paths)
    output = json.dumps(snapshot, ensure_ascii=False, indent=2)
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(output + "\n", encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())