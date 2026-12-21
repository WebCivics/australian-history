# Epistemic Claims, Provenance & Probability Evaluation Model (`history.civics.au`)

**Document Version:** 1.0  
**Companion Document:** [RESEARCH_AND_ACQUISITION_PLAN.md](file:///C:/github/lhotsky/research/RESEARCH_AND_ACQUISITION_PLAN.md)  
**Target Formats:** QualiaDB `.q42` (`NQuin48`), N3Logic, SHACL, `.hmc` v1.1  
**License:** Copyright (c) 2026 Timothy Charles Holborn (CC BY-NC-ND 4.0 during development, transitioning to [mediaprophet/license](https://github.com/mediaprophet/license)).

---

## 1. Core Principle: Historical Statements Are Witnesses, Not Ground Truth

Primary and secondary historical documents frequently contain **errors, exaggerations, strategic omissions, transcription corruptions, anachronisms, or institutional bias**. For example:
- An official colonial station return (Mr. Bath's 1834 Kuma return) omits unlicensed squatters operating beyond the Limits of Location—so **absence from an official return is not evidence of absence on the ground**.
- A traveller's newspaper dispatch (Lhotsky, 15 April 1834) omits the names of four hired Monaro horsemen out of personal pique—while those horsemen had strong legal incentives to remain unnamed.
- Later family or High Country oral memory can merge two names (*John* Lhotsky + *James* McFarlane + older brother *John* Macfarlane) while still preserving an authentic underlying spatial link.
- Colonial officials, squatters, and rival explorers (e.g., Strzelecki vs. Lhotsky) had material and reputational incentives that shaped what was printed, rewarded, or suppressed.

Therefore, `history.civics.au` NEVER stores bare, flattened "facts." Every statement in the spatio-temporal semantic geometry is represented as a **reified, provenance-bearing Claim** paired with its **Source Witnesses**, **Contextual Modifiers**, and **Probability / Plausibility Evaluation**.

---

## 2. Semantic Model: Claim → Witness → Context → Probability

Every assertion in `04_semantic_geometry/claims_and_probabilities/` is modeled across four linked layers (expressible in RDFS/N3Logic/SHACL and compiled into 48-byte `NQuin48` quads):

### Layer A — The Proposition (What is claimed)
- `claim:id` — Stable URI (e.g., `urn:civics:hist:claim:mcfarlane_at_kariwon_1834`)
- `claim:subject` / `claim:predicate` / `claim:object` — Linked to canonical entities (`bio:NaturalPersonShape` for living/historical people and communities—never `owl:Thing`), georeferenced places (with 2D uncertainty ellipses), and bitemporal intervals (`event_time_start`, `event_time_end`).
- `claim:epistemicModality` — One of:
  - `episteme:Empirical` (directly attested by primary witness/physical record)
  - `episteme:Inferential` (structured deduction across multiple primary witnesses)
  - `episteme:CulturalTradition` (First Peoples custodial knowledge or High Country oral tradition, governed by TK/BC ICIP protocols where applicable)
  - `episteme:Allegorical` (civic/interpretive framing)
  - `episteme:Hypothetical` (open research hypothesis under active test, e.g., H3)
  - `episteme:Fictional` (explicitly badged narrative dramatization bridging archival gaps)

### Layer B — The Source Witness (Where the statement comes from)
- `witness:sourceHmcDigest` — BLAKE3 digest of the immutable `.hmc` v1.1 container (`stream_id 0x10`).
- `witness:locator` — Exact page index, byte offset, and normalized `[x0, y0, x1, y1]` bounding box.
- `witness:author` & `witness:audience` — Who wrote/spoke it and *to whom* (e.g., Governor Bourke to Secretary of State; Lhotsky to Sydney newspapers; private diary; Colonial Office minute).
- `witness:bitemporalDates` — `event_time` vs. `assertion_time` (time lag between event and recording) vs. `ingestion_time`.
- `witness:verbatimQuote` — Exact diplomatic transcription (preserving archaic spellings like `Menero`, `Kariwon`, `Dilighet`).

### Layer C — Source-Criticism & Contextual Modifiers (Why the witness might be right, partial, or wrong)
Each witness carries explicit structured context tags evaluated by N3Logic rules:
1. **Proximity:** `eyewitness_contemporaneous` | `eyewitness_retrospective` | `secondhand_named` | `hearsay_unnamed` | `institutional_compilation` | `physical_or_environmental_proxy` (e.g., CSIRO hydrology, ELVIS DEM).
2. **Incentive / Bias Vector:** `legal_jeopardy_omission` (e.g., unlicensed squatting), `career_or_patronage_bias` (e.g., Colonial Office flattery, Strzelecki courtier dynamic), `polemical_advocacy` (e.g., Lhotsky's public-interest journalism), `colonial_gaze_distortion` (requiring cross-check against First Peoples scholarship), `ocr_or_transcription_noise`.
3. **Inter-Claim Relations:** `corroborates`, `independently_corroborates`, `contradicts`, `refines`, `explains_omission_of`, `supersedes`.

### Layer D — Probability & Plausibility Evaluation (Subjective Logic)
Rather than a single misleading percentage, each claim carries a **Subjective Logic opinion tuple** `(b, d, u, a)` where:
- **`b` (Belief ∈ [0, 1]):** Mass of positive supporting evidence weighted by witness proximity and independence.
- **`d` (Disbelief ∈ [0, 1]):** Mass of contradicting evidence (e.g., conflicting contemporaneous dates, physical impossibility, disproven genealogy).
- **`u` (Uncertainty ∈ [0, 1]):** Explicit epistemic ignorance (`b + d + u = 1.0`), ensuring untested hypotheses or missing archives remain visibly uncertain rather than forced to 0 or 1.
- **`a` (Base Rate ∈ [0, 1]):** Prior plausibility given historical/physical constraints (e.g., alpine winter snow closure May–Sept 1834).
- **Expected Probability:** $E = b + a \cdot u$, reported alongside the **Uncertainty Band** `[b, b + u]`.

**Key N3Logic Evaluation Rules:**
1. **Non-Equivalence of Omission:** If a witness has `legal_jeopardy_omission` (e.g., unlicensed squatter outside the 1829 Limits), absence from that witness contributes **zero disbelief (`d += 0`)**—it only preserves uncertainty `u`.
2. **Independence Discounting:** Ten newspapers reprinting the same *Sydney Gazette* dispatch count as **one** independent witness, not ten.
3. **Non-Monotonic Revision:** When new documents from Stage 1–3 (e.g., CO 201 enclosures or Lambie's 1839 census) are ingested, the N3Logic engine recomputes `(b, d, u)` and logs a bitemporal revision without erasing the prior evaluation.
4. **Contradiction Preservation:** Conflicting claims are NEVER deleted; both remain linked via `contradicts` so visitors on `history.civics.au` can inspect *why* sources disagree.

---

## 3. Clear Statements of Historical Aspects to Represent (Initial Register)

Each statement below defines **what must be represented**, its **known provenance**, its **contextualisation / potential distortion**, and its **current pre-Stage-1 probability posture** (to be updated once Stage 1–3 archives are processed).

### Group 1 — Legal Geography & The Pre-1836 Statutory Vacuum (H1)

| ID | Statement to Represent | Primary Provenance (Target / Held) | Context & Source-Criticism Notes | Initial Modality & Posture |
| :--- | :--- | :--- | :--- | :--- |
| **C-01** | Between Governor Darling's 19 Oct 1829 Nineteen Counties Proclamation (*Limits of Location*) and Governor Bourke's *Crown Lands Occupation Act 1836* (effective 1 Oct 1836), no statutory pastoral licensing or Crown Lands Commissioner machinery regulated grazing runs beyond the Limits. | 1829 Proclamation; 1836 Act (7 Wm. IV No. 4); Lhotsky 1834 Book pp. 68–80; *HRA* S1 Vols. XV–XVIII. | Statutory text is unambiguous (`b ≈ 0.98`); Lhotsky's vivid phrase (*"absolute anarchy and lawlessness"*) reflects polemical emphasis alongside real absence of courts, mail, and medical care. | `Empirical` (High belief, low uncertainty) |
| **C-02** | The 1831 Ripon Land Regulations (ending free small grants in favour of 5s./acre minimum auctions) restricted smallholders while enabling capitalised pastoralists to consolidate vast holdings and drove debt-pressed stockmen beyond the Limits. | 1831 Ripon Regulations; Lhotsky 1834 Book pp. 5, 17, 46, 68; *HRA* S1 Vols. XVI–XVII. | Regulation text is `Empirical`; socioeconomic causal impact is `Inferential` (cross-check against land sale returns in *HRA* & Parliamentary Papers). | `Empirical` + `Inferential` |
| **C-03** | Scottish pastoral networks (Robert Campbell, Imlay brothers, James Macfarlane, George MacKillop, George Livingstone, Stewart Ryrie, later Benjamin Boyd) expanded rapidly across the Monaro, Twofold Bay, and Omeo during 1829–1839 using capital backing and assigned convict labour. | Lambie 1839–40 censuses; Bath 1834 return (`lhotsky003.pdf`); *HRA* S1 Vols. XVII–XX; `Arrochybeg` & `mcfarlane_Lhotsky.pdf`. | Official returns lag actual occupation by 2–5 years due to `legal_jeopardy_omission`; network topology must distinguish verified runs from inferred capital links. | `Empirical` (actors) + `Inferential` (network structure) |

### Group 2 — Lhotsky's 1834 Expedition, McFarlane Disambiguation & the Pass Britannia Nexus

| ID | Statement to Represent | Primary Provenance (Target / Held) | Context & Source-Criticism Notes | Initial Modality & Posture |
| :--- | :--- | :--- | :--- | :--- |
| **C-04** | On 4–6 March 1834, following a Ngarigu *"Black path"* to Mount King William IV, Lhotsky recorded the earliest European geographical account of the plains and lake of **Omeo** from *"the only man of the Menero tribe, who had been once at this plain."* | `Lhotsky_Notes.pdf` (MS pp. 6–7); `lhotsky002.pdf` (*Sydney Gazette* 15 Apr 1834); Book p. 70. | Contemporaneous eyewitness MS + print; note colonial framing ("discovery" applies strictly to European geography, not to Jaithmathang/Ngarigu Country). | `Empirical` (High belief) |
| **C-05** | The Omeo pastoral pioneer was **James Macfarlane / McFarlane (1796–1860)** (arrived *Triton* 1824, Inveralochy 1828, dishonoured Emu Plains cattle notes Dec 1830, squatted at `Currawang`/`Kariwon`, stocked Omeo B 1835–36, died Melbourne 1860 leaving £12,000+), NOT his elder brother John Macfarlane (b. 1791, remained in Scotland). | `Arrochybeg-to-Australia-Part-One.pdf`; `mcfarlane_Lhotsky.pdf`; *Triton*/*Minerva* lists; 1830 Emu Plains records; PROV VPRS 7591. | Resolves persistent secondary/oral conflation ("John McFarlane") by linking primary shipping, probate, and parish records; still needs direct Stage 2 verification of 1830 Emu Plains & PROV VPRS 7591 originals. | `Empirical` (High belief pending Stage 2 original PDFs) |
| **C-06** | On 10–22 March 1834, Lhotsky hired four unnamed local Monaro horsemen (*"not my own"*) and rode first to **`Kariwon` / Plato's Plains** (adjacent to James McFarlane's unlicensed `Currawang` run) en route to Pass Britannia, 1.5 days short of Omeo. | `Lhotsky_Notes.pdf` (MS pp. 8–9); `lhotsky002.pdf` (15 Apr 1834); `mcfarlane_Lhotsky.pdf` & `smaller_Lhotsky_1.jpg`. | `Kariwon` camp and four unnamed horsemen are `Empirical`; exact spatial alignment of `Kariwon` and `Currawang` requires Stage 3 georeferencing with uncertainty ellipse. | `Empirical` (event) + `Inferential` (exact hut co-location) |
| **C-07** | James McFarlane personally rode as one of Lhotsky's four hired Monaro horsemen to Pass Britannia in March 1834, gaining pre-print route knowledge before moving cattle onto Macfarlane's Flat (1834) and guiding MacKillop to Omeo (early 1835). | High Country oral tradition (`digitalibrary.pdf`, MCAV); circumstantial forensic timeline (10 Mar 1834 vs. 15 Apr print vs. Aug 1834 blizzard vs. Jan 1835 MacKillop arrival). | **Critical distinction:** No primary document names McFarlane as one of the four horsemen. Mutual anonymity is *consistent* with `legal_jeopardy_omission` + Lhotsky's pique, raising plausibility, but uncertainty `u` remains substantial (~0.35–0.45). Must NEVER be flattened into bare `Empirical` fact. | `CulturalTradition` + `Inferential` (Moderate belief, explicit uncertainty) |
| **C-08** | Three names competed for the Omeo basin in 1834–35—Lhotsky's *"Stanley's Plains"*, MacKillop's *"Strath Downie"*, and the Indigenous name *"Omeo"* (which Lhotsky printed first on 15 Apr 1834 and which survived). | `lhotsky002.pdf` (15 Apr 1834); MacKillop 1835 report; `mcfarlane_Lhotsky.pdf`. | Directly attested across dated primary publications. | `Empirical` (High belief) |

### Group 3 — Twofold Bay Opening (H2) & The "10,000 Irish Immigrants / Southern Border" Hypothesis (H3)

| ID | Statement to Represent | Primary Provenance (Target / Held) | Context & Source-Criticism Notes | Initial Modality & Posture |
| :--- | :--- | :--- | :--- | :--- |
| **C-09** | Governor Bourke actively corresponded with London (1834–1835) on opening land westward of Twofold Bay for location and establishing a government port/township to govern and tax Monaro trade—converging with Lhotsky's 1834 advocacy for a Monaro–Twofold Bay road. | *HRA* S1 Vol. XVII (4 Sep 1834, 25 Dec 1834) & Vol. XVIII (10 Oct 1835, OPAL `files/39667726`); Lhotsky 1834–35 writings. | Needs Stage 1 ingestion of `files/39667726` and Vol. XVII to verify exact wording and date-of-receipt causality (whether Bourke read Lhotsky or arrived independently). | `Empirical` (correspondence) + `Inferential` (convergence) |
| **C-10 (H3a)** | Proposals existed (colonial/imperial officials, emigration memorialists, or private syndicates) to land ~10,000 assisted Irish settlers at Eden / Twofold Bay to settle inland as a governed smallholder/administrative buffer against unregulated Scottish squatting runs. | **Target Stage 2:** *HRA* S1 Vols. XVI–XXVI; **CO 201 / CO 202 AJCP unprinted memorials & enclosures**; British Parliamentary Emigration Papers (1835–1848). | **Currently unverified hypothesis (`u ≈ 0.80+`).** Must be tested against primary texts without confirmation bias; if disproven or found to be a different number/scheme (e.g., bounty emigration or Boyd/Lang/Maconochie variants), record exact `contradicts`/`refines` links. | `Hypothetical` (High uncertainty until Stage 1–2 sweep completes) |
| **C-11 (H3b)** | Twofold Bay port jurisdiction, inland settlement schemes, and pastoral run alignments influenced the imperial rejection of the Murrumbidgee River boundary in favour of the straight Cape Howe-to-Murray-headwaters line in the *Australian Colonies Government Act 1850*. | *Australian Colonies Government Act 1850* (13 & 14 Vict. c. 59); *HRA* S1 Vols. XXI–XXVI; CO 201 boundary despatches; Cape Howe–Murray survey maps. | The 1850 statutory line is `Empirical`; the causal weight of Twofold Bay/Irish/pastoral factors vs. Port Phillip separation politics is `Hypothetical`/`Inferential` pending Stage 1–2 despatches. | `Empirical` (statute) + `Hypothetical` (causal weights) |

### Group 4 — Public Science, Colonial Governance, First Peoples Country & Ecology

| ID | Statement to Represent | Primary Provenance (Target / Held) | Context & Source-Criticism Notes | Initial Modality & Posture |
| :--- | :--- | :--- | :--- | :--- |
| **C-12** | Colonial Estimates continued voting £200/year (including £130 for Colonial Zoologist W. Holmes, who died Aug 1830) while the Treasury held a £100,000 surplus and inland communities lacked mail, schools, and surgeons. | Lhotsky 1834 Book pp. 55–58, 69, 83–84; **Stage 2 verification:** official 1831–1835 *NSW Colonial Estimates Voted*. | Lhotsky is a polemical witness (`polemical_advocacy`); cross-checking against the official published *Colonial Estimates* converts this from single-witness accusation to independently corroborated audit. | `Empirical` (Lhotsky claim; independent audit pending Stage 2) |
| **C-13** | Lhotsky documented gold-bearing quartz/sand in 1834 (pre-dating Clarke 1841 and Hargraves 1851) and was marginalised relative to Count Paul Strzelecki (1840) due to political friction rather than lack of scientific merit. | Book p. 65; 1861 appeal to J. D. Lang; `trove_.pdf` (1835); `John Lhotsky (1).pdf` (*SMH* 1954). | Mineralogical observation in print is `Empirical`; priority and political causation are `Inferential` (requires geological context on whether Lhotsky's 1834 specimens were independently assayed). | `Empirical` + `Inferential` |
| **C-14** | First Peoples (**Ngarigu**, **Jaithmathang**, **Pajong/Gundungurra**, **Ngunnawal/Ngambri**, **Bidawal**, **Gunaikurnai**) maintained deep custodial Country, seasonal bogong moth pathways, and ceremonial song traditions across the route long prior to 1834, and experienced severe dispossession following 1835–1860 pastoral and gold-rush expansion. | Lhotsky 1834 Book & Nov 1834 *Song of the Women*; Troy & Barwick (2021); Wakefield (1975); PROV *Provenance* (2026); Traditional Custodian records. | Colonial texts carry `colonial_gaze_distortion` and must be contextualised alongside First Peoples scholarship and fail-closed ICIP governance. | `Empirical` + `CulturalTradition` (ICIP-governed) |
| **C-15** | Pre-1834 tableland and sub-alpine valleys functioned as spongy, reed-lined **Chains of Ponds** and *murnong* wetlands that were incised into erosion gullies after 1835 by hard-hoofed cattle compaction and post-1852 hydraulic gold sluicing. | Lhotsky 1834 Book pp. 26, 88 (*systema gangliosum*); `tr43-01.pdf` (CSIRO Technical Report 43/01); ELVIS DEMs. | High corroboration combining 1834 eyewitness hydrography with modern CSIRO geomorphology (`physical_or_environmental_proxy`). | `Empirical` + `Inferential` (High belief) |

---

## 4. Operational Rules for Future Updates & Versioning

1. **Append, Never Overwrite:** When Stage 1–3 documents confirm, refine, or refute any statement (e.g., C-10/H3a), append a new `Witness` and `EvaluationRevision` node in `04_semantic_geometry/claims_and_probabilities/` referencing the exact `.hmc` BLAKE3 digest.
2. **Preserve Disproven Leads as Evidence:** If an exhaustive sweep of *HRA* and CO 201 shows the "10,000 Irish immigrants at Eden" figure was a myth, a conflation, or a much smaller scheme, record that finding with high disbelief `d` and full negative-search provenance (`searched_corpora`, `query_terms`, `date`) so future researchers do not repeat the same blind alley.
3. **UI Transparency:** On `history.civics.au`, every exhibit node exposes its `(b, d, u)` plausibility badge, modality tag, and clickable primary-source bounding box so citizens can see *how* history is established—including where the record is incomplete or contested.
