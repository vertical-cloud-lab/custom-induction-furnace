#!/usr/bin/env python3
"""Rebuild the power-command figures (SI Figs. S4 and S5) in milliamperes.

The nickel anneals ran on the earlier 10 kW vacuum-tube generator, whose
power command is a current from 0 to 5 mA ("off" to "full power"; SOP of
1 Sep 2020, paper/extracted-context/SOP_induction_200901.md on main). The
LabVIEW VI logged it in a column headed ``Power Control (mA)``, and the
front panel of 18 Feb 2020 (frontPanel_200219.PNG, repository root) gives
the ramp setpoints in mA. The logged values are therefore milliamperes:
0.44-0.74 mA during the operating-curve soaks and about 1.6 mA during the
representative IFrun079 soak. Percent of full scale is the same as in the
earlier volt labels (5 mA here, 5 V there), so only the unit labels change.

History: build_power_figures_volts.py (PR #12, 2026-07-24) relabeled the
axis in volts on the 0-5 V scale of the later 6 kW build's DAQ. S. Baird
corrected this (PR #21, 2026-12-29): the nickel command was mA.

Reads the per-run CSV traces in ``docs/data_log/processed/csv/``
(produced by ``build_run_traces.py`` on the data-import branch) and
rewrites ``paper/figures/fig_calibration.png`` (SI Fig. S4),
``paper/figures/fig_representative.png`` (SI Fig. S5), and
``paper/figures/fig_longsoak.png`` (SI Fig. S7). For S4 and S5, the
soak-window logic and cohort are identical to ``build_validation_figures.py``.

S7 (PR #21, 2026-12-30): the long-soak legends use one definition, every
reading from the first to the last reading at or above setpoint - 15 C,
with no temperature band inside the soak (S. Baird). The 20 h soak gives the
same values under either definition; the 40 h soak changes from
1328.7 +/- 7.1 C (readings within +/-15 C) to 1330.7 +/- 8.3 C.
``paper/review-round-1/soak_statistics/`` recomputes every soak from the raw
logs. The two long-soak CSVs are copied unchanged from ``main``.

Usage::

    python3 paper/build_power_figures.py
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = ROOT / "docs" / "data_log" / "processed" / "csv"
FIG_DIR = Path(__file__).resolve().parent / "figures"

CALIBRATION = [
    "IFrun039_Ni4N5_026_1200C_6h",
    "IFrun040_Ni4N5_027_1250C_6h",
    "IFrun038_Ni4N5_025_1300C_1h",
    "IFrun032_Ni4N5_022_1400C_10min",
]
REPRESENTATIVE = "IFrun079_Ni4N5_084_1300C_12h"
LONG_SOAK = [
    "IFrun081_Ni200_015_1325C_20h",
    "IFrun080_Ni200_017_1325C_40h",
]
BAND = 15.0  # +/- deg C deadband used to define the soak window
FULL_SCALE_MA = 5.0  # vacuum-tube generator command full scale (mA)


def load_trace(stem: str):
    t, p, temp = [], [], []
    with (CSV_DIR / f"{stem}.csv").open(newline="") as fh:
        for row in csv.DictReader(fh):
            try:
                t.append(float(row["elapsed_s"]))
                p.append(float(row["power_mA"]))  # logged command, mA
                temp.append(float(row["temperature_C"]))
            except (ValueError, KeyError):
                continue
    return t, p, temp


def setpoint_from_stem(stem: str) -> float | None:
    for tok in stem.split("_"):
        if tok.endswith("C") and tok[:-1].isdigit():
            return float(tok[:-1])
    return None


def soak_indices(temp, setpoint):
    reached = next((i for i, v in enumerate(temp) if v >= setpoint - BAND), None)
    if reached is None:
        return []
    return [i for i in range(reached, len(temp)) if abs(temp[i] - setpoint) <= BAND]


def soak_indices_all(temp, setpoint):
    """Every reading from the first to the last reading at or above
    setpoint - BAND; readings inside the soak are not filtered by a band."""
    above = [i for i, v in enumerate(temp) if v >= setpoint - BAND]
    if not above:
        return []
    return list(range(above[0], above[-1] + 1))


def mean(xs):
    return sum(xs) / len(xs)


def std(xs):
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def linregress(xs, ys):
    mx, my = mean(xs), mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = sxy / sxx
    intercept = my - slope * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (intercept + slope * x)) ** 2 for x, y in zip(xs, ys))
    return slope, intercept, 1 - ss_res / ss_tot


def add_percent_axis(ax):
    sec = ax.secondary_xaxis(
        "top",
        functions=(lambda v: v / FULL_SCALE_MA * 100.0,
                   lambda p: p / 100.0 * FULL_SCALE_MA),
    )
    sec.set_xlabel("Power command (% of full scale)", fontsize=8)
    sec.tick_params(labelsize=8)
    return sec


def fig_calibration():
    xs, ys, xerr = [], [], []
    for stem in CALIBRATION:
        t, p, temp = load_trace(stem)
        idx = soak_indices(temp, setpoint_from_stem(stem))
        xs.append(mean([p[i] for i in idx]))
        ys.append(mean([temp[i] for i in idx]))
        xerr.append(std([p[i] for i in idx]))
    slope, intercept, r2 = linregress(xs, ys)
    fig, ax = plt.subplots(figsize=(5.0, 3.8))
    ax.errorbar(xs, ys, xerr=xerr, fmt="o", color="#1f77b4", capsize=3, zorder=3)
    xline = [min(xs) - 0.02, max(xs) + 0.02]
    ax.plot(xline, [intercept + slope * x for x in xline], "--", color="#444",
            label=f"T = {intercept:.0f} + {slope:.0f}·I  (I in mA; R² = {r2:.3f})")
    for s, x, y in zip(CALIBRATION, xs, ys):
        nominal = s.split("_")[3]  # e.g. "1200C"
        ax.annotate(nominal.replace("C", " °C"), (x, y),
                    textcoords="offset points",
                    xytext=(6, -10), fontsize=7, color="#333")
    ax.set_xlabel("Soak-mean power command (mA, 0–5 mA full scale)")
    ax.set_ylabel("Soak-mean pyrometer temperature (°C)")
    ax.set_title("Power-command → temperature (fixed Ni4N5 configuration)",
                 fontsize=10, pad=28)
    add_percent_axis(ax)
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_calibration.png", dpi=200)
    plt.close(fig)
    print(f"calibration fit: T = {intercept:.1f} + {slope:.1f}*I_mA, R2 = {r2:.4f}")
    print("soak means (mA):", [round(x, 3) for x in xs])


def fig_representative():
    t, p, temp = load_trace(REPRESENTATIVE)
    setpoint = setpoint_from_stem(REPRESENTATIVE)
    idx = soak_indices(temp, setpoint)
    st = [temp[i] for i in idx]
    times = [t[i] for i in idx]
    # least-squares drift over the soak window, deg C per hour
    slope, _, _ = linregress([x / 3600.0 for x in times], st)
    th = [x / 3600.0 for x in t]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(5.4, 4.4), sharex=True,
                                 gridspec_kw={"height_ratios": [2, 1]})
    a1.plot(th, temp, color="#d62728", lw=0.8)
    a1.axhline(setpoint, ls="--", color="#555", lw=0.8,
               label=f"setpoint {setpoint:.0f} °C")
    a1.set_ylabel("Temperature (°C)")
    a1.legend(fontsize=8, loc="lower right")
    a1.grid(alpha=0.3)
    a1.set_title(f"Representative closed-loop 12 h soak\n"
                 f"soak {mean(st):.1f} ± {std(st):.1f} °C, "
                 f"drift {slope:+.3f} °C/h", fontsize=9)
    a2.plot(th, p, color="#1f77b4", lw=0.8)
    a2.set_ylabel("Power cmd (mA)")
    a2.set_xlabel("Elapsed time (h)")
    a2.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_representative.png", dpi=200)
    plt.close(fig)
    sp_soak = [p[i] for i in idx]
    print(f"representative soak: {mean(st):.1f} +/- {std(st):.1f} C, "
          f"drift {slope:+.3f} C/h, power {mean(sp_soak):.2f} mA "
          f"({mean(sp_soak) / FULL_SCALE_MA * 100:.0f}% of full scale)")


def fig_longsoak():
    colors = {"IFrun081_Ni200_015_1325C_20h": "#9467bd",
              "IFrun080_Ni200_017_1325C_40h": "#8c564b"}
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    for stem in LONG_SOAK:
        t, p, temp = load_trace(stem)
        idx = soak_indices_all(temp, setpoint_from_stem(stem))
        st = [temp[i] for i in idx]
        sp_soak = [p[i] for i in idx]
        ax.plot([x / 3600.0 for x in t], temp, lw=0.7, color=colors[stem],
                label=f"{stem.split('_')[-1]} run: "
                      f"{mean(st):.1f}±{std(st):.1f} °C")
        print(f"{stem}: soak {mean(st):.2f} +/- {std(st):.2f} C (n = {len(st)}), "
              f"power {mean(sp_soak):.3f} +/- {std(sp_soak):.3f} mA")
    ax.axhline(1325, ls="--", color="#555", lw=0.7)
    ax.set_xlabel("Elapsed time (h)")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Long-duration stability (Ni200, 1325 °C)")
    ax.legend(fontsize=8, loc="lower center")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_longsoak.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    fig_calibration()
    fig_representative()
    fig_longsoak()
