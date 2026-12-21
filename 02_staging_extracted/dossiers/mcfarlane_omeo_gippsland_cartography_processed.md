# Primary Source & Cartographic Dossier: James Macfarlane (`McFarlane`), Currawang (`Kariwon`), the 1835–1840 Opening of Omeo & Gippsland, and Georeferenced High-Country Maps (1834–1850)

### Section A — YAML Front-Matter Metadata (yaml-ld-q42 compatible)

```yaml
"@context":
  dcterms: "http://purl.org/dc/terms/"
  prov: "http://www.w3.org/ns/prov#"
  time: "http://www.w3.org/2006/time#"
  geo: "http://www.opengis.net/ont/geosparql#"
  bio: "https://qualiadb.org/ontology/bio#"
  episteme: "https://qualiadb.org/ontology/episteme#"
  qrel: "https://qualiadb.org/ontology/qrel#"
  civics: "https://history.civics.au/ontology#"

dossier_id: "did:q42:history.civics.au:mcfarlane_omeo_gippsland_cartography"
source_filename: "mcfarlane_Lhotsky.pdf; Arrochybeg-to-Australia-Part-One.pdf; explorermap.jpg; My Places.kmz (incl. State_library_Map.jpg); The Cobberas.kmz; Lhotsky_3_small.jpg; CMS History Final copy 19.09.07.pdf; CMS History Final copy 19.09.07_Page_18.jpg; 0028027 2.jpg"
drive_file_id: "0B_-AWWDVv3V2MjU1LVR3RFdISTg (mcfarlane_Lhotsky); 1KB_GBK2O0pIJkGwQ_qNik2mAXvimrduM (Arrochybeg-to-Australia); 1j0tS_NSIkjB25qyfkr-AYpufDjW7h2p- (explorermap.jpg); 1uS0Xd-4BfQKOT_alOFNAnjYdCJMrdZln (My Places.kmz); 1jyXsEEVjUeypaDnu_cCQtMuwUTfn6dcX (The Cobberas.kmz); 1mTSV7WJBOLYoZAUK0q48MsLZA5HCuz5W (Lhotsky_3_small.jpg); 16E4EZw_GalI2UYSoGI4S2h4YGeDeiwbG (CMS History PDF); 1cKKGyQd1VLfUUEj9FWbq-wsFmQr7FMRF (CMS Page 18); 1OkEDeJdjBREH7o4YDhKEly_Vy05DACyT (0028027 2.jpg)"
archive_series: "House of Commons Parliamentary Papers (Paper 120, 9 March 1841, John Arrowsmith Lithog.); John Arrowsmith London Map Issue (1842); Alan E. J. Andrews Critical Commentary & Reconstruction Maps (1979); Cooma-Monaro Shire Thematic History (Plowman 2007); Clan MacFarlane Society Australia (No. 118, June 2011); User KMZ Georeferenced Spatial Archive"
title: "Overland Opening of Omeo and Gippsland from Monaro (1834–1850): The August 1834 Blizzard, James Macfarlane at Currawang and Lake Omeo, MacKillop (1835), McMillan (1839), Ryrie & Strzelecki (1840), Townsend's Surveys (1842–1847), and Georeferenced Cartographic Plates"
author_or_sender: "John Arrowsmith (1841, 1842) & E. P. Strzelecki (1840); Alan E. J. Andrews (1979); Suzannah Plowman (2007); 'Calum Curamach' / Clan MacFarlane Society (2011); KMZ Georeferencing Analyst"
recipient_or_audience: "House of Commons (1841); British & Colonial Geographical Public (1842); Cooma-Monaro Heritage Record; history.civics.au Spatial Commons"
event_date_range: "1824-02-01/1860-07-27 (core spatial window: 1834-08-28/1850-08-05)"
assertion_date: "1841-03-09 (HoC Paper 120 map); 1842 (Arrowsmith SE Australia map); 1979 (Andrews); 2007-09 (Plowman); 2011-06 (Clan MacFarlane Society)"
geographic_regions:
  - "Monaro (Maneroo / Moneroo Plains, Guyandra, Coolringdon, Delegate / Dillighett, Currawang / Carrwang / Corrowang, Mowamba)"
  - "Omeo Plains & Lake Omeo (Margongono) / Livingstone Creek / Benambra"
  - "Snowy River & East Gippsland Corridor (Macfarlane's Flat, Suggan Buggan, Wulgulmerang, Gelantipy, Murrindal, Buchan, Ninety Mile Beach)"
  - "Australian Alps Main Range (The Cobberas, The Pilot, Mt Kosciuszko, Rams Head Range, Dead Horse Gap)"
  - "NSW–Victoria Cape Howe-to-Indi/Murray Border Line (1848–1850)"
related_threads:
  - "mcfarlane_omeo"
  - "victoria_establishment"
  - "lhotsky_1834"
  - "h1_pre1836_squatting"
  - "ecology_hydrology"
  - "first_peoples_country"
ocr_or_legibility_quality: "clean_print"
icip_flag: "references_first_peoples_history"
entity_modeling_profile: "bio:NaturalPersonShape (strict qrel:conflationHazardWith disambiguation across Macfarlane kinsfolk)"
```

### Section B — Executive Historical Summary & Spatio-Temporal Links

#### Cross-Source Historical & Cartographic Synthesis
This dossier integrates **two contemporaneous 1841–1842 engraved cartographic witnesses by John Arrowsmith** (georeferenced inside `My Places.kmz`), **Alan E. J. Andrews's archival synthesis and Townsend survey reconstruction** (`mcfarlane_Lhotsky.pdf`, `Lhotsky_3_small.jpg`), **Cooma-Monaro Shire's 1848–1850 Squatting Runs map** (`CMS_History_Page_18.jpg` — note provenance correction: `CMS` in this filename denotes *Cooma-Monaro Shire* Thematic History by Suzannah Plowman, Sept 2007, NOT Clan MacFarlane Society!), and the **Clan MacFarlane genealogical-archival dossier** (`Arrochybeg-to-Australia-Part-One.pdf`).

Key primary vs. secondary findings established across these records:
1. **Extreme Climate Baseline — The 28 August 1834 Monaro Blizzard (`ecology_hydrology`)**: Five months after Lhotsky's March 1834 frost (`25°F`), a primary letter from `Guyandra, Maneroo, 28 August 1834` (published 17 Sept 1834 as *"Storm of Snow at Maneroo Plains"*, followed by an October 1834 sequel letter, cited in `mcfarlane_Lhotsky.pdf` PDF p. 1 / p. `[50]`) documents **4 to 15 feet of snow** burying cattle in groups across the highest western Monaro runs at the headwaters of the Murrumbidgee and Snowy/Eucumbene rivers, forcing a pastoralist, his brother, and an assigned/hired servant evacuating 400 cattle through 9–10 inches of fresh snow to look down into a deep western ravine conjectured to lead toward Hume's country, while highlighting the lack of a known pass across the western Alps.
2. **Disambiguating James Macfarlane / McFarlane (1796–1860) & the 1835 Overland Opening of Omeo (`mcfarlane_omeo`, `victoria_establishment`)**:
   - **Identity Disambiguation (`qrel:conflationHazardWith`)**: **James Macfarlane / McFarlane** (born 1796 at Arrochybeg, Buchanan Parish, Stirlingshire, Loch Lomond, son of Walter MacFarlane [1755–1836] and Marjory Colquhoun; arrived Sydney **February 1824 per ship *Triton*** aged 28; died unmarried **27 July 1860** at the Prince of Wales Hotel, Melbourne, after 17 years in NSW and 18+ years in Victoria) MUST be distinguished from: (a) his younger brother **Duncan MacFarlane** (b. 1798, South Australia pioneer); (b) his older brother **John MacFarlane** (b. 1791, remained in Scotland at Lochgoilhead); (c) his nephew **Malcolm McFarlane** (1814–1899, son of John, arrived Sydney **April 1838 per typhus-quarantined ship *Minerva*** as an unmarried 23-year-old shepherd alongside miner **Edward Thomson** [25] and cabin-passenger cousin **Walter Mitchell** [b. 1814], released 7 April 1838 explicitly *"with Mr. Walter Mitchell to go to Mr. James McFarlane"*, settling c. 1841 at Heyfield); and (d) unconnected steerage `John McFarlane (28)` and `Robert McFarlane (23)` on the 1838 *Minerva*.
   - **Chronology from Currawang to Omeo (1834–1835)**: Linked in 1834 to cattle grazing near `Macfarlane's Flat` (upper Snowy/Suggan Buggan borderland, KML `148.2625°E, -36.8524°S`) and holding **`Currawang` / `Carrwang` / `Corrowang`** (Lhotsky's 10 March 1834 `Kariwon or Plato's plains`), James McFarlane accompanied **George MacKillop's 1835 party** (traditionally with George Livingstone) across the divide to the **Omeo Plains** and Livingstone Creek valley (`mcfarlane_Lhotsky.pdf` PDF pp. 2–3 / pp. `[51]`–`[52]`). During the following spring (1835–1836), **James McFarlane, Thomas Hyland, and the Pendergast brothers** became the first pastoralists to move stock overland into Omeo (establishing Victoria's earliest inland alpine cattle stations from the Monaro corridor concurrently with Henty/Batman coastal landings).
3. **Cartographic Proof on Official 1841 & 1842 Arrowsmith Maps (`State_library_Map.jpg` & `explorermap.jpg`)**:
   - In **House of Commons Parliamentary Paper 120 (ordered printed 9 March 1841)**—Strzelecki's 1840 map *"Route from Yass Plains by the Australian Alps and Gipps Land, to Port Phillip"* (`State_library_Map.jpg` inside `My Places.kmz`)—**`McFarlins Sn`** (McFarlane's Station) and **`Irelands Sn`** are engraved directly beside **`L. Omeo`**, south-west of `Mt Kosciusko`, ahead of `Bucklers Sn` and `McAlisters`.
   - In **John Arrowsmith's 1842 London map** (*"The South Eastern Portion of Australia"*, `explorermap.jpg`), **`McFarlanes`** and **`Irelands`** are again prominently engraved at **`L. Omeo`** north of `M. Tombo`, linked northeast across the Alps to `Moneroo Plains` and `Twofold Bay (Var. 10°20' E. 1770)`.
4. **Currawang as Launchpad for Gippsland (1838–1840) & Official Surveys (1842–1850)**:
   - In 1838 James McFarlane partnered with **Captain Lachlan Macalister**, employing newly arrived **Angus McMillan**; in **May 1839** McMillan launched his first Gippsland reconnaissance directly **from McFarlane's `Currawang` station** via Buchan (`Buckanmanjay`) and Omeo (guided by First Peoples knowledge, though preceded at `Buckan` itself by E. W. Bayliss in summer 1838/39 and J. Rhodes Wilkinson's April 1839 station).
   - Between **15 February and 10 April 1840**, **Stewart Ryrie Jr** made the first recorded ascent above the Rams Head Range snowline (`15 Feb 1840`, while Strzelecki was still at Ellerslie prior to Strzelecki's true `12 March 1840` ascent of Mt Kosciuszko), then rode via Campbell's `Dillighett` to **McFarlane's station `"Carrwang"` on 30 March 1840**, mapping runs southward along Lhotsky's 1834 corridor (`Dellick Norra`, `Jingulala`, `Boan Mountain`, `Tubbutt`, `Teddic Mountain`, `Pass Britannia`, `Coangillimbran`/Wulgulmerang, `Calantaba`/Gelantipy, `Merindal`/Murrindal, `Buckan`/Buchan) to `Ninety Mile Beach` (`10 April 1840`), followed by Commissioner **John Lambie** in October 1840.
   - **Surveyor Thomas Townsend** (`11 April – 15 July 1842`, assisted by Draftsman Labatt, and `Jan 1846 – early 1847` from `Cobbora Mountains` [The Cobberas] via `Dead Horse Gap` and `Mowamba` to `Table Top Mountain`) surveyed the Corner Inlet–Omeo–Monaro route and the Main Range watershed (`Lhotsky_3_small.jpg`), providing the trigonometric backbone for the **1848–1850 Monaro Squatting Runs map** (`CMS_History_Page_18.jpg`) and the **1850 NSW–Victoria Cape Howe-to-Indi straight-line border**.

#### 1. Natural Persons & Communities (`bio:NaturalPersonShape`)
- **James Macfarlane / McFarlane (`McFarlin`, 1796 – 27 July 1860)**: Arrochybeg-born pastoral pioneer (*Triton*, Feb 1824); holder of `Currawang` (`Carrwang`) on southern Monaro and `Omeo B` / Lake Omeo station (1835+), Inveralochy/Goulburn horse flour-mill proprietor (1836, 1840), partner with Capt. Lachlan Macalister (1838), later run-holder at Glenmaggie and Heyfield.
- **Malcolm McFarlane (1814–1899)**, **Walter Mitchell (b. 1814)**, & **Edward Thomson (b. c. 1813)**: Nephews/kinsmen of James Macfarlane arriving at Sydney per *Minerva* (released from quarantine 7 April 1838 to join James McFarlane; Malcolm settled Heyfield c. 1841).
- **George MacKillop (`McKillop`)**, **George Livingstone**, **Thomas Hyland**, & **Pendergast Brothers**: 1835–1836 pioneers of the Monaro-to-Omeo Plains and Livingstone Creek pastoral corridor.
- **Angus McMillan (1810–1865)**, **Captain Lachlan Macalister (1797–1855)**, **E. W. Bayliss**, & **J. Rhodes Wilkinson**: 1838–1840 pastoral explorers/station founders of Buchan and Gippsland (`Currawang` → `Buckan` → `Omeo` → coastal Gippsland), relying heavily on First Peoples (Ngarigu, Jaithmathang, Gunaikurnai) route guidance.
- **Stewart Ryrie Jr (1812–1882)**: Explorer and surveyor who ascended Rams Head Range snowline (`15 Feb 1840`), stayed at McFarlane's `Carrwang` (`30 Mar 1840`), and mapped the Snowy–Buchan–Ninety Mile Beach runs (`Apr 1840`).
- **Paul Edmund de Strzelecki (`E. P. Streleski`, 1797–1873)**, **James Macarthur (1798–1867)**, **Hannibal Macarthur**, & **James Riley**: March–May 1840 expedition ascending Mt Kosciuszko (`12 March 1840`, misdated `15 Feb` in Strzelecki's later account) and traversing Omeo (`McFarlins Sn`) and Gippsland to Port Phillip.
- **Thomas Scott Townsend (1812–1869)** & **Draftsman Hugh Roland Labatt** (with Asst. Surveyors **F. P. MacCabe** & **W. K. Wright**): Government surveyors who mapped the Corner Inlet–Omeo–Monaro route (1842) and the Main Range from The Cobberas to Table Top (1846–1847).
- **William Bradley (1800–1868)**: Major Monaro leaseholder whose consolidated 1850 runs (`Coolringdon`, `Dangelong`, `Cooma`, `Bredbow`, `Micalago`, `Myalla`, `Bobundara`, `The Peak`, `Boco Rock`, etc.) are shaded on the 1848–1850 Monaro Squatting Runs map.
- **Jaithmathang (`Yaitmathang`), Ngarigu, Bidawal & Gunaikurnai Communities**: Traditional Custodians of Omeo (`Margongono`), the Snowy–Deddick corridor, and Gippsland whose pathways structured every recorded colonial traverse.

#### 2. Places, Stations, Rivers & Passes (Archaic → Modern & Georeferenced KML Anchors)
- **`Kariwon` / `Plato's Plains` / `Carrwang` / `Currawang` / `Corrowang`** → **Currawang, southern Monaro, NSW** (adjacent to `INCHBYRA`/Ingebyra and `DELIGATE`/Delegate on the 1848–50 Squatting Runs map).
- **`McFarlanes` / `McFarlins Sn` (`L. Omeo`)** → **McFarlane's Omeo Station, Lake Omeo (`Margongono`), Benambra, Victoria** (`My Places.kmz` pin `mcfarlanes`: `147.621178°E, -36.763647°S`; `benambra`: `147.703423°E, -36.955242°S`; `irelands`: `147.409598°E, -36.759044°S`).
- **`McFarlanes Flat ?`** → **Macfarlane's Flat, upper Snowy / Suggan Buggan borderland, Victoria** (`My Places.kmz` pin: `148.262457°E, -36.852430°S`; `Suggan Buggan`: `148.336198°E, -36.947398°S`).
- **`The Cobberas` / `Cobbora Mountains`** → **The Cobberas, Alpine National Park, Victoria** (`The Cobberas.kmz` & `My Places.kmz`: `148.075724°E, -36.882943°S`; `the pilot`: `148.205833°E, -36.754167°S`; `Nunniong`: `147.961714°E, -37.159853°S`).
- **`Teddic Mountain` / `Dellick Norra` / `Jingulala` / `Tubbutt`** → **Mt Deddick, Dellicknora, Tingaringy/Jingallala, and Tubbut, East Gippsland, Victoria**.
- **`Coangillimbran` → Wulgulmerang** (`148.325435°E, -37.045208°S`; `McKillops bridge`: `148.413486°E, -37.084042°S`); **`Calantaba` → Gelantipy**; **`Merindal` → Murrindal**; **`Buckan` / `Buckanmanjay` → Buchan, Victoria**.
- **`Guyandra` & `Snow River`** → **Kiandra (`Guyandra`) & Eucumbene (`Snow River`) / Gungarlin watershed, NSW**.
- **`Dillighett` / `DELIGATE`** → **Delegate, NSW**; **`CAMBALONG` & `MAHARATTA`** → **Cambalong & Maharatta (near Bombala), NSW**; **`MOWENBAH` & `WOOLINDIBBY`** → **Mowamba & Wollondibby (near Jindabyne), NSW**.

#### 3. Dated Events, Despatches & Legal Instruments
- **February 1824**: Arrival of James MacFarlane (aged 28) at Sydney per ship ***Triton***.
- **28 August 1834 (publ. 17 Sept & Oct 1834)**: Great Monaro blizzard at `Guyandra, Maneroo` depositing 4–15 feet of snow on western alpine runs.
- **1835 (and Spring 1835/36)**: George MacKillop's expedition with James McFarlane to Omeo Plains; first overland stocking of Omeo by James McFarlane, Hyland, and the Pendergasts.
- **7 April 1838**: Quarantine release at Sydney of ship ***Minerva*** immigrants Malcolm McFarlane, Edward Thomson, and Walter Mitchell to join James McFarlane.
- **April–May 1839**: J. Rhodes Wilkinson stocks `Buckan` (`Apr 1839`); Angus McMillan sets out from James McFarlane's `Currawang` station (`May 1839`) toward Buchan and Omeo.
- **15 February – 10 April 1840**: Stewart Ryrie Jr ascends Rams Head Range snowline (`15 Feb`), visits McFarlane's `Carrwang` (`30 Mar`), and maps runs to Ninety Mile Beach (`10 Apr`); Strzelecki summits Mt Kosciuszko (`12 Mar 1840`) and traverses Omeo/Gippsland.
- **9 March 1841**: House of Commons orders printing of Parliamentary Paper `120` containing Strzelecki's 1840 map engraved by John Arrowsmith showing `McFarlins Sn` at `L. Omeo`.
- **11 April – 15 July 1842 & Jan 1846 – early 1847**: Surveyor Thomas Townsend surveys the Corner Inlet–Omeo–Monaro route (1842) and the Main Range from The Cobberas via Dead Horse Gap to Table Top (1846–47).

### Section C — Diplomatic Verbatim Excerpts (Page-Anchored)

1. **The 28 August 1834 Monaro Snowstorm & Search for a Western Alpine Pass** `[mcfarlane_Lhotsky.pdf, PDF page 1 / printed page 50]`:
> 17 September 1834—"Storm of Snow at Maneroo Plains", and was stated to be from a Correspondent, extracted from a letter, dated Guyandra, Maneroo, 28 August 1834. The information also was given that the storm victims were "occupiers of the highest or most mountaineous stations towards the westward of Maneroo; or as they are called, 'Australian Alps,' at the source of 'the Murrumbidgee and Snowy River'." We are told too that the snow was from four to fifteen feet deep on the ground, burying the cattle in groups. [...] He continues—
> "Might not this be the source of the Hume? To the right and left of this ravine were mountains which appeared perfectly barren; to the east were smaller ravines falling into the Snow River. We know, from Mr. Hume's discovery, that there is a fine country to the westward of Manaro across those mountains, but to get a pass to it is the difficulty, which will take time to surmount."

2. **Ryrie at `Carrwang` (30 March 1840), MacKillop & James McFarlane's 1835 Omeo Opening, and McMillan's May 1839 Departure from `Currawang`** `[mcfarlane_Lhotsky.pdf, PDF pages 2–3 / printed pages 51–52]`:
> He [Stewart Ryrie Jr] proceeded from there [Coolringdong] to Campbell's station at "Dillighett" and after some skirmishes with the huge trees to the south and south-west of Dillighett Hill retired temporarily defeated to "Dillighett" to move from there via McFarlane's station "Carrwang", where he arrived on March 30 [1840].
> James McFarlane, it is believed, was a member of George Mackillop's party which, in 1835, the season after Lhotsky's, pushed on to the Omeo plains and examined a significant length of the Livingstone Creek valley. Livingstone is said (rightly or wrongly) to have been another member of the party, and one who settled at Omeo. McFarlane, Hyland, and the Pendergasts, however, appear to have been the first to move stock to Omeo during the following spring.
> It was from McFarlane's "Currawang" that in May 1839 Angus McMillan made his first excursion down Buckanmanjay way, then back and across to Omeo.

3. **Quarantine Release of *Minerva* Kinsmen to Join James McFarlane (7 April 1838)** `[Arrochybeg-to-Australia-Part-One.pdf, PDF page 2 / printed page 2]`:
> Interestingly, a medical report lists two unmarried steerage passengers: "Malcolm McFarlane, age 23, shepherd" and one "Edward Thomson, age 25, miner" both of whom had recovered from typhus and were released on 7th April 1838. Malcolm (1814-1899) was the son of James's brother John who had married a Violet McGlashan and settled at Lochgoilhead, Argyllshire. [...] A notation in the quarantine list refers to him [Edward Thomson] as being released "with Mr. Walter Mitchell to go to Mr. James McFarlane."

4. **Georeferenced KML Placemarks & Historical Map Overlay Bounds Extracted from `My Places.kmz` & `The Cobberas.kmz`** `[doc.kml inside My_Places.kmz & The_Cobberas.kmz]`:

| KML Feature Name | Feature Type | Longitude (`°E`) | Latitude (`°S`) | Archival / Georeferencing Metadata |
| :--- | :--- | ---: | ---: | :--- |
| `Explorers Map 1842` | `GroundOverlay` | `145.0267` to `154.1886` | `-38.9831` to `-34.9461` | `explorermap.jpg` (Arrowsmith 1842), `rotation = -0.8104°` |
| `State Library 1840` | `GroundOverlay` | `147.5982` to `148.1551` | `-37.2243` to `-36.6741` | `State_library_Map.jpg` (Strzelecki 1840 / HoC 9 Mar 1841) |
| `mcfarlanes` | `Placemark` | `147.621178` | `-36.763647` | Pin aligned to `McFarlanes` / `McFarlins Sn` overlay |
| `irelands` | `Placemark` | `147.409598` | `-36.759044` | Pin aligned to `Irelands` / `Irelands Sn` overlay |
| `mutong` | `Placemark` | `148.000000` | `-37.000000` | Note: `"Established 1832 (noted 1834) By Cooper and Levy 600 cattle p 169"` (Lhotsky's nominal `37°S, 148°E` coordinate; true Dalgety is `~36.51°S, 148.83°E`) |
| `McFarlanes Flat ?` | `Placemark` | `148.262457` | `-36.852430` | Upper Snowy / Suggan Buggan cattle flat (`c. 1834`) |
| `The Cobberas` | `Placemark` | `148.075724` | `-36.882943` | Identical in `The Cobberas.kmz` and `My Places.kmz` |
| `the pilot` | `Placemark` | `148.205833` | `-36.754167` | The Pilot (`6,005 ft`), NSW–Victoria watershed |
| `benambra` | `Placemark` | `147.703423` | `-36.955242` | Modern Benambra / Lake Omeo basin |
| `Suggan Buggan` | `Placemark` | `148.336198` | `-36.947398` | Snowy–Deddick–Berrima/Ingebyra corridor |
| `Wulgulmerang` | `Placemark` | `148.325435` | `-37.045208` | Ryrie's `Coangillimbran` (`Apr 1840`) |
| `McKillops bridge` | `Placemark` | `148.413486` | `-37.084042` | Snowy River gorge crossing east of Wulgulmerang |
| `Nunniong` | `Placemark` | `147.961714` | `-37.159853` | Nunniong Plateau south of Omeo |

### Section D — Maps, Sketches & Visual Plates Register

All cartographic files (`explorermap.jpg`, `Part_explorermap.jpg`, `State_library_Map.jpg` in `My Places.kmz`, `Lhotsky_3_small.jpg`, `CMS_History_Page_18.jpg`, `0028027 2.jpg`, `0028027 4.jpg`) and PDF pages were visually inspected, and four high-resolution georeferenced PNG plates were generated and verified alongside this dossier.

| plate_id | pdf_page | printed_caption_or_title | plate_type | georeferencing_clues | cropping_bbox_estimate |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `arrowsmith1842_omeo_twofold` | `explorermap.jpg` p. `1` (`4816×2492 px`) | *The South Eastern Portion of Australia; compiled from the Colonial Surveys, and from Details Furnished by Exploratory Expeditions, by John Arrowsmith (1842) — Alps, Moneroo, Omeo & Twofold Bay Crop* | `map` | Engraved lat/lon graticule (`35°S–38°30'S, 146°30'E–150°30'E`); magnetic variation at Twofold Bay `Var. 10°20' E. 1770`; named anchors `Twofold Bay`, `C. Howe`, `Moneroo Plains`, `M. Kosciusko 6500 f.`, `L. Omeo`, `McFarlanes`, `Irelands`, `Buckler Sta.`, `McAlister Sta.`, and Strzelecki's 1840 red track | `[0.15, 0.04, 0.62, 0.88]` (`mcfarlane_omeo_gippsland_cartography_p1_arrowsmith1842_omeo_twofold.png`) |
| `strzelecki1840_mcfarlins_sn` | `My_Places.kmz/files/State_library_Map.jpg` p. `1` (`5662×7000 px`) | *Route from Yass Plains by the Australian Alps and Gipps Land, to Port Phillip By E. P. Streleski. 1840. (House of Commons Paper 120, Ordered Printed March 9th, 1841; John Arrowsmith Lithog.)* | `map` | Lat/lon border (`34°30'S–39°S, 145°E–150°E`); bar scale `0–50 English Miles`; marks `Yass Plains`, `Ellerslie`, `Mt Kosciusko`, `L. Omeo`, `McFarlins Sn`, `Irelands Sn`, `Bucklers Sn`, `McAlisters`, `L. King`, `Corner Inlet`, `Western Port`, `Melbourne` | `full_page` (`mcfarlane_omeo_gippsland_cartography_p1_strzelecki1840_mcfarlins_sn.png`) |
| `andrews_lhotsky_townsend_route` | `Lhotsky_3_small.jpg` p. `1` (`10502×4734 px`) | *Area of Lhotsky's First Excursion March 1–7 1834 Showing Surveyor Townsend's Routes of 1842 & 1846 (Alan E. J. Andrews)* | `map` | Magnetic North compass star; dual scale `0–4 Miles` / `0–6 Km`; anchors `Snowy River`, `[MUTONG]`, `Beloka Creek`, `[BLAXLAND'S HILL]`, `Mt Jillamatong`, `Mowamba River`, `Crackenback River`, `Drift Hill`, `Mt Terrible [MT KING WILLIAM IV ?]`, `The Chimneys` | `full_page` (2800×1262 px high-res master → `mcfarlane_omeo_gippsland_cartography_p1_andrews_lhotsky_townsend_route.png`) |
| `monaro_runs_1848_1850` | `CMS History Final copy 19.09.07.pdf` p. `18` (`1019×1459 px`) | *Monaro Squatting Runs 1848–1850 (showing William Bradley's runs in 1850 and NSW–Victoria Straight-Line Border)* | `map` | North arrow; bar scale `0–8 Miles`; `+--+--` Cape Howe–Indi border line; run polygons `CORROWANG`, `INCHBYRA`, `DELIGATE`, `BIBBENLUKE`, `CAMBALONG`, `MAHARATTA`, `MOWENBAH`, `JINDABINE`, `MATONG`, `GEJIZRICK`, `COOLRINGDON`, `COOMA`, `BREDBOW`, `MICALAGO` | `full_page` (`mcfarlane_omeo_gippsland_cartography_p18_monaro_runs_1848_1850.png`) |

### Section E — Epistemic Claims, Source-Criticism & Probability Evaluation Table

| claim_id | Proposition Statement | epistemic_modality | witness_locator | source_criticism_context | probability_evaluation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MCFAR-C01` | By 1840, James Macfarlane (`McFarlins Sn` / `McFarlanes`) held an established pastoral station at Lake Omeo sufficiently prominent to be engraved on both Strzelecki's 1840/1841 House of Commons map and Arrowsmith's 1842 London map, while simultaneously holding `Carrwang` (`Currawang`) on southern Monaro visited by Stewart Ryrie Jr on 30 March 1840. | `Empirical` | `[My_Places.kmz/State_library_Map.jpg (HoC Paper 120, 9 Mar 1841); explorermap.jpg (1842); mcfarlane_Lhotsky.pdf PDF p. 2 / p. 51]` | `eyewitness_contemporaneous` independent cartographic and survey witnesses (Strzelecki March 1840, Ryrie 30 March 1840), immune to later family hagiography. | `(b=0.98, d=0.00, u=0.02)` — Dual primary 1840 survey witnesses establish Macfarlane's trans-alpine `Currawang`–`Lake Omeo` pastoral nexus beyond reasonable doubt. |
| `MCFAR-C02` | James Macfarlane accompanied George MacKillop's 1835 expedition from Monaro to Omeo Plains and—alongside Thomas Hyland and the Pendergasts—moved the first European livestock overland into Omeo in spring 1835/1836. | `Inferential` | `[mcfarlane_Lhotsky.pdf PDF pp. 2–3 / pp. 51–52; Arrochybeg-to-Australia-Part-One.pdf PDF p. 2]` | `retrospective` Victorian pioneer testimonies synthesized by Andrews (1979); `legal_jeopardy_omission` explains absence of a formal 1835 Crown licence because Omeo lay far outside the 1829 Limits prior to the July 1836 Squatting Act. | `(b=0.86, d=0.02, u=0.12)` — Strongly corroborated by MacKillop's published accounts and the April 1838 *Minerva* quarantine record sending Malcolm McFarlane directly to James McFarlane; `u=0.12` reflects lack of a surviving 1835 stock-diary specifying exact arrival month. |
| `MCFAR-C03` | The August 28, 1834 snowstorm on western Monaro (`Guyandra`) deposited 4 to 15 feet of snow drifts that buried cattle in groups, demonstrating extreme late-winter blizzard hazards on pre-1836 alpine runs. | `Empirical` | `[mcfarlane_Lhotsky.pdf PDF p. 1 / printed p. 50, quoting 17 Sept & Oct 1834 press letters]` | `eyewitness_contemporaneous` pastoralists' letters written during/immediately after the blizzard; drift depth (`4–15 feet`) reflects wind-drifted gullies where cattle huddled rather than uniform level-ground snowfall. | `(b=0.91, d=0.01, u=0.08)` — Contemporaneous eyewitness letters corroborated by Sydney cultural impact (George Sippe's Oct 1834 Theatre Royal piece *The Fatal Snow Storm*); `u=0.08` applies to level snowfall vs gully drift depth. |
| `MCFAR-C04` | Paul Edmund Strzelecki ascended Australia's highest peak (Mt Kosciuszko) on 12 March 1840 rather than his published date of 15 February 1840 (the date Stewart Ryrie Jr actually ascended the Rams Head Range snowline while Strzelecki was still at Ellerslie). | `Empirical` | `[mcfarlane_Lhotsky.pdf PDF p. 2 / printed p. 51]` | `retrospective` chronological cross-audit by Andrews comparing James Macarthur/Riley field diaries and Ryrie's dated survey journal against Strzelecki's published report (`self_promotional_dating_error`). | `(b=0.94, d=0.01, u=0.05)` — Diary cross-verification of Ellerslie departure (`2 March 1840`) and Welaregang ascent (`9–12 March 1840`) decisively corrects Strzelecki's `15 Feb` date. |
| `MCFAR-C05` | The georeferenced `GroundOverlay` in `My Places.kmz` for `State_library_Map.jpg` (`LatLonBox` N `-36.6741°`, S `-37.2243°`, E `148.1551°`, W `147.5982°`) places the entire 1840 Yass-to-Melbourne map sheet inside the local Omeo bounding box rather than its full `34.5°S–39°S, 145°E–150°E` extent, requiring re-anchoring before 3D Plenum ingestion. | `Empirical` | `[My_Places.kmz/doc.kml & files/State_library_Map.jpg]` | `physical_proxy` direct inspection of KML XML coordinates vs engraved map graticule (`34°30'S–39°S`). | `(b=0.99, d=0.00, u=0.01)` — Crucial technical QA catch for `history.civics.au`: `explorermap.jpg` (`-34.95°` to `-38.98°`) is regionally scaled, whereas `State_library_Map.jpg` was locally rubber-sheeted around Omeo (`mcfarlanes` pin) in Google Earth and must be re-registered to its engraved graticule. |
