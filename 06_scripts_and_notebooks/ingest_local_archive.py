#!/usr/bin/env python3
"""
Index and hash local archival files from C:\github\lhotsky\archives into
C:\github\australian-history\01_raw_archives\local_google_archive_index.jsonl
and merge Australian-history entries into acquisition_ledger.jsonl.

Read-only with respect to the source directory: computes MD5, SHA-256, and
BLAKE3 digests, detects exact duplicates by BLAKE3, and tags scope.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
from typing import Dict, List, Tuple

import blake3

NON_AU_HINTS = (
    "timbl history",
    "knights templar",
    "order of the temple",
    "arabization",
    "berners-lee",
    "vannevarbush",
    "aswemaythink",
    "cerf74",
    "hospitals",
    "new_view_of_london",
    "londoncitizens",
    "system_of_arithmetic",
    "mathematical_manual",
    "dtic_ada",
)

AU_HINTS = (
    "lhotsky",
    "mcfarlane",
    "macfarlane",
    "arrochybeg",
    "omeo",
    "monaro",
    "menero",
    "snowy",
    "alps",
    "cobberas",
    "cattlemen",
    "high country",
    "southern_country",
    "exploration of australia",
    "tr43-01",
    "song_nla",
    "trove",
    "digitalibrary",
    "mcav",
    "puls polonii",
    "pacificislanders",
    "maps",
    "timelines",
    "entered",
)


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def compute_digests(path: pathlib.Path) -> Dict[str, str]:
    md5_h = hashlib.md5()
    sha256_h = hashlib.sha256()
    b3_h = blake3.blake3()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            md5_h.update(chunk)
            sha256_h.update(chunk)
            b3_h.update(chunk)
    return {
        "md5": md5_h.hexdigest(),
        "sha256": sha256_h.hexdigest(),
        "blake3": b3_h.hexdigest(),
    }


def classify_scope(rel_posix: str) -> str:
    low = rel_posix.lower()
    if any(h in low for h in NON_AU_HINTS):
        return "other_general_history"
    if any(h in low for h in AU_HINTS):
        return "australian_history_core"
    return "unclassified_review"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source-dir",
        type=pathlib.Path,
        default=pathlib.Path(r"C:\github\lhotsky\archives"),
    )
    parser.add_argument(
        "--base-dir",
        type=pathlib.Path,
        default=pathlib.Path(r"C:\github\australian-history"),
    )
    args = parser.parse_args()

    src_root = args.source_dir.resolve()
    raw_dir = args.base_dir / "01_raw_archives"
    raw_dir.mkdir(parents=True, exist_ok=True)
    index_path = raw_dir / "local_google_archive_index.jsonl"
    ledger_path = raw_dir / "acquisition_ledger.jsonl"

    files = sorted(p for p in src_root.rglob("*") if p.is_file())
    seen_blake3: Dict[str, str] = {}
    indexed: List[Dict] = []
    scope_counts: Dict[str, int] = {}
    dup_count = 0

    for p in files:
        rel = p.relative_to(src_root).as_posix()
        size_bytes = p.stat().st_size
        digests = compute_digests(p)
        b3 = digests["blake3"]
        dup_of = seen_blake3.get(b3)
        if dup_of is None:
            seen_blake3[b3] = rel
        else:
            dup_count += 1
        scope = classify_scope(rel)
        scope_counts[scope] = scope_counts.get(scope, 0) + 1
        rec = {
            "source_repo": "local_google_drive_archive",
            "source_abspath": str(p),
            "source_relpath": rel,
            "filename": p.name,
            "ext": p.suffix.lower(),
            "size_bytes": size_bytes,
            "sentinel_42mib_ok": size_bytes <= 42 * 1024 * 1024,
            "scope": scope,
            "duplicate_of": dup_of,
            "indexed_at_utc": utc_now_iso(),
            **digests,
        }
        indexed.append(rec)

    with index_path.open("w", encoding="utf-8") as fh:
        for rec in indexed:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Merge ONLY confirmed unique australian_history_core entries into acquisition_ledger.jsonl
    # (unclassified_review & other_general_history remain in local_google_archive_index.jsonl only)
    existing: Dict[Tuple[str, str], Dict] = {}
    if ledger_path.exists():
        with ledger_path.open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                r = json.loads(line)
                if r.get("source_repo") == "local_google_drive_archive":
                    continue
                key = (r.get("source_repo", ""), r.get("local_relpath", r.get("source_relpath", "")))
                existing[key] = r

    merged_count = 0
    for rec in indexed:
        if rec["scope"] != "australian_history_core" or rec["duplicate_of"] is not None:
            continue
        ledger_rec = {
            "source_repo": "local_google_drive_archive",
            "series_dir": "local_google_archive",
            "scope": rec["scope"],
            "volume_title": f"Local Google Drive Archive: {rec['source_relpath']}",
            "filename": rec["filename"],
            "local_relpath": f"external:C:/github/lhotsky/archives/{rec['source_relpath']}",
            "size_bytes": rec["size_bytes"],
            "downloaded": True,
            "md5": rec["md5"],
            "sha256": rec["sha256"],
            "blake3": rec["blake3"],
            "acquired_at_utc": rec["indexed_at_utc"],
        }
        existing[(ledger_rec["source_repo"], ledger_rec["local_relpath"])] = ledger_rec
        merged_count += 1

    with ledger_path.open("w", encoding="utf-8") as fh:
        for key in sorted(existing.keys()):
            fh.write(json.dumps(existing[key], ensure_ascii=False) + "\n")

    print(f"[Local Archive] Indexed {len(indexed)} files ({dup_count} exact duplicates).")
    print(f"[Local Archive] Scope breakdown: {scope_counts}")
    print(f"[Local Archive] Merged {merged_count} unique non-other entries into {ledger_path}")


if __name__ == "__main__":
    main()
