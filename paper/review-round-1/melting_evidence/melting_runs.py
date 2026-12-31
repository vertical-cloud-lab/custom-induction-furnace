#!/usr/bin/env python3
"""Peak and soak readings of the nickel runs whose notes bear on melting.

Round-1 revision (PR 21, S. Baird's request of 2026-12-31, item 2; R1.2,
R2.1, A4). For each run, reads the raw LabVIEW .xlsx log (columns Time,
Power Control (mA), Temperature (deg C)[, Flow-rate]) with a loader adapted
from ../soak_statistics/soak_stats.py and reports:

  peak_C           highest logged reading of the run
  setpoint_C       from the file name ("_1300C_"), or None
  soak_min         minutes from the first to the last reading at or above
                   setpoint - 15 C (None without a setpoint)
  soak_median_C    median reading over that window
  min_above_1329   minutes with the reading at or above 1329 C (the Ni-C
                   eutectic; see README.md)
  date             first logged timestamp (UTC as stored by LabVIEW/Excel)

Some early logs mix local time and UTC from row to row, and some keep the
date of the first reading past midnight; load() repairs both (see there). Logs headed "Time, Untitled, Untitled 1" (IFrun030)
hold the command and the temperature in that order, as in IFrun032.

The logs come from two places: runs mirrored on main (docs/data_log/) and
runs whose logs exist only in the lab's public Box share (same folder
layout; fetched with ../ebsd_quality/scripts/box_fetch.py, SHA-256 in
box_fetch_manifest.json).

Usage:
    git worktree add /tmp/main origin/main
    python3 melting_runs.py --main-dir /tmp/main/docs/data_log \
        --box-dir /tmp/boxdata/data_log > melting_runs.json
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import warnings
import datetime as dt
from pathlib import Path

import numpy as np
from python_calamine import CalamineWorkbook

HERE = Path(__file__).resolve().parent

# (folder/file, where the log lives)
def load(path: Path):
    """Time (s from the first reading), command (mA) and reading (deg C)."""
    rows = CalamineWorkbook.from_path(str(path)).get_sheet_by_index(0).to_python()
    hdr = [str(h).strip().lower() for h in rows[0]]
    ti = next(i for i, h in enumerate(hdr) if "time" in h)
    pi = next((i for i, h in enumerate(hdr) if "power" in h or "signal" in h), 1)
    Ti = next((i for i, h in enumerate(hdr) if "temp" in h), 2)
    t, p, T = [], [], []
    for r in rows[1:]:
        if len(r) <= max(ti, pi, Ti) or r[ti] in ("", None):
            continue
        try:
            tv = r[ti].timestamp() if hasattr(r[ti], "timestamp") else float(r[ti])
            pv, Tv = float(r[pi]), float(r[Ti])
        except (TypeError, ValueError):
            continue
        t.append(tv); p.append(pv); T.append(Tv)
    t = np.asarray(t, dtype=float)
    # Repair the time base: some early logs mix local time (UTC-7) with UTC
    # from row to row (steps within 300 s of +/-25 200 s), and some keep the
    # date of the first reading past midnight (steps below -43 200 s). Only
    # steps that match those signatures are shifted; real gaps are kept.
    tc = t.copy()
    for i in range(1, len(t)):
        x = t[i]
        if x - tc[i - 1] < -43200.0:
            x += 86400.0
        dd = x - tc[i - 1]
        if abs(dd - 25200.0) < 300.0:
            x -= 25200.0
        elif abs(dd + 25200.0) < 300.0:
            x += 25200.0
        tc[i] = x
    return tc - tc[0], np.asarray(p), np.asarray(T)


RUNS = [
    ("IFrun001-020/IFrun014_Ni4N5_009.xlsx", "box"),
    ("IFrun001-020/IFrun018_Ni4N5_011.xlsx", "main"),
    ("IFrun001-020/IFrun019_Ni4N5_012.xlsx", "main"),
    ("IFrun001-020/IFrun020_Ni4N5_013.xlsx", "main"),
    ("IFrun021-040/IFrun021_Ni4N5_014_1300C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun022_Ni4N5_015_1300C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun023_Ni4N5_016_1350C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun025_Ni4N5_017_1350C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun026_Ni4N5_018_1350C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun027_Ni4N5_019_1350C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun030_Ni4N5_020_1350C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun031_Ni4N5_021_1400C_1h.xlsx", "box"),
    ("IFrun021-040/IFrun032_Ni4N5_022_1400C_10min.xlsx", "main"),
    ("IFrun021-040/IFrun033_Ni4N5_023_1400C_5min.xlsx", "box"),
    ("IFrun021-040/IFrun034_Ni4N5_024_1400C_5min.xlsx", "main"),
    ("IFrun021-040/IFrun036_crucible_1100C_5min.xlsx", "main"),
    ("IFrun021-040/IFrun037_crucible_1100C_5min.xlsx", "main"),
    ("IFrun021-040/IFrun038_Ni4N5_025_1300C_1h.xlsx", "main"),
    ("IFrun041-060/IFrun044_Ni4N5_030_1200C_12h.xlsx", "box"),
    ("IFrun041-060/IFrun045_Ni4N5_030_1300C_1h.xlsx", "box"),
    ("IFrun041-060/IFrun046_Ni4N5_031_1300C_1h.xlsx", "box"),
    ("IFrun041-060/IFrun047_Ni4N5_032_1300C_1h.xlsx", "box"),
    ("IFrun041-060/IFrun054_Ni4N5_042,044_1200C_12h.xlsx", "main"),
    ("IFrun061-080/IFrun061_Ni4N5_058,059_1200C_4h.xlsx", "box"),
    ("IFrun061-080/IFrun066_Ni4N5_068,069_1300C_12h.xlsx", "box"),
    ("IFrun061-080/IFrun067_Ni4N5_070,071_1350C_12h.xlsx", "box"),
    ("IFrun061-080/IFrun070_Ni4N5_075,076_1300C_12h.xlsx", "box"),
    ("IFrun061-080/IFrun071_Ni4N5_077,078_1350C_12h.xlsx", "main"),
    ("IFrun061-080/IFrun072_Ni4N5_079,080_1400C_12h.xlsx", "main"),
    ("IFrun061-080/IFrun079_Ni4N5_084_1300C_12h.xlsx", "main"),
    ("IFrun061-080/IFrun080_Ni200_017_1325C_40h.xlsx", "main"),
    ("IFrun081-100/IFrun081_Ni200_015_1325C_20h.xlsx", "main"),
    ("IFrun081-100/IFrun082_Ni4N5_081_1300C_20h.xlsx", "main"),
    ("IFrun081-100/IFrun083_Ni4N5_083_1300C_20h.xlsx", "main"),
    ("IFrun081-100/IFrun084_Ni4N5_086_1300C_20h.xlsx", "main"),
]
EUTECTIC_C = 1329.0
warnings.filterwarnings("ignore", category=DeprecationWarning)


def first_timestamp(path: Path):
    rows = CalamineWorkbook.from_path(str(path)).get_sheet_by_index(0).to_python()
    for r in rows[1:]:
        if r and hasattr(r[0], "isoformat"):
            return r[0].isoformat()
    return None


# Setpoints of runs whose file names carry none, from their notes:
# IFrun018 "Heated to 1300 C"; IFrun020 file IFrun020_..._1250C_1h.txt;
# IFrun019 "Heating to 1200 C". IFrun014's notes give only the lid reading
# ("~1200 C"), so 1200 C is used as a nominal value for its window.
SETPOINT_OVERRIDE = {"IFrun014": 1200.0, "IFrun018": 1300.0, "IFrun019": 1200.0, "IFrun020": 1250.0}


def setpoint_or_none(name: str):
    run = Path(name).stem.split("_")[0]
    if run in SETPOINT_OVERRIDE:
        return SETPOINT_OVERRIDE[run]
    for tok in Path(name).stem.split("_"):
        if tok.endswith("C") and tok[:-1].isdigit():
            return float(tok[:-1])
    return None


def analyse(path: Path) -> dict:
    t, p, T = load(path)
    sp = setpoint_or_none(path.name)
    dts = np.diff(t, append=t[-1])
    out = {
        "n_readings": int(len(T)),
        "date": first_timestamp(path),
        "peak_C": round(float(T.max()), 1),
        "peak_time_h": round(float(t[int(T.argmax())]) / 3600.0, 3),
        "max_command_mA": round(float(p.max()), 3),
        "setpoint_C": sp,
        "min_above_1329": round(float(dts[T >= EUTECTIC_C].sum()) / 60.0, 1),
        "logged_h": round(float(t[-1]) / 3600.0, 2),
    }
    if sp is not None and (T >= sp - 15).any():
        idx = np.nonzero(T >= sp - 15)[0]
        s, e = idx[0], idx[-1]
        out["soak_min"] = round(float(t[e] - t[s]) / 60.0, 1)
        out["soak_median_C"] = round(float(np.median(T[s:e + 1])), 1)
    else:
        out["soak_min"] = None
        out["soak_median_C"] = None
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--main-dir", type=Path, required=True)
    ap.add_argument("--box-dir", type=Path, required=True)
    a = ap.parse_args()
    res = {"eutectic_C": EUTECTIC_C, "runs": {}}
    for rel, where in RUNS:
        path = (a.main_dir if where == "main" else a.box_dir) / rel
        rec = {"log": rel, "source": "main (docs/data_log/)" if where == "main" else "Box share (data_log/)"}
        try:
            rec.update(analyse(path))
        except Exception as exc:  # noqa: BLE001
            rec["error"] = f"{type(exc).__name__}: {exc}"
        res["runs"][Path(rel).stem.split("_")[0]] = rec
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
