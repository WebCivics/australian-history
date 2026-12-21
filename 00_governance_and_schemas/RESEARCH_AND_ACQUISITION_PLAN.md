# `history.civics.au` — Archival Research & Document Acquisition Plan

**Document Version:** 1.1  
**Status:** Draft for Review (Pre-Acquisition)  
**Author / Architect:** Timothy Charles Holborn  
**Date:** December 2026  
**Target Ecosystem:** `history.civics.au`, `civics.au`, `observatory.civics.au`, `qualiaDB`, `etalon`, `hmc-kit`, Webizen Plenum  
**License:** Copyright (c) 2026 Timothy Charles Holborn. Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0) during development, transitioning to the finite-recoupment Permissive Commons framework at [mediaprophet/license](https://github.com/mediaprophet/license).

---

## 1. Architectural Vision: Spatio-Temporal Historical Semantic Geometry

`history.civics.au` is not a single-story site; it is an expanding network of interactive historical exhibits, investigations, and civic counterfactuals built over a shared **spatio-temporal historical semantic geometry**.

In this model, a single primary document, place, person, law, or event participates in **many overlapping stories simultaneously** without duplicating raw archives or fracturing provenance:

- **Shared Canonical Commons (Story-Agnostic):** Raw immutable archival records (`.hmc` v1.1), georeferenced historical map plates (`0x12`), DEM/ecological baselines, natural-person records (`bio:NaturalPersonShape`), places, laws, and provenance-bearing epistemic claims (`.q42` 48-byte `NQuin48` graphs).
- **Composable Exhibits & Investigations (Story-Specific Views):** Each exhibit (e.g., *Beyond the Limits: Lhotsky, McFarlane & Omeo*) or thematic investigation (e.g., *Pre-1836 Scottish Squatting Networks*, *Twofold Bay & the 10,000 Irish Immigrants Hypothesis*, *The 1850 NSW–Victoria Border*, *Pre-Clearing Chains of Ponds*) is a lightweight semantic lens / choreography (`.q42` + `.vibe` + `manifest.q42.yaml`) that **references** canonical records by content-addressed URI and BLAKE3 digest.
- **QualiaDB Semantic File-System Alignment:**
  - **Content-addressed, append-only provenance:** Raw archives are sealed once (`stream_id 0x10`) and never silently mutated. New transcriptions, improved georeferencing, or revised historical probability evaluations append new versioned `.q42` / `.hmc` layers while preserving superseded states in `.qar` bitemporal cold storage.
  - **42 MiB Prolog Sentinel Compliance:** Large archival volumes are ingested as split-section `.hmc` packets (`< 42 MiB`) linked by volume index manifests so symbolic reasoning stays zero-heap.
  - **Two-Tier Constituency:** Exhibits compose external canonical `.hmc`/`.q42`/`.10d` references rather than flattening copies into siloed project folders.

---

## 2. Recommended Directory Structure (`C:\github\australian-history`)

To prevent `C:\github\lhotsky` from becoming a silo for multi-story Australian history, **creating a dedicated parent commons repository at `C:\github\australian-history`** (synced/mirrored with Google Drive `history.civics.au/`) is strongly recommended. Under this topology, Lhotsky–McFarlane–Omeo becomes **Exhibit 01** consuming the shared corpus and semantic geometry:

```text
C:\github\australian-history\                 # (Mirrors Drive: history.civics.au/)
├── manifest.q42.yaml                         # Root yaml-ld-q42 v2 catalog (UTF-8, CC-BY-NC-ND-4.0)
├── 00_governance_and_schemas\
│   ├── epistemic_probability_model.n3        # N3Logic + Subjective Logic plausibility rules
│   ├── shacl_archival_shapes.ttl             # bio:NaturalPersonShape, ClaimShape, SourceWitnessShape
│   └── icip_protocols\                       # Fail-closed TK/BC custody & community consultation logs
├── 01_raw_archives\                          # Immutable primary sources + acquisition_ledger.jsonl
│   ├── acquisition_ledger.jsonl              # Master MD5 / SHA-256 / BLAKE3 + source URI ledger
│   ├── hra_series_1\                         # HRA Series I (Vols. I–XXVI, split sections < 42 MiB)
│   ├── hra_series_3\                         # HRA Series III (Vols. I–VI)
│   ├── hrnsw\                                # HRNSW (Vols. 1–7)
│   ├── co_201_ajcp\                          # UK Colonial Office CO 201 & CO 202 (unprinted memorials/enclosures)
│   ├── parliamentary_emigration_papers\      # British Parliamentary Papers (1834–1850) & Statutes
│   ├── newspapers_trove\                     # Sydney Gazette, Monitor, Herald, Colonist, Times, SMH
│   ├── colonial_surveys_and_returns\         # Lambie 1839–40, Bath 1834, Ryrie 1840, Townsend 1842, Estimates
│   ├── personal_and_clan_papers\             # Lhotsky 1834–61, BL MS Notes, McFarlane / PROV VPRS 7591
│   └── ecology_and_maps\                     # Historical map rasters (TIFF/JP2/PNG) + CSIRO TR 43/01
├── 02_staging_extracted\                     # OCR/HTR JSON, cropped 600 DPI map plates, GCPs, draft Turtle
├── 03_hmc_packages\                          # Sealed 4 KB-aligned BLAKE3 .hmc v1.1 archival containers
├── 04_semantic_geometry\                     # Shared spatio-temporal .q42 knowledge graphs
│   ├── entities\                             # Natural persons, communities, ships, stations, institutions
│   ├── places_and_pathways\                  # Georeferenced toponyms, Ngarigu/Jaithmathang pathways, passes
│   ├── timelines_and_laws\                   # Bitemporal events, proclamations, acts, weather logs
│   └── claims_and_probabilities\             # Reified historical claims, witness contexts, probability scores
├── 05_plenum_3d_prep\                        # ELVIS DEMs fused with dated ecological/settlement masks
├── 06_scripts_and_notebooks\                 # Deterministic curl/Python fetchers, Colab notebooks, hmc-kit gates
├── investigations\                           # Cross-cutting research dossiers (feed many exhibits)
│   ├── h1_pre_1836_squatting_networks\
│   ├── h2_twofold_bay_coastal_corridor\
│   ├── h3_eden_irish_buffer_and_1850_border\
│   └── chains_of_ponds_ecological_shift\
└── exhibits\                                 # Interactive civics.au / Webizen Plenum story lenses
    ├── beyond_the_limits_lhotsky_mcfarlane\  # Consumes shared 03_hmc_packages + 04_semantic_geometry
    └── <future_exhibits>\                    # e.g., canberra_kembery_1834, gippsland_overlanders, gold_1852
```

*Migration note:* Existing work in `C:\github\lhotsky` can either remain as the seed folder for `exhibits/beyond_the_limits_lhotsky_mcfarlane/` or be linked directly once `C:\github\australian-history` is approved.

---

## 3. Phased Document Acquisition Plan (Pre-Processing)

No Colab OCR/VLM extraction or 3D synthesis begins until target documents are acquired, hashed, and logged in `01_raw_archives/acquisition_ledger.jsonl`.

### Stage 0 — Workspace Bootstrap & Inventory of Existing Google Drive Archive
*Objective: Register and hash the 12 primary/secondary files already held in your Google Drive (cited in Volumes I & II) so nothing is duplicated.*

| Local Target Subfolder | Document / Drive Reference | Historical Role |
| :--- | :--- | :--- |
| `personal_and_clan_papers/` | Lhotsky 1834 Book Digital Edition (Google Doc `1SA-6HoGXoG8NF81w28CWeDcz7S9-yQ_zrsknh0PZvRI` — export UTF-8 snapshot) | Core empirical text (163 paragraphs + 33 footnotes, pp. 1–89) |
| `personal_and_clan_papers/` | `Lhotsky_Notes.pdf` (British Library MS pp. 1–9) | Handwritten 30 Jan – 22 Mar 1834 log incl. `Kariwon` → Pass Britannia |
| `newspapers_trove/` | `lhotsky002.pdf` (*Sydney Gazette* & *Monitor*, 15 Apr 1834) | First print report of Omeo & four unnamed hired horsemen |
| `colonial_surveys_and_returns/` | `lhotsky003.pdf` (Mr. Bath's early-1834 Kuma station return) | Baseline official Monaro station list (omits unlicensed `Currawang`) |
| `personal_and_clan_papers/` | `mcfarlane_Lhotsky.pdf` & `smaller_Lhotsky_1.jpg` (Alan E. J. Andrews) | Route reconstruction linking `Carrawang` beside `Plato's Plains` |
| `personal_and_clan_papers/` | `Arrochybeg-to-Australia-Part-One.pdf` (Clan MacFarlane Society No. 118) | Disambiguates James (1796–1860), John (1791), Duncan, Malcolm |
| `personal_and_clan_papers/` | `mining_Lhostsky.pdf` (Aug 1833 *Australian Mine Exploring Co.*) | Pre-1834 colonial science & institutional blockages |
| `newspapers_trove/` | `trove_.pdf` (*The Colonist* 23 Apr 1835 & *Illustrations* preface) | Colonial elite hostility & Lhotsky's civic science manifesto |
| `newspapers_trove/` | `John Lhotsky (1).pdf` (*SMH* 13 Mar 1954) | Comparative reception of Lhotsky vs. Count Paul Strzelecki |
| `ecology_and_maps/` | `tr43-01.pdf` (CSIRO Technical Report 43/01) | Pre-1834 Chains of Ponds hydrology vs. post-grazing/sluicing incision |
| `personal_and_clan_papers/` | `digitalibrary.pdf` (2013 MCAV Digital Library Proposal) | Modern High Country memory & archival provenance trail |

---

### Stage 1 — Automated Public-Domain Corpus Acquisition (API / `curl` Batch)
*Objective: Acquire the foundational colonial despatches and primary printings via deterministic Python + resumable `curl` with MD5/SHA-256/BLAKE3 verification.*

1. **Fix & Deploy Fetcher Script:** Repair the Markdown-escaped `fetch_archival_corpus.py` from the Directive and add the missing Internet Archive download loop for `INTERNET_ARCHIVE_ITEMS`.
2. **Smoke Test (Mandatory First Fetch):**
   - Download `https://opal.latrobe.edu.au/ndownloader/files/39667726` (*HRA* Series I Vol. XVIII split section: Bourke to Glenelg, 10 Oct 1835 on Twofold Bay) → `01_raw_archives/hra_series_1/hra_s1_v18_bourke_glenelg_twofold_bay_39667726.pdf`.
3. **La Trobe OPAL (Figshare API v2) — *Historical Records of Australia*:**
   - Run `--manifest-only` to catalog all Series I (Vols. I–XXVI, 1788–1848) and Series III (Vols. I–VI) volumes and split-section PDFs (`_SOURCE02_`..`_SOURCE25_`, ~14–18 MB each).
   - **Wave 1A (Highest Priority — 1829–1848):** *HRA* Series I **Vols. XV–XXVI**, prioritizing **Vols. XVII & XVIII (1833–1837)** for Bourke's Twofold Bay despatches (4 Sep 1834 to Spring Rice; Aberdeen 25 Dec 1834; Bourke 10 Oct 1835 to Glenelg) and the 1836 Squatting Act.
   - **Wave 1B (Baseline & Southern Settlements):** Remaining Series I volumes + Series III Vols. I–VI (Port Phillip / Van Diemen's Land context).
4. **Internet Archive — *HRNSW* & Lhotsky Primary Printings:**
   - *Historical Records of NSW* Vols. 1–7 (`historicalrecord01newsuoft`–`07`).
   - Lhotsky's *A Journey from Sydney to the Australian Alps* (`journeyfromsydne00lhot`) as the authoritative facsimile master.
   - Lhotsky's Track A printings (IA / NLA / Google Books public domain): *Illustrations of the Present State and Future Prospects of the Colony of NSW* (1835), *Hunger and Revolution* (1843), *On Cases of Death by Starvation* (1844).

---

### Stage 2 — Targeted Archival, Parliamentary & Newspaper Retrieval (H1, H2, H3 & Track B)
*Objective: Retrieve primary records omitted from HRA—especially unprinted memorials, petitions, censuses, statutes, and frontier press.*

1. **UK Colonial Office Correspondence — CO 201 & CO 202 (`co_201_ajcp/`):**
   - Search Trove AJCP finding aids for **CO 201 (1833–1850)** and **CO 202**, targeting unprinted enclosures, private memorials, colonisation syndicate proposals, and Colonial Office minutes.
   - Required keyword/phonetic sweep for **H3**: `10,000`, `ten thousand`, `Irish`, `emigrants`, `immigrants`, `Twofold Bay`, `Eden`, `Cape Howe`, `Maneroo`, `Gipps Land`, `Irish system`, `Maconochie`, `Lang`, `Boyd`, `Murrumbidgee`.
2. **British Parliamentary Papers & Statutory Texts (`parliamentary_emigration_papers/`):**
   - British Parliamentary Papers on *Colonial Land and Emigration* (1834–1850) & Emigration Commissioners' annual reports.
   - Verbatim legal texts:
     - *Nineteen Counties / Limits of Location Proclamation* (19 Oct 1829)
     - *Ripon Land Regulations* (1831)
     - *Crown Lands Occupation Act 1836* (7 Wm. IV No. 4)
     - *Australian Colonies Government Act 1850* (13 & 14 Vict. c. 59)
     - *NSW Colonial Estimates Voted* (1831–1835) — independent verification of Lhotsky's p. 57 dead-zoologist audit.
3. **Monaro, Omeo & Pastoral Network Records (`colonial_surveys_and_returns/` & `personal_and_clan_papers/`):**
   - **Commissioner John Lambie** 1839–1840 Maneroo station censuses & itineraries (mapping Robert Campbell, Imlay brothers, James Macfarlane, George MacKillop, George Livingstone, Stewart Ryrie, Benjamin Boyd).
   - **McFarlane & Omeo Primary Records:** *Triton* (24 Feb 1824) & *Minerva* (Apr 1838) shipping/quarantine lists; Dec 1830 Emu Plains Government Farm cattle promissory notes / Colonial Secretary correspondence; 1828 NSW Census (Inveralochy); George MacKillop's 1835 Omeo report; Angus McMillan's 1839 expedition records; **PROV VPRS 7591** (James McFarlane's 1860 will); PROV *Provenance* 2026 (*Exploiting the High Country*).
4. **Trove Digitized Newspapers (1833–1861) (`newspapers_trove/`):**
   - *Sydney Gazette*, *Sydney Monitor*, *Sydney Herald* (incl. 17 Sep 1834 August blizzard report), *Sydney Times* (30 Jan 1835), *The Colonist* (Apr 1835), and Lhotsky's 1861 appeal to J. D. Lang regarding pre-1851 gold discovery.

---

### Stage 3 — Cartographic Plates & Geospatial/Ecological Baselines (`ecology_and_maps/` & `05_plenum_3d_prep/`)
*Objective: Gather lossless historical map rasters and modern GDA2020/WGS84 baselines so 1830s dead-reckoning distortion (~9°–10° E magnetic declination) can be quantified with 2D uncertainty ellipses rather than silently warped.*

1. **Historical Maps (TIFF/JP2/PNG):**
   - Lhotsky's 1834 route map (British Library / NLA).
   - Deputy Surveyor **Stewart Ryrie** 1840 Maneroo survey & sketches.
   - Surveyor **Thomas Townsend** 1842 Corner Inlet–Omeo–Monaro survey.
   - Early **Twofold Bay / Eden / Boydtown** port & township plans (1834–1845).
   - **Cape Howe–Murray headwaters** border survey charts (1850s).
   - William Hilton Hovell's 1824 chart (reference for Scene 02).
2. **Modern GIS & Ecological Ground Truth:**
   - Geoscience Australia **ELVIS** 5m/30m LiDAR/SRTM DEMs covering the 7 hero terrains (Razorback, Breadalbane, Limestone/Canberra, Michelago/Tinderry, Snowy River/Mutong, Alpine Main Range, Omeo/Lake Omeo) plus the Twofold Bay–Cape Howe corridor.
   - Pre-clearing vegetation and hydrology masks paired with CSIRO TR 43/01.

---

### Stage 4 — First Peoples Cultural Provenance & ICIP Protocol Register (`00_governance_and_schemas/icip_protocols/`)
*Objective: Establish fail-closed Traditional Knowledge / Biocultural (TK/BC) custody boundaries before automated extraction or representation.*

1. **Archival & Scholarly Sources:**
   - Lhotsky's Nov 1834 *A Song of the Women of the Menero Tribe near the Australian Alps* (NLA / SLNSW facsimile).
   - Jakelin Troy & Linda Barwick (2021) Ngarigu linguistic & musical reclamation scholarship.
   - Wakefield (1975) on Ngarigu guidance along the Dellicknora–Pass Britannia corridor.
   - Custodial histories and place-name records for **Ngarigu**, **Jaithmathang (Yaitmathang)**, **Pajong / Gundungurra**, **Ngunnawal / Ngambri**, **Bidawal**, and **Gunaikurnai** Country.
2. **Fail-Closed ICIP Gate:** Record attribution, community contact/consultation status, and representation constraints (e.g., no synthetic ceremonial vocals; documentary/archival framing until community partnership is confirmed).

---

## 4. Hypothesis-to-Document Coverage Matrix

| Research Thread / Exhibit Track | Primary Document Sets Required |
| :--- | :--- |
| **Lhotsky 1834 Expedition & Track A (1834–1866)** | Stage 0 Drive archive (`Lhotsky_Notes.pdf`, `lhotsky002.pdf`, Book Doc, `trove_.pdf`, `mining_Lhostsky.pdf`, `John Lhotsky (1).pdf`) + IA `journeyfromsydne00lhot` + 1831–35 Colonial Estimates + Trove 1834–61 + 1843–44 London tracts |
| **McFarlane–Lhotsky Nexus & Track B (1830–1860)** | Stage 0 Drive (`Arrochybeg`, `mcfarlane_Lhotsky.pdf`, `lhotsky003.pdf`, `smaller_Lhotsky_1.jpg`) + *Triton*/*Minerva* lists + 1830 Emu Plains records + MacKillop 1835 + PROV VPRS 7591 + PROV 2026 |
| **H1: Pre-1836 Statutory Vacuum & Scottish Squatting** | 1829 Limits / 1831 Ripon / 1836 Act + HRA S1 Vols. XV–XX + Lambie 1839–40 Maneroo censuses + Ryrie 1840 survey |
| **H2: Bourke's Twofold Bay Opening (1834–1836)** | HRA S1 Vols. XVII–XVIII (incl. `files/39667726`) + Lhotsky 1834–35 road/port writings + Twofold Bay port plans |
| **H3a/b: "10,000 Irish Immigrants at Eden" & 1850 Border** | HRA S1 Vols. XVI–XXVI + **CO 201 / CO 202 AJCP unprinted memorials/enclosures** + British Parliamentary Emigration Papers (1834–1850) + 1850 Act + Cape Howe–Murray border surveys |
| **First Peoples Country & Pre-Settlement Ecology** | CSIRO `tr43-01.pdf` + ELVIS DEMs + 1834 *Song of the Women* + Troy & Barwick (2021) + Wakefield (1975) + ICIP protocol register |

---

## 5. Readiness Gates Before Processing & 3D Synthesis

1. **Acquisition Integrity Gate:** Every acquired file in `01_raw_archives/` has verified MD5 (where provided upstream), SHA-256, and BLAKE3 digests recorded in `acquisition_ledger.jsonl`, with individual files `< 42 MiB` (or split-section linked).
2. **Epistemic Claim & Probability Registration Gate:** Every core historical assertion extracted in Stage 2/4 is bound to the Claim–Witness–Context–Probability model defined in [EPISTEMIC_CLAIMS_AND_PROBABILITY_MODEL.md](file:///C:/github/lhotsky/research/EPISTEMIC_CLAIMS_AND_PROBABILITY_MODEL.md) with zero orphan citations.
3. **Human Poet & ICIP Review Gate:** High-impact inferences (especially H1 squatting network links, H3 Irish settlement/border evidence, and First Peoples cultural records) pass human curator and applicable ICIP review before any `05_plenum_3d_prep/` asset is generated.
