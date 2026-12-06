# Village MCQ cheat sheet

Built from: the brief, the MV design guide (Merlin Gerin), the France Transfo catalogue (Minera), the VSD connection slides (Voyant, 2026), the ATV66 tables, and the HOMER load files. "Trap" = the kind of wrong statement the exam is likely to use.

## 1. Loads
- Village subscribed power: 180x6 + 250x9 + 100x12 + 36 + 36 = **4602 kVA**. Peak measured about 1.61 MW, so simultaneity about **0.35**. Average 579 kW, load factor about **0.36**.
- Simultaneity coefficient = max measured power / sum of subscribed power. Residential **0.25-0.45**, industrial **0.6-0.8**.
- Winter peak: demand follows temperature (correlation about -0.8 for village and eco-district, -0.64 for the resort). Heating plus tourism. Monthly mean village: about 1100 kW (Jan, Dec) vs about 200 kW (Jul).
- Eco-district: 5x6 + 12x9 + 12x3 = 174 kVA subscribed, peak 62 kW (about 0.36), average 22 kW.
- Resistive heating: pf = 1. Induction motors: lagging, cos phi about 0.84. Direct-on-line start: **5-8 x In**.
- Water tower = storage, so the pump is a **deferrable load**. Street lighting = predictable, at night.
- EV chargers and drives = power electronics = harmonic sources. 22 kW three-phase at 400 V is about 32 A.

## 2. Motors and drives
- Speed: n = 60 f / p (p = pole pairs). 4-pole 1500 rpm, 8-pole 750 rpm (minus slip).
- Slip-ring motor: rotor resistances give low starting current and high starting torque. It draws a sinusoidal current.
- Drive: diode rectifier input draws non-sinusoidal current, harmonics **5, 7, 11, 13 (6k +/- 1)**. No triplen in the line current. Cannot return braking energy to the grid without a braking resistor or regenerative front end.
- Torque = P / omega: 100 kW at 1478 rpm = 646 N.m, so 110 kW / 711 N.m motor, ATV66 C15N4.
- Trap: a bigger drive does not make a smaller motor adequate.

## 3. Harmonics and power quality
- Course order to comply: **(1) series inductance, (2) oversize transformer (more Ssc), (3) parallel passive filters, then reconsider the coupling point (dedicated transformer).**
- Rcc = Ssc / Sapp. Higher Rcc means higher accepted harmonic current (IEC 61000-3-4). I5 limit about 10.7% at Rcc above 33, about 30% at Rcc above 250.
- Vh = Ih x |Z(h)|. EN 50160: **THDv <= 8%**, h5 6%, h7 5%, h11 3.5%, h13 3%. LV amplitude 230 V +/- 10% (95% of 10-min means over a week).
- Single-tuned filter: very low Z at its tuning frequency, tuned slightly below (h = 4.8). Plain capacitor banks can create parallel resonance with the network inductance.
- Harmonic voltage at a coupling point affects **every** customer on it.
- Fundamental voltage drop: dV about R.I.cos(phi) + X.I.sin(phi).

## 4. Network architecture and substations
- Current layout: **radial** (63/20 kV, 8 km overhead, village node, 4 km to the resort). Single point of failure. Open loop = reconfiguration, better availability. Closing a loop **raises** Isc and complicates protection.
- Underground: less exposed to snow, wind, lightning, but more expensive per km. Overhead is sized for snow load (mechanical breaking load).
- Place MV/LV transformers near the load centre: shorter LV runs, less voltage drop. More, smaller transformers = shorter LV cables but more MV cells and no-load losses.
- Isolate a disturbing load (the drive) on its own transformer, so the PCC moves upstream and the other consumers are shielded.
- Dyn11: delta primary blocks zero-sequence current from the LV side.
- The 150 mm2 Almelec line: R about 0.224 ohm/km, X about 0.3 ohm/km, 315 A thermal. At 1.6 MW, I is about 49 A: **thermal is not binding**, voltage drop is only about 1%.

## 5. Transformers (20 kV / 400 V, France Transfo)
- uk: **4%** up to 630 kVA, **6%** for 800-2500 kVA, 7% at 3150 kVA. Isc = In / uk (250 kVA: In = 361 A, Isc about 9 kA).
- No-load losses are constant (not proportional to load). Load losses scale with I^2. Maximum efficiency when load losses = no-load losses (below rated load).
- Voltage drop at full load: about 1.2% at pf 1 vs about 3.3% at pf 0.8 (400 kVA).
- Off-circuit tap changer: de-energised only.
- Same uk, larger kVA = higher LV Isc. Oversizing = higher no-load losses and poor efficiency at low load.
- Sizing: sum of subscribed kVA x simultaneity. Drive: 100 kW shaft is about 125 kVA at the input.

## 6. Short-circuit
- Ssc = sqrt3 U Isc. Source 300 MVA at 20 kV: Isc = **8.66 kA**. Village node about **97 MVA** (Z about 4.1 ohm). Resort node lower still.
- Reactance: overhead MV about 0.3 ohm/km, MV cable 0.10-0.15 ohm/km, busbar 0.15 ohm/km. Impedance through a transformer: Z2 = Z1 (U2/U1)^2.
- Max Isc: breaking capacity, thermal (1 s or 3 s) and dynamic withstand. **Min Isc** (end of feeder): protection thresholds.
- Peak making current about **2.5 x Isc** (50 Hz, IEC). Motors feed the fault with about **3 x Ir**.
- Standard breaking currents: 8, 12.5, 16, 20, 25, 31.5, 40 kA.

## 7. Switchgear and protection
| Device | Isolates | Load current | Fault current |
|---|---|---|---|
| Disconnector | yes | no | no |
| Earthing switch | (earths) | no | closing only |
| Load-break switch | no | yes | closing only |
| Circuit breaker | no (yes if withdrawn) | yes | **yes (breaks)** |
| Contactor | no | yes, frequent | no |
| Fuse | no | no | yes, once |
- 20 kV network: equipment rated **24 kV**, 125 kV impulse, 50 kV (50 Hz, 1 min). Rated voltage always above operating voltage.
- Operating current of a transformer feeder: S / (sqrt3 U). 250 kVA at 20 kV is 7.2 A.
- CT: **never open the secondary**. VT: **never short the secondary**. CT rated current >= operating current (not above about 1.5x).
- Derating: insulation above **1000 m** (about 1.25% per 100 m); current about **1% per degree** above 40 C.
- Overcurrent: selective (only the device just upstream of the fault trips); threshold above load and inrush, below the min Isc. Reclosing (O - 0.3 s - CO - 3 min - CO) on overhead lines (transient faults), **not** on cables.
- Motor feeder: short-circuit **and** thermal overload protection.

## 8. Economics and generation
- Capitalised cost = investment + sum of C_t / (1+a)^t. Annuity factor at 8%, 20 years: **9.82**. CRF about 0.102.
- Higher discount rate favours the lower-investment solution. Losses follow I^2: use the load profile. Economic section can be larger than the thermal minimum (Kelvin).
- Discount rate is not the inflation rate (the sample trap).
- EDF: kWh above the subscription are billed at a very high price.
- Hydro: P = rho g Q H eta. 219 m head about 21 kW, 342 m about 33 kW (same flow). PV is low in winter and absent at the evening peak: needs storage or another source.
- Grid-extension break-even: the more expensive the stand-alone option, the longer the line that pays off.

## How to answer when wrong is penalised
Answer if P(right) > w / (1 + w): -1 penalty: above 50%, -0.5: above 33%, -0.25: above 20%. Statements with "always", "never", "only", "the same whatever" are usually false. Quantitative statements: check the order of magnitude (factor 10 and 50 traps).
