#!/usr/bin/env python3
"""
Verify browser-downloaded La Trobe OPAL HRA PDFs (e.g. in
C:\\github\\lhotsky\\archives\\Governors despatches) against expected MD5s
in acquisition_ledger.jsonl, compute SHA-256 + BLAKE3 digests, check the
42 MiB sentinel cap, and update acquisition_ledger.jsonl.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
from typing import Dict, List, Tuple

import blake3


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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--downloads-dir",
        type=pathlib.Path,
        default=pathlib.Path(r"C:\github\lhotsky\archives\Governors despatches"),
    )
    parser.add_argument(
        "--ledger",
        type=pathlib.Path,
        default=pathlib.Path(r"C:\github\australian-history\01_raw_archives\acquisition_ledger.jsonl"),
    )
    args = parser.parse_args()

    dl_dir = args.downloads_dir.resolve()
    if not dl_dir.exists():
        raise SystemExit(f"Directory not found: {dl_dir}")

    records: List[Dict] = []
    by_md5: Dict[str, Dict] = {}
    by_fname: Dict[str, Dict] = {}
    with args.ledger.open("r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            records.append(r)
            if r.get("source_repo") == "latrobe_opal_figshare":
                if r.get("expected_md5"):
                    by_md5[r["expected_md5"].lower()] = r
                if r.get("filename"):
                    by_fname[r["filename"].lower()] = r

    files = sorted(p for p in dl_dir.rglob("*") if p.is_file())
    print(f"Found {len(files)} files in {dl_dir}")

    matched_md5 = 0
    matched_extra = 0
    zip_files = []
    for p in files:
        size = p.stat().st_size
        mb = size / (1024 * 1024)
        ext = p.suffix.lower()
        if ext == ".zip":
            zip_files.append((p.name, mb))
            print(f"  [ZIP] {p.name} ({mb:.1f} MiB) — needs extraction")
            continue
        digests = compute_digests(p)
        md5 = digests["md5"].lower()
        rec = by_md5.get(md5)
        if rec is not None:
            rec["downloaded"] = True
            rec["md5_verified"] = True
            rec["md5"] = digests["md5"]
            rec["sha256"] = digests["sha256"]
            rec["blake3"] = digests["blake3"]
            rec["local_verified_path"] = str(p)
            rec["acquired_at_utc"] = utc_now_iso()
            matched_md5 += 1
            sentinel = "OK" if size <= 42 * 1024 * 1024 else ">42MiB"
            print(f"  [MD5 MATCH] {p.name} ({mb:.1f} MiB, {sentinel}) -> {rec.get('volume_title','')[:70]}")
        else:
            # Could be a SOURCE01 monolithic PDF or another volume not in split list
            rec_fn = by_fname.get(p.name.lower())
            extra_rec = {
                "source_repo": "latrobe_opal_local_manual",
                "series_dir": "hra_series_1",
                "volume_title": f"Local Governors Despatches: {p.relative_to(dl_dir).as_posix()}",
                "filename": p.name,
                "local_relpath": f"external:{p.as_posix()}",
                "size_bytes": size,
                "downloaded": True,
                "md5_verified": rec_fn is not None and rec_fn.get("expected_md5", "").lower() == md5,
                "acquired_at_utc": utc_now_iso(),
                **digests,
            }
            # Avoid duplicate insertion
            records = [
                r for r in records
                if not (r.get("source_repo") == "latrobe_opal_local_manual" and r.get("local_relpath") == extra_rec["local_relpath"])
            ]
            records.append(extra_rec)
            matched_extra += 1
            sentinel = "OK" if size <= 42 * 1024 * 1024 else ">42MiB"
            print(f"  [EXTRA/FULL] {p.name} ({mb:.1f} MiB, {sentinel}) | BLAKE3={digests['blake3'][:16]}")

    with args.ledger.open("w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\nSummary: {matched_md5} OPAL MD5-verified matches, {matched_extra} additional PDFs/files registered, {len(zip_files)} ZIP archives.")


if __name__ == "__main__":
    main()
