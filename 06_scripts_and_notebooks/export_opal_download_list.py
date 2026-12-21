#!/usr/bin/env python3
"""Generate OPAL_MANUAL_DOWNLOAD_LIST.md from acquisition_ledger.jsonl."""

import json
import pathlib
from collections import defaultdict

BASE = pathlib.Path(r"C:\github\australian-history\01_raw_archives")
LEDGER = BASE / "acquisition_ledger.jsonl"
OUT = BASE / "OPAL_MANUAL_DOWNLOAD_LIST.md"

by_article = defaultdict(list)
with LEDGER.open("r", encoding="utf-8") as fh:
    for line in fh:
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("source_repo") == "latrobe_opal_figshare" and not r.get("downloaded"):
            by_article[(r.get("series_dir", "hra_other"), r.get("article_id"), r.get("volume_title", ""), r.get("doi", ""))].append(r)

PRIORITY_MARKERS = (
    "volume xv,", "volume xvi,", "volume xvii,", "volume xviii,",
    "volume xix,", "volume xx,", "volume xxi,", "volume xxii,",
    "volume xxiii,", "volume xxiv,", "volume xxv,", "volume xxvi,"
)

def is_priority(title: str) -> bool:
    t = title.lower()
    return any(m in t for m in PRIORITY_MARKERS)

lines = [
    "# La Trobe OPAL — Manual Browser Download List (WAF-Gated Files)",
    "",
    "La Trobe OPAL's `ndownloader` endpoint is gated by an AWS WAF anti-bot challenge for non-browser clients.",
    "Save downloaded PDFs into the target subfolder shown under each volume (`01_raw_archives/hra_series_1/` or `hra_series_3/`),",
    "preserving the filename (or prefixing with `<article_id>_`). Once saved, we can verify MD5/SHA-256/BLAKE3 against `acquisition_ledger.jsonl`.",
    "",
    "## Priority Wave 1A — HRA Series I, Vols. XV–XXVI (1829–1848: Limits of Location, Lhotsky, Twofold Bay, Squatting Act, Irish Emigration & Border)",
    "",
]

def emit_group(items):
    for (series_dir, art_id, title, doi), files in sorted(items, key=lambda x: x[0][2]):
        doi_url = f"https://doi.org/{doi}" if doi else f"https://opal.latrobe.edu.au/articles/book/{art_id}"
        lines.append(f"### {title}")
        lines.append(f"- **OPAL Page / DOI:** {doi_url}")
        lines.append(f"- **Target Folder:** `C:\\github\\australian-history\\01_raw_archives\\{series_dir}\\`")
        for f in sorted(files, key=lambda x: x["filename"]):
            mb = (f.get("size_bytes") or 0) / (1024 * 1024)
            fid = f["download_url"].rstrip("/").split("/")[-1]
            opal_dl = f"https://opal.latrobe.edu.au/ndownloader/files/{fid}"
            lines.append(f"  - `{f['filename']}` ({mb:.1f} MiB) — [OPAL Download]({opal_dl}) | MD5: `{f.get('expected_md5', '')}`")
        lines.append("")

priority_items = [kv for kv in by_article.items() if kv[0][0] == "hra_series_1" and is_priority(kv[0][2])]
other_items = [kv for kv in by_article.items() if kv not in priority_items]

emit_group(priority_items)
lines.append("## Wave 1B — Remaining HRA Series I, Series III & Other Volumes")
lines.append("")
emit_group(other_items)

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {OUT} ({len(priority_items)} priority volumes, {len(other_items)} remaining volumes)")
for (series_dir, art_id, title, doi), files in sorted(priority_items, key=lambda x: x[0][2]):
    print(f"PRIORITY | {art_id} | {len(files)} files | https://doi.org/{doi} | {title}")
