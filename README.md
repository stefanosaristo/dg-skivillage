# dg-skivillage

Distributed Generation (DG) course project, M2 Smart Grids, Grenoble INP (Ense3), 2026/27. The task is to study the electric distribution network of a mountain village (village + ski resort + eco-district), size lines, cables and transformers, check harmonics and standards, and assess local PV/hydro generation with HOMER.

**This file is a map for AI assistants and humans.** Read it first, then open only the file you need. PDFs are large; use the page pointers below instead of reading them whole.

## Where to look (by question)

| If you need... | Open |
|---|---|
| What the brief asks (requirements R0-R19, constraints C1-C5) and who does what | `PLAN.md` |
| Status, decisions D1-D7, known data, where each number comes from | `PROGRESS.md` |
| The written report text for the chairlift drive + harmonics section (1B) | `REPORT_1B.md` |
| **The current written report: final design, results, figures, conclusions** | `latest.pdf` (44 p., Group C, chapter map below) |
| The group defence slides summarising it | `DG_Village_Group_C presentation.pptx.pdf` |
| An OLD report on the same brief by other students, reference only, **not ours** | `Village_project_report_Group_2.pdf` |
| Numbers behind harmonic, filter or transformer calculations | `calc/*.py` (docstrings explain each) |
| Hourly load / temperature data | `Simulation_Homer/*.txt` |
| Quick facts for the Yes/No exam, or to practise it | `MCQ_prep/cheatsheet.md`, `MCQ_prep/village_mcq.html` |
| The original assignment text | `BE-village-master-m2-smartgrid-26-27.pdf` (5 p) |

## Repository layout

```
.
├── README.md                          this map
├── PLAN.md / PLAN.pdf                 task plan (PDF is an export of the .md, may be older: prefer the .md)
├── PROGRESS.md                        progress tracker for the chairlift drive + harmonic study
├── REPORT_1B.md                       report draft, section 1B (a-f)
├── fady.md                            scratch note, irrelevant, ignore
├── BE-village-master-m2-smartgrid-26-27.pdf   the brief
├── SLD Mountain.jpeg                  early single-line diagram + line impedance hand calc
├── latest.pdf                         CURRENT report, Group C (44 p.): source of truth for final results
├── DG_Village_Group_C presentation.pptx.pdf   defence slides (33)
├── Village_project_report_Group_2.pdf         OLD report (47 p.) by other students, reference only
├── calc/                              Python calculation scripts (standard library only)
├── MCQ_prep/                          exam preparation
├── Simulation_Homer/                  HOMER inputs, HOMER and course docs
└── (datasheets and standards, see "Reference documents")
```

## Markdown files (start here, they are small)

- **`PLAN.md`** (11 KB). Part I quotes the brief word for word as numbered requirements (R0-R19) and constraints (C1-C5). Part II splits the work: S1 shared load study; Part 1 network (1A configurations and sizing, 1B chairlift drive and harmonics, 1C connection costs and resort supply choice, 1D final network design); Part 2 generation (2A common inputs, 2B eco-district stand-alone, 2C village + resort grid-connected); S2 report and defence; handovers between parts.
- **`PROGRESS.md`** (15 KB). Tracker for the chairlift 2 variable speed drive (VSD) and harmonic study. Sections: 1 documents available, 2 decisions (D1-D7), 3 known data, 4 steps, 5 open questions, first-pass results, 6b dedicated drive transformer scheme, 7 evidence for D1 (where every number comes from), 6 change log (at the end of the file).
- **`REPORT_1B.md`** (13 KB). Report draft. 1B.a motor + drive (READY), 1B.b grid impedance at the connection point, 1B.c harmonic method, 1B.d mitigation (choke + passive filter), 1B.e EV chargers in the harmonic check, 1B.f chairlift 1 slip-ring motor (DRAFT).
- **`MCQ_prep/cheatsheet.md`** (7 KB). Exam facts in 8 sections: loads, motors and drives, harmonics, architecture and substations, transformers, short-circuit, switchgear and protection, economics and generation. Ends with how to answer when wrong answers are penalised.

## Calculations (`calc/`, run with `python calc/<file>.py`, no dependencies)

| Script | What it does |
|---|---|
| `harmonics_first_pass.py` | Base module, imported by the others. Network constants (Ssc 300 MVA, 8 km + 4 km lines), IEC 61000-3-4 current limits by Rcc = Ssc/Sapp, EN 50160 voltage limits, Ssc at each candidate coupling point. Values marked ASSUMED are placeholders. |
| `filter_design.py` | Sizes single-tuned parallel filters at the resort 400 V bus for the drive's 5/7/11/13 harmonic currents (after the 0.15 mH choke). |
| `dedicated_transformer.py` | Scheme where the drive sits on its own transformer, so the coupling point moves to the 20 kV resort node. Checks limits there plus a small filter on the drive bus. |
| `transformer_sizing.py` | Resort transformer sizing with simultaneity factors: T_MOT for the two chairlift motors, T_OTH for houses, restaurant/HQ and EV charger. Rounds up to the standard sizes in `Minera_letEN00.pdf`. |

## Data (`Simulation_Homer/`)

- `P_village_2010_1h.txt`, `P_ski_station_2010_1h.txt`, `P_ecodistrict_2010_1h.txt`: yearly load curves, **8760 hourly values, one number per line, no header**, in W (village peak is about 1.61 MW).
- `Temperature_2010_1h.txt`: hourly temperature, same format (deg C).
- `HOMER_mode_demploi.pdf` (24 p., French): worked hybrid PV + generator example, the model for the HOMER tasks. `HOMERGettingStartedGuide.pdf` (28 p.): HOMER Legacy 2.68 guide. `Finding-Data-Run-HOMER.pdf` (4 p.): where to find input data. `Virtual-classrooms-user-documentation.pdf` (13 p., ENSE3 IT): how to use the school's virtual classrooms, not about the project itself. `Head-losses-link.html`: links to online pipe friction-loss calculators (hydro head).
- The HOMER installer (`HOMER268Beta.exe`) is not in the repo.

## Exam prep (`MCQ_prep/`)

- `cheatsheet.md`: described above.
- `village_mcq.html`: self-contained Yes/No quiz trainer. Open it in a browser. The question bank is a JS array near the top of the script (each item: statement, correct answer, explanation).

## Reference documents (root PDFs)

| File | Pages | Content and useful pointers |
|---|---|---|
| `BE-village-master-m2-smartgrid-26-27.pdf` | 5 | The brief. Doc 1 (network study) pp.1-2, "Other information" on p.2 (chairlift 2 now 100 kW); Doc 2 (local generation, HOMER) pp.3-5 |
| `Connection-variable-speed-controler_prez2026.pdf` | 7 | Course slides on connecting a VSD: harmonic limits, filter escalation order, filter formulas (slide 6) |
| `Harmonics_ATV66.pdf` | 4 (scan) | ATV66 harmonic current tables H5/H7/H11/H13, with and without line choke, Icc = 22 kA |
| `Inverter_ALTIVAR_ATV66_USER_MANUAL.pdf` | 52 | Altivar 66 manual. Motor-drive pairing tables at the start (400 V, constant torque, p.5), torque curves, dimensions, cables, fuses |
| `4-LS-triphases-en.pdf` | 41 | Leroy-Somer 3-phase motor catalogue. Selection table on p.5 |
| `Minera_letEN00.pdf` | 2 | France Transfo 20 kV/400 V transformers, 100-3150 kVA: uk, losses, voltage drop, dimensions |
| `Alloy-conductor_almelec-graisse.pdf` | 1 | Almelec (AAAC) bare overhead conductors: section, resistance at 20 C, current rating. No reactance |
| `2211_catMT.pdf` | 9 | Silec 12/20 kV aluminium underground MV cables: R, L, C, ampacity, short-circuit current |
| `EMC_Standards__Harmonics_Ih.pdf` | 1 | IEC 61000-3-4 extract: current limits by Rcc |
| `EMC_Standards_Harmonics_Uh.pdf` | 1 | EN 50160 extract: voltage harmonic limits (THD 8 %) |
| `mv_design_guide.pdf` | 80 | Merlin Gerin MV design guide (architecture, protection, switchgear). Large: search, do not read whole |

## Current report map (`latest.pdf`, 44 pages)

Page numbers are **PDF pages**; the printed page numbers are 6 lower because of the front matter. It is the most up to date document: where it disagrees with `PLAN.md`, `PROGRESS.md` or `REPORT_1B.md` (working drafts), trust `latest.pdf`.

| Chapter | PDF pages | Content |
|---|---|---|
| Introduction | 7-8 | Study area (0.1), methodology and tools (0.2) |
| 1. The Village | 8-14 | Input data (1.1), configurations and single-line diagrams (1.2), load characteristics (1.3), transformers, lines, cables and map placement (1.4), voltage and harmonic compliance (1.5), connection costs (1.6) |
| 2. The Ski Resort | 14-23 | Context (2.1), configurations (2.2), chairlift drive systems (2.3), subscribers and loads (2.4), transformers, lines and motors (2.5), voltage and harmonic compliance (2.6), grid connection and 20-year capitalised cost (2.7), distributed generation in village + resort (2.8) |
| 3. The Eco-District | 23-33 | Site (3.1), load (3.2), solar and biomass (3.3), hydropower (3.4), HOMER modelling and results (3.5), grid-extension break-even distance (3.6), network design (3.7), compliance (3.8) |
| 4. Protection | 33-34 | Protection scheme and final single-line diagram |
| 5. Conclusions | 34-36 | Recommendation; references on p.36 |
| Appendices | 37-44 | A (p.37), B (p.39, includes the chairlift drives table), C (p.41, includes break-even distance table), D (p.44) |

The drive and harmonics work drafted in `REPORT_1B.md` corresponds to sections 2.3 and 2.6.

## Group presentation map (`DG_Village_Group_C presentation.pptx.pdf`, 33 slides)

1-4 intro and method; 5-11 village (load, drivers, network, substation placement, transformers and cables, compliance and cost, protection); 12-19 ski resort (load, configurations, chairlift drives, harmonics, voltage and cables, protection, cost); 20 HOMER for village (hydro first, then PV); 21-29 eco-district (site, load, solar and biogas, hydro, stand-alone system, break-even distance to the grid, network, compliance, protection); 30-33 whole-network selectivity and closing.

## Key facts (verify in the source before relying on them)

The network, chairlift 2 choice, 96.6 MVA and eight-substation facts below were checked against `latest.pdf`.

- Source: 63/20 kV substation, Ssc = 300 MVA. Village node is 8 km away on a 20 kV overhead line, 150 mm2 Almelec ("Aster 148"), R = 0.224 ohm/km, X = 0.30 ohm/km. The resort is a further 4 km (the link must be replaced after an incident). Short-circuit power at the village 20 kV bus is about 96.6 MVA (see `SLD Mountain.jpeg`).
- Economics: 20-year project life, 8 % discount rate.
- Chairlift 2 (renovated): 100 kW mechanical. Chosen: Leroy-Somer LS 315 SN 110 kW motor + ATV66 C15N4 drive, rated torque 711 N.m vs 646 N.m needed (91 % loaded). Chairlift 1 is a 75 kW slip-ring motor.
- Harmonics: the drive's 5/7/11/13 currents are checked against IEC 61000-3-4 (current) and EN 50160 (voltage). Mitigation order from the course: series choke, larger transformer, parallel filters, then a dedicated transformer.
- Village load: subscribed 4602 kVA, peak about 1.61 MW, simultaneity about 0.35, strong negative correlation with temperature.
- `SLD Mountain.jpeg` is an **early** diagram (three 800 kVA village transformers, 160 + 250 kVA at the resort). The final design in the presentation uses eight 20/0.4 kV village substations.

## Notes for AI assistants

- Prefer the `.md` files and `calc/` docstrings over PDFs. For a PDF, read only the pages named above.
- For final results (sizing, costs, HOMER outcomes, protection), go to the relevant chapter of `latest.pdf` using the map above. Do not use `Village_project_report_Group_2.pdf` as a source for our design: it is an old report by other students on the same brief, and its numbers can differ.
- `PROGRESS.md` section 7 records the source (file + page) of each design number. Use it to answer "where does X come from".
- Some documents from the course site (transformer and line impedance sheets, ATV66 reference pages 90-91) are not in the repo; `PROGRESS.md` marks them missing.
- The repo contains no code beyond the four scripts in `calc/`. The Python virtual environment (`.venv`) is deliberately not committed.
