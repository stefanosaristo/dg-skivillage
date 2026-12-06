# Presentation notes: harmonics (chairlift 2 drive)

Speaker notes for the harmonics part of `DG_Village_Group_C presentation.pptx.pdf`. Main slide: **16**. Supporting: 14, 15, 18.
Numbers come from [REPORT_1B.md](REPORT_1B.md) and the scripts in [calc/](calc/), and were **recomputed independently on 2026-12-06** (see "Fix before presenting").

---

## 1. What to say

### Bridge, slide 15 to 16 (one sentence)
"The drive gives soft start and variable speed. The price is harmonics: it is a six-pulse diode rectifier, so it draws current in pulses and injects orders 5, 7, 11 and 13 (6k +/- 1)."

### Slide 16 (about 90 s)
- "Two standards apply. IEC 61000-3-4 limits the **current** the drive may inject. EN 50160 limits the **voltage** distortion other customers see."
- "We took the coupling point (PCC) at the **resort 20 kV node**, the first point where the drive's current meets other users: the 100 kVA transformer with the residences, restaurant and chargers."
- "At that node the 300 MVA source plus 12 km of Aster 148 gives 5.6 ohm, so Ssc = 71.2 MVA. The drive is 150 kVA, so **Rcc = 475**. That is the '>250' row: THD 35 %, H5 30 %, H7 18 %, H11 13 %, H13 8 %."
- Blue bars: "Unmitigated, H5 is 70 %, H7 48 % and THDi 86 %. Three limits fail."
- Red bars: "The standard 0.15 mH line choke (step 1 of the course method) brings H7, H11 and H13 inside the limits. H5 (39 % vs 30 %) and THDi (42.6 % vs 35 %) still fail."
- Green bars: "We add a single-tuned filter on the 400 V bus of the lift transformer: 20 kVAr, tuned to order 4.8, C = 398 uF, L = 1.11 mH. H5 falls to about 20 % and THDi to about 25 %, roughly 10 points of margin on H5."
- Message: "The voltage limit is easy: a 71 MVA grid is stiff, so THDv is under 0.4 % against 8 %. The current limits are the hard test."

### Slide 18, filter protection
"The filter breaker is 63 A, capacitor duty. The filter carries 30 A at 50 Hz and about 34 A at the 5th, roughly 46 A rms. The capacitors are rated 440 V, because a tuned capacitor sees 400 x h^2/(h^2 - 1) = about 418 V."

### Slide 14
"In Configuration 1 the filter sits on the busbar shared by both lifts. Only the drive produces harmonics; the slip-ring lift is a linear load."

---

## 2. Not on the slides (add to slides or speaker notes)

1. **Single-line sketch with the PCC marked.** The slide says "at the PCC" but never defines it. The ASCII diagram at the end of [REPORT_1B.md](REPORT_1B.md) is enough.
2. **The mitigation ladder from the course.** Choke, then oversize the transformer, then parallel filter, then dedicated transformer. Say why you stopped at step 3:
   - TR9 (250 kVA) already serves only the lifts, so it **is** the dedicated transformer.
   - Oversizing does nothing at a 20 kV PCC, because Ssc is set by the source and line, not by the transformer.
3. **PCC sensitivity (strong point).** At the village busbar Ssc = 96.6 MVA (slide 7), so Rcc = 644, above 600. The choke alone would pass there. We used the stricter reading (resort node), and that is why a filter is needed.
4. **Filter size rationale.**
   - 10 kVAr passes by only 3-4 points (H5 26.6 %).
   - 20 kVAr gives H5 20.2 %, THD 25.3 %.
   - 30 kVAr gives only H5 16.3 %, not worth it.
   - Tuned at 4.8, not 5, to stay clear of drift and resonance. Grid-filter parallel resonance is at h about 4.6, where there is no harmonic.
5. **Robustness.** Tested +/-5 % on C or L, tuning 4.7-4.9, Q 30-100. H5 stays between 12 % and 25 %, all pass.
6. **Conservatism.** The ATV66 table was measured at 22 kA. The lift bus is about 8.9 kA (slide 11), so the real harmonics are lower.
7. **Drive-bus voltage.** THDv on the lift's own 400 V bus: 5.0 % with the choke only, 3.3 % with the filter.
8. **Operating note.** The filter must be in service whenever the drive runs. Without it H5 and THDi fail again (voltage stays fine). Recommend an interlock or alarm. At no load the filter raises voltage by only about 0.3 %.
9. **Power factor.** The course asks for PF > 0.95 at the connection point. The filter was sized for harmonics, not PF, and the PF was **not computed**. Do not claim it.

---

## 3. Fix before presenting

- **Current divider ([REPORT_1B.md](REPORT_1B.md), 1B.d).** The report prints Zg = 0.00107 + j0.0197 ohm, which is the grid only. The results 0.508, 19.8 % and 24.9 % only come out if the 250 kVA transformer is in that path (R 8.3 + X 24.2 mohm).
  - Grid-only gives H5 = 36 %, which **fails**.
  - The printed "0.150/0.170 = 0.508" is also wrong arithmetic (it equals 0.88).
  - Say: "the filter competes with transformer plus grid."
  - With the transformer included: H5 20.2 %, H7 13.1 %, H11 6.9 %, H13 3.2 %, THD 25.3 %. This matches slide 16 to rounding.
- **Voltage example (1B.d).** "5 x 19.8 % x 125.4 / 71,200 = 0.32 %" actually equals 0.17 %. The 0.32 % comes from the grid-only divider. Consistent figures give THDv about 0.29 %. Slide 16's 0.40 % is conservative and "about 20x below" is safe. Safer wording: "under 0.4 %".
- **Slides 10 and 28.** They carry other harmonic claims (< 2.5 % distortion at village LV busbars; PV inverter THDi 3 % vs 13 %; stand-alone THDv 3.3 %). The basis is not in this repo: ask the teammate who did them. On slide 28, 13 % looks like the strictest IEC 61000-3-12 row, which would be conservative at Rsce = 118. Verify against the standard.
- **Small mismatch.** Slide 15 says 186 A, the harmonic study uses 181 A. Percentages are relative to the fundamental, so the effect is under 3 %, but know the answer.

---

## 4. Likely questions

| Question | Short answer |
|---|---|
| Why is the PCC at 20 kV and not 400 V? | Only the lifts are on the 400 V bus. Other resort users sit on the 100 kVA transformer and share the 20 kV node. At 400 V the limits are far stricter (Rcc about 40-60); the early first pass needed a 5th/7th/11th bank of about 110-120 kvar (placeholder data). |
| Why not oversize the transformer? | Even 1600 kVA failed at 400 V (first pass, Rcc 136), and it is irrelevant at a 20 kV PCC. |
| Why not 12-pulse or an active filter? | The brief fixes the ATV66 catalogue; a passive filter is the course's step 3. |
| EV chargers? | Active PFC (50 kW DC: THDi < 5 %); the AC rectifier is in the car. Worst case about 10 A of harmonics vs the drive's 71 A at H5. Per the brief only the dual 22 kW AC charger is at the resort (on the 100 kVA transformer); the 50 kW unit is in the village centre. |
| What if the grid weakens? | The '>250' row holds until Ssc drops to 37.5 MVA, nearly 2x margin. |
| What if the filter is out of service? | Choke only: H5 39 % and THDi 42.6 % exceed the limits; voltage still fine (THDv about 0.4 %). |

---

## 5. Source of each number

| Item | Where |
|---|---|
| Drive harmonic % (no choke / 0.15 mH choke), Icc = 22 kA | `Harmonics_ATV66.pdf`, C15N4 |
| IEC 61000-3-4 limits by Rcc | `EMC_Standards__Harmonics_Ih.pdf` |
| EN 50160 voltage limits | `EMC_Standards_Harmonics_Uh.pdf` |
| Method (course order, filter formulas, Vh = Ih x abs(Zeq)) | `Connection-variable-speed-controler_prez2026.pdf`, slides 2-7 |
| Network, PCC, filter design | [REPORT_1B.md](REPORT_1B.md) 1B.b-1B.d |
| Transformer impedance (4 %, load losses 3250 W at 250 kVA) | `Minera_letEN00.pdf`, used in [calc/dedicated_transformer.py](calc/dedicated_transformer.py) |
