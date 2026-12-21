# `history.civics.au` — Open-World Spatio-Temporal Metaverse Production Plan (Webizen AI Synth + Colab Ultra)

**Document Version:** 1.0  
**Status:** Active Master Production Plan (Phase 0 Ready)  
**Author / Architect:** Timothy Charles Holborn  
**Date:** December 2026  
**Target Runtime & Publishing Surfaces:** QualiaPortal / Webizen Plenum (`.qap` / `.hmc` v1.1 / `.10d` v2 / `.q42`), `history.civics.au`, `civics.au`, `dev.civics.au`, `observatory.civics.au`  
**Development Toolchain:** Webizen AI Synth (`synth`), Hypermedia-Production (`1,186`-morphism catalog), Etalon (`HOLO 0x0306`), QualiaDB (`.q42` 42 MiB Prolog Sentinel), Google Colab Ultra Burst (`synth_colab` + `colab-mcp`)  
**License:** Copyright (c) 2026 Timothy Charles Holborn. Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0) during development, transitioning to the finite-recoupment Permissive Commons framework at [mediaprophet/license](https://github.com/mediaprophet/license).

---

## 1. Architectural Vision: A 4D Spatio-Temporal Open World

Rather than building isolated linear videos or disconnected 3D levels, `history.civics.au` is produced as a **single, continuous, geodetically anchored open world** covering South-Eastern Australia—from **Sydney Cove → Razorback/Bargo → Breadalbane/Fish River → Canberra (`Limestone`/`Kembery`) → Tinderry/Michelago → Monaro (`Kuma`/`Mutong`/`Currawang`/`Delegate`) → Australian Alps (`Mt King William IV`/`Mt Kosciuszko`/`Pass Britannia`) → Omeo (`Lake Omeo`/`Margongono`) → Gippsland (`Buchan`/`Ninety Mile Beach`/`Port Albert`) → Twofold Bay (`Tullemullerer`/`Bilgalera`/`Eden`/`Cape Howe`)**.

Multiple stories and interactive exhibits operate as **composable spatio-temporal lenses** inside this shared world:

1. **Spatial Continuity (Two-Tier `.10d` v2 Constituency):**
   - Streaming terrain tiles, watersheds, pathways, stations, and props are sealed as Holographic `.10d` v2 containers (`HOLO 0x0306` with `M64HoloRecord` + `EulerianWavefieldRecord`, scale-space harmonic LODs $k=0..K$, and `AREF`/`IOVR`/`INST` instancing).
   - Visitors can freely explore on foot/horseback/flight or jump directly via semantic URLs (e.g., `qualia://history.civics.au/monaro/kariwon@1834-03-10`).
2. **Multi-Clock Temporal Mechanics (4D Scrubbing & Bifurcation):**
   - **Historical Epoch Clock (`1827 → 1834 → 1835/36 → 1839/40 → 1844 → 1848 → 1850/52 → 1860 → 2026`):** Dynamically transitions `.m64` hydrology/soil strata (pre-1835 intact *Chains of Ponds* → post-1846–49 drought & 1852 gold-rush gully incision per CSIRO TR 43/01), pastoral station footprints (30 Monaro runs in 1834 → 1848–50 consolidated runs & 28 New Counties → 1850 Cape Howe–Murray border → modern Canberra/Benambra), and active narrative portals.
   - **Empirical Diurnal & Weather Clock:** Driven by Lhotsky's 1834 thermometer/weather logs (`129°F` Limestone heatwave → `25°F` 1-inch alpine ice on 4 Mar 1834 → 28 Aug 1834 Monaro blizzard with 4–15 ft drifts).
   - **Story Clock:** Integer **flicks** (`705,600,000 flicks/s`) governing `.vibe` narrative beats, Pass Britannia Two-Track Split (Track A Lhotsky vs. Track B McFarlane), and synchronized split-chronology diptychs.
3. **Epistemic & Probability Transparency HUD:**
   - Every visible landmark, station hut, route line, border, and character interaction resolves to a `.q42` `NQuin48` claim node carrying its `episteme:*` modality (`Empirical`, `Inferential`, `CulturalTradition`, `Allegorical`, `Hypothetical`, `Fictional`), clickable primary-source bounding-box citation (`stream_id 0x10` in `.hmc`), and Subjective Logic plausibility `(b, d, u)` per [EPISTEMIC_CLAIMS_AND_PROBABILITY_MODEL.md](file:///C:/github/australian-history/00_governance_and_schemas/EPISTEMIC_CLAIMS_AND_PROBABILITY_MODEL.md).
4. **Fail-Closed ICIP & Human-Rights Governance:**
   - All living/historical people and First Peoples communities are modeled with `bio:NaturalPersonShape` and `qctx:HumanBelongingContinuum` (never `owl:Thing`).
   - Cultural material flagged `contains_cultural_material_requires_icip_review` (e.g., *Song of the Women of the Menero Tribe*, Bundian Way custodial pathways, Ngarigu/Jaithmathang/Pajong representation) remains behind fail-closed TK/BC custody gates pending Traditional Custodian consultation and co-curation.

---

## 2. Synth + Google Colab Ultra Burst Toolchain Allocation

**Strict Separation of Concerns:** **Webizen AI Synth** + **Google Colab Ultra** (`synth_colab` + `colab-mcp`) are the production/compilation tools; **QualiaPortal / Webizen Plenum** is the visitor runtime (no per-scene Rust rebuilds; all world assets are external `.hmc` / `.10d` / `.q42` / `.vibe` files).

| Workload Category | Execution Host & Hardware Profile | Synth / Colab Routine | Output Artifacts & Invariants |
| :--- | :--- | :--- | :--- |
| **Archival `.q42` & N3Logic Knowledge Graphs** | **Colab Profile B** (`profile_b_high_ram_cpu`, 83 GB High-RAM CPU + NVMe) OR Local `synth_compile_q42` | `ontology_factory_wave` / `ontology_compile_q42` | Sharded `< 42 MiB` `.q42` (`NQuin48`) vaults, `_shapes.shacl.ttl`, `_rules.n3`, `.qar` bitemporal cold-storage (never wastes A100 GPU units) |
| **Complex Hero 3D Props & Colonial Architecture** | **Colab Profile A** (`profile_a_nvidia_gpu_cuda_vulkan`, A100 40/80GB or L4 24GB) | `trellis2_image_to_3d` / `trellis2_multiview_to_3d` (`TRELLIS.2-4B` O-Voxel + 4K PBR) | `.glb` + `.ovoxel.json` (`M64HoloRecord`/`VOX0`) → `synth_colab action=ingest` → Holographic `.10d` v2 (`HOLO 0x0306` + `CBLD` + `PROV`) |
| **Multi-Part Compositional Assemblies (`AREF`/`INST`)** | **Colab Profile A** (A100 / L4) | `partcrafter_decompose_3d` | Mode-A Archetype `.10d` + Mode-B `instances/*.10d` (`AREF`/`IOVR`/`INST`), e.g., cart wheels/hood/chests, slab-and-bark hut components |
| **Delighted 4K PBR / `.emf` v4 Material Baking** | **Colab Profile A** (A100 / L4) | `hunyuan3d_shape_and_pbr` (`mode="pbr_only"`) | Delighted 4K PBR & `.emf` v4 spectral maps baked onto clean parametric Synth `.vibe` CAD meshes |
| **Historical Characters, Horses & Cattle Rigging** | **Colab Profile A** (A100 / L4) | `unirig_auto_skeleton` + `domain_3d_master_wave` | `SKL1`/`SKL2` kinematic rigs + `KLOD0..KLOD3` + `SSM1`/`MRP1` facial blendshapes |
| **Multi-Epoch Terrain, Hydrology & Weather Bakes (`L0`–`L6`)** | **Colab Profile A** (A100 / L4) | `multiscale_sim_bake_wave` & `domain_3d_master_wave` | Streaming ELVIS DEM `.10d` tiles + `.m64` Chains-of-Ponds erosion & blizzard snow-drift fields |
| **Scene Assembly, Licensing, Verification & Visual Review** | **Local Synth** (`C:\github\synth\target-prod\debug\synth.exe` / MCP) | `synth_produce_present`, `synth_convert_3d`, `synth_validate_model`, `synth_verify_outputs` | Sealed `.hmc` v1.1 + `.10d` v2 + `.qap`, `source-asset-licensing.n3` compliance, mandatory visual PNG review (`front/side/three-quarter`) |

*Permissive Commons Shared Asset & Upstream Improvement Invariant:*
- **Zero Siloed Project Assets:** The vast majority of 3D assets built for `history.civics.au` are **first-class Permissive Commons library assets** shared across multiple projects (`history.civics.au`, `ecopunk`, `game-demo`, `wellfair`, and future exhibits):
  - **Made-World Things & Architecture** (1834 cart, colonial slab-and-bark huts, split-timber fences, pocket watch, compass, mineral specimens, whaling jetty, log gaol, period garments) are authored and maintained in **`C:\github\poiesis\<thing-slug>\`** (`qualia-poiesis`).
  - **Biosphere Species & Ecology** (*Eucalyptus pulvigera*, *Callitris*, *Poa* tussock, *murnong*, *Agrotis infusa* bogong moth, platypus, wedge-tailed eagle, red-bellied black snake, magpie, livestock) are authored and maintained in **`C:\github\eco-intent\<species-slug>\`** (`intenteco`), requiring sealed evidence `.q42` before biosphere modelling.
- **Upstream Improvement & Multi-Project Inheritance:** When an existing `eco-intent` or `poiesis` asset needs improvement (higher-fidelity `KLOD0..3`, upgraded `.emf` v4 spectral materials, refined `SKL2` rigging, or botanical/anatomical corrections), the upgrade is committed **upstream in the shared library**—never forked privately inside an exhibit. Exhibits consume library assets by content-addressed URI via **Two-Tier `.10d` v2 Constituency (`AREF` / `IOVR` / `INST`)**, so every downstream project benefits from improvements while `.qar` cold storage preserves exact prior sealed versions and Permissive Commons (`PC-PAYDOWN-1.0` / `mediaprophet/license`) contributor/provenance chains (`PRV1`/`CBLD`).

---

## 2.5 Spatio-Temporal Navigation & Multi-Story ("Mission / Quest") Interface

Because `history.civics.au` hosts **many overlapping stories within one continuous 4D open world** (similar to branching stories/missions in a game like *Fable*, grounded in real Australian geography and archives), the QualiaPortal / Webizen Plenum UI provides a dedicated **Spatio-Temporal Story Navigator**:

1. **4D Atlas & Timeline Scrubber (`Space × Time`):**
   - An interactive orbital/map-table view of SE Australia paired with a continuous **Epoch Timeline (`1827 → 2026`)**.
   - Scrubbing the timeline shifts the visible world state (`.m64` Chains-of-Ponds hydrology, pastoral station pins, colonial boundaries, 1850 NSW–Victoria border, modern towns) and illuminates which **Stories / Missions** are active in that era.
2. **Story / Mission Selector & Progress Graph:**
   - Visitors can pick any Story/Mission thread—e.g. *Beyond the Limits: Lhotsky 1834*, *McFarlane's Overland Road to Omeo (1834–36)*, *Bourke, Twofold Bay & the 1,000 Ulster Families (1834)*, *The 1850 Southern Border*, *Budginbro & the Bundian Way (1843–44)*, *Chains of Ponds Ecological Shift (1834–1860)*—tracking discovered primary sources, inspected specimens, and unlocked counterfactuals in their local session.
3. **Shared Spatio-Temporal Nexus Points:**
   - Where multiple stories collide in space or time (e.g., `Kariwon / Currawang`, `Pass Britannia`, `Twofold Bay / Bilgalera`, `Limestone Plains / Canberra`), in-world **Story Portals** let visitors seamlessly branch from one historical character's arc into another—or switch into **Free Open-World Exploration** at any chosen year without being locked onto a rail.
4. **Live Epistemic & Probability Inspector:**
   - Toggling the **Archival Lens** at any location reveals the underlying `.q42` claims, `episteme:*` modality badges, Subjective Logic `(b, d, u)` plausibility bars, and clickable primary-source PDF bounding boxes.

---

## 3. Six-Phase Open-World Production Roadmap

### Phase 0 — Epistemic Graph Sealing & Archival Closure *(Immediate Next Sprint)*
*Goal: Convert our 6 verified Gemini dossiers + 11 cropped plates + local HRA Vol. XVIII into the authoritative `.q42` / `.hmc` foundation before any 3D world generation.*

1. **Close Remaining H2/H3 Archival Gap (`HRA` Series I Vol. XVIII, 1835–1837):**
   - Extract Governor Bourke's 10 Oct 1835 Twofold Bay despatch and run the H3 check on our already-downloaded `01_raw_archives/hra_series_1/historicalrecord00v18aust_historicalrecord00v18aust.pdf`, resolving the last `u=0.13`–`0.20` uncertainty on H3.
2. **Compile Canonical Spatio-Temporal Semantic Geometry (`04_semantic_geometry/`):**
   - Author N3Logic + SHACL files (`entities.n3`, `places_and_pathways.n3`, `timelines_and_laws.n3`, `claims_and_probabilities.n3`, `subjective_logic_rules.n3`) encoding all **27+ epistemic claims** (`BOURKE1834-C01..06`, `HRA1926-C01..05`, `LHOTSKY-C01..05`, `MCFAR-C01..05`, `ECOL-C01..03`, `SONG1834-C01..03`), Lhotsky's 30-station 1834 Menero return, and Lambie's 1847 census.
   - Compile via `synth_compile_q42` into verified `< 42 MiB` `.q42` vaults and test with `query_sparql`.
3. **Seal Immutable Archival `.hmc` v1.1 Containers (`03_hmc_packages/`):**
   - Pack raw source PDFs (`0x10`, split `< 42 MiB`), diplomatic transcriptions (`0x11`), plate metadata (`0x12`), and `.q42` epistemic `nquins` (`0x13`) with BLAKE3 Merkle roots.
4. **Gate 0 Check:** 100% zero-orphan citations; 100% `< 42 MiB` sentinel compliance; ICIP flags active on `lhotsky_1834_menero_women_song_icip` and `bundian_way_and_chains_of_ponds_ecology`.

---

### Phase 1 — Geodetic Open-World Terrain & Historical Map Re-Registration (`05_plenum_3d_prep/`)
*Goal: Establish the true GDA2020/WGS84 3D terrain canvas and accurately georeference all 11 historical map plates with explicit 2D uncertainty ellipses.*

1. **ELVIS DEM Acquisition & Tiling:**
   - Fetch Geoscience Australia ELVIS 5m/30m LiDAR/SRTM DEMs covering the open-world corridor:
     - **Tile Group A (Northern Tablelands):** Sydney/Razorback/Bargo → Breadalbane/Fish River → Canberra (`Limestone`/`Kembery`).
     - **Tile Group B (Monaro & Alps):** Tinderry/Michelago → `Kuma`/Bredbo → `Mutong`/Snowy River → `Mt King William IV`/Mt Kosciuszko → `Kariwon` (`Currawang`) / `Delegate` → `Pass Britannia`.
     - **Tile Group C (Omeo, Gippsland & Twofold Bay):** `Lake Omeo` (`Margongono`) / Benambra → Buchan / Ninety Mile Beach → **Bundian Way** (`Moyangul` → `Bundian Pass` → Towamba → `Bilgalera` / Twofold Bay / Cape Howe).
2. **Cartographic QA Fix & Georeferencing (`MCFAR-C05`):**
   - **Fix `State_library_Map.jpg` (Strzelecki 1840 / HoC Paper 120):** Re-register from its broken local Omeo KML box (`-36.67°` to `-37.22°`) to its true engraved graticule (`34°30'S–39°S, 145°E–150°E`).
   - Compute affine + Thin-Plate Spline (TPS) transforms with ~9°–10° E 1830s magnetic declination and explicit `(sigma_major_m, sigma_minor_m, azimuth_deg)` uncertainty ellipses for Arrowsmith 1842, Strzelecki 1840, Andrews/Townsend 1834–1846, 1848–1850 Monaro Squatting Runs, and Bundian Way route plates.
3. **Open-World Greybox Prototype:**
   - Generate streaming `.10d` v2 terrain tiles + `AREF`/`INST` waypoint markers and verify continuous navigation across all 3 tile groups in Synth preview.

---

### Phase 2 — Multi-Epoch Ecology, Chains of Ponds `.m64` & Biosphere Assets (`L0`–`L5`)
*Goal: Populate the open world with historically accurate 1834 pre-clearing ecology that dynamically transforms across the 1834 → 1860 → 2026 Epoch Clock.*

1. **Biosphere Evidence `.q42` & 5 Vegetation Scatter Packs (`C:\github\eco-intent\`):**
   - Seal botanical/faunal evidence `.q42` first (mandatory non-fiction biosphere gate), then generate reusable `.10d` v2 foliage/fauna archetypes matching Lhotsky's Five Vegetation Systems: (1) Sydney/Bargo *Banksia*/*Lambertia*/*Xanthorrhoea*, (2) Rocky gully palms, (3) Monaro/Omeo *Poa* tussock & *murnong* plains, (4) *Eucalyptus pulvigera* & ribbon-bark gums (incl. hollow burning gum), (5) Alpine snow-gums & 80-ft *Callitris* ("Old Man's Oak").
2. **CSIRO TR 43/01 Chains of Ponds `.m64` Temporal Hydrology Field (`multiscale_sim_bake_wave`):**
   - Bake dual-state alluvial valley fields (`Giribombery`, `Ingelara`, `Burra`, `Wangrah`, Lake Omeo wetlands):
     - `1834` state: unincised 0.8–1.0 m *Poa*/reed swampy meadows + deep 20–200 ft spring-fed oval ponds (`systema gangliosum`).
     - `1848–1860` state: post-grazing compaction + 1846–49 drought + 1852 Livingstone Creek hydraulic sluicing carving 2.8–10 m bedrock gullies and 60 m Oriental Claims cliffs.
3. **Atmospheric & Meteorological Shaders (Etalon WGSL):**
   - Drive sun/heat-haze/ice/snow uniforms from Lhotsky's 1834 thermometer logs (`129°F` → `25°F`) and the 28 Aug 1834 blizzard, enforcing `safety:photosensitiveFlashHzMax = 2.5 Hz`.

---

### Phase 3 — Hero Made-World Props, Colonial Stations & Character Rigs (Colab Profile A Burst)
*Goal: Produce high-grade reusable `.10d` v2 open-master assets with `AREF`/`IOVR`/`INST` composition and mandatory visual review.*

1. **Hero Made-World Assemblies (`C:\github\poiesis\`, via `trellis2_*` + `partcrafter_decompose_3d` + `hunyuan3d_shape_and_pbr`):**
   - **Expedition Kit:** Lhotsky's one-horse covered cart ("threemaster") decomposed into `AREF`/`INST` parts (wheels, canvas hood, specimen chests, 10,000 insect pin box, *Robinson Crusoe*, cordwain thermometer, brass balance-wheel pocket watch, 6 inspectable mineral specimens).
   - **Frontier Architecture (Epoch-Swappable):** 1834 slab-and-bark stockman huts (`Limestone Cottage`, `Mutong`, `Kariwon`/`Currawang`, `Delegate`), post-and-rail Bong Bong fences, Boyd-era Byadbo split-timber fence (no wire/nails), Oswald Brierly's `Bilgalera` cottage & Twofold Bay whaling/customs jetty, 1858 Omeo Log Gaol.
2. **Historical Characters & Livestock (`unirig_auto_skeleton` + `domain_3d_master_wave`):**
   - Rigged `SKL2`/`MRP1`/`KLOD0..3` characters with epoch wardrobes (`char_john_lhotsky`, `char_james_mcfarlane`, `char_walker`, `char_william`, `char_kelf`, `char_paddy`, `char_strzelecki`) + Sydney shaft-horse, Monaro stock horses, and long-horned cattle.
   - **First Peoples Representations (`char_ngarigu_custodians`, `char_pajong_camp`, `char_jaithmathang_omeo`, `Budginbro`, `Al.mil.gong`):** Default to respectful documentary / `Symbolic_Origami_Silhouette` mode under fail-closed ICIP gates until Traditional Custodian co-curation approves full-fidelity representations and authentic licensed audio.
3. **Mandatory Visual & Licensing Gate:** Every asset passes `synth_convert_3d` / `synth_colab action=ingest` (`source-asset-licensing.n3`), `synth_validate_model`, `synth_verify_outputs`, and human visual inspection of `front/side/three-quarter` PNG renders.

---

### Phase 4 — Spatio-Temporal `.vibe` Choreography & Multi-Exhibit Lenses
*Goal: Wire multiple interactive stories and investigative overlays into the same open world without duplicating terrain or assets.*

1. **Exhibit 01 — *Beyond the Limits: Lhotsky, McFarlane & Omeo*:**
   - Unified Trunk (Scenes 01–08, Sydney → Pass Britannia) → Interactive Spatial Bifurcation at Pass Britannia → **Track A** (Lhotsky 1834–1866: Mutong, Castlereagh St Repository, Hobart, London) & **Track B** (McFarlane 1834–1860: Currawang, Macfarlane's Flat, Lake Omeo, Gippsland, Melbourne) → Scene 13 `civics.au` Multi-Epoch Convergence.
2. **Exhibit 02 — *Twofold Bay, Squatting & the 1850 Southern Border* (H1 / H2 / H3 Lens):**
   - Interactive 3D map-table and coastal-to-alpine flyover visualizing: the 1829 Limits of Location, Lhotsky's 30 Monaro runs (1834), Bourke's Despatch No. 59 (4 Jul 1834: Atkinson–Verner 1,000-Ulster-family Twofold Bay proposal vs. H3 audit), 1836 Squatting Act, 1848 28 New Counties, and the 1850 Cape Howe–Murray border line.
3. **Exhibit 03 — *The Bundian Way & Chains of Ponds* (Country & Ecology Lens):**
   - Walkable 265 km cultural-ecological corridor (`Targangal` → `Moyangul` → `Bundian Pass` → `Bilgalera` / Twofold Bay) pairing Brierly's 1847 watercolour, `Al.mil.gong`'s 1844 walk, and CSIRO TR 43/01 hydrology scrubbers.
4. **Audience-Adaptive Profiles (`story:AudienceAdaptationProfile`):** `CivicsGeneralPublic`, `AustralianSchools_Yr9_12`, `ArchivalResearcher` (inline `.q42` `nquin` + PDF bounding boxes), and `TraumaSafe_CalmClearing`.

---

### Phase 5 — Human Poet & ICIP Review, `civics.au` Counterfactuals & `.qap` Packaging
*Goal: Final human-rights/ICIP verification, civic simulator wiring, and public release.*

1. **Human Poet & Traditional Custodian ICIP Review Gate:** Formal review with Ngarigu, Jaithmathang, Pajong/Gundungurra, Ngunnawal/Ngambri, Bidawal, and Eden LALC representatives prior to public release of cultural audio/overlays.
2. **`dev.civics.au` & `observatory.civics.au` Integration:** Wire counterfactual controls (Land Commons vs. 1836 Squatting Monopoly, Watershed/Chains-of-Ponds restoration, Public Science Fiduciary Ledger auditing the 1834 Colonial Estimates).
3. **Dual Delivery Packaging:**
   - **Native QualiaPortal Package:** Signed `.qap` (`QAP\0` v1, QECP `Ed25519 + ML-DSA-87`) bundling `.q42`, `.hmc` v1.1, `.10d` v2, `.m64`, `.vibe`, and spatial audio.
   - **Universal Web Client (`history.civics.au`):** Progressive WebGPU/WebGL2 browser build streaming the same `.q42` epistemic inspector and `.10d` LODs.

---

## 4. Immediate Actionable Work Packets (Starting Phase 0 Now)

| Packet ID | Scope | Tool / Owner | Deliverable |
| :--- | :--- | :--- | :--- |
| **WP-00** | Check local *HRA* Vol. XVIII (1835–37) for Bourke's 10 Oct 1835 Twofold Bay despatch & H3 closure | Local Python / Gemini | `hra_series1_vol18_twofold_bay_processed.md` |
| **WP-01** | Compile 6 staged dossiers (27+ claims, 30-station 1834 return, 1847 Lambie census, Subjective Logic N3 rules) into `.q42` | Local `synth_compile_q42` / Colab Profile B | `04_semantic_geometry/australian_history_core.q42` + SPARQL check |
| **WP-02** | Re-register `State_library_Map.jpg` (`MCFAR-C05`) & compute GCP + TPS uncertainty ellipses for all 11 plates | Local GIS / Colab Profile A | `05_plenum_3d_prep/historical_maps_georef.json` |
| **WP-03** | Acquire ELVIS 5m/30m DEM tiles for Tile Group B (Monaro–Alps–Omeo–Twofold Bay hero corridor) | Local GIS fetcher | `05_plenum_3d_prep/dem_tiles/` + greybox `.10d` v2 |
| **WP-04** | First Colab Profile A Hero Asset Burst: Lhotsky's 1834 "threemaster" cart (`partcrafter_decompose_3d` + `trellis2_image_to_3d`) | `synth_colab` Profile A + Local Synth review | `C:\github\poiesis\lhotsky-1834-cart\*.10d` + verified preview PNGs |
