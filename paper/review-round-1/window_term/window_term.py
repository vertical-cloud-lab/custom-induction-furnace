"""Clean-window term of the pyrometer uncertainty budget (SI Table S1).

A ratio pyrometer infers temperature from the ratio of its two channel
signals (0.90 and 1.05 um for the IMPAC ISR 6 Advanced). A window whose
transmittance differs between the two channels multiplies that ratio by
r = tau(0.90)/tau(1.05) and shifts the reading. In the Wien approximation

    1/T_ind = 1/T - ln(r) * lambda_eq / c2,  lambda_eq = l1*l2/(l2 - l1),

so r < 1 lowers the reading by about T^2 |ln r| lambda_eq / c2.

Transmittances are Fresnel losses at normal incidence for a non-absorbing
slab with incoherent multiple reflections, tau = (1 - R)/(1 + R),
R = ((n - 1)/(n + 1))^2, with refractive indices from Sellmeier fits:
fused silica (Malitson, J. Opt. Soc. Am. 55, 1205 (1965)) and sapphire,
ordinary ray (Malitson and Dodge, J. Opt. Soc. Am. 62, 1405 (1972)).

Paths (SI Sec. SII.A, Fig. S12):
  nickel (graphite crucible): 55 mm fused-quartz disc + 0.5 mm sapphire
      lid window -> evaluated at 1200 and 1325 C;
  ceramic (YSZ, tantalum blocks): the quartz disc alone -> 2500 C.
The combined +/- values of Table S1 do not include this term.

Usage: python3 -I window_term.py  (writes window_term.json next to itself)
"""
import json
import math
from pathlib import Path

L1, L2 = 0.90, 1.05            # channel wavelengths, um
C2 = 14388.0                   # second radiation constant, um K
LAMBDA_EQ = L1 * L2 / (L2 - L1)  # 6.3 um


def n_sellmeier(lam_um, coeffs):
    lam2 = lam_um ** 2
    return math.sqrt(1.0 + sum(b * lam2 / (lam2 - c ** 2) for b, c in coeffs))


FUSED_SILICA = [(0.6961663, 0.0684043), (0.4079426, 0.1162414),
                (0.8974794, 9.896161)]
SAPPHIRE_O = [(1.4313493, 0.0726631), (0.65054713, 0.1193242),
              (5.3414021, 18.028251)]


def slab_tau(n):
    r = ((n - 1.0) / (n + 1.0)) ** 2
    return (1.0 - r) / (1.0 + r)


def ratio(coeffs):
    return slab_tau(n_sellmeier(L1, coeffs)) / slab_tau(n_sellmeier(L2, coeffs))


def shift_c(t_c, r):
    """Indicated minus true temperature (C) for a ratio factor r."""
    t = t_c + 273.15
    t_ind = 1.0 / (1.0 / t - math.log(r) * LAMBDA_EQ / C2)
    return t_ind - t


def main():
    r_q = ratio(FUSED_SILICA)
    r_s = ratio(SAPPHIRE_O)
    paths = {
        "nickel: quartz disc + sapphire window": (r_q * r_s, [1200.0, 1325.0]),
        "ceramic: quartz disc alone": (r_q, [2500.0]),
    }
    out = {
        "lambda_eq_um": round(LAMBDA_EQ, 4),
        "tau_ratio_fused_silica": round(r_q, 6),
        "tau_ratio_sapphire_o": round(r_s, 6),
        "paths": {},
    }
    for name, (r, temps) in paths.items():
        out["paths"][name] = {
            "tau_ratio": round(r, 6),
            "ratio_difference_percent": round(100.0 * (1.0 - r), 4),
            "shift_C": {f"{t:.0f}": round(shift_c(t, r), 3) for t in temps},
        }
    # For reference only: the submitted-revision value at 2500 C assumed both
    # windows; the ceramic path has no sapphire window.
    out["both_windows_at_2500C_superseded"] = round(shift_c(2500.0, r_q * r_s), 3)
    # Largest clean-window shift over the nickel readings (to 1458.6 C,
    # the IFrun032 overshoot) and the ceramic path up to 2500 C.
    out["max_abs_shift_C"] = round(max(abs(shift_c(1458.6, r_q * r_s)),
                                       abs(shift_c(2500.0, r_q))), 3)
    dest = Path(__file__).with_name("window_term.json")
    dest.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
