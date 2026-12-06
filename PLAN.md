# DG project - Lock in plan

**Inshallah we'll follow this plan and get shit done**

**Please take a few minutes to say which of these you started doing or will do!!!! At least page 3 which is the tasks for 1st part**

---

# Part I: What the brief asks word for word

## Document 1: "Study of the electric distribution network of a mountain village" (pp.1–2)

**Deliverable** (p.2)
- **R0** "5/7-student working groups - study, defence and report for each group"

**Preliminary technical study** (p.2)
- **R1** "Identify possible configurations and propose the corresponding line diagrams."
- **R2** "Identify the main load characteristics (behaviour, power, power factor, harmonics, etc.)"
- **R3** "Selection of lines (or cables) and transformers, placement on a map"
- **R4** "Estimation of connection costs"
- **R5** "Ensure compliance with the standards on the voltage provided at each point of delivery (under-load amplitude and harmonic content)"
- **R6** "Confirm your choice of grid connection solutions for the ski station. Calculation of the capitalized cost over 20 years with a discount rate of 8%"

**Economical feasibility of renewable-source integration: (refer to pages 3-5)** (p.2)
- **R7** "With the "Homer" program, assess local power generation solutions in the village and in the eco-district."
- **R8** "Establish the definitive (single line) detailed wiring diagrams of MV / LV networks from the HV/MV substation source to the different points of delivery, showing the connection of equipment, protections, etc."

**Constraints** (p.2)
- **C1** "the second chairlift has been renovated with a variable speed drive (choose from the catalogue ATV66). The flow of skiers is increased on this occasion and the operating mechanical power is 100kW."
- **C2** "Following a major electrical incident on the ski site, the connection and associated elements between the station and the village has to be replaced."

## Document 2: "Evaluation of local solutions for electricity production" (pp.3–5)

**1°/ Eco-district** (p.3)
- **R9** "want to make a comparative technical and economic study of electrical power solutions for the eco-district. The aim is to focus as much as possible on a production based on renewable energy while not neglecting the financial aspect of the project. You may decide to use multiple sources allocated to specific needs (hot water, night consumption, deferrable load, etc.)."
- **R10** "Self-feeding of the eco-district (= isolated grid) by photovoltaic panels integrated into buildings and / or a small hydroelectric plant (other sources may be added),"
- **R11** "the construction cost of a line connecting the eco-district to the village to determine in km the break-even point with the stand-alone solution (use the 'grid extension' option)."

**2°/ Village facilities** (p.3)
- **R12** "study the integration of distributed generation in the existing local network (village + ski resort) connected to the transmission network. The goal is to evaluate solutions that reduce the cost of subscription to EDF. Choose a subscription contract in order to avoid the additional costs due to the consumption peaks exceeding this subscription."
- **R13** "The village study will therefore include a local photovoltaic and / or hydro production plants."

**4°/ Work objectives** (p.5)
- **R14** "Analysis of the power curves: knowing the three categories of consumers (residential, commercial and industrial) that are conventionally defined. Discuss the structure of the provided curves (cyclical, correlation with temperature, average power, maximum power, simultaneity coefficient, etc.)."
- **R15** "Complete the provided yearly curves to estimate the new consumption values."
- **R16** "Modelisation of the eco-district problem in HOMER. You can use the document HOMER_mode_demploi.pdf which contains an example of an hybrid system."
- **R17** "Concurrently to this modelling, a research of data will be necessary."
- **R18** "Launch of the optimization calculations and analysis of the resulting solutions."
- **R19** "Repetition of the previous steps for the integration of distributed generation in the local existing grid of the village."

**Constraints** (pp.4–5)
- **C3** "Two (mutualy exclusives) water intakes can be selected for the eco-district stream."
- **C4** "We'll take a discount rate of 8% and the project life is 20 years."
- **C5** "For your study in the event of resale on the network, you will use the updated rates of the 2007 decree to which existing power plants are still currently subject (20-years contracts). For new power plants, it can be assumed that the prices proposed by the winners are close to the previous calculation conditions."

Note: R7 is on page 2, but its heading points to pages 3–5, so it is handled in Part 2.

---

# Part II: What we need to do. SAY WHICH YOU WANNA DO, OR ARE DOING

## S1. Shared: Village + resort load study
*Formally a Part 2 ask (R14, R15), but Part 1 needs it first for sizing. Do it early and hand it to both parts.*
- [ ] **a.** Analyse the village curve: consumer type mix, cycles, link with temperature, average and maximum power, simultaneity coefficient. *→ R14*
- [ ] **b.** Same analysis for the ski resort curve. *→ R14*
- [ ] **c.** Describe each new or changed load (behaviour, power, power factor, harmonics): chairlifts 1 and 2, the 50 kW fast charger, the dual 22 kW chargers, the municipal site, the sawmill. *→ R2*
- [ ] **d.** Build the updated yearly curves: village + EV chargers; resort + renovated chairlift + EV charger. *→ R15: sizing input for Part 1, load input for HOMER in 2C*
- [ ] **e.** Peak kVA and power factor at each node. *→ R3: sizing input*

---

## PART 1: Distribution network study (pp.1–2)

### 1A. Configurations & sizing
- [ ] **a.** List the possible ways to supply the village and the resort from the 63/20 kV substation. *→ R1*
- [ ] **b.** Draw a single-line diagram for each configuration. *→ R1*
- [ ] **c.** Check the existing 8 km, 150 mm² overhead line (current capacity, voltage drop). *→ R3, R5*
- [ ] **d.** Choose the new 4 km link to the resort (overhead or underground). *→ R3, C2*
- [ ] **e.** Size the transformers (village substation, resort substation, dedicated drive transformer if kept). *→ R3*
- [ ] **f.** Place substations and lines on the map. *→ R3*
- [ ] **g.** Short-circuit power at each node. *→ R5: needed for the harmonic limits*
- [ ] **h.** Check that the voltage at every delivery point stays within the standard under load. *→ R5: the amplitude part*

### 1B. Chairlift drive & harmonics
- [ ] **a.** Choose the motor and drive for chairlift 2 (ATV66). *→ C1*
- [ ] **b.** Grid impedance at each candidate connection point. *→ R5*
- [ ] **c.** Harmonic currents and voltages compared with the IEC 61000-3-4 and EN 50160 limits. *→ R5: the harmonic part*
- [ ] **d.** Choose the mitigation (dedicated transformer + filter, or filter bank). *→ R5; its cost goes into 1C*
- [ ] **e.** Add the EV chargers to the harmonic check. *→ R2, R5*
- [ ] **f.** Settle the chairlift 1 operating point and the chairlift 2 duty cycle. *→ R2*
- [ ] **g.** Chairlift 1 (slip-ring motor) starting: check the voltage dip. *→ R2, R5*
- [ ] **h.** Power factor correction at the resort. *→ R2*

### 1C. Connection costs & resort supply choice
- [ ] **a.** Investment cost of each configuration (lines, cables, transformers, filters, switchgear). *→ R4*
- [ ] **b.** Yearly losses and maintenance costs. *→ R6*
- [ ] **c.** Capitalised cost over 20 years at 8%. *→ R6, C4*
- [ ] **d.** Choose and justify the resort supply. *→ R6, C2*
- [ ] **e.** Line cost per km, the same figure used for the eco-district break-even (2B.i). *→ R4, R11*

### 1D. Final network design *(done last, needs Part 2 results)*
- [ ] **a.** Final single-line diagram from the 63/20 kV substation to every delivery point, with equipment, protections, the local generation plants from 2C, and the eco-district link if chosen in 2B. *→ R8*
- [ ] **b.** Choose protections and coordinate them. *→ R8: the "protections" part*
- [ ] **c.** Check voltage and power flows with the local generation connected. *→ R5: compliance still holds once 2C's plants are added*

---

## PART 2: Local generation study (pp.3–5)

### 2A. Common inputs
- [ ] **a.** Data research: PVGIS solar data, ground reflectance, PV / micro-hydro / battery / generator costs. *→ R17*
- [ ] **b.** Buy-back rates (updated 2007 hydro decree, OA/CR for PV). *→ C5*

### 2B. Eco-district (stand-alone)
- [ ] **a.** Analyse the eco-district forecast curve: cycles, link with temperature, average and maximum power. *→ R14*
- [ ] **b.** Check it against the subscriptions (5×6, 12×9, 12×3 kVA) and the simultaneity coefficient. *→ R14*
- [ ] **c.** Decide which loads are flexible (hot water, deferrable loads, night consumption). *→ R9*
- [ ] **d.** Hydro potential of the two intakes (219 m and 342 m heads): power each month after penstock losses. *→ R10, C3*
- [ ] **e.** Biogas potential from the farms (150 cows, 50 pigs). *→ R10: "other sources may be added"*
- [ ] **f.** Build the stand-alone HOMER model. *→ R7, R16*
- [ ] **g.** Run the optimisation and sensitivity cases (intake choice, costs, flows). *→ R18, C3, C4*
- [ ] **h.** Compare the best combinations: renewable share, cost of energy, unmet load. *→ R9*
- [ ] **i.** Grid extension: break-even distance against the stand-alone solution. *→ R11*
- [ ] **j.** Choose and justify the eco-district supply, with its single-line diagram. *→ R9; diagram goes to 1D (R8)*

### 2C. Village + resort (grid-connected)
- [ ] **a.** Load input: the updated yearly curves from S1. *→ R19*
- [ ] **b.** Grid tariff model: EDF subscription levels and the over-subscription penalty. *→ R12*
- [ ] **c.** River hydro potential (22 m head, 250 m penstock, 75%) and village PV potential. *→ R13, R17*
- [ ] **d.** Build the HOMER model, optimise, run sensitivity cases. *→ R7, R18, R19*
- [ ] **e.** Recommend a subscription level and a generation mix. *→ R12*
- [ ] **f.** Hand the plant sizes and connection points to 1D. *→ R8, R5*

---

## S2. Shared: Report & defence
- [ ] **a.** Agree on the report outline and a shared assumptions/references list. *→ R0*
- [ ] **b.** Write the sections (one owner per block). *→ R0*
- [ ] **c.** Final consistency pass, and check every R and C above is answered. *→ R0, all*
- [ ] **d.** Defence slides and a rehearsal. *→ R0*

---

## Handovers between the two parts
- **S1 → both parts**: the updated curves feed Part 1's sizing and 2C's HOMER model. First thing to finish.
- **Part 2 → 1D**: the generation plants from 2C and the eco-district link from 2B go onto the final diagram and its voltage check.
- **1C.e → 2B.i**: Part 1's costs and the eco-district break-even use the same line cost per km.
