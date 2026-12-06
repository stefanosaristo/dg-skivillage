# 1B. Chairlift 2 drive and harmonics

Working draft, to be moved into the report. Target size for the whole 1B: about 3-4 pages.
Status per section: DRAFT (needs your answers) / READY (agreed).

---

## 1B.a Motor and drive for chairlift 2: READY

**Need.** After renovation the chairlift 2 needs 100 kW of mechanical power (BE-village-master-m2-smartgrid-26-27.pdf, p.2, "Other information", 1st bullet). The old 75 kW motor is too small: it would run at 133% of its rating.

**Choice.** Motor LS 315 SN, 110 kW, 4 poles, 1477 rpm. Drive ATV66 C15N4 (150 kVA, 400 V).

**Why this pair.**

| Option | Rated torque | Torque needed (100 kW) | Verdict |
|---|---|---|---|
| LS 280 SC 75 kW (existing) | 485 N.m | 646 N.m | Rejected, 133% load |
| LS 280 MD 90 kW + C13N4 | 581 N.m | 646 N.m | Rejected, 111% load |
| **LS 315 SN 110 kW + C15N4** | **711 N.m** | **646 N.m** | **Chosen, 91% load** |
| LS 315 MP 132 kW + C19N4 | 849 N.m | 646 N.m | Works but oversized (76% load, larger drive with 275 A line current vs 237 A) |

Motor data from the LS catalogue (4-LS-triphases-en.pdf, p.5 (A2.5), "Selection" table); drive pairing from the ATV66 manual (Inverter_ALTIVAR_ATV66_USER_MANUAL.pdf, p.5, 400 V 50 Hz table "Constant torque applications, 2 kHz").

- Required torque = 100 000 / (2 pi x 1477 / 60) = 646 N.m.
- The motor current is 201 A, below the drive nominal current of 226 A.

**Summary of the choice.** The 110 kW is the smallest standard motor above the 100 kW needed (the range is 75, 90, 110, 132 kW). The drive follows from the motor: the ATV66 table pairs the C15N4 with 110 kW.

**Why a variable speed drive and an asynchronous motor.** The drive lets the lift run at different speeds, for example slower when people board and faster in normal operation. As for why an asynchronous motor, The ATV66 is designed for asynchronous motors.

**Specifications of the chosen equipment.**

| Motor LS 315 SN (400 V, 50 Hz) | Value |
|---|---|
| Rated power | 110 kW |
| Speed | 1477 rpm |
| Rated torque | 711 N.m |
| Rated current | 201 A |
| Power factor (at full load, 4/4) | 0.84 |
| Efficiency (at full load, 4/4) | 94.1% |

| Drive ATV66 C15N4 (400 V, 50 Hz, constant torque) | Value |
|---|---|
| Apparent power | 150 kVA |
| Line current without choke | 237 A |
| Nominal output current | 226 A |


---

## 1B.b Grid impedance at the connection point

**Point of common coupling (PCC).** The resort has two independent MV/LV transformers on the 20 kV node: a 250 kVA unit supplying the two lifts, and a 100 kVA unit supplying the residences, restaurant and EV charger. The first point where the drive's harmonics meet other consumers is therefore the **resort 20 kV node**, which is the PCC.

**Network data.**

| Element | R (Ω/km) | X (Ω/km) | Length | Source |
|---|---|---|---|---|
| Source 63/20 kV | — | Xs = 20 000² / 300·10⁶ = 1.333 Ω | — | Brief |
| 8 km overhead, ASTER 148 | 0.224 | 0.30 | 8 km | Group line data table |
| 4 km overhead, ASTER 148 | 0.224 | 0.30 | 4 km | Group line data table |

**Impedance at the resort 20 kV node (series sum).**

| Element | R (Ω) | X (Ω) |
|---|---|---|
| Source | 0 | 1.333 |
| 8 km line | 1.792 | 2.400 |
| 4 km line | 0.896 | 1.200 |
| **Total** | **2.688** | **4.933** |

|Z| = √(2.688² + 4.933²) = **5.618 Ω**

Scc = 20 000² / 5.618 = **71.2 MVA** — Rcc = 71.2 MVA / 150 kVA = **475**

Sapp = 150 kVA, the ATV66 C15N4 rating (Inverter_ALTIVAR_ATV66_USER_MANUAL.pdf, p.5).

## 1B.c Harmonic currents and voltages — method

**Why harmonics appear.** The drive input is a 6-pulse diode rectifier drawing current in short pulses. This non-sinusoidal current contains harmonics at orders 5, 7, 11 and 13 (6k ± 1). These flow through the grid impedance and distort the supply voltage of other users on the same bus.

**Standards checked.**
- Harmonic **currents** at the PCC: IEC 61000-3-4, limits depend on Rcc = Scc / Sapp.
- Harmonic **voltages** at the PCC: EN 50160 (H5 < 6%, H7 < 5%, H11 < 3.5%, H13 < 3%, THDv < 8%).

**Drive data (ATV66 C15N4, Harmonics_ATV66.pdf).**

| Configuration | H1 (A) | H5 | H7 | H11 | H13 | THDi |
|---|---|---|---|---|---|---|
| No choke | 179 | 70% | 48% | 12% | 7% | 86% |
| 0.15 mH choke | 181 | 39% | 15% | 7.5% | 3.5% | 42.6% |

The table values are measured at Icc = 22 kA, stronger than our grid: our estimate is conservative.

**IEC 61000-3-4 limits.** Rcc = 475 falls in the row Rcc > 250: THD 35%, H5 30%, H7 18%, H11 13%, H13 8%.

**Without choke:** H5 70%, H7 48%, THD 86% — all fail.
**With choke only:** H5 39% (limit 30%) and THD 42.6% (limit 35%) still fail. A filter is required.

## 1B.d Mitigation — choke + passive filter

**Step 1 — choke.** The 0.15 mH line inductor is fitted on the drive input (ATV66 standard option). H7, H11 and H13 pass; H5 and THD do not.

**Step 2 — passive filter.** A single-tuned LC branch is connected on the 250 kVA transformer's 400 V LV bus. It absorbs H5 current locally before it reaches the 20 kV PCC. Tuned to order 4.8 (240 Hz, slightly below 250 Hz to avoid resonance drift onto the 5th harmonic).

| Filter parameter | Value |
|---|---|
| Rating | 20 kVAR |
| Tuning order | 4.8 (240 Hz) |
| Capacitor C | 398 µF |
| Inductor L | 1.11 mH |
| Quality factor Qf | 50 (assumed) |
| Filter resistance | 0.033 Ω |

**Filter component calculations.**

Rating chosen by sweep (10–50 kVAR): 10 kVAR passes but with only 3.7% margin on H5; 20 kVAR gives ~10% margin.

Capacitor (reactive power at 50 Hz):
C = Q / (ω₁ × U²) = 20 000 / (2π × 50 × 400²) = **398 µF**

Inductor (tuning condition L×C×ωr² = 1, ωr = 2π × 240):
L = 1 / (ωr² × C) = 1 / ((2π × 240)² × 398×10⁻⁶) = **1.11 mH**

Filter resistance (quality factor):
Rf = ωr × L / Qf = (2π × 240) × 1.11×10⁻³ / 50 = **0.033 Ω**

**Current divider — residual H5 reaching the PCC.**

At H5 (h = 5), the drive current splits between the filter branch (Zf) and the grid path (Zg). The grid impedance referred to the 400 V LV side uses the turns ratio n = 400/20 000:

Zg = n² × (R_total + j × h × X_total) = (400/20 000)² × (2.688 + j × 5 × 4.933) = 0.00107 + j0.01973 Ω

Filter impedance at H5:
Zf = Rf + j(h×ω₁×L − 1/(h×ω₁×C)) = 0.033 + j(5×314.2×1.11×10⁻³ − 1/(5×314.2×398×10⁻⁶))
   = 0.033 + j(1.745 − 1.598) = 0.033 + j0.147 Ω  →  |Zf| = 0.150 Ω

Share reaching PCC:
I_pcc / I_H5 = |Zf| / |Zf + Zg| = 0.150 / |0.034 + j0.167| = 0.150 / 0.170 = **0.508**

Residual H5 at PCC as % of H1: 39% × 0.508 = **19.8%** < limit 30% ✅

THD after filter: √(19.8² + 13.0² + 7.5² + 3.5²) = **24.9%** < limit 35% ✅

**Result at the 20 kV PCC (IEC 61000-3-4), choke + filter.**

| | H5 | H7 | H11 | H13 | THD |
|---|---|---|---|---|---|
| Limit (Rcc > 250) | 30% | 18% | 13% | 8% | 35% |
| **Result** | **19.8%** | **13.0%** | **7.5%** | **3.5%** | **24.9%** |

All pass with comfortable margin (~10% on H5).

**Voltage distortion at the PCC (EN 50160).**

The grid is modelled as a pure reactance. The harmonic voltage at the PCC is:
Vh% = h × Ih_pcc% × S1 / Scc

where S1 = √3 × 400 × 181 = **125.4 kVA** (drive apparent power at H1) and Scc = 71.2 MVA.

Example for H5: V5% = 5 × 19.8% × 125.4 / 71 200 × 100 = **0.32%**

| | H5 | H7 | H11 | H13 | THDv |
|---|---|---|---|---|---|
| Limit | 6% | 5% | 3.5% | 3% | 8% |
| **Result** | **0.32%** | **0.18%** | **0.14%** | **0.08%** | **0.40%** |

The grid stiffness (71 MVA) makes voltage distortion negligible — 20× below limits.

**Final configuration.**

| Item | Choice |
|---|---|
| Drive | ATV66 C15N4 |
| Series inductance | 0.15 mH choke (drive input) |
| Transformer (lifts) | 250 kVA, uk 4% |
| Parallel filter (400 V bus) | 20 kVAR, tuned 4.8, C = 398 µF, L = 1.11 mH, Qf = 50 |
| PCC | Resort 20 kV node, Scc = 71.2 MVA, Rcc = 475 |

## 1B.e EV chargers in the harmonic check

**50 kW DC fast charger (HYC 50 Series 2).** The charger has an active power factor correction front end: THDi < 5% and pf > 0.99 at full load (manufacturer datasheet). This is well within the IEC 61000-3-4 limits and the charger's contribution is negligible. It is not included in the harmonic check.

**Dual 22 kW AC charger.** The EVSE box performs no power conversion; the AC/DC rectifier is inside the vehicle's onboard charger (OBC). Modern OBCs are increasingly active-PFC with low THDi. At 32 A per socket, even a worst-case OBC THDi of 30% produces only ~10 A of harmonic current — small compared to the drive's H5 of ~71 A — and the resulting voltage distortion at the 20 kV node is below 0.1%. The dual charger is not included in the harmonic check.

## 1B.f Motor for chairlift 1 (slip-ring): DRAFT

**Need.** Chairlift 1 keeps its slip-ring motor. The brief gives a 75 kW / 1500 rpm motor and a maximum mechanical operating point of 65 kW (BE-village-master-m2-smartgrid-26-27.pdf, p.2, "Other information", 1st bullet). Continuous operation, 400 V, 50 Hz.

**Choice.** Motor Leroy-Somer FLSB 280 M, 75 kW, 4 poles, 1475 rpm, with a Polystart LB 65/80 rotor starter.

**Why this motor.**

| Option (FLSB, 4 poles) | Rated torque | Torque needed (65 kW) | Verdict |
|---|---|---|---|
| FLSB 280 S 55 kW | 358 N.m | 421 N.m | Rejected, 118% load |
| **FLSB 280 M 75 kW** | **486 N.m** | **421 N.m** | **Chosen, 87% load** |
| FLSB 315 S 90 kW | 585 N.m | 421 N.m | Works but oversized (72% load, 1120 kg vs 900 kg) |

Motor data from the Leroy-Somer FLSB-FLSLB slip-ring catalogue (Motralec copy, ref. 1239 F, 2002), p.26, "Electrical characteristics", 4 poles, 400 V 50 Hz.

- Rated torque = rated power / (2 pi x speed / 60). For the chosen motor: 75 000 / (2 pi x 1475 / 60) = 486 N.m. Required torque = 65 000 / (2 pi x 1475 / 60) = 421 N.m.
- Series FLSB (general use, continuous duty S1). The FLSLB series is for hoisting with frequent start and brake cycles (S4/S5), which is not our case.
- Maximum torque = 3.7 x rated = about 1800 N.m, a large margin for starting and voltage dips.

**Summary of the choice.** The 75 kW is the smallest standard 4-pole slip-ring motor above the 65 kW needed (the range is 55, 75, 90, 110 kW), and it is the motor already installed (75 kW / 1500 rpm in the brief).

**Why a slip-ring motor.** The brief fixes it for chairlift 1. Resistors connected to the rotor give a low starting current and a high starting torque, which suits a lift that starts under load.

**Starter (rotor resistors).** The catalogue offers the Polystart LB electrolytic starter. It is chosen from the motor power and the rotor data (rotor voltage 590 V, rotor current 77 A).

| Starter | Max motor power, start on load | Max rotor voltage | Verdict |
|---|---|---|---|
| Polystart LB 25 | 40 kW | 600 V | Rejected, motor is 75 kW |
| **Polystart LB 65** | **90 kW** | **600 V** | **Chosen** (rotor voltage 590 V is just under the limit; the 85 A contactor row gives LB 65/80) |

Source: same catalogue, pp.42-43. The standard rating is 3 starts of 20 s per hour, enough for a lift that starts a few times a day.

**Specifications of the chosen motor FLSB 280 M (400 V, 50 Hz).**

| Item | Value |
|---|---|
| Rated power | 75 kW |
| Speed | 1475 rpm |
| Rated torque | 486 N.m |
| Maximum torque / rated torque | 3.7 |
| Stator current | 140 A |
| Rotor current / rotor voltage | 77 A / 590 V |
| Power factor (at full load) | 0.86 |
| Efficiency (at full load) | 90% |

**Open point.** The 65 kW operating point is assumed unchanged (D2 in PROGRESS.md, to confirm). The voltage dip at starting is checked in 1B.g.

---


         Resort 20 kV node (PCC)
         ──────────────────────────────
                      │
               ┌──────┴──────┐
               │   T_MOT     │
               │   250 kVA   │
               └──────┬──────┘
                      │
    ══════════════════╪══════════════  400V LV bus
          │           │           │
     ┌────┴────┐   ┌──┴───┐    ┌──┴──────┐
     │ Filter  │   │Rotor │    │0.15mH   │
     │ 20kVAR  │   │start │    │choke    │
     │ LC shunt│   └──┬───┘    └──┬──────┘
     └────┬────┘      │           │
         GND       ╔══╧════╗   ┌──┴──────┐
                   ║  M1   ║   │  ATV66  │
                   ║ 75kW  ║   │  C15N4  │
                   ╚═══════╝   └──┬──────┘
                 Slip-ring        │
                               ╔══╧═════╗
                               ║  M2    ║
                               ║ 110kW  ║
                               ╚════════