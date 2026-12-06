"""Single-tuned parallel filters at the resort LV bus (first sizing).

Model (per phase, 400 V side, all at harmonic order h):
  - drive = ideal current source Ih (values after the 0.15 mH choke,
    Harmonics_ATV66.pdf, C15N4)
  - grid  = inductive impedance  Zg(h) = j h Xnet   (Xnet from step 1)
  - each filter = R + jh*XL - jXc/h, tuned slightly BELOW its harmonic
    (usual practice, to avoid a resonance with the grid on the harmonic)
  - current into the grid = Ih * Zf_par / (Zf_par + Zg)
Slide formulas (Connection-variable-speed-controler_prez2026.pdf, slide 6):
  L*C*wh^2 = 1,   Q = wh*L/R,   Qvar = 3 V^2 C w
"""
from math import sqrt, pi
import sys

sys.path.insert(0, __file__.rsplit("calc", 1)[0] + "calc")
import harmonics_first_pass as hp  # noqa: E402

U = 400.0
W1 = 2 * pi * 50
I1 = 181.0                                    # A, with choke
RATES = hp.RATES["0.15 mH choke"]             # % of I1: 5, 7, 11, 13
RCC = hp.ssc_lv(400e3) / hp.S_DRIVE
LIMITS = hp.iec_limits(RCC)

x_net = U**2 / hp.ssc_lv(400e3)               # ohm at 50 Hz (mostly reactive)


def make_filter(q_kvar, h_tune, q_factor):
    """Return (Xc, XL, R) in ohm at 50 Hz for a single-tuned branch.

    q_kvar = reactive power of the CAPACITOR bank at 400 V."""
    xc = U**2 / (q_kvar * 1e3)
    xl = xc / h_tune**2
    r = h_tune * xl / q_factor
    return xc, xl, r


def z_filter(f, h):
    xc, xl, r = f
    return complex(r, h * xl - xc / h)


def evaluate(filters, verbose=True):
    out = {}
    for h, pct in RATES.items():
        yf = sum(1 / z_filter(f, h) for f in filters) if filters else 0
        zg = complex(0, h * x_net)
        # current divider: filters in parallel with the grid
        zpar = 1 / yf if yf else 1e9
        frac = abs(zpar / (zpar + zg))
        out[h] = (pct, pct * frac, LIMITS[h])
    thd = sqrt(sum(v[1] ** 2 for v in out.values()))
    if verbose:
        print(f"  grid reactance at 50 Hz: {x_net*1e3:.1f} mOhm, Rcc = {RCC:.0f}")
        for h, (p0, p1, lim) in out.items():
            ok = "OK" if p1 <= lim else "over"
            print(f"  h={h:2d}: {p0:5.1f}% -> {p1:5.1f}%   limit {lim}%  {ok}")
        print(f"  THDi: {sqrt(sum(v[0]**2 for v in out.values())):.1f}% -> {thd:.1f}%")
    return out


def reactive_kvar(filters):
    """Fundamental reactive power delivered by the filters at 400 V (kvar)."""
    q = 0.0
    for xc, xl, r in filters:
        q += U**2 / (xc - xl) / 1e3
    return q


if __name__ == "__main__":
    for label, spec in {
        "no filter": [],
        "5th only, 30 kvar": [(30, 4.8, 30)],
        "5th 30 + 7th 15 kvar": [(30, 4.8, 30), (15, 6.8, 30)],
        "5th 50 + 7th 25 kvar": [(50, 4.8, 30), (25, 6.8, 30)],
    }.items():
        fl = [make_filter(*s) for s in spec]
        print(f"\n{label}  (fundamental kvar supplied: {reactive_kvar(fl):.0f})")
        evaluate(fl)
