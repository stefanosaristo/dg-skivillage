"""Drive on its own transformer: PCC moves to the 20 kV resort node.

Scheme:   source - 8 km line - 4 km cable - [PCC, 20 kV] -+- 400 kVA transformer - other users
                                                          +- dedicated transformer - choke - drive

Checks
  1. At the PCC (20 kV): Scc, Rcc, IEC 61000-3-4 current limits, EN 50160.
  2. Drive current harmonics: table values (Harmonics_ATV66.pdf, C15N4 with
     0.15 mH choke) used as they are. CONSERVATIVE: the dedicated
     transformer adds series impedance, so the real values should be lower.
  3. Small shunt filter on the drive-side 400 V bus (tuned 5th branch).
Filter formulas: Connection-variable-speed-controler_prez2026.pdf slide 6.
"""
from math import sqrt, pi
import sys

sys.path.insert(0, __file__.rsplit("calc", 1)[0] + "calc")
import harmonics_first_pass as hp  # noqa: E402

U = 400.0
W1 = 2 * pi * 50
I1 = hp.H1["0.15 mH choke"]                  # 181 A
S1 = sqrt(3) * U * I1                        # VA, fundamental apparent power
RATES = hp.RATES["0.15 mH choke"]            # % of I1 at h = 5, 7, 11, 13

# Minera_letEN00.pdf: uk 4 %, load losses at 75 C (W)
LOAD_LOSS = {160e3: 2350, 250e3: 3250, 315e3: 3900}

# --- PCC (20 kV resort node) ------------------------------------------------
SSC_PCC = hp.ssc_mv(True)
RCC_PCC = SSC_PCC / hp.S_DRIVE
LIM = hp.iec_limits(RCC_PCC)


def trafo_z(s_tr):
    """(R, X) of the dedicated transformer at 400 V, ohm."""
    z = hp.UK_TABLE[s_tr] / 100 * U**2 / s_tr
    i_n = s_tr / (sqrt(3) * U)
    r = LOAD_LOSS[s_tr] / (3 * i_n**2)
    return r, sqrt(z**2 - r**2)


def upstream_400():
    r, x = hp.z_line(True)
    k = (U / hp.U_MV) ** 2
    return r * k, x * k


def grid_z(s_tr, h):
    """Impedance seen by the drive harmonics at the drive bus (ohm)."""
    r_t, x_t = trafo_z(s_tr)
    r_u, x_u = upstream_400()
    return complex(r_t + r_u, h * (x_t + x_u))


def make_filter(q_kvar, h_tune, q_factor):
    """Single-tuned branch: returns (Xc, XL, R) in ohm at 50 Hz.

    q_kvar = capacitor bank power at 400 V (star)."""
    xc = U**2 / (q_kvar * 1e3)
    xl = xc / h_tune**2
    return xc, xl, h_tune * xl / q_factor


def z_filter(f, h):
    xc, xl, r = f
    return complex(r, h * xl - xc / h)


def fractions(s_tr, filters):
    """Share of each harmonic current that goes through the transformer."""
    out = {}
    for h in RATES:
        zg = grid_z(s_tr, h)
        if filters:
            yf = sum(1 / z_filter(f, h) for f in filters)
            zf = 1 / yf
            out[h] = abs(zf / (zf + zg))
        else:
            out[h] = 1.0
    return out


def report(s_tr, filters, label):
    fr = fractions(s_tr, filters)
    i_pcc = {h: RATES[h] * fr[h] for h in RATES}        # % of I1 to the PCC
    thd = sqrt(sum(v**2 for v in i_pcc.values()))
    ok = all(i_pcc[h] <= LIM[h] for h in RATES) and thd <= LIM["THD"]
    s = " ".join(f"h{h}={i_pcc[h]:4.1f}/{LIM[h]}" for h in RATES)
    print(f"  {label:26s} {s} THD={thd:4.1f}/{LIM['THD']} -> "
          f"{'OK' if ok else 'over'}")
    return i_pcc, thd, ok


def drive_bus_voltage(s_tr, filters):
    """Harmonic voltage on the drive's own 400 V bus (% of 231 V)."""
    v_ph = U / sqrt(3)
    vh = {}
    for h, p in RATES.items():
        ih = I1 * p / 100
        zg = grid_z(s_tr, h)
        if filters:
            zf = 1 / sum(1 / z_filter(f, h) for f in filters)
            z = zg * zf / (zg + zf)
        else:
            z = zg
        vh[h] = abs(ih * z) / v_ph * 100
    return vh, sqrt(sum(v**2 for v in vh.values()))


def filter_kvar_fund(f):
    xc, xl, _ = f
    return U**2 / (xc - xl) / 1e3


if __name__ == "__main__":
    print(f"PCC (20 kV node): Ssc = {SSC_PCC/1e6:.1f} MVA, "
          f"Rcc = {RCC_PCC:.0f}, IEC row: >{LIM['rcc']}")
    for s_tr in (160e3, 250e3):
        r_t, x_t = trafo_z(s_tr)
        r_u, x_u = upstream_400()
        print(f"\nDedicated transformer {s_tr/1e3:.0f} kVA, uk 4 %: "
              f"R={r_t*1e3:.1f} mOhm, X={x_t*1e3:.1f} mOhm "
              f"(upstream {r_u*1e3:.1f} + j{x_u*1e3:.1f} mOhm)")
        print("  harmonic current to the PCC, % of I1 / IEC limit")
        report(s_tr, [], "no filter (table values)")
        vh, thdv = drive_bus_voltage(s_tr, [])
        print("  drive-bus voltage, no filter: "
              + " ".join(f"h{h}={v:.1f}%" for h, v in vh.items())
              + f"  THDv={thdv:.1f}%")
        print("  scan of one 5th-harmonic branch (tuned 4.8, Q = 40):")
        for kv in (5, 10, 15, 20, 30, 40):
            f = make_filter(kv, 4.8, 40)
            report(s_tr, [f], f"{kv} kvar")
