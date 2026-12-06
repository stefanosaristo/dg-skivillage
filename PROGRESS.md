# VSD Selection & Harmonic Study: Progress Tracker

Scope: chairlift 2 variable speed drive (ATV66) for the ski resort, harmonic study, filter decision.
Source brief: `BE-village-master-m2-smartgrid-26-27.pdf` (p1-2).

Legend: `[ ]` todo, `[~]` in progress, `[x]` done

---

## 1. Documents available

| File | Content | Status |
|---|---|---|
| `BE-village-master-m2-smartgrid-26-27.pdf` | Project brief (5 p) | [x] read |
| `Connection-variable-speed-controler_prez2026.pdf` | Method: grid model, limits, filter escalation (7 slides, several are figures) | [x] read (text only, figures not yet checked) |
| `Harmonics_ATV66.pdf` | ATV66 H5/H7/H11/H13 tables, with/without line inductor, Icc = 22 kA (scan, 4 p) | [x] read |
| `4-LS-triphases-en.pdf` | Leroy-Somer LS motor catalogue (41 p) | [x] partly read (75 kW 4-pole row only) |
| `Inverter_ALTIVAR_ATV66_USER_MANUAL.pdf` | ATV66 user manual (52 p): motor-drive combination tables (printed pp.3-12), torque curves (p.13), characteristics, dimensions, cable sections, fuses | [x] combination tables and torque read |
| Transformer + line documents (Chamilo) | MV/LV transformer rating and uk, cable/line impedance per km | [ ] **missing** |
| `Minera_letEN00.pdf` | France Transfo 20 kV/400 V distribution transformers, 100-3150 kVA (2 p): uk, losses, voltage drop, efficiency, dimensions | [x] read (uk table checked visually) |
| `Alloy-conductor_almelec-graisse.pdf` | Almelec (AAAC) bare overhead conductors 22-851 mm2 (1 p): section, diameter, tensile load, DC resistance at 20 C, current at 30 C, weight. No reactance | [x] read |
| `2211_catMT.pdf` | Silec MV underground cables 12/20 kV Al, 50-240 mm2 (9 p): resistance, inductance, capacitance, ampacity, short-circuit screen current. Underground only, no overhead line data | [x] read (table checked visually) |
| `EMC_Standards__Harmonics_Ih.pdf` | IEC 61000-3-4 extract: current limits (THD, I5, I7, I11, I13) by Rcc = Scc/Sapp | [x] read |
| `EMC_Standards_Harmonics_Uh.pdf` | EN 50160 extract: voltage limits at the coupling point | [x] read |
| ATV66 references pages 90-91 | Drive references and ratings | [ ] **missing** |

---

## 2. Decisions to make

| # | Decision | Options | Status / answer |
|---|---|---|---|
| D1 | Motor of chairlift 2 (resort is fully redesigned, so size for the need, not the existing 75 kW) | (a) **LS 315 SN 110 kW + ATV66 C15N4 [recommended]**: rated torque 711 N.m vs 646 N.m needed at 100 kW / 1478 rpm (91% loaded); (b) LS 280 MD 90 kW + C13N4: rated torque 581 N.m, **fails** (111% of rating) at 100 kW continuous; (c) LS 315 MP 132 kW + C19N4: works but oversized (76% load, lower efficiency/pf at part load, bigger harmonic current, higher cost); (d) keep 75 kW: 133%, rejected | [x] decided (a): LS 315 SN 110 kW + ATV66 C15N4, see section 7 |
| D2 | Chairlift 1 (slip-ring, 75 kW) duty point | Brief says max mechanical point is 65 kW. Confirm it stays unchanged | [ ] open |
| D3 | Duty cycle of lift 2 | Continuous 100 kW vs. a realistic profile (affects average harmonics and energy) | [ ] open |
| D4 | Coupling point (PCC) for the ski resort | LV at resort transformer vs. MV, dedicated transformer for the drive | [x] PCC = resort LV bus (shared by resort subscribers, EV chargers, drive), per user 2026-10-19. A dedicated drive transformer (slide 4) would move the PCC to the MV side (Rcc about 420), kept as a mitigation option |
| D5 | Ski resort supply configuration | To be compared on 20-year capitalised cost at 8% | [ ] open |
| D6 | Harmonic limits to apply | IEC 61000-3-4 (Rcc = Ssc/Sapp) for current, EN 50160 for voltage (THDv 8%) | [ ] to confirm with course material |
| D7 | Filtering strategy | Follow the course order: (1) series inductance, (2) larger transformer Ssc, (3) parallel single-tuned filters, last resort: move PCC / dedicated transformer | [~] user leaning to a **dedicated drive transformer** (2026-10-19): PCC moves to the 20 kV resort node (Rcc about 500). To confirm with size, cost and residual h5/THD check |

---

## 3. Known data

**Network (brief)**
- Source 63/20 kV, Ssc = 300 MVA
- 20 kV overhead line, 8 km to village, 150 mm2; ski resort a further 4 km
- Resort: 15 x 3 kVA, 2 x 12 kVA, dual 22 kW EV charger
- Resort link must be replaced (post-incident)

**Lift 2 (brief)**
- Original mechanical max 65 kW, now **100 kW** after renovation
- Motors originally 75 kW / 1500 rpm
- Drive to be chosen from ATV66 catalogue

**Motor (LS catalogue, 75 kW 4-pole, LS 280 SC)**: 1478 rpm, about 138 A at 400 V, cos phi about 0.84, efficiency about 93.5%. *Verify column headers before using.*

**ATV66 at 400 V, constant torque, no inductor (Icc = 22 kA, L_net = 33.4 uH)**

| Ref | kW | Line current (A) | H5 | H7 | H11 | H13 |
|---|---|---|---|---|---|---|
| C10N4 | 75 | 171 | 75% | 55% | 19% | 9% |
| C13N4 | 90 | 198 | 73% | 52% | 15% | 8% |
| C15N4 | 110 | 237 | 70% | 48% | 12% | 7% |

With 0.15 mH inductor, C15N4: H5 39%, H7 15%, H11 7.5%, H13 3.5% (re-read at high resolution 2026-10-19; earlier I had read H5 as 40).
*Values read from a scan, so recheck against the PDF before the report.*

---

## 4. Steps

- [ ] **S1** Settle D1-D3 (motor, duty point, duty cycle)
- [ ] **S2** Size the drive: motor current, drive input power at 100 kW mechanical, pick ATV66 reference
- [ ] **S3** Build the upstream impedance at the PCC: 300 MVA source + 12 km of 150 mm2 line + transformer uk + LV cable (needs transformer and line docs)
- [ ] **S4** Port manufacturer data to our grid: Xnet + Xfilter = Xeq + Xremainder, find the required choke
- [ ] **S5** Compute Ih, THDi, Vh = Ih.|Zeq|, THDv at the PCC and at the drive terminals; add background distortion (EV chargers are also rectifiers)
- [ ] **S6** Compare with limits (Rcc = Ssc/Sapp, IEC 61000-3-4; EN 50160)
- [~] **S7** Decide on filtering (D7); if needed size single-tuned filters (h = 5, 7) and kVAR for power factor above 0.95. First sizing in `calc/filter_design.py` (PCC = resort LV bus, 400 kVA, Rcc 60): 5th+7th filters alone (about 80 kvar, Q 60) leave h5 at 16% (limit 10.7) and h11/h13 over; 5th/7th/11th(/13th) bank of about 110-120 kvar, Q 60, gets close (h5 still 14.6%). Needs Q about 100 on the 5th to pass. Large kvar vs reactive need (to be checked) and the dedicated-transformer alternative to compare
- [ ] **S8** Check voltage drop and voltage amplitude at the resort under load
- [ ] **S9** Feed result into the 20-year capitalised cost comparison (8% discount rate)
- [ ] **S10** Write the results table and assumptions for the report

Planned implementation: one Python script in the project `.venv` (numpy/pandas/matplotlib), rerunnable when the transformer or connection choice changes.

---

## 5. Open questions / assumptions log

| # | Item | Assumption used | Confirmed? |
|---|---|---|---|
| A1 | Lift 2 load type | Constant torque | no |
| A2 | Supply voltage at drive | 400 V / 50 Hz | no |
| A3 | Transformer uk | now from `Minera_letEN00.pdf`: 4% up to 630 kVA, 6% for 800-2500 kVA, 7% at 3150 kVA. The transformer **size** for the resort is still to be chosen (load study) | uk yes; size decided by user: **400 kVA, uk 4%** (2026-10-19), still to be checked against the total resort load |
| A4 | Lines | 8 km overhead: Almelec 148 mm2 from `Alloy-conductor_almelec-graisse.pdf` (148-AL4 ASTER 148): R = 0.224 ohm/km (DC, 20 C), 315 A at 30 C; reactance not in the doc, estimated X = 0.33 ohm/km (spacing 1.2 m assumed). 4 km resort link modelled as 150 mm2 Al underground cable from `2211_catMT.pdf` p.2 (C 33-226): R 0.265 ohm/km (AC, 90 C), L 0.350 mH/km (X = 0.110 ohm/km), C 0.30 uF/km. The cable type for the resort link is an assumption | partly |
| A5 | EN 50160 voltage limits (THDv 8%, U5 6%, U7 5%, U11 3.5%, U13 3%) | now taken from `EMC_Standards_Harmonics_Uh.pdf` | yes |
| A6 | IEC 61000-3-4 current limits by Rcc | now taken from `EMC_Standards__Harmonics_Ih.pdf`; Sapp = 150 kVA (drive rating, ATV66 manual) | yes (Sapp choice to confirm) |
| A7 | Only the drive is considered; other resort loads (EV chargers, lift 1) not yet added | | no |
| A8 | Manufacturer harmonic % were measured on a stronger grid (22 kA) than ours (8-18 kA), so real currents are probably somewhat lower: our estimate is conservative | | no |
| A9 | Where the 100 kW is measured (motor shaft or after the gearbox) | motor shaft | no |

### First-pass results (`calc/harmonics_first_pass.py`, placeholder line/transformer data)

Drive current distortion (manufacturer tables): THDi 86% without choke, 42.6% with 0.15 mH choke.

| PCC | Ssc (MVA) | Rcc | Current limits (IEC 61000-3-4) | Voltage limits (EN 50160) |
|---|---|---|---|---|
| A. MV, village node (8 km overhead) | 91.8 | 612 | choke: **OK** (Rcc just above 600; no choke: FAIL h5, h7, THD) | OK, THDv < 1% |
| B. MV, resort node (+4 km cable) | 76.1 | 508 | choke: FAIL h5 (39% vs 30%) and THD (42.6% vs 35%) | OK, THDv < 1% |
| C. LV, 250 kVA transformer | 5.8 | 39 | FAIL all | no choke FAIL (10.8%), choke OK (5.2%) |
| **C. LV, 400 kVA transformer (chosen)** | **9.0** | **60** | **FAIL all (h5, h7, h11, h13)** | no choke OK (7.1%), choke OK (3.4%) |
| C. LV, 630 kVA transformer | 13.4 | 89 | FAIL h5, h7, THD | OK (2.3% with choke) |
| C. LV, 1600 kVA transformer | 20.4 | 136 | FAIL h5, h7, THD | OK |

Line data now from the Almelec and Silec catalogues (A4); drive harmonics re-read at high resolution (C15N4 with choke: H5 = 39%).

Reading: the **voltage limits (EN 50160) are easy to meet**, with a choke. The **current limits (IEC 61000-3-4) are the hard test**: they need Rcc above about 600, i.e. coupling at MV at the village node (Rcc 612, borderline). At the chosen PCC (resort LV bus, 400 kVA, Rcc 60) the choke alone fails on all four orders, so a filter or a dedicated transformer is needed.

---

## 6b. Dedicated drive transformer scheme (`calc/dedicated_transformer.py`)

PCC = 20 kV resort node: Z = 5.254 ohm, **Scc = 76.1 MVA, Rcc = 508** (IEC row above 250: THD 35, I5 30, I7 18, I11 13, I13 8).
The dedicated transformer is downstream of the PCC: not in Scc/Rcc, but it adds series impedance for the drive (250 kVA, uk 4%: R 8.3 + X 24.2 mohm; 160 kVA: R 14.7 + X 37.2 mohm; R from the Minera load losses).

Without filter, using the manufacturer table values (conservative, real values should be lower): h5 39% (limit 30) and THD 42.6% (limit 35) are over; h7, h11, h13 pass. Voltage on the drive bus: THDv 4.9% (250 kVA) or 7.4% (160 kVA), below 8%.

Small filter on the drive-side 400 V bus (one branch tuned 4.8, quality factor 40 assumed). Smallest passing size: 10 kvar (250 kVA) / 5 kvar (160 kVA). Chosen example with margin, **250 kVA transformer + 20 kvar branch**: h5 20.5% (limit 30), h7 13.1, h11 6.9, h13 3.2, THD 25.5% (limit 35): all OK.

| Filter component (20 kvar, tuned 4.8, Q 40) | Value |
|---|---|
| Capacitor | 398 uF per phase (star), rated at least 418 V (use 440 V) |
| Reactor | 1.105 mH per phase |
| Resistance | 41.7 mohm |
| Fundamental reactive power | 20.9 kvar (drive needs roughly 50 kvar, so no over-compensation) |
| Currents | 30 A fundamental, 34 A at 5th, about 45 A rms |
| Parallel resonance with grid | h = 4.63 (below the 5th, as intended; check sensitivity) |
| Drive-bus THDv with filter | 3.3% (4.9% without) |

Open points: transformer size 160 vs 250 kVA (user to confirm, 250 recommended), quality factor and tuning to be confirmed with a supplier, estimate of drive-side reactive power.

---

## 7. D1 evidence: where each number comes from

| Item | File | Location |
|---|---|---|
| Lift mechanical power 100 kW (was 65 kW max) | `BE-village-master-m2-smartgrid-26-27.pdf` | p2, section 2 "Other information", 1st bullet |
| Motor candidates, 4-pole 1500 rpm, 400 V (kW, rpm, torque, current, cos phi, efficiency, Id/In) | `4-LS-triphases-en.pdf` | PDF page 5 (printed catalogue page 4), "Selection" table, rows LS 280 SC 75, LS 280 MD 90, LS 315 SN 110, LS 315 MP 132 (text lines 353, 355, plus the two rows after) |
| Drive candidates and harmonic rates | `Harmonics_ATV66.pdf` | PDF page 1 (printed p.86) 400 V constant-torque table without inductor; PDF page 3 (printed p.88) with inductor. Columns C10N4 / C13N4 / C15N4 / C19N4 |
| Selection method (what to check, filter escalation) | `Connection-variable-speed-controler_prez2026.pdf` | slides 2-5 |

Motor rows (400 V, 4/4 load):

| Motor | kW | rpm | Torque N.m | In (A) | cos phi | Eff % | Id/In |
|---|---|---|---|---|---|---|---|
| LS 280 SC | 75 | 1478 | 485 | 138 | 0.84 | 93.5 | 7.2 |
| LS 280 MD | 90 | 1478 | 581 | 165 | 0.84 | 93.5 | 7.6 |
| **LS 315 SN** | **110** | **1477** | **711** | **201** | **0.84** | **94.1** | **7.6** |
| LS 315 MP | 132 | 1484 | 849 | 238 | 0.85 | 94.2 | 7.6 |

Required shaft torque at 100 kW, 1478 rpm = 100000 / (2 pi 1478 / 60) = **646 N.m**.

Drive pairing, from `Inverter_ALTIVAR_ATV66_USER_MANUAL.pdf`: PDF page 9 (printed p.5), "Constant torque applications (switching frequency 2 kHz)", 400 V 50 Hz table:

| Drive | kVA | Motor kW | Line current (A, no choke) | Nominal current Inv (A) | Max transient current 60 s (A) | Dissipated at nominal (W) |
|---|---|---|---|---|---|---|
| C13N4 | 130 | 90 | 198 | 187 | 258 | 2525 |
| **C15N4** | **150** | **110** | **237** | **226** | **307.5** | **3000** |
| C19N4 | 190 | 132 | 275 | 270 | 367.5 | 3500 |

- Motor rated current (LS 315 SN, 110 kW) is 201 A, below the C15N4 nominal 226 A. Good.
- Peak capability: 307.5 A for 60 s (1.36 x Inv); torque curve p.13 (PDF 17): about 1.7 Tn transient for 60 s, start up to 2 In for 0.2 s.
- Manual p.3 (PDF 7): adding a line choke or a suitable transformer brings the line current close to the drive nominal current (example given for D23N4: 45 A without choke, 28 A with choke).
- Rows for the C sizes (size 6) only appear in the 2 kHz constant-torque table; the 4 kHz table (PDF p.8) stops at 30-40 kW.
- Drive efficiency estimate: 3000 W / 110 kW = about 2.7% losses at nominal.

Selection criteria still to confirm:
- Is 100 kW the continuous (S1) point or a peak? (brief says "operating mechanical power", I treat it as the design point)
- Margin policy (91% load for the 110 kW is reasonable; ask what the course expects)
- Starting/overload torque: motor Mmax/Mn = 3.2 for the 110 kW; drive overload capability is not in the documents given (ATV66 references pp. 90-91 missing)
- Catalogue is IE1 only; the 110 kW has the best efficiency of the options near the load
- Cost of motor and drive (no price data yet)
- Harmonic penalty of a larger drive (more kVA on the network)

---

## 6. Change log

- 2026-10-18: D1 decided; ATV66 manual added; first-pass harmonic script written with placeholder grid data (S3-S6 started, not final).
- 2026-10-18: file created after reading the brief, VSD presentation, ATV66 harmonic tables and LS motor catalogue.
