#!/usr/bin/env python3
"""
Sweep HRA Series I Vol. XVIII (July 1835 - June 1837)
[historicalrecord00v18aust_historicalrecord00v18aust.pdf]
for H1 (1836 Squatting Act, Monaro/Maneroo), H2 (Bourke 10 Oct 1835 Twofold Bay),
and H3 (Atkinson/Verner, Ulster/Irish immigrants, 10,000, Eden, Omeo, Cape Howe).
"""

from __future__ import annotations

import json
import pathlib
import re
import fitz  # PyMuPDF

PDF_PATH = pathlib.Path(
    r"C:\github\australian-history\01_raw_archives\hra_series_1\historicalrecord00v18aust_historicalrecord00v18aust.pdf"
)
OUT_JSON = pathlib.Path(
    r"C:\github\australian-history\02_staging_extracted\hra_vol18_sweep.json"
)

PATTERNS = {
    "twofold_bay": re.compile(r"twofold\s+bay|two\s+fold\s+bay", re.I),
    "eden": re.compile(r"\beden\b", re.I),
    "maneroo_monaro": re.compile(r"maneroo|monaro|monarro|menero", re.I),
    "omeo": re.compile(r"\bomeo\b", re.I),
    "cape_howe": re.compile(r"cape\s+howe", re.I),
    "verner_atkinson": re.compile(r"\bverner\b|\batkinson\b|\bulster\b", re.I),
    "irish_emig": re.compile(r"\birish\b.{0,80}(emigra|immigra|settl|famil|colon)|\b(emigra|immigra|settl|famil).{0,80}\birish\b", re.I | re.S),
    "ten_thousand": re.compile(r"10,000|ten\s+thousand", re.I),
    "bourke_10oct1835": re.compile(r"10\s+october,?\s+1835|10th\s+october,?\s+1835", re.I),
    "squatting_1836": re.compile(r"7\s+wm\.?\s+iv|7\s+gul\.?\s+iv|limits\s+of\s+location|beyond\s+the\s+boundaries", re.I),
    "lhotsky": re.compile(r"lhotsky", re.I),
    "macfarlane": re.compile(r"macfarlane|mcfarlane|m'farlane", re.I),
}

doc = fitz.open(PDF_PATH)
print(f"Opened {PDF_PATH.name}: {len(doc)} pages")

hits = {k: [] for k in PATTERNS}
bourke_oct_pages = []

for i in range(len(doc)):
    txt = doc[i].get_text("text")
    if not txt:
        continue
    for k, pat in PATTERNS.items():
        m = pat.search(txt)
        if m:
            start = max(0, m.start() - 180)
            end = min(len(txt), m.end() + 260)
            snippet = re.sub(r"\s+", " ", txt[start:end]).strip()
            hits[k].append({"pdf_page": i + 1, "snippet": snippet})
            if k == "bourke_10oct1835":
                bourke_oct_pages.append(i + 1)

summary = {k: len(v) for k, v in hits.items()}
print("Hit counts:", json.dumps(summary, indent=2))

# Dump full text of Bourke 10 Oct 1835 + surrounding 6 pages and all twofold_bay / verner_atkinson / ten_thousand hits
extract = {
    "pdf_path": str(PDF_PATH),
    "page_count": len(doc),
    "summary": summary,
    "hits": hits,
    "bourke_10oct1835_full_pages": {},
}

for pno in bourke_oct_pages[:3]:
    for offset in range(0, 7):
        idx = pno - 1 + offset
        if 0 <= idx < len(doc):
            extract["bourke_10oct1835_full_pages"][idx + 1] = doc[idx].get_text("text")

OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
OUT_JSON.write_text(json.dumps(extract, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Wrote {OUT_JSON}")
for k in ("twofold_bay", "verner_atkinson", "irish_emig", "ten_thousand", "omeo", "cape_howe", "maneroo_monaro", "lhotsky", "macfarlane"):
    if hits[k]:
        print(f"\n--- {k} ({len(hits[k])} hits, showing up to 5) ---")
        for h in hits[k][:5]:
            print(f"  p.{h['pdf_page']}: {h['snippet'][:220]}")
