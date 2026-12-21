# Exhibit 01 Production Manifest — *Beyond the Limits: Dr. John Lhotsky, James McFarlane & Omeo (1834–1866)*

**Exhibit ID:** `urn:civics:history:exhibit:beyond-the-limits-lhotsky-mcfarlane`  
**Author & Natural-Person Steward:** Timothy Charles Holborn  
**Copyright:** Copyright (c) 2026 Timothy Charles Holborn  
**License:** `CC-BY-NC-ND-4.0` during development, transitioning to Permissive Commons (`PC-PAYDOWN-1.0`, <https://github.com/mediaprophet/license>) under UDHR Article 27(2) and ICESCR Article 15(1)(c)  
**Production Toolchain:** Webizen AI Synth `0.0.41.32` (`exhibit` profile, Holographic `.10d` v2 `HOLO 0x0306`, 42 MiB `.q42` Prolog Sentinel, No-ASCII UTF-8 + `CBLD`)

---

## 1. Sealed `.q42` Semantic Vaults (`5` Vaults)

All five `.q42` vaults fit well within the `42 MiB` Prolog Sentinel hot-path budget (`<= 35 KiB` each) and use deterministic `NQuin48` storage without duplicating raw archives.

| Vault ID | Role | Bytes | SHA-256 | Path |
|---|---|---:|---|---|
| `australian_history_core_v1` | Canonical epistemic claims (Subjective Logic `b, d, u`), natural persons, places, dossiers & plates | 24,516 | `2da69142bfe8677eeccec21f12ef5d3157f1a4e08c15a208abe07065b4cd0de1` | [australian_history_core_v1.q42](file:///C:/github/australian-history/04_semantic_geometry/australian_history_core_v1.q42) |
| `georef_plates_v1` | Georeferenced historical map plates with magnetic declination & 2D uncertainty ellipses | 5,769 | `d3df7eb76b0bb6a25d67c26d21c6a149091acbca8cda86e13b62cd35de7eb6ed` | [georef_plates_v1.q42](file:///C:/github/australian-history/04_semantic_geometry/georef_plates_v1.q42) |
| `stories_registry_v2` | 4D Multi-Story / Mission Registry, 5 Spatio-Temporal Nexus Portals & 11 AREF/IOVR/INST bindings | 34,983 | `258824f4cb13501734e51516f24b330101428c3ace29d26bee793aed01683793` | [stories_registry_v2.q42](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/stories_registry_v2.q42) |
| `eucalyptus_pulvigera_evidence_v1` | Biosphere taxonomic & botanical evidence gate for *Eucalyptus pulvigera* (`fiction=false`) | 7,594 | `f9c5e76cbe9c16a7b05ca30088f0877ab0efccb43f1e94ea71fdf27726b6795e` | [eucalyptus_pulvigera_evidence_v1.q42](file:///C:/github/eco-intent/eucalyptus-pulvigera/eucalyptus_pulvigera_evidence_v1.q42) |
| `eucalyptus_pauciflora_evidence_v1` | Biosphere taxonomic & botanical evidence gate for *Eucalyptus pauciflora* subsp. *niphophila* (`fiction=false`) | 7,722 | `e5f81a592a419e81e4bc2065861ef771226735483de003974b8f06fb841e5093` | [eucalyptus_pauciflora_evidence_v1.q42](file:///C:/github/eco-intent/eucalyptus-pauciflora/eucalyptus_pauciflora_evidence_v1.q42) |

---

## 2. Copernicus GLO-30 DEM & CSIRO `.m64` / `.hmc` Terrain Packages (`4` Packages)

| Package ID | Coverage & Source | `.m64` Bytes & SHA-256 | `.hmc` Bytes & SHA-256 | Paths |
|---|---|---|---|---|
| `canberra_monaro_real_dem_v1` | Tile Group A: Canberra / Limestone Plains / Tinderry / Michelago / Kuma (Cooma) Copernicus GLO-30 (30 m) DEM (`352.77–1,841.07 m` ASL) | `262,400` B · `f8ff35d31151d8259aec1c85e73669e52f6b1a95d660cbcc815560f3dc12dc1b` | `1,473,602` B · `6b6132a2ea664a98f93b3a5015ccbc48fc29d21619ee1d24cb0fa845b6925718` | [canberra_tinderry_monaro_real_dem.m64](file:///C:/github/australian-history/05_plenum_3d_prep/canberra_monaro_real_dem_v1/canberra_tinderry_monaro_real_dem.m64) · [canberra_tinderry_monaro_real_dem.hmc](file:///C:/github/australian-history/05_plenum_3d_prep/canberra_monaro_real_dem_v1/canberra_tinderry_monaro_real_dem.hmc) |
| `real_dem_v1` | Monaro / Australian Alps / Snowy Gorge / Kariwon / Lake Omeo Copernicus GLO-30 (30 m) DEM (`167.15–2,208.26 m` ASL) | `262,400` B · `13fe9781c2f44623fcd62b1a3a11171ab517c4610a41086e42d74159f3d9018f` | `1,637,411` B · `f5cb1ba166d0f70f8531a9c7d8c83cbe30d43cfe76ef5427f34b5fa74a8d6bea` | [monaro_alps_omeo_real_dem.m64](file:///C:/github/australian-history/05_plenum_3d_prep/real_dem_v1/monaro_alps_omeo_real_dem.m64) · [monaro_alps_omeo_real_dem.hmc](file:///C:/github/australian-history/05_plenum_3d_prep/real_dem_v1/monaro_alps_omeo_real_dem.hmc) |
| `twofold_bay_real_dem_v1` | Twofold Bay (Tullemullerer / Bilgalera) / Bundian Pass / Delegate / Cape Howe Copernicus GLO-30 (30 m) DEM (`0.00–1,177.25 m` ASL) | `262,400` B · `238407909c3c44e45294c0456775981f73a20db2e5d5295d04eb6d8595fc20a5` | `1,432,633` B · `dcecb50d84061718465000ea2cdf5f46c7894df1c6e6ee00c6b4051c86dc5bf4` | [twofold_bay_bundian_real_dem.m64](file:///C:/github/australian-history/05_plenum_3d_prep/twofold_bay_real_dem_v1/twofold_bay_bundian_real_dem.m64) · [twofold_bay_bundian_real_dem.hmc](file:///C:/github/australian-history/05_plenum_3d_prep/twofold_bay_real_dem_v1/twofold_bay_bundian_real_dem.hmc) |
| `chains_of_ponds_v1` | CSIRO TR 43/01 Dual-Epoch Chains of Ponds (1834 intact vs. 1855 incised) — Ingelara Creek / Giribombery (`640 m × 640 m @ 10 m`) | 1834: `262,400` B · `28ddac2a3423da51b783f1f2a42beb8aeafa379b96fdcd5c31dc4c53f40f1366`<br>1855: `262,400` B · `5602de6b6f68171f30bb8102094bb6ded96f69814051112d3135d49f4389c288` | `579,911` B · `eceb6843e3c12faf2a09f8c97d6ff4cbca2719e2cf5cee201f8017052bf2b56c` | [chains_of_ponds_1834.m64](file:///C:/github/australian-history/05_plenum_3d_prep/chains_of_ponds_v1/chains_of_ponds_1834.m64) · [chains_of_ponds_1855.m64](file:///C:/github/australian-history/05_plenum_3d_prep/chains_of_ponds_v1/chains_of_ponds_1855.m64) · [chains_of_ponds_dual_epoch.hmc](file:///C:/github/australian-history/05_plenum_3d_prep/chains_of_ponds_v1/chains_of_ponds_dual_epoch.hmc) |

---

## 3. Sealed Exhibit-Grade Permissive Commons `.10d` v2 Open Masters (`7` Archetypes: Wave 1 + Wave 2)

Every archetype is sealed under the `exhibit` profile with `HOLO 0x0306`, `MSTR 0x0304`, `CBLD 0x0305`, `MID2`, `Q42EMF64` v4 (`VIS_ONLY` / `HumanPhotopicD65`), `40,000` triangles, `2` extracted PBR textures (`textures/tex_00.png`, `textures/tex_01.png`), companion `*-open-master.json`, `*-provenance.n3` / `.q42`, and 4-view verification render.

### Wave 1 (`3` Archetypes)

| Archetype ID | Domain | `.10d` Bytes | `.10d` SHA-256 | `.10d` CRC-32C | Source `.glb` SHA-256 | Tris / Tex | Sealed `.10d` & 4-View Preview |
|---|---|---:|---|---:|---|---|---|
| `lhotsky-1834-cart` | `made_world` | 922,624 | `e8fab9c8914b2e0fa9c4c0c1b90873cb939553e71f662e74f328673737a16007` | `3723127515` | `c99b08686af938ba4211ad84aee951cb62425f2faf1d4be3f4f2e733609a239d` | 40,000 / 2 | [lhotsky_1834_cart_pbr_v1-archetype.10d](file:///C:/github/poiesis/lhotsky-1834-cart/colab_v1/sealed_pbr_v2_10d/lhotsky_1834_cart_pbr_v1-archetype.10d) · [lhotsky_1834_cart_pbr_v2_4view.png](file:///C:/github/poiesis/lhotsky-1834-cart/colab_v1/lhotsky_1834_cart_pbr_v2_4view.png) |
| `monaro-slab-hut-1834` | `made_world` | 920,896 | `2ec8bc62847f1f6b473d7292363dc9e117aa8dfbb57f80930e26b5c66d75bc0f` | `2774785890` | `4218c356c6e5f595107f7b31bbe63033871e09e7401ae46ec87938500947c63c` | 40,000 / 2 | [monaro_slab_hut_pbr_v1-archetype.10d](file:///C:/github/poiesis/monaro-slab-hut-1834/colab_v1/sealed_pbr_v2_10d/monaro_slab_hut_pbr_v1-archetype.10d) · [monaro_slab_hut_pbr_v2_4view.png](file:///C:/github/poiesis/monaro-slab-hut-1834/colab_v1/monaro_slab_hut_pbr_v2_4view.png) |
| `eucalyptus-pulvigera` | `biosphere` | 1,455,360 | `33279f960f81fe4d2f1b25c5e5df0f085b568db79a753160aa80141799884d2a` | `1675159884` | `05b7324447d9d183685cc35823e563cad8308d045f1dc446096e0d280cbc46ed` | 40,000 / 2 | [eucalyptus_pulvigera_pbr_v1-archetype.10d](file:///C:/github/eco-intent/eucalyptus-pulvigera/colab_v1/sealed_pbr_v2_10d/eucalyptus_pulvigera_pbr_v1-archetype.10d) · [eucalyptus_pulvigera_pbr_v2_4view.png](file:///C:/github/eco-intent/eucalyptus-pulvigera/colab_v1/eucalyptus_pulvigera_pbr_v2_4view.png) |

### Wave 2 (`4` Archetypes — Status: `sealed_exhibit_10d_v2_verified`)

| Archetype ID | Domain | `.10d` Bytes | `.10d` SHA-256 | `.10d` CRC-32C | Source `.glb` SHA-256 | Tris / Tex | Sealed `.10d` & 4-View Preview |
|---|---|---:|---|---:|---|---|---|
| `bilgalera-whaling-cottage-1842` | `made_world` | 903,744 | `c27e6a67c8b9caafb5e171f1fda3886ed75927ed01530daa4940b352bb926790` | `3099953006` | `9ba620599a4754cb28e077f763add105ff3938f443d7b6cd4bd17810de98853c` | 40,000 / 2 | [bilgalera_whaling_cottage_1842_pbr_v1-archetype.10d](file:///C:/github/poiesis/bilgalera-whaling-cottage-1842/colab_v1/sealed_pbr_v2_10d/bilgalera_whaling_cottage_1842_pbr_v1-archetype.10d) · [bilgalera_whaling_cottage_1842_pbr_v2_4view.png](file:///C:/github/poiesis/bilgalera-whaling-cottage-1842/colab_v1/bilgalera_whaling_cottage_1842_pbr_v2_4view.png) |
| `omeo-log-gaol-1858` | `made_world` | 942,656 | `3abb778eae14176403a0228beee2baef4b0270dc32b8a6ba5050851a09934d05` | `583003795` | `249741165a44747d2fb4e160af281778b11013f7c7dd239abf1b443a129aef8c` | 40,000 / 2 | [omeo_log_gaol_1858_pbr_v1-archetype.10d](file:///C:/github/poiesis/omeo-log-gaol-1858/colab_v1/sealed_pbr_v2_10d/omeo_log_gaol_1858_pbr_v1-archetype.10d) · [omeo_log_gaol_1858_pbr_v2_4view.png](file:///C:/github/poiesis/omeo-log-gaol-1858/colab_v1/omeo_log_gaol_1858_pbr_v2_4view.png) |
| `lhotsky-brass-pocket-watch-1834` | `made_world` | 870,912 | `e6207a6060b7e621ebb1c2d17a4ccbc4557af8961ef67dc61ae5c6855ef517d2` | `829156154` | `36df188db26e9435788e07762e9a7faed6531bfcdb42c2e2d9fc7be2e042a1ae` | 40,000 / 2 | [lhotsky_brass_pocket_watch_1834_pbr_v1-archetype.10d](file:///C:/github/poiesis/lhotsky-brass-pocket-watch-1834/colab_v1/sealed_pbr_v2_10d/lhotsky_brass_pocket_watch_1834_pbr_v1-archetype.10d) · [lhotsky_brass_pocket_watch_1834_pbr_v2_4view.png](file:///C:/github/poiesis/lhotsky-brass-pocket-watch-1834/colab_v1/lhotsky_brass_pocket_watch_1834_pbr_v2_4view.png) |
| `eucalyptus-pauciflora` | `biosphere` | 1,419,072 | `c5ebf43061ac0fd5bff7f4ded97da0f0812a44b32e1381f9cf0690265e8c3380` | `2920708332` | `8b9e1c6b3370c8e21f5d2eec9eb0049c33bd923e3d541ffb4af55cf197c771f4` | 40,000 / 2 | [eucalyptus_pauciflora_pbr_v1-archetype.10d](file:///C:/github/eco-intent/eucalyptus-pauciflora/colab_v1/sealed_pbr_v2_10d/eucalyptus_pauciflora_pbr_v1-archetype.10d) · [eucalyptus_pauciflora_pbr_v2_4view.png](file:///C:/github/eco-intent/eucalyptus-pauciflora/colab_v1/eucalyptus_pauciflora_pbr_v2_4view.png) |

---

## 4. Sealed Exhibit 01 Master `.hmc`, Constituency `.10d` & Interactive Portal

Compiled via `mcp_synth_synth_produce_present` (`quality_profile="exhibit"`, `verify_outputs=true`, `strict_replay_verified=true`) from [exhibit_01_master_world.vibe](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_master_world.vibe) and [constituency_aref_manifest.json](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/constituency_aref_manifest.json):

| Deliverable | Role | Bytes | SHA-256 | Verification / Path |
|---|---|---:|---|---|
| Master `.hmc` Bundle | Sealed Hypermedia Container bundling world `.10d`, AREF/IOVR/INST constituency `.10d`, turntable, blueprint & provenance | 7,854,376 | `18099e3e2ed941c0edcdeeef13fe75fef02e5c5b0b03f0ee25235bc4f3d142f1` | [exhibit_01_beyond_the_limits_v1.hmc](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1.hmc) |
| Interactive HTML Portal | Standalone Synth/Qualia presentation portal (`document_digest: 2ba5c71a60f06f8ab5c3bee58d0b82bcdad3303a6f9684cea7decbd1e02d9d06`) | 3,632,112 | — | [exhibit_01_beyond_the_limits_v1.html](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1.html) |
| World Diorama `.10d` | Regional 5-Nexus corridor scene (`7,480` tris, `5,006` verts, `77` MAT1 materials, CRC-32C valid) | 174,592 | `40235c8a898c3562f808a657f9feb88f7795093b5fd3e1875851d942be63e96e` | [exhibit_01_world.10d](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export/exhibit_01_world.10d) |
| Two-Tier Constituency `.10d` | Mode-B `AREF` / `IOVR` / `INST` assembly composing all 7 Wave 1 + Wave 2 archetypes across 11 placements (CRC-32C valid) | 30,848 | `21147a73de602c51e0db4d834c40e27131ec5956933379c2aa335986a7e97af9` | [exhibit_01_constituency_assembly.10d](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export/exhibit_01_constituency_assembly.10d) |
| World Turntable & Blueprint | 3-view turntable PNG + technical SVG blueprint (`overall_technical_status: pass`) | 24,042 / 93,053 | `f210241fe3581b181a498563a47138bd16a4c1f665fa87c72babaff612287c8f` / `116e05768a7551ed42eb6e24f17b1022a48970a1d804f19c31f9a14f3fa4f264` | [exhibit_01_world_turntable.png](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export/exhibit_01_world_turntable.png) · [exhibit_01_world_blueprint.svg](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export/exhibit_01_world_blueprint.svg) |
| Native GPU Offscreen Previews | 2048×2048 native GPU readback renders (`front`, `side`, `three-quarter`) inspected via `read_file` | 169,249 / 176,864 / 236,381 | `46c9809bedf782fed009e70dc7bf1011b113946d360f67eb073fef39109dac8d` / `a3f5c5e367a6ba8157e0022984c845ce8d3a53db64279467acbb4df9731fa0a6` / `42361883874abfdccf8bbe402d25d32d6571af2ee8410d5ed631c6ebe61da6f9` | [three-quarter-view-assumed.png](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export-review-0/three-quarter-view-assumed.png) · [front-view-assumed.png](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export-review-0/front-view-assumed.png) · [side-view-assumed.png](file:///C:/github/australian-history/exhibits/beyond_the_limits_lhotsky_mcfarlane/exhibit_01_world_v1/exhibit_01_beyond_the_limits_v1_export-review-0/side-view-assumed.png) |

---

## 5. Governance & Honest Open-Work Disclosure

### Licensing & Human-Rights Governance
- **Dual-Stage Rights Posture:** All QualiaDB, Webizen AI Synth, Poiesis, Eco-Intent, and `history.civics.au` exhibit assets remain governed by **CC BY-NC-ND 4.0** during development and transition to **Permissive Commons (`PC-PAYDOWN-1.0`)** under <https://github.com/mediaprophet/license>, protecting the moral and material interests of the natural-person author (UDHR Article 27(2), ICESCR Article 15(1)(c)) and human agency stewardship.
- **Safety & Container Invariants:** Photosensitive flash clamping is capped at `<= 2.5 Hz`, `.q42` reasoning hot-paths enforce the `42 MiB` Prolog Sentinel, and all textual/binary semantic assets adhere to UTF-8 + deterministic CBOR-LD (`CBLD`).

### Fail-Closed ICIP / TK-BC Custodian Review Gates
- Two archival dossiers remain **fail-closed** pending Traditional Custodian co-curation and approval:
  1. `lhotsky_1834_menero_women_song_icip` (`did:q42:history.civics.au:lhotsky_1834_menero_women_song_icip`) — Ngarigu (Menero) Traditional Custodians.
  2. `bundian_way_and_chains_of_ponds_ecology` (`did:q42:history.civics.au:bundian_way_and_chains_of_ponds_ecology`) — Ngarigu, Jaithmathang, Pajong/Gundungurra, Ngunnawal/Ngambri, Bidawal & Eden LALC Traditional Custodians.
- Until explicit custodian approval is recorded, protected visual depictions default to `Symbolic_Origami_Silhouette` (`bio:NaturalPersonShape` / `qctx:HumanBelongingContinuum`) and protected cultural audio remains muted (`protected_audio_muted_until_custodian_approval = true`).

### Honest Open-Work & Remaining Scope Disclosure
1. **Optional 5 m ELVIS LiDAR DEM Upgrade:** Current regional terrain packages (`canberra_monaro_real_dem_v1`, `real_dem_v1`, `twofold_bay_real_dem_v1`) use 30 m Copernicus GLO-30 DEM tiles (paired with the 10 m CSIRO TR 43/01 dual-epoch valley model). Higher-resolution 5 m Geoscience Australia ELVIS LiDAR DEM tiles remain an optional future upgrade.
2. **Rigged Historical Character Meshes:** `SKL1`/`SKL2` articulated character, horse, and cattle meshes (Lhotsky, McFarlane, Robert Campbell Sr., Budginbro, Al.mil.gong, and expedition livestock) are not yet modeled or rigged and remain future production work; protected human representations stay under `Symbolic_Origami_Silhouette`.
3. **Human Visual Review & Roof-Yaw Detail:** Automated technical verification (`synth.output-verification/v1`) passed (`pass`) for all 4 exported outputs, while `human_visual_acceptance` remains `pending_human_review` in the production receipt. Visual inspection of `exhibit_01_world.10d` confirms all 5 Nexus landmarks are grounded and readable, with a minor Euler-angle roof-eave twist on the Bilgalera and Omeo pitched roof panels left as cosmetic polish in a future revision.
