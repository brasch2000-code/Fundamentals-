"""Scan course raw materials and vault_solutions for file changes and duplicates."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CHUNK_SIZE = 65536


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _is_respaldo(path: Path) -> bool:
    return any(part.lower() == "respaldo" for part in path.parts)


def _target_dirs(root: Path, course: str | None) -> list[Path]:
    dirs: list[Path] = []
    courses_dir = root / "courses"
    if course:
        cdir = courses_dir / course
        dirs.extend([cdir / "raw" / "actual", cdir / "raw" / "otros_semestres"])
        vdir = root / "vault_solutions" / course
        if vdir.is_dir():
            dirs.append(vdir)
    else:
        if courses_dir.is_dir():
            for cdir in sorted(courses_dir.iterdir()):
                if cdir.is_dir() and not _is_respaldo(cdir):
                    dirs.append(cdir / "raw" / "actual")
                    dirs.append(cdir / "raw" / "otros_semestres")
        vroot = root / "vault_solutions"
        if vroot.is_dir():
            for item in sorted(vroot.iterdir()):
                if not _is_respaldo(item):
                    dirs.append(item)
    return dirs


def _in_course_scope(rel_posix: str, course: str | None) -> bool:
    if not course:
        return True
    prefixes = (
        f"courses/{course}/raw/actual/",
        f"courses/{course}/raw/otros_semestres/",
        f"vault_solutions/{course}/",
    )
    return rel_posix.startswith(prefixes)


def _load_manifest(manifest_path: Path) -> dict[str, dict[str, Any]]:
    if not manifest_path.is_file():
        return {}
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    if isinstance(data, dict) and isinstance(data.get("files"), dict):
        return {str(k): v for k, v in data["files"].items() if isinstance(v, dict)}
    if isinstance(data, dict):
        return {str(k): v for k, v in data.items() if isinstance(v, dict) and "sha256" in v}
    return {}


def _write_manifest_atomic(manifest_path: Path, files_map: dict[str, dict[str, Any]]) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = manifest_path.with_name(f"{manifest_path.name}.{os.getpid()}.tmp")
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "files": dict(sorted(files_map.items())),
    }
    tmp_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp_path, manifest_path)


def scan_changes(
    root: Path,
    manifest_path: Path | None = None,
    course: str | None = None,
) -> dict[str, Any]:
    """Scan allowed directories, update manifest atomically, and classify changes."""
    root = root.resolve()
    mpath = manifest_path.resolve() if manifest_path is not None else (root / "state" / "file_manifest.json")

    previous_all = _load_manifest(mpath)
    previous_scoped = {
        k: v for k, v in previous_all.items() if _in_course_scope(k, course)
    }

    current_scoped: dict[str, dict[str, Any]] = {}
    seen_paths: set[Path] = set()

    for target in _target_dirs(root, course):
        if not target.exists() or _is_respaldo(target):
            continue
        candidates = [target] if target.is_file() else sorted(target.rglob("*"))
        for fpath in candidates:
            if not fpath.is_file():
                continue
            resolved = fpath.resolve()
            if resolved in seen_paths or _is_respaldo(fpath.relative_to(root)):
                continue
            seen_paths.add(resolved)
            rel_posix = fpath.relative_to(root).as_posix()
            stat = fpath.stat()
            current_scoped[rel_posix] = {
                "sha256": _sha256_file(fpath),
                "size": stat.st_size,
                "mtime_ns": stat.st_mtime_ns,
            }

    new_files: list[str] = []
    modified_files: list[str] = []
    deleted_files: list[str] = []

    for rel_path, meta in sorted(current_scoped.items()):
        prev = previous_scoped.get(rel_path)
        if prev is None:
            new_files.append(rel_path)
        elif prev.get("sha256") != meta["sha256"]:
            modified_files.append(rel_path)

    for rel_path in sorted(previous_scoped):
        if rel_path not in current_scoped:
            deleted_files.append(rel_path)

    by_hash: dict[str, list[str]] = defaultdict(list)
    for rel_path, meta in sorted(current_scoped.items()):
        by_hash[meta["sha256"]].append(rel_path)

    duplicates = [
        {"sha256": digest, "paths": paths}
        for digest, paths in sorted(by_hash.items())
        if len(paths) >= 2
    ]

    updated_all = {
        k: v for k, v in previous_all.items() if not _in_course_scope(k, course)
    }
    updated_all.update(current_scoped)
    _write_manifest_atomic(mpath, updated_all)

    return {
        "root": str(root),
        "manifest_path": str(mpath),
        "course": course,
        "total_scanned": len(current_scoped),
        "new": new_files,
        "modified": modified_files,
        "deleted": deleted_files,
        "duplicates": duplicates,
    }


def _format_summary(report: dict[str, Any]) -> str:
    lines = [
        f"Scanned {report['total_scanned']} file(s) -> manifest: {report['manifest_path']}",
        f"NEW ({len(report['new'])}): {', '.join(report['new']) if report['new'] else 'none'}",
        f"MODIFIED ({len(report['modified'])}): {', '.join(report['modified']) if report['modified'] else 'none'}",
        f"DELETED ({len(report['deleted'])}): {', '.join(report['deleted']) if report['deleted'] else 'none'}",
    ]
    if report["duplicates"]:
        dup_desc = "; ".join(
            f"{d['sha256'][:12]}: [{', '.join(d['paths'])}]" for d in report["duplicates"]
        )
        lines.append(f"DUPLICATE ({len(report['duplicates'])} group(s)): {dup_desc}")
    else:
        lines.append("DUPLICATE (0): none")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scan raw academic files for changes and duplicates.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (default: repo root).",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=None,
        help="Path to file_manifest.json (default: <root>/state/file_manifest.json).",
    )
    parser.add_argument(
        "--course",
        type=str,
        default=None,
        help="Optional course SIGLA to filter scan.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Output machine-readable JSON.",
    )
    args = parser.parse_args(argv)
    report = scan_changes(root=args.root, manifest_path=args.manifest, course=args.course)
    if args.as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(_format_summary(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
