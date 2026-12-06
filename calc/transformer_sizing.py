"""Transformer sizing with simultaneity factors, ski resort side.

Two transformers (design choice of 2026-11-22):
  T_MOT : the two chairlift motors (slip-ring lift 1 + VSD lift 2)
  T_OTH : resort houses, restaurant/HQ and EV charger, residential Ks

S = P_shaft / (eta_motor * eta_drive * pf), rounded up to the nearest
standard size from Minera_letEN00.pdf (France Transfo, 20 kV / 400 V).

Run:  python calc/transformer_sizing.py
"""
from math import sqrt

U_LV = 400.0

# --- Simultaneity factors ----------------------------------------------------
KS_MOTORS = 1.0   # both lifts run together all day: no diversity (user choice)
KS_RES = 0.35     # village curve: 1.61 MW / 4602 kVA = 0.35 (cheatsheet)
KS_EV = KS_RES    # user asked for the residential factor on the resort EV charger

# --- Motor / drive parameters (from datasheets) ------------------------------
# Lift 1: Leroy-Somer FLSB 280 M, 75 kW, pf 0.86 (user datasheet 2026-11-22)
#         operating at 65 kW shaft (brief max), eta ~0.935 (LS catalogue)
P_LIFT1_SHAFT = 65e3          # W, operating point
ETA_LIFT1     = 0.935
PF_LIFT1      = 0.86
S_LIFT1       = P_LIFT1_SHAFT / (ETA_LIFT1 * PF_LIFT1)   # VA

# Lift 2: LS 315 SN 110 kW + ATV66 C15N4, operating at 100 kW shaft
#         pf 0.84 at drive input (user datasheet 2026-11-22)
#         motor eta ~0.950 (LS catalogue, 110 kW 4-pole), drive eta ~0.970
P_LIFT2_SHAFT = 100e3
ETA_MOTOR2    = 0.950
ETA_DRIVE     = 0.970
PF_LIFT2      = 0.84
S_LIFT2       = P_LIFT2_SHAFT / (ETA_MOTOR2 * ETA_DRIVE * PF_LIFT2)   # VA

MOTORS = {
    f"Lift 1 slip-ring 65 kW op, pf {PF_LIFT1}": S_LIFT1 / 1e3,
    f"Lift 2 VSD 100 kW shaft,   pf {PF_LIFT2}": S_LIFT2 / 1e3,
}
OTHERS = {
    "15 houses (3 kVA each)": 45.0,
    "Restaurant + HQ (2 x 12 kVA)": 24.0,
}
EV = {"EV charger, 2 x 22 kW": 55.0}        # SLD: 44 kW / 55 kVA

# --- Standard sizes and uk, Minera_letEN00.pdf -----------------------------
UK = {100: 4, 160: 4, 250: 4, 315: 4, 400: 4, 500: 4, 630: 4, 800: 6,
      1000: 6, 1250: 6, 1600: 6, 2000: 6, 2500: 6, 3150: 7}   # kVA: uk %

# --- ATV66 C15N4 current distortion (Harmonics_ATV66.pdf), % of H1 ---------
DRIVE_H1 = {"0.15 mH choke": 181.0, "no choke": 179.0}        # A
DRIVE_RATES = {
    "0.15 mH choke": (39, 15, 7.5, 3.5),
    "no choke": (70, 48, 12, 7),
}


def pick(s_kva):
    return min(k for k in UK if k >= s_kva)


def report(name, s_req, extra=""):
    size = pick(s_req)
    print(f"  -> {name}: required {s_req:6.1f} kVA, standard size {size} kVA "
          f"(loaded {100 * s_req / size:.0f}%, uk {UK[size]}%, "
          f"Ssc of transformer alone {size / UK[size] * 100 / 1000:.2f} MVA){extra}")
    return size


print("=== T_MOT: the two motors, Ks =", KS_MOTORS)
for k, v in MOTORS.items():
    print(f"  {k:32s} {v:7.2f} kVA")
s_inst = sum(MOTORS.values())
s_mot = KS_MOTORS * s_inst
print(f"  installed {s_inst:.2f} kVA")
report("T_MOT", s_mot)

# Harmonic heating: the transformer carries the rms current, not only H1.
i_lift1 = S_LIFT1 / (sqrt(3) * U_LV)   # A rms fundamental, lift 1
print("  rms check (fundamentals added arithmetically, harmonics from the drive):")
for case, h1 in DRIVE_H1.items():
    thd = sqrt(sum(r ** 2 for r in DRIVE_RATES[case])) / 100
    i_fund = i_lift1 + h1
    i_rms = sqrt(i_fund ** 2 + (h1 * thd) ** 2)
    s_rms = sqrt(3) * U_LV * i_rms / 1e3
    size = pick(s_mot)
    print(f"     drive {case:14s} THDi {100 * thd:4.1f}%  I_rms {i_rms:5.1f} A  "
          f"-> {s_rms:6.1f} kVA ({100 * s_rms / size:.0f}% of {size} kVA)")

print()
print("=== T_OTH: houses, restaurant/HQ, EV charger, residential Ks =", KS_RES)
for k, v in {**OTHERS, **EV}.items():
    print(f"  {k:32s} {v:7.2f} kVA")
s_oth_inst = sum(OTHERS.values()) + sum(EV.values())
s_oth = KS_RES * sum(OTHERS.values()) + KS_EV * sum(EV.values())
print(f"  installed {s_oth_inst:.2f} kVA")
report("T_OTH", s_oth)

print()
print("=== Sensitivity of T_OTH to the residential Ks and to the EV charger")
print("  Ks_res   EV Ks=Ks_res            EV Ks=1.0")
for ks in (0.25, 0.35, 0.45, 0.60, 1.0):
    a = ks * sum(OTHERS.values()) + ks * sum(EV.values())
    b = ks * sum(OTHERS.values()) + 1.0 * sum(EV.values())
    print(f"  {ks:4.2f}     {a:6.1f} kVA -> {pick(a):4d} kVA      "
          f"{b:6.1f} kVA -> {pick(b):4d} kVA")
