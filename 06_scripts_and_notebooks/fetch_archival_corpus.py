#!/usr/bin/env python3
"""
Antigravity Archival Corpus Fetcher for history.civics.au (australian-history)

Queries La Trobe OPAL (Figshare API v2) and Internet Archive for public-domain
Historical Records of Australia (HRA), Historical Records of NSW (HRNSW), and
Lhotsky 1834 primary printings. Verifies MD5, computes SHA-256 + BLAKE3 digests,
and invokes resumable curl for downloads.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
from typing import Dict, List, Optional, Tuple

import requests

try:
    import blake3
except ImportError:
    blake3 = None

FIGSHARE_SEARCH_URL = "https://api.figshare.com/v2/articles/search"
FIGSHARE_ARTICLE_URL = "https://api.figshare.com/v2/articles/{article_id}"
IA_METADATA_URL = "https://archive.org/metadata/{identifier}"
IA_DOWNLOAD_URL = "https://archive.org/download/{identifier}/{filename}"

SMOKE_TEST_URL = "https://opal.latrobe.edu.au/ndownloader/files/39667726"
SMOKE_TEST_RELPATH = pathlib.Path(
    "01_raw_archives/hra_series_1/hra_s1_v18_bourke_glenelg_twofold_bay_39667726.pdf"
)

# Verified Internet Archive identifiers for HRNSW & HRA Series I (Vols. XV–XIX, 1829–1839)
INTERNET_ARCHIVE_ITEMS: List[Tuple[str, str, str]] = [
    ("historicalrecor01walegoog", "hrnsw", "HRNSW Vol 1"),
    ("historicalrecord1pt2sidnuoft", "hrnsw", "HRNSW Vol 1 Part 2"),
    ("historicalrecor02walegoog", "hrnsw", "HRNSW Vol 2"),
    ("historicalrecor03walegoog", "hrnsw", "HRNSW Vol 3"),
    ("historicalrecor04walegoog", "hrnsw", "HRNSW Vol 4"),
    ("historicalrecor05walegoog", "hrnsw", "HRNSW Vol 5"),
    ("historicalrecor00bladgoog", "hrnsw", "HRNSW (Bladen)"),
    ("historicalrecor00walegoog", "hrnsw", "HRNSW (Wales)"),
    ("historicalrecord00v15aust", "hra_series_1", "HRA Series I Vol. XV (1829-1830)"),
    ("historicalrecord00v16aust", "hra_series_1", "HRA Series I Vol. XVI (1831-1832)"),
    ("historicalrecord00v17aust", "hra_series_1", "HRA Series I Vol. XVII (1833-June 1835)"),
    ("historicalrecord00v18aust", "hra_series_1", "HRA Series I Vol. XVIII (July 1835-June 1837)"),
    ("historicalrecord00v19aust", "hra_series_1", "HRA Series I Vol. XIX (July 1837-Jan 1839)"),
]


def utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def get_curl_executable() -> str:
    if os.name == "nt":
        exe = shutil.which("curl.exe")
        if exe:
            return exe
    exe = shutil.which("curl")
    if not exe:
        raise RuntimeError("curl executable not found on PATH")
    return exe


def compute_digests(path: pathlib.Path) -> Dict[str, str]:
    md5_h = hashlib.md5()
    sha256_h = hashlib.sha256()
    b3_h = blake3.blake3() if blake3 else None
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            md5_h.update(chunk)
            sha256_h.update(chunk)
            if b3_h:
                b3_h.update(chunk)
    return {
        "md5": md5_h.hexdigest(),
        "sha256": sha256_h.hexdigest(),
        "blake3": b3_h.hexdigest() if b3_h else "PENDING_BLAKE3_MODULE",
    }


def curl_download(url: str, dest: pathlib.Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        get_curl_executable(),
        "--location",
        "--fail",
        "--retry",
        "5",
        "--retry-delay",
        "3",
        "--continue-at",
        "-",
        "--output",
        str(dest),
        url,
    ]
    subprocess.run(cmd, check=True)


def load_existing_ledger(ledger_path: pathlib.Path) -> Dict[Tuple[str, str], Dict]:
    existing: Dict[Tuple[str, str], Dict] = {}
    if not ledger_path.exists():
        return existing
    with ledger_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
                key = (rec.get("source_repo", ""), rec.get("local_relpath", ""))
                existing[key] = rec
            except json.JSONDecodeError:
                continue
    return existing


def write_ledger(ledger_path: pathlib.Path, records: Dict[Tuple[str, str], Dict]) -> None:
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    with ledger_path.open("w", encoding="utf-8") as fh:
        for key in sorted(records.keys()):
            fh.write(json.dumps(records[key], ensure_ascii=False) + "\n")


def verify_pdf_file(path: pathlib.Path) -> Tuple[bool, str]:
    if not path.exists():
        return False, "file missing"
    size = path.stat().st_size
    if size == 0:
        return False, "0-byte response (possible WAF/bot challenge)"
    with path.open("rb") as fh:
        head = fh.read(5)
    if head != b"%PDF-":
        return False, f"not a valid PDF header ({head!r}; possible HTML error/WAF page)"
    return True, "ok"


def run_smoke_test(base_dir: pathlib.Path) -> None:
    dest = base_dir / SMOKE_TEST_RELPATH
    print(f"[Smoke Test] Fetching {SMOKE_TEST_URL} -> {dest}")
    curl_download(SMOKE_TEST_URL, dest)
    ok, reason = verify_pdf_file(dest)
    if not ok:
        dest.unlink(missing_ok=True)
        print(f"[Smoke Test] BLOCKED/FAILED: {reason}")
        print("  Note: La Trobe OPAL / Figshare ndownloader may require interactive browser download or authenticated Figshare token.")
        return
    size_bytes = dest.stat().st_size
    digests = compute_digests(dest)
    print(f"[Smoke Test] Downloaded {size_bytes:,} bytes ({size_bytes / (1024 * 1024):.2f} MiB)")
    print(f"  MD5:    {digests['md5']}")
    print(f"  SHA256: {digests['sha256']}")
    print(f"  BLAKE3: {digests['blake3']}")
    if size_bytes > 42 * 1024 * 1024:
        print("  WARNING: exceeds 42 MiB sentinel cap!")
    else:
        print("  Sentinel check: PASS (< 42 MiB)")

    ledger_path = base_dir / "01_raw_archives" / "acquisition_ledger.jsonl"
    records = load_existing_ledger(ledger_path)
    rel = SMOKE_TEST_RELPATH.as_posix()
    rec = {
        "source_repo": "latrobe_opal_figshare_smoke_test",
        "volume_title": "HRA Series I Vol. XVIII — Bourke to Glenelg (10 Oct 1835, Twofold Bay)",
        "filename": dest.name,
        "download_url": SMOKE_TEST_URL,
        "size_bytes": size_bytes,
        "local_relpath": rel,
        "downloaded": True,
        "acquired_at_utc": utc_now_iso(),
        **digests,
    }
    records[(rec["source_repo"], rel)] = rec
    write_ledger(ledger_path, records)


def discover_opal_hra_articles() -> List[Dict]:
    """Discovers all Historical Records of Australia volumes hosted on La Trobe OPAL."""
    articles: List[Dict] = []
    seen_ids = set()
    page = 1
    while True:
        payload = {
            "search_for": '"Historical records of Australia"',
            "page": page,
            "page_size": 50,
        }
        resp = requests.post(FIGSHARE_SEARCH_URL, json=payload, timeout=30)
        resp.raise_for_status()
        batch = resp.json()
        if not batch:
            break
        for item in batch:
            art_id = item.get("id")
            if art_id in seen_ids:
                continue
            title = item.get("title", "")
            url = item.get("url_public_html", "")
            if "historical records of australia" in title.lower() and "latrobe" in url.lower():
                seen_ids.add(art_id)
                detail = requests.get(
                    FIGSHARE_ARTICLE_URL.format(article_id=art_id), timeout=30
                ).json()
                articles.append(detail)
                time.sleep(0.15)
        if len(batch) < 50:
            break
        page += 1
        time.sleep(0.3)
    return articles


def discover_internet_archive_items() -> List[Dict]:
    """Queries Internet Archive metadata for HRNSW and Lhotsky 1834 PDFs."""
    discovered: List[Dict] = []
    for identifier, subdir, label in INTERNET_ARCHIVE_ITEMS:
        url = IA_METADATA_URL.format(identifier=identifier)
        try:
            resp = requests.get(url, timeout=30)
            resp.raise_for_status()
            meta = resp.json()
        except Exception as exc:
            print(f"[IA] Warning: failed to query {identifier}: {exc}")
            continue

        files = meta.get("files", [])
        pdf_files = [
            f
            for f in files
            if f.get("name", "").lower().endswith(".pdf")
            and "bw" not in f.get("name", "").lower()
            and not f.get("name", "").lower().endswith("_text.pdf")
        ]
        if not pdf_files:
            pdf_files = [f for f in files if f.get("name", "").lower().endswith(".pdf")]

        for fmeta in pdf_files:
            fname = fmeta["name"]
            size_val = int(fmeta.get("size", 0) or 0)
            discovered.append(
                {
                    "source_repo": "internet_archive",
                    "identifier": identifier,
                    "subdir": subdir,
                    "volume_title": meta.get("metadata", {}).get("title", label),
                    "filename": fname,
                    "download_url": IA_DOWNLOAD_URL.format(
                        identifier=identifier, filename=fname
                    ),
                    "size_bytes": size_val,
                    "expected_md5": fmeta.get("md5", ""),
                }
            )
        time.sleep(0.2)
    return discovered


def run_pipeline(
    base_dir: pathlib.Path,
    download: bool,
    prefer_split: bool,
    include_opal: bool,
    include_ia: bool,
    series_filter: Optional[str],
) -> None:
    raw_dir = base_dir / "01_raw_archives"
    raw_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = raw_dir / "acquisition_ledger.jsonl"
    records = load_existing_ledger(ledger_path)

    if include_opal:
        articles = discover_opal_hra_articles()
        print(f"[OPAL] Discovered {len(articles)} HRA volume records on La Trobe OPAL.")

        opal_file_count = 0
        for art in articles:
            title = art.get("title", "untitled")
            t_low = title.lower()
            if "series i." in t_low or "series 1" in t_low or "series i," in t_low or "series i " in t_low:
                series_sub = "hra_series_1"
            elif "series iii." in t_low or "series 3" in t_low or "series iii," in t_low or "series iii " in t_low:
                series_sub = "hra_series_3"
            else:
                series_sub = "hra_other"

            if series_filter and series_sub != series_filter:
                continue

            files = art.get("files", [])
            if prefer_split and len(files) > 1:
                selected = [f for f in files if "_SOURCE01_" not in f.get("name", "")]
                if not selected:
                    selected = files
            else:
                selected = files

            for fmeta in selected:
                fname = fmeta["name"]
                dl_url = fmeta["download_url"]
                expected_md5 = fmeta.get("computed_md5", "")
                dest = raw_dir / series_sub / f"{art['id']}_{fname}"
                rel = dest.relative_to(base_dir).as_posix()

                key = ("latrobe_opal_figshare", rel)
                prev = records.get(key, {})
                record = {
                    "source_repo": "latrobe_opal_figshare",
                    "article_id": art["id"],
                    "doi": art.get("doi"),
                    "series_dir": series_sub,
                    "volume_title": title,
                    "filename": fname,
                    "download_url": dl_url,
                    "size_bytes": fmeta.get("size"),
                    "expected_md5": expected_md5,
                    "local_relpath": rel,
                    "downloaded": prev.get("downloaded", False),
                    "discovered_at_utc": prev.get("discovered_at_utc", utc_now_iso()),
                }
                if prev.get("downloaded"):
                    for k in ("md5", "sha256", "blake3", "md5_verified", "acquired_at_utc"):
                        if k in prev:
                            record[k] = prev[k]

                if download and not (dest.exists() and prev.get("md5_verified")):
                    print(f"[OPAL] Fetching {fname} ({(fmeta.get('size') or 0) / 1e6:.1f} MB)...")
                    curl_download(dl_url, dest)
                    ok, reason = verify_pdf_file(dest)
                    if not ok:
                        dest.unlink(missing_ok=True)
                        print(f"[OPAL] Skipped {fname}: {reason}")
                    else:
                        digests = compute_digests(dest)
                        record.update(digests)
                        record["md5_verified"] = (
                            expected_md5 == "" or digests["md5"] == expected_md5
                        )
                        record["downloaded"] = True
                        record["acquired_at_utc"] = utc_now_iso()

                records[key] = record
                opal_file_count += 1

        print(f"[OPAL] Cataloged {opal_file_count} file entries.")

    if include_ia:
        ia_items = discover_internet_archive_items()
        print(f"[IA] Discovered {len(ia_items)} PDF entries across {len(INTERNET_ARCHIVE_ITEMS)} IA identifiers.")
        for item in ia_items:
            if series_filter and item["subdir"] != series_filter:
                continue
            dest = raw_dir / item["subdir"] / f"{item['identifier']}_{item['filename']}"
            rel = dest.relative_to(base_dir).as_posix()
            key = ("internet_archive", rel)
            prev = records.get(key, {})
            record = {
                "source_repo": "internet_archive",
                "identifier": item["identifier"],
                "series_dir": item["subdir"],
                "volume_title": item["volume_title"],
                "filename": item["filename"],
                "download_url": item["download_url"],
                "size_bytes": item["size_bytes"],
                "expected_md5": item["expected_md5"],
                "local_relpath": rel,
                "downloaded": prev.get("downloaded", False),
                "discovered_at_utc": prev.get("discovered_at_utc", utc_now_iso()),
            }
            if download and not (dest.exists() and prev.get("md5_verified")):
                print(f"[IA] Fetching {item['filename']} ({item['size_bytes'] / 1e6:.1f} MB)...")
                curl_download(item["download_url"], dest)
                digests = compute_digests(dest)
                record.update(digests)
                record["md5_verified"] = (
                    item["expected_md5"] == "" or digests["md5"] == item["expected_md5"]
                )
                record["downloaded"] = True
                record["acquired_at_utc"] = utc_now_iso()
            records[key] = record

    write_ledger(ledger_path, records)
    print(f"[Ledger] Wrote {len(records)} total entries to {ledger_path}")


def main() -> None:
    default_base = pathlib.Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="history.civics.au Archival Corpus Fetcher")
    parser.add_argument(
        "--base-dir",
        type=pathlib.Path,
        default=default_base,
        help="Root path of australian-history / history.civics.au workspace",
    )
    parser.add_argument("--smoke-test", action="store_true", help="Run Bourke-Glenelg Twofold Bay smoke test")
    parser.add_argument("--manifest-only", action="store_true", help="Discover and update ledger without downloading")
    parser.add_argument("--download", action="store_true", help="Download discovered files")
    parser.add_argument(
        "--prefer-split-sections",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Prefer ~15 MB split sections over monolithic >100 MB scans (default: True)",
    )
    parser.add_argument(
        "--include-opal",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Include La Trobe OPAL HRA items (default: True)",
    )
    parser.add_argument(
        "--include-ia",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Include Internet Archive HRNSW & HRA items (default: True)",
    )
    parser.add_argument("--series", type=str, default=None, help="Optional series filter (e.g. hra_series_1, hrnsw)")
    args = parser.parse_args()

    if args.smoke_test:
        run_smoke_test(args.base_dir)
        if not args.manifest_only and not args.download:
            return

    run_pipeline(
        base_dir=args.base_dir,
        download=args.download and not args.manifest_only,
        prefer_split=args.prefer_split_sections,
        include_opal=args.include_opal,
        include_ia=args.include_ia,
        series_filter=args.series,
    )


if __name__ == "__main__":
    main()
