#!/usr/bin/env python3
"""Soak statistics for the nickel anneals from the raw LabVIEW run logs.

Round-1 revision (PR 21, item 3 of S. Baird's 2026-12-30 request): the 40 h
soak (IFrun080) is reported with one definition, "every soak reading, no
temperature band". This script computes that definition for every soak cohort
in Sec. IV and SI Figs. S4-S7 / Table S4, next to the earlier definition
(readings within +/-15 C of the setpoint after first reaching it), so the
differences can be reported.

Definitions (setpoint from the file name, e.g. "_1325C_"):
  start   first reading at or above setpoint - 15 C
  end     last reading at or above setpoint - 15 C
  no band every reading from start to end inclusive
  band15  readings from start onward within +/-15 C of the setpoint
          (build_validation_figures.py on main; the definition behind the
          submitted numbers, which used the processed CSVs)
  band10  the same within +/-10 C (for comparison with the other "Logged
          soak T" entries of SI Table S4)

Reads the raw .xlsx logs (columns: Time, Power Control (mA), Temperature
(deg C)[, Flow-rate (sccm)]) with python-calamine, using the logged
timestamps (not a rebuilt uniform axis) for durations and drifts. The
processed CSVs in docs/data_log/processed/csv/ store temperature to four
significant figures (whole degrees above 1000 C), which moves the band15
counts slightly; the no-band statistics do not depend on that rounding.

Usage:
    git worktree add /tmp/main origin/main        # raw logs live on main
    python3 soak_stats.py --data-dir /tmp/main/docs/data_log > soak_stats.json
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from python_calamine import CalamineWorkbook

BAND = 15.0
COHORTS = {
    "operating_curve": [
        "IFrun021-040/IFrun039_Ni4N5_026_1200C_6h.xlsx",
        "IFrun021-040/IFrun040_Ni4N5_027_1250C_6h.xlsx",
        "IFrun021-040/IFrun038_Ni4N5_025_1300C_1h.xlsx",
        "IFrun021-040/IFrun032_Ni4N5_022_1400C_10min.xlsx",
    ],
    "representative": ["IFrun061-080/IFrun079_Ni4N5_084_1300C_12h.xlsx"],
    "repeatability": [
        "IFrun041-060/IFrun052_Ni4N5_040_1200C_12h.xlsx",
        "IFrun041-060/IFrun054_Ni4N5_042,044_1200C_12h.xlsx",
        "IFrun041-060/IFrun055_Ni4N5_045,046_1200C_12h.xlsx",
        "IFrun041-060/IFrun056_Ni4N5_047,048_1200C_12h.xlsx",
        "IFrun041-060/IFrun057_Ni4N5_049,050_1200C_12h.xlsx",
        "IFrun041-060/IFrun058_Ni4N5_051,052_1200C_12h.xlsx",
        "IFrun041-060/IFrun059_Ni4N5_053,054_1200C_12h.xlsx",
        "IFrun041-060/IFrun060_Ni4N5_056,057_1200C_12h.xlsx",
    ],
    "long_soak": [
        "IFrun081-100/IFrun081_Ni200_015_1325C_20h.xlsx",
        "IFrun061-080/IFrun080_Ni200_017_1325C_40h.xlsx",
    ],
    # other runs with a logged soak temperature in SI Table S4
    "linkage_table_other": [
        "IFrun041-060/IFrun049_Ni4N5_034_1200C_12h.xlsx",
        "IFrun081-100/IFrun082_Ni4N5_081_1300C_20h.xlsx",
        "IFrun001-020/IFrun016_Ni4N5_010.xlsx",
        "IFrun001-020/IFrun019_Ni4N5_012.xlsx",
    ],
}
# file names without a setpoint token: nominal soak from SI Table S4
SETPOINT_OVERRIDE = {"IFrun016_Ni4N5_010": 1200.0, "IFrun019_Ni4N5_012": 1200.0}


def setpoint(name: str) -> float:
    if Path(name).stem in SETPOINT_OVERRIDE:
        return SETPOINT_OVERRIDE[Path(name).stem]
    for tok in Path(name).stem.split("_"):
        if tok.endswith("C") and tok[:-1].isdigit():
            return float(tok[:-1])
    raise ValueError(name)


def load(path: Path):
    rows = CalamineWorkbook.from_path(str(path)).get_sheet_by_index(0).to_python()
    hdr = [str(h).strip().lower() for h in rows[0]]
    ti = next(i for i, h in enumerate(hdr) if "time" in h)
    # IFrun032 is headed "Time, Signal, Untitled": command, then temperature
    pi = next(i for i, h in enumerate(hdr) if "power" in h or "signal" in h)
    Ti = next((i for i, h in enumerate(hdr) if "temp" in h), 2)
    fi = next((i for i, h in enumerate(hdr) if "flow" in h), None)
    t, p, T, F = [], [], [], []
    for r in rows[1:]:
        if len(r) <= max(ti, pi, Ti) or r[ti] in ("", None):
            continue
        try:
            tv = r[ti].timestamp() if hasattr(r[ti], "timestamp") else float(r[ti])
            pv, Tv = float(r[pi]), float(r[Ti])
        except (TypeError, ValueError):
            continue
        t.append(tv); p.append(pv); T.append(Tv)
        try:
            F.append(float(r[fi]) if fi is not None else np.nan)
        except (TypeError, ValueError, IndexError):
            F.append(np.nan)
    t = np.asarray(t); t = t - t[0]
    return t, np.asarray(p), np.asarray(T), np.asarray(F)


def slope_per_h(t, y):
    th = t / 3600.0
    A = np.vstack([th, np.ones_like(th)]).T
    return float(np.linalg.lstsq(A, y, rcond=None)[0][0])


def stats(t, p, T, F, idx):
    Ts, ps, ts, Fs = T[idx], p[idx], t[idx], F[idx]
    dts = np.diff(ts)
    pm = float(ps.mean())
    return {
        "n": int(len(idx)),
        "T_mean": round(float(Ts.mean()), 3),
        "T_sd": round(float(Ts.std(ddof=1)), 3),
        "T_min": round(float(Ts.min()), 1),
        "T_max": round(float(Ts.max()), 1),
        "P_mean_mA": round(pm, 4),
        "P_sd_mA": round(float(ps.std(ddof=1)), 4),
        "P_drift_pct_per_h": round(100.0 * slope_per_h(ts, ps) / pm, 3),
        "T_drift_C_per_h": round(slope_per_h(ts, Ts), 3),
        "window_h": round(float(ts[-1] - ts[0]) / 3600.0, 3),
        "max_gap_s": round(float(dts.max()), 1) if len(dts) else None,
        "flow_sccm_range": ([round(float(np.nanmin(Fs)), 3), round(float(np.nanmax(Fs)), 3)]
                            if np.isfinite(Fs).any() else None),
    }


def run(path: Path):
    sp = setpoint(path.name)
    t, p, T, F = load(path)
    start = int(np.argmax(T >= sp - BAND))
    end = int(np.nonzero(T >= sp - BAND)[0][-1])
    nob = np.arange(start, end + 1)
    b15 = np.array([i for i in range(start, len(T)) if abs(T[i] - sp) <= BAND])
    b10 = np.array([i for i in range(start, len(T)) if abs(T[i] - sp) <= 10.0])
    return {
        "setpoint_C": sp,
        "start_index": start, "end_index": end,
        "no_band": stats(t, p, T, F, nob),
        "band15": stats(t, p, T, F, b15),
        "band10": stats(t, p, T, F, b10),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True, type=Path)
    a = ap.parse_args()
    out = {"definitions": {
        "no_band": "every reading from the first to the last reading at or above setpoint - 15 C",
        "band15": "readings after first reaching setpoint - 15 C that lie within +/-15 C of the setpoint",
        "band10": "as band15 but within +/-10 C (comparison with the existing SI Table S4 entries)"},
        "runs": {}, "cohorts": {}}
    for cohort, files in COHORTS.items():
        for f in files:
            out["runs"][Path(f).stem] = run(a.data_dir / f)
    for key in ("no_band", "band15"):
        reps = [out["runs"][Path(f).stem][key] for f in COHORTS["repeatability"]]
        means = np.array([r["T_mean"] for r in reps])
        sds = np.array([r["T_sd"] for r in reps]); ns = np.array([r["n"] for r in reps])
        pooled = math.sqrt(float(((ns - 1) * sds ** 2).sum() / (ns - 1).sum()))
        cal = [out["runs"][Path(f).stem][key] for f in COHORTS["operating_curve"]]
        x = np.array([c["P_mean_mA"] for c in cal]); y = np.array([c["T_mean"] for c in cal])
        b, a0 = np.polyfit(x, y, 1)
        r2 = 1 - ((y - (a0 + b * x)) ** 2).sum() / ((y - y.mean()) ** 2).sum()
        out["cohorts"][key] = {
            "repeatability": {"mean_of_means": round(float(means.mean()), 2),
                              "sd_of_means": round(float(means.std(ddof=1)), 2),
                              "min": round(float(means.min()), 1), "max": round(float(means.max()), 1),
                              "pooled_within_sd": round(pooled, 2),
                              "P_range_mA": [round(float(min(r["P_mean_mA"] for r in reps)), 3),
                                             round(float(max(r["P_mean_mA"] for r in reps)), 3)]},
            "operating_curve": {"intercept": round(float(a0), 1), "slope": round(float(b), 1),
                                "r2": round(float(r2), 4),
                                "P_mA": [round(float(v), 3) for v in x],
                                "T_C": [round(float(v), 2) for v in y]},
        }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
