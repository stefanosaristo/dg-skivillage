"""First-pass harmonic estimate for chairlift 2 drive (ATV66 C15N4, 110 kW).

PLACEHOLDER VALUES are marked ASSUMED: replace them when the real
transformer / line data are available.

Two checks, at several possible points of common coupling (PCC):
  1. Current limits, IEC 61000-3-4 (extract in EMC_Standards__Harmonics_Ih.pdf),
     which depend on Rcc = Ssc / Sapp.
  2. Voltage limits, EN 50160 (extract in EMC_Standards_Harmonics_Uh.pdf).

Voltage distortion uses  Vh% = h * Ih% * S1 / Ssc  (network treated as a pure
reactance, valid since Xnet = U^2/Ssc).
"""
from math import sqrt

# --- Given in the brief ---------------------------------------------------
SSC_SOURCE = 300e6        # VA, 63/20 kV substation
U_MV = 20e3               # V
U_LV = 400.0              # V
KM_VILLAGE = 8            # km source -> village node
KM_RESORT = 4             # km village node -> resort

# --- ASSUMED (not in the documents yet) -----------------------------------
# --- 8 km overhead line, Alloy-conductor_almelec-graisse.pdf ------------------
# Almelec (AAAC) 148-AL4 "ASTER 148", 148.01 mm2, 19 x 3.15 mm, diameter
# 15.75 mm, DC resistance 0.224 ohm/km at 20 C, 315 A at 30 C.
R_KM = 0.224              # ohm/km  (from the catalogue)
# The catalogue gives no reactance. Estimated from geometry:
# x = 0.1445 * log10(GMD / GMR), GMD ASSUMED 1.2 m, GMR about 6.1 mm
# (0.775 x conductor radius) -> about 0.33 ohm/km.   ASSUMED
X_KM = 0.33

# Resort link: "cable" (underground, below) or "overhead" (same Almelec as
# the village line). Open design choice, to be settled by the cost study.
RESORT_LINK = "cable"

# --- 4 km resort link as underground cable, 2211_catMT.pdf (Silec C 33-226) --
# 150 mm2 Al, 12/20 kV, page 2: AC resistance at 90 C 0.265 ohm/km,
# inductance 0.350 mH/km. ASSUMPTION: the resort link is this cable (not
# stated in the brief).
CAB_R_KM = 0.265
CAB_X_KM = 2 * 3.141592653589793 * 50 * 0.350e-3   # 0.110 ohm/km
TR_SIZES = [250e3, 400e3, 630e3, 800e3, 1000e3, 1600e3]   # VA, candidates

# --- Transformer, Minera_letEN00.pdf (France Transfo, 20 kV / 400 V) ---------
# rated impedance voltage uk (%): 4 up to 630 kVA, 6 from 800 to 2500, 7 at 3150
UK_TABLE = {100e3: 4, 160e3: 4, 250e3: 4, 315e3: 4, 400e3: 4, 500e3: 4,
            630e3: 4, 800e3: 6, 1000e3: 6, 1250e3: 6, 1600e3: 6,
            2000e3: 6, 2500e3: 6, 3150e3: 7}

# --- From Harmonics_ATV66.pdf, C15N4 (110 kW), % of H1 ----------------------
H1 = {"no choke": 179.0, "0.15 mH choke": 181.0}          # A
RATES = {
    "no choke": {5: 70, 7: 48, 11: 12, 13: 7},
    "0.15 mH choke": {5: 39, 7: 15, 11: 7.5, 13: 3.5},
}
S_DRIVE = 150e3           # VA, ATV66 manual (150 kVA) = Sapp

# --- EN 50160, EMC_Standards_Harmonics_Uh.pdf (% of U1) ---------------------
EN50160 = {5: 6.0, 7: 5.0, 11: 3.5, 13: 3.0}
THDV_LIMIT = 8.0

# --- IEC 61000-3-4, EMC_Standards__Harmonics_Ih.pdf (% of I1) ---------------
# (min Rcc, THD, I5, I7, I11, I13); THD None = no limit
IEC = [
    (600, 70, 60, 40, 25, 18),
    (250, 35, 30, 18, 13, 8),
    (120, 18, 16, 12, 11, 8),
    (66, 16, 14, 11, 10, 8),
    (33, None, 10.7, 7.2, 3.1, 2),
]


def iec_limits(rcc):
    """Row of the IEC table for this Rcc, or None (< 33: DNO agreement)."""
    for row in IEC:
        if rcc > row[0]:
            return dict(zip(("rcc", "THD", 5, 7, 11, 13), row))
    return None


def z_line(resort):
    """Source + line impedance at 20 kV (ohm, ohm).

    8 km overhead to the village node; if resort, add the 4 km cable."""
    r = R_KM * KM_VILLAGE
    x = U_MV**2 / SSC_SOURCE + X_KM * KM_VILLAGE
    if resort:
        if RESORT_LINK == "cable":
            r += CAB_R_KM * KM_RESORT
            x += CAB_X_KM * KM_RESORT
        else:
            r += R_KM * KM_RESORT
            x += X_KM * KM_RESORT
    return r, x


def ssc_mv(resort):
    r, x = z_line(resort)
    return U_MV**2 / sqrt(r**2 + x**2)


def ssc_lv(s_tr):
    """Short-circuit power on the 400 V side of a resort transformer."""
    r, x = z_line(True)
    k = (U_LV / U_MV) ** 2
    z_tr = UK_TABLE[s_tr] / 100 * U_LV**2 / s_tr
    return U_LV**2 / sqrt((r * k) ** 2 + (x * k + z_tr) ** 2)


def check(label, ssc):
    rcc = ssc / S_DRIVE
    lim = iec_limits(rcc)
    print(f"\n{label}: Ssc = {ssc/1e6:.1f} MVA, Rcc = {rcc:.0f}")
    for name, rates in RATES.items():
        s1 = sqrt(3) * U_LV * H1[name]
        thdi = sqrt(sum((p / 100) ** 2 for p in rates.values())) * 100
        vh = {h: h * p * s1 / ssc for h, p in rates.items()}
        thdv = sqrt(sum(v**2 for v in vh.values()))
        v_ok = thdv <= THDV_LIMIT and all(vh[h] <= EN50160[h] for h in vh)
        if lim is None:
            i_txt = "Rcc < 33: DNO agreement needed"
            i_ok = False
        else:
            bad = [h for h in rates if rates[h] > lim[h]]
            thd_bad = lim["THD"] is not None and thdi > lim["THD"]
            i_ok = not bad and not thd_bad
            i_txt = "OK" if i_ok else f"FAIL (h={bad}{', THD' if thd_bad else ''})"
        print(f"  {name:14s} THDi={thdi:5.1f}%  current limits: {i_txt}"
              f" | THDv={thdv:4.1f}%  voltage limits: {'OK' if v_ok else 'FAIL'}")


if __name__ == "__main__":
    print("IEC 61000-3-4 current limits need Rcc > 600 for this drive's "
          "h5 (39% with choke vs 60%); Rcc > 250 gives only 30%.")
    check("A. MV, village node (8 km overhead)", ssc_mv(False))
    check("B. MV, resort node (+4 km cable)", ssc_mv(True))
    for s in TR_SIZES:
        check(f"C. LV side of resort transformer {s/1e3:.0f} kVA (uk={UK_TABLE[s]}%)",
              ssc_lv(s))
