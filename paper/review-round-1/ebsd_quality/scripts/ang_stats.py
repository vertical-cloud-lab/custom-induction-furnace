#!/usr/bin/env python3
"""ang_stats.py - EBSD quality metrics from TSL/EDAX OIM ``.ang`` text files.

Standalone (numpy only).  For every ``.ang`` path given it reports

* header facts: grid type, XSTEP/YSTEP, NCOLS_ODD/EVEN, NROWS (taken from the
  header when present, otherwise INFERRED from the x/y columns - OIM DC often
  omits these keys), number of points, mapped area, phase(s) (name, formula,
  symmetry, lattice constants, hkl families flagged "use in indexing"),
  pattern-centre / working distance, and any header text hinting at
  cleanup/processing;
* the assumed column layout and sanity checks of it (standard TSL order
  ``phi1 Phi phi2 x y IQ CI phaseID [SEM signal] [fit]``; extra columns of
  OIM Analysis exports are reported as ``extra<N>``);
* indexing-rate proxies: fraction of points with CI >= 0.1 and >= 0.2, CI < 0,
  CI == 0, CI == -1, mean/median CI; IQ mean/median/5th/95th percentile;
  fit mean/median (all points and CI >= 0.1);
* cleanup diagnostics: share of in-row neighbour pairs with identical CI and
  identical Euler triplets (grain-CI standardization / dilation copy values to
  neighbours, raw OIM DC data almost never repeat them), most common CI values;
* IQ drift along the scan (Pearson r of IQ vs y; first/last 10 % of rows);
* optional ``--region-match`` analysis for masked specimens (see
  ``iq_region``): the specimen region is defined as points whose locally
  averaged IQ (box filter, (2k+1) x (2k+1) grid neighbourhood) is >= an Otsu
  threshold computed on the per-point IQ histogram; stats are reported inside
  and outside that region, plus a per-point IQ >= threshold variant and a
  window-size sensitivity check.

Percentiles use numpy's default linear interpolation.  Fractions are given
together with integer counts so nothing is lost to rounding.

Usage:
    python3 -E -P ang_stats.py [--json OUT.json] [--md OUT.md]
        [--region-match SUBSTR ...] [--region-k K] [--pair A.ang B.ang] FILE.ang ...
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

STD_COLS = ["phi1", "Phi", "phi2", "x", "y", "IQ", "CI", "phase", "sem_signal", "fit"]
HINT_WORDS = ("clean", "dilat", "standard", "neighbo", "ncic", "correlat", "mod", "export",
              "flip", "rotat", "pix", "filter", "partition")


# --------------------------------------------------------------------------- I/O
def read_ang(path: str | Path) -> dict:
    """Parse an .ang file into header lines, header key/values, phases and a data array."""
    text = Path(path).read_bytes().decode("latin-1")
    header, rows = [], []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        (header if s.startswith("#") else rows).append(s)
    if not rows:
        raise ValueError(f"{path}: no data rows")
    widths = np.array([len(r.split()) for r in rows])
    ncol = int(np.bincount(widths).argmax())
    bad = int(np.sum(widths != ncol))
    good_rows = rows if bad == 0 else [r for r, w in zip(rows, widths) if w == ncol]
    data = np.array(" ".join(good_rows).split(), dtype=np.float64).reshape(-1, ncol)

    kv: dict[str, str] = {}
    phases: list[dict] = []
    for h in header:
        body = h.lstrip("#").strip()
        if not body:
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_\- ]*?)\s*:\s*(.*)$", body)  # "KEY: value"
        if m and m.group(1).isupper() or (m and m.group(1) in ("GRID",)):
            kv.setdefault(m.group(1).strip(), m.group(2).strip())
            continue
        if body.startswith("Use Band Widths"):
            kv.setdefault("Use Band Widths", body[len("Use Band Widths"):].strip())
            continue
        parts = body.split(None, 1)
        key, val = parts[0], (parts[1].strip() if len(parts) > 1 else "")
        if key == "Phase":
            phases.append({"Phase": val})
            continue
        if key == "MaterialName" and (not phases or "MaterialName" in phases[-1]):
            phases.append({})
        if key in ("MaterialName", "Formula", "Symmetry", "LatticeConstants", "NumberFamilies"):
            phases[-1][key] = val
        elif key == "hklFamilies":
            v = val.split()
            phases[-1].setdefault("hkl_used_for_indexing", [])
            phases[-1].setdefault("n_hkl_lines", 0)
            phases[-1]["n_hkl_lines"] += 1
            if len(v) >= 4 and v[3] == "1":  # h k l useInIndexing intensity showBands
                phases[-1]["hkl_used_for_indexing"].append(" ".join(v[:3]))
        elif key in ("ElasticConstants", "Categories"):
            continue
        else:
            kv.setdefault(key, val)
    return {"path": str(path), "header": header, "kv": kv, "phases": phases,
            "data": data, "ncol": ncol, "n_malformed_rows": bad}


# ----------------------------------------------------------------------- grid
def infer_grid(x: np.ndarray, y: np.ndarray, kv: dict) -> dict:
    """Infer grid geometry from coordinates and compare with header keys if present."""
    yr = np.round(y, 4)
    uy, row_idx = np.unique(yr, return_inverse=True)
    counts = np.bincount(row_idx)
    nrows = len(uy)
    order_ok = bool(np.all(np.diff(row_idx) >= 0))  # row-major storage
    r0 = np.sort(x[row_idx == 0])
    # full-span estimates (no rounding): (last - first) / (count - 1)
    xstep = float((r0[-1] - r0[0]) / (len(r0) - 1)) if len(r0) > 1 else float("nan")
    ystep = float((y.max() - y.min()) / (nrows - 1)) if nrows > 1 else float("nan")
    ncols_odd = int(counts[0])
    ncols_even = int(counts[1]) if nrows > 1 else ncols_odd
    grid = kv.get("GRID", "").strip() or ("HexGrid" if ncols_odd != ncols_even else "SqrGrid")
    if grid.lower().startswith("hex"):
        n_expected = math.ceil(nrows / 2) * ncols_odd + (nrows // 2) * ncols_even
    else:
        n_expected = nrows * ncols_odd
    # on-grid check: each point within 1e-3 step of row start + k * xstep
    row_start = np.array([x[row_idx == r].min() for r in range(nrows)])
    col_f = (x - row_start[row_idx]) / xstep
    col_idx = np.rint(col_f).astype(int)
    on_grid = float(np.mean(np.abs(col_f - col_idx) < 1e-3))
    same = row_idx[1:] == row_idx[:-1]
    n_out_of_order = int(np.sum(same & (x[1:] < x[:-1])))
    even_offset = float(row_start[1] - row_start[0]) if nrows > 1 else 0.0
    out = {
        "grid": grid, "grid_from_header": "GRID" in kv,
        "xstep_um": xstep, "ystep_um": ystep,
        "ncols_odd": ncols_odd, "ncols_even": ncols_even, "nrows": nrows,
        "n_points": int(len(x)), "n_expected_full_grid": int(n_expected),
        "complete_rows": int(np.sum(counts == np.where(np.arange(nrows) % 2 == 0, ncols_odd, ncols_even))),
        "row_major_order": order_ok, "fraction_points_on_grid": on_grid,
        "n_within_row_out_of_order_steps": n_out_of_order,
        "n_unique_xy": int(len(np.unique(np.round(np.c_[x, y], 4), axis=0))),
        "even_row_x_offset_um": even_offset,
        "hex_ystep_over_xstep": (ystep / xstep) if xstep else float("nan"),
        "x_range_um": [float(x.min()), float(x.max())], "y_range_um": [float(y.min()), float(y.max())],
        "dims_from_header": {k: kv[k] for k in ("XSTEP", "YSTEP", "NCOLS_ODD", "NCOLS_EVEN", "NROWS") if k in kv},
    }
    # header consistency (only when header has the keys)
    chk = {}
    for k, v in (("XSTEP", xstep), ("YSTEP", ystep), ("NCOLS_ODD", ncols_odd),
                 ("NCOLS_EVEN", ncols_even), ("NROWS", nrows)):
        if k in kv:
            try:
                chk[k] = abs(float(kv[k]) - float(v)) < 1e-3 * max(1.0, abs(float(v)))
            except ValueError:
                chk[k] = None
    out["header_matches_inferred"] = chk
    cell = xstep * ystep  # hex: in-row step x row spacing (= s * s*sqrt(3)/2)
    out["cell_area_um2"] = cell
    out["mapped_area_mm2"] = len(x) * cell / 1e6
    out["bbox_area_mm2"] = (max(ncols_odd, ncols_even) * xstep) * (nrows * ystep) / 1e6
    out["_row_idx"], out["_col_idx"] = row_idx, col_idx
    return out


# ---------------------------------------------------------------------- stats
def _f(v):
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else float(v)


def quality_stats(d: np.ndarray, sel: np.ndarray | None = None) -> dict:
    """Indexing-rate proxies and IQ/CI/fit distribution for the selected points."""
    if sel is not None:
        d = d[sel]
    n = len(d)
    if n == 0:
        return {"n": 0}
    iq, ci = d[:, 5], d[:, 6]
    sent = np.isclose(d[:, 0], 4 * np.pi, atol=1e-3)  # OIM 'no solution' marker (Euler = 4*pi)
    out = {"n": int(n), "count_unindexed_4pi": int(sent.sum()), "frac_unindexed_4pi": float(sent.mean())}
    for name, m in (("ci_ge_0.1", ci >= 0.1), ("ci_ge_0.2", ci >= 0.2), ("ci_lt_0", ci < 0),
                    ("ci_eq_0", ci == 0), ("ci_eq_-1", ci == -1)):
        c = int(np.sum(m))
        out[f"count_{name}"] = c
        out[f"frac_{name}"] = c / n
    out.update(ci_mean=float(ci.mean()), ci_median=float(np.median(ci)),
               ci_min=float(ci.min()), ci_max=float(ci.max()),
               iq_mean=float(iq.mean()), iq_median=float(np.median(iq)),
               iq_p5=float(np.percentile(iq, 5)), iq_p95=float(np.percentile(iq, 95)),
               iq_min=float(iq.min()), iq_max=float(iq.max()))
    if d.shape[1] >= 10:
        fit = d[:, 9]
        hi = ci >= 0.1
        out["fit_mean_deg"] = float(fit.mean())
        out["fit_median_deg"] = float(np.median(fit))
        out["fit_mean_deg_ci_ge_0.1"] = _f(fit[hi].mean()) if hi.any() else None
        out["fit_mean_deg_excl_4pi"] = _f(fit[~sent].mean()) if (~sent).any() else None
    if d.shape[1] >= 9:
        out["sem_signal_mean"] = float(d[:, 8].mean())
    return out


def cleanup_diagnostics(d: np.ndarray, row_idx: np.ndarray, col_idx: np.ndarray) -> dict:
    """Neighbour-repetition statistics that reveal OIM cleanup (CI standardization, dilation)."""
    same_row = (row_idx[1:] == row_idx[:-1]) & (col_idx[1:] == col_idx[:-1] + 1)
    ci = d[:, 6]
    both_pos = same_row & (ci[1:] > 0) & (ci[:-1] > 0)
    eul_eq = np.all(d[1:, 0:3] == d[:-1, 0:3], axis=1)
    vals, cnt = np.unique(ci, return_counts=True)
    top = np.argsort(cnt)[::-1][:5]
    n_pairs = int(both_pos.sum())
    return {
        "n_inrow_pairs_both_ci_gt_0": n_pairs,
        "frac_pairs_identical_ci": (float(np.mean((ci[1:] == ci[:-1])[both_pos])) if n_pairs else None),
        "frac_pairs_identical_euler": (float(np.mean(eul_eq[both_pos])) if n_pairs else None),
        "n_distinct_ci_values": int(len(vals)),
        "top5_ci_values": [[float(vals[i]), int(cnt[i]), float(cnt[i] / len(ci))] for i in top],
        "n_euler_4pi_sentinel": int(np.sum(np.isclose(d[:, 0], 4 * np.pi, atol=1e-3))),
    }


def sanity(d: np.ndarray) -> dict:
    sent = np.isclose(d[:, 0], 4 * np.pi, atol=1e-3)
    e = d[~sent]
    ci_pos = np.unique(d[:, 6][d[:, 6] >= 0])
    quantum = None
    for nq in range(1, 201):  # smallest N with every CI >= 0 within 6e-4 of k/N (3-decimal rounding)
        if np.all(np.abs(ci_pos * nq - np.rint(ci_pos * nq)) <= 6e-4 * nq):
            quantum = nq
            break
    out = {
        "n_euler_4pi_sentinel": int(sent.sum()),
        "sentinel_ci_values": [float(v) for v in np.unique(d[sent, 6])],
        "sentinel_fit_values": [float(v) for v in np.unique(d[sent, 9])] if d.shape[1] >= 10 else None,
        "euler_within_bounds_excl_sentinel": bool(len(e) == 0 or (e[:, 0].min() >= 0 and e[:, 0].max() <= 2 * np.pi + 1e-4
                                                  and e[:, 1].min() >= 0 and e[:, 1].max() <= np.pi + 1e-4
                                                  and e[:, 2].min() >= 0 and e[:, 2].max() <= 2 * np.pi + 1e-4)),
        "ci_quantum_denominator": quantum,
        "phi1_range": [float(d[:, 0].min()), float(d[:, 0].max())],
        "Phi_range": [float(d[:, 1].min()), float(d[:, 1].max())],
        "phi2_range": [float(d[:, 2].min()), float(d[:, 2].max())],
        "euler_within_bounds": bool(d[:, 0].min() >= 0 and d[:, 0].max() <= 2 * np.pi + 1e-4
                                    and d[:, 1].min() >= 0 and d[:, 1].max() <= np.pi + 1e-4
                                    and d[:, 2].min() >= 0 and d[:, 2].max() <= 2 * np.pi + 1e-4),
        "ci_within_minus1_1": bool(d[:, 6].min() >= -1 and d[:, 6].max() <= 1),
        "iq_nonnegative": bool(d[:, 5].min() >= 0),
        "phase_ids": {str(int(k)): int(v) for k, v in zip(*np.unique(d[:, 7], return_counts=True))},
    }
    if d.shape[1] >= 9:
        u = np.unique(d[:, 8])
        out["sem_signal_distinct_values"] = [float(v) for v in u[:10]] + (["..."] if len(u) > 10 else [])
    if d.shape[1] >= 10:
        out["fit_range_deg"] = [float(d[:, 9].min()), float(d[:, 9].max())]
    for j in range(10, d.shape[1]):
        col = d[:, j]
        out[f"extra{j + 1}_all_zero"] = bool(np.all(col == 0))
        out[f"extra{j + 1}_range"] = [float(col.min()), float(col.max())]
    return out


def iq_trend(d: np.ndarray, row_idx: np.ndarray) -> dict:
    y, iq = d[:, 4], d[:, 5]
    nrows = int(row_idx.max()) + 1
    row_mean = np.bincount(row_idx, weights=iq) / np.bincount(row_idx)
    k = max(1, nrows // 10)
    r = float(np.corrcoef(y, iq)[0, 1]) if np.ptp(y) > 0 else None
    seg = np.minimum((row_idx * 10) // nrows, 9)
    prof = []
    for sgi in range(10):
        m = seg == sgi
        prof.append({"segment": sgi, "y_range_um": [float(y[m].min()), float(y[m].max())], "n": int(m.sum()),
                     "frac_ci_ge_0.1": float(np.mean(d[m, 6] >= 0.1)), "ci_mean": float(d[m, 6].mean()),
                     "iq_mean": float(iq[m].mean())})
    return {"pearson_r_iq_vs_y": r, "iq_mean_first_10pct_rows": float(row_mean[:k].mean()),
            "iq_mean_last_10pct_rows": float(row_mean[-k:].mean()), "rows_per_10pct": k,
            "profile_10_row_segments": prof}


# --------------------------------------------------------------- region (mask)
def otsu(values: np.ndarray, bins: int = 256) -> tuple[float, float]:
    """Otsu threshold and effectiveness (between-class / total variance)."""
    h, e = np.histogram(values, bins=bins)
    c = (e[:-1] + e[1:]) / 2
    p = h / h.sum()
    w0 = np.cumsum(p)
    mu = np.cumsum(p * c)
    mt = mu[-1]
    with np.errstate(divide="ignore", invalid="ignore"):
        sb = (mt * w0 - mu) ** 2 / (w0 * (1 - w0))
    sb = np.nan_to_num(sb)
    i = int(np.argmax(sb))
    var_t = float(np.sum(p * (c - mt) ** 2))  # total variance of the binned histogram
    return float(e[i + 1]), float(sb[i] / var_t)


def box_mean(img: np.ndarray, k: int) -> np.ndarray:
    """NaN-aware (2k+1)x(2k+1) moving mean via summed-area tables."""
    v = np.nan_to_num(img)
    m = (~np.isnan(img)).astype(float)
    def sat(a):
        s = np.zeros((a.shape[0] + 1, a.shape[1] + 1))
        s[1:, 1:] = a.cumsum(0).cumsum(1)
        return s
    sv, sm = sat(v), sat(m)
    R, C = img.shape
    r0 = np.clip(np.arange(R) - k, 0, R); r1 = np.clip(np.arange(R) + k + 1, 0, R)
    c0 = np.clip(np.arange(C) - k, 0, C); c1 = np.clip(np.arange(C) + k + 1, 0, C)
    def win(s):
        return s[r1][:, c1] - s[r0][:, c1] - s[r1][:, c0] + s[r0][:, c0]
    with np.errstate(invalid="ignore", divide="ignore"):
        return win(sv) / win(sm)


def region_analysis(d, row_idx, col_idx, cell_um2, k=3, ks_sens=(1, 2, 5, 8)) -> dict:
    iq = d[:, 5]
    thr, eff = otsu(iq)
    R, C = int(row_idx.max()) + 1, int(col_idx.max()) + 1
    img = np.full((R, C), np.nan)
    img[row_idx, col_idx] = iq
    def region(kk):
        sm = box_mean(img, kk)
        return sm[row_idx, col_idx] >= thr
    reg = region(k)
    per_point = iq >= thr
    sens = {}
    for kk in ks_sens:
        rr = region(kk)
        st = quality_stats(d, rr)
        sens[f"k={kk}"] = {"window_points": f"{2*kk+1}x{2*kk+1}", "n": st["n"],
                           "frac_ci_ge_0.1": st.get("frac_ci_ge_0.1"), "ci_mean": st.get("ci_mean")}
    xr, yr = d[reg, 3], d[reg, 4]
    cx, cy = float(xr.mean()), float(yr.mean())
    deq = 2 * math.sqrt(reg.sum() * cell_um2 / math.pi)
    inside_circle = float(np.mean(np.hypot(xr - cx, yr - cy) <= deq / 2)) if reg.any() else None
    geom = {"centroid_um": [cx, cy], "equivalent_circle_diameter_um": deq,
            "frac_region_within_equivalent_circle": inside_circle,
            "x_extent_um": [float(xr.min()), float(xr.max())], "y_extent_um": [float(yr.min()), float(yr.max())],
            "touches_map_edge": bool(xr.min() <= d[:, 3].min() or xr.max() >= d[:, 3].max()
                                     or yr.min() <= d[:, 4].min() or yr.max() >= d[:, 4].max())}
    return {
        "region_geometry": geom,
        "criterion": (f"Otsu threshold T on per-point IQ (256-bin histogram); specimen region = points whose "
                      f"mean IQ over the {2*k+1}x{2*k+1} grid neighbourhood (NaN-aware box filter) is >= T"),
        "otsu_threshold_iq": thr, "otsu_effectiveness": eff, "k": k,
        "n_region": int(reg.sum()), "region_area_mm2": float(reg.sum() * cell_um2 / 1e6),
        "frac_region_points_with_pointwise_iq_below_T": float(np.mean(iq[reg] < thr)) if reg.any() else None,
        "inside_region": quality_stats(d, reg),
        "outside_region": quality_stats(d, ~reg),
        "pointwise_iq_ge_T": quality_stats(d, per_point),
        "sensitivity_window": sens,
    }


# --------------------------------------------------------------------- driver
def analyse(path: str, region: bool, k: int) -> dict:
    a = read_ang(path)
    d = a["data"]
    cols = STD_COLS[: min(a["ncol"], 10)] + [f"extra{j + 1}" for j in range(10, a["ncol"])]
    g = infer_grid(d[:, 3], d[:, 4], a["kv"])
    row_idx, col_idx = g.pop("_row_idx"), g.pop("_col_idx")
    hints = [h.strip() for h in a["header"] if any(w in h.lower() for w in HINT_WORDS)
             and "hklfamilies" not in h.lower()]
    res = {
        "file": path,
        "header": {
            "n_header_lines": len(a["header"]),
            "phases": a["phases"],
            "pattern_center_xyz_star": [a["kv"].get("x-star"), a["kv"].get("y-star"), a["kv"].get("z-star")],
            "working_distance_mm": a["kv"].get("WorkingDistance"),
            "sem_voltage_kV": a["kv"].get("SEMVoltage"),
            "interplanar_tolerance": a["kv"].get("InterplanarTolerance"),
            "ci_calc_method": a["kv"].get("CI_CalcMethod"),
            "use_band_widths": a["kv"].get("Use Band Widths"),
            "operator": a["kv"].get("OPERATOR"), "sampleid": a["kv"].get("SAMPLEID"),
            "scanid": a["kv"].get("SCANID"),
            "processing_hint_lines": hints,
        },
        "columns_assumed": cols, "n_columns": a["ncol"], "n_malformed_rows": a["n_malformed_rows"],
        "grid": g,
        "sanity": sanity(d),
        "quality_all_points": quality_stats(d),
        "cleanup_diagnostics": cleanup_diagnostics(d, row_idx, col_idx),
        "iq_trend_along_y": iq_trend(d, row_idx),
    }
    if region:
        res["iq_region"] = region_analysis(d, row_idx, col_idx, g["cell_area_um2"], k=k)
    return res


def compare(a_path: str, b_path: str) -> dict:
    """Column-wise comparison of two scans of identical geometry (e.g. raw vs OIM export)."""
    A, B = read_ang(a_path)["data"], read_ang(b_path)["data"]
    out = {"a": a_path, "b": b_path, "n_a": len(A), "n_b": len(B)}
    if len(A) != len(B):
        return out
    for j, name in enumerate(STD_COLS[: min(A.shape[1], B.shape[1], 10)]):
        diff = np.abs(A[:, j] - B[:, j])
        out[name] = {"max_abs_diff": float(diff.max()), "n_differing": int(np.sum(diff > 0))}
    ia, ib = np.lexsort((A[:, 3], A[:, 4])), np.lexsort((B[:, 3], B[:, 4]))  # sort by y, then x
    As, Bs = A[ia], B[ib]
    srt = {}
    for j, name in enumerate(STD_COLS[: min(A.shape[1], B.shape[1], 10)]):
        diff = np.abs(As[:, j] - Bs[:, j])
        srt[name] = {"max_abs_diff": float(diff.max()), "n_differing": int(np.sum(diff > 0))}
    sent = np.isclose(As[:, 0], 4 * np.pi, atol=1e-3)
    ci_d = As[:, 6] != Bs[:, 6]
    srt["CI_differences_all_at_4pi_points_set_to_-1_in_b"] = bool(np.all(sent[ci_d]) and np.all(Bs[ci_d, 6] == -1))
    out["after_sort_by_y_then_x"] = srt
    return out


# ------------------------------------------------------------------- markdown
def fmt(v, nd=6):
    if v is None:
        return "n/a"
    if isinstance(v, float):
        if v == 0:
            return "0"
        if abs(v) < 1e-3 or abs(v) >= 1e6:
            return f"{v:.6g}"
        return f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return str(v)


def md_rows(r: dict, q: dict) -> list[tuple[str, str]]:
    g, h = r["grid"], r["header"]
    ph = "; ".join(f"{p.get('MaterialName','?')} ({p.get('Formula','?')}), sym {p.get('Symmetry','?')}, "
                   f"a={p.get('LatticeConstants','?').split()[0]} A, indexing hkl: "
                   f"{', '.join(p.get('hkl_used_for_indexing', []))}" for p in h["phases"])
    hdr_dims = g["dims_from_header"]
    src = "header" if hdr_dims else "inferred from x/y (absent from header)"
    rows = [
        ("Grid", f"{g['grid']} (GRID key {'present' if g['grid_from_header'] else 'absent'})"),
        (f"XSTEP / YSTEP (um) [{src}]", f"{fmt(g['xstep_um'])} / {fmt(g['ystep_um'])}"),
        ("NCOLS_ODD / NCOLS_EVEN / NROWS", f"{g['ncols_odd']} / {g['ncols_even']} / {g['nrows']}"),
        ("Data points (expected for full grid)", f"{g['n_points']} ({g['n_expected_full_grid']})"),
        ("Mapped area, N x cell (mm^2)", fmt(g["mapped_area_mm2"], 8)),
        ("Map extent x by y (um)", f"{fmt(g['ncols_odd'] * g['xstep_um'])} x {fmt(g['nrows'] * g['ystep_um'])}"),
        ("Phase(s)", ph),
        ("PC x*, y*, z* / WD (mm) / kV", f"{', '.join(map(str, h['pattern_center_xyz_star']))} / "
                                          f"{h['working_distance_mm']} / {h['sem_voltage_kV']}"),
        ("Columns", " ".join(r["columns_assumed"])),
        ("N", str(q["n"])),
        ("CI >= 0.1", f"{fmt(q['frac_ci_ge_0.1'])} ({q['count_ci_ge_0.1']})"),
        ("CI >= 0.2", f"{fmt(q['frac_ci_ge_0.2'])} ({q['count_ci_ge_0.2']})"),
        ("CI < 0", f"{fmt(q['frac_ci_lt_0'])} ({q['count_ci_lt_0']})"),
        ("CI == 0", f"{fmt(q['frac_ci_eq_0'])} ({q['count_ci_eq_0']})"),
        ("Unindexed, Euler = 4pi marker (fit 180)", f"{fmt(q['frac_unindexed_4pi'])} ({q['count_unindexed_4pi']})"),
        ("CI mean / median", f"{fmt(q['ci_mean'])} / {fmt(q['ci_median'])}"),
        ("IQ mean / median", f"{fmt(q['iq_mean'], 3)} / {fmt(q['iq_median'], 3)}"),
        ("IQ p5 / p95", f"{fmt(q['iq_p5'], 3)} / {fmt(q['iq_p95'], 3)}"),
        ("Fit mean (deg): all / excl. 4pi / CI>=0.1",
         f"{fmt(q.get('fit_mean_deg'))} / {fmt(q.get('fit_mean_deg_excl_4pi'))} / {fmt(q.get('fit_mean_deg_ci_ge_0.1'))}"),
        ("CI quantum (CI values are k/N)", f"N = {r['sanity']['ci_quantum_denominator']}"),
    ]
    c = r["cleanup_diagnostics"]
    rows.append(("Identical-CI / identical-Euler in-row neighbour pairs (CI>0)",
                 f"{fmt(c['frac_pairs_identical_ci'])} / {fmt(c['frac_pairs_identical_euler'])}"))
    t = r["iq_trend_along_y"]
    rows.append(("IQ vs y: Pearson r; mean IQ first / last 10% rows",
                 f"{fmt(t['pearson_r_iq_vs_y'])}; {fmt(t['iq_mean_first_10pct_rows'], 3)} / "
                 f"{fmt(t['iq_mean_last_10pct_rows'], 3)}"))
    return rows


def to_markdown(results: list[dict]) -> str:
    out = []
    for r in results:
        out.append(f"### `{r['box_path'] if 'box_path' in r else r['file']}`\n")
        out.append("| Quantity | Value |\n|---|---|")
        out += [f"| {a} | {b} |" for a, b in md_rows(r, r["quality_all_points"])]
        if "iq_region" in r:
            rg = r["iq_region"]
            out.append(f"\nRegion criterion: {rg['criterion']}. T = {fmt(rg['otsu_threshold_iq'], 3)}, "
                       f"Otsu effectiveness = {fmt(rg['otsu_effectiveness'], 4)}; region = {rg['n_region']} points "
                       f"({fmt(rg['region_area_mm2'], 6)} mm^2).\n")
            out.append("| Subset | N | CI>=0.1 | CI>=0.2 | CI<0 | unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | fit mean (excl. 4pi) |")
            out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
            for lab, q in (("all points", r["quality_all_points"]), ("inside region", rg["inside_region"]),
                           ("outside region", rg["outside_region"]), ("per-point IQ >= T", rg["pointwise_iq_ge_T"])):
                out.append(f"| {lab} | {q['n']} | {fmt(q['frac_ci_ge_0.1'])} | {fmt(q['frac_ci_ge_0.2'])} | "
                           f"{fmt(q['frac_ci_lt_0'])} | {fmt(q['frac_unindexed_4pi'])} | {fmt(q['ci_mean'])} | "
                           f"{fmt(q['ci_median'])} | {fmt(q['iq_mean'], 3)} | {fmt(q['iq_median'], 3)} | "
                           f"{fmt(q['iq_p5'], 3)} | {fmt(q['iq_p95'], 3)} | {fmt(q.get('fit_mean_deg_excl_4pi'))} |")
            out.append("\nWindow sensitivity (inside-region N, CI>=0.1, CI mean): " + "; ".join(
                f"{s['window_points']}: {s['n']}, {fmt(s['frac_ci_ge_0.1'])}, {fmt(s['ci_mean'])}"
                for s in rg["sensitivity_window"].values()))
        out.append("")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", help="write all results to this JSON file")
    ap.add_argument("--md", help="write per-file markdown tables to this file")
    ap.add_argument("--region-match", action="append", default=[],
                    help="run the IQ-region (mask) analysis for files whose path contains this substring")
    ap.add_argument("--region-k", type=int, default=3, help="box-filter half width in grid points (default 3)")
    ap.add_argument("--pair", nargs=2, action="append", default=[], metavar=("A", "B"),
                    help="column-wise comparison of two same-geometry scans")
    ap.add_argument("--strip-prefix", default="", help="prefix removed from paths to give the Box path")
    ap.add_argument("--manifest", help="box_fetch.py manifest; matching provenance is attached per file")
    args = ap.parse_args()

    results = []
    for f in args.files:
        r = analyse(f, any(s in f for s in args.region_match), args.region_k)
        if args.strip_prefix and f.startswith(args.strip_prefix):
            r["box_path"] = f[len(args.strip_prefix):].lstrip("/")
        q, g = r["quality_all_points"], r["grid"]
        print(f"{r.get('box_path', f)}: {g['grid']} step {g['xstep_um']:.6g}/{g['ystep_um']:.6g} um, "
              f"{g['ncols_odd']}/{g['ncols_even']} x {g['nrows']}, N={q['n']}, area={g['mapped_area_mm2']:.8g} mm2, "
              f"CI>=0.1 {q['frac_ci_ge_0.1']:.6f}, CI>=0.2 {q['frac_ci_ge_0.2']:.6f}, CI<0 {q['frac_ci_lt_0']:.6f}, "
              f"CI mean {q['ci_mean']:.6f} median {q['ci_median']:.3f}, IQ mean {q['iq_mean']:.3f} "
              f"median {q['iq_median']:.3f} p5 {q['iq_p5']:.3f} p95 {q['iq_p95']:.3f}, "
              f"fit {q.get('fit_mean_deg', float('nan')):.6f}")
        results.append(r)
    if args.manifest:
        man = json.loads(Path(args.manifest).read_text())
        by_local = {m.get("local_path"): m for m in man.get("files", [])}
        for r in results:
            m = by_local.get(str(Path(r["file"]).resolve()))
            if m:
                r["provenance"] = {k: m.get(k) for k in ("box_path", "file_id", "folder_id", "listed_size",
                                                          "downloaded_size", "sha256", "listing_page")}
                r["provenance"]["shared_link"] = man.get("shared_link")
                r["provenance"]["fetched_utc"] = man.get("fetched_utc")
    pairs = [compare(a, b) for a, b in args.pair]
    for p in pairs:
        print("pair:", json.dumps(p))
    if args.json:
        Path(args.json).write_text(json.dumps({"files": results, "pair_comparisons": pairs}, indent=2))
    if args.md:
        Path(args.md).write_text(to_markdown(results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
