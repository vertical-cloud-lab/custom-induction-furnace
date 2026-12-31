#!/usr/bin/env python3
"""Render compact cross-file tables (geometry, quality, 081 side-by-side, 069 region) from ebsd_metrics.json.

Usage: python3 -E -P make_summary_tables.py ebsd_metrics.json OUT.md
"""
import json
import sys


def f(v, nd=6):
    if v is None:
        return "n/a"
    if isinstance(v, float):
        if v == 0:
            return "0"
        if abs(v) < 1e-3:
            return f"{v:.6g}"
        return f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return str(v)


def fam(hkl: str) -> str:
    """Canonical cubic family label, e.g. '0 -2 2' -> '{220}'."""
    return "{" + "".join(str(v) for v in sorted((abs(int(t)) for t in hkl.split()), reverse=True)) + "}"


def frac(q, key):
    return f"{f(q['frac_' + key])} ({q['count_' + key]})"


R = json.load(open(sys.argv[1]))
files = R["files"]
L = []
L.append("#### A. Geometry and header facts (step sizes / grid dimensions inferred from x,y unless noted)\n")
L.append("| Box path | Grid | XSTEP / YSTEP (um) | NCOLS_ODD / EVEN / NROWS | N points | Mapped area (mm^2) | Phase (indexing hkl) | PC x*, y*, z* | WD (mm) |")
L.append("|---|---|---|---|---|---|---|---|---|")
for r in files:
    g, h = r["grid"], r["header"]
    ph = "; ".join(f"{p.get('MaterialName')} a={p.get('LatticeConstants', '').split()[0]} A "
                   f"({' / '.join(fam(x) for x in p.get('hkl_used_for_indexing', []))})"
                   for p in h["phases"])
    hdr = " (header)" if g["dims_from_header"] else ""
    L.append(f"| `{r['box_path']}` | {g['grid']} | {f(g['xstep_um'])} / {f(g['ystep_um'])}{hdr} | "
             f"{g['ncols_odd']} / {g['ncols_even']} / {g['nrows']}{hdr} | {g['n_points']} | {f(g['mapped_area_mm2'], 8)} | "
             f"{ph} | {', '.join(h['pattern_center_xyz_star'])} | {h['working_distance_mm']} |")

L.append("\n#### B. Indexing-rate proxies and pattern quality, all points (fraction (count))\n")
L.append("| Box path | CI >= 0.1 | CI >= 0.2 | CI < 0 | Unindexed (Euler = 4pi, fit 180) | CI == 0 | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | Fit mean (deg), excl. 4pi | Fit mean (deg), all |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in files:
    q = r["quality_all_points"]
    L.append(f"| `{r['box_path']}` | {frac(q, 'ci_ge_0.1')} | {frac(q, 'ci_ge_0.2')} | {frac(q, 'ci_lt_0')} | "
             f"{frac(q, 'unindexed_4pi')} | {frac(q, 'ci_eq_0')} | {f(q['ci_mean'])} | {f(q['ci_median'])} | "
             f"{f(q['iq_mean'], 3)} | {f(q['iq_median'], 3)} | {f(q['iq_p5'], 3)} | {f(q['iq_p95'], 3)} | "
             f"{f(q['fit_mean_deg_excl_4pi'])} | {f(q['fit_mean_deg'])} |")

# 081 side by side
pair = [r for r in files if "Ni4N5_081" in r["box_path"]]
if len(pair) == 2:
    a, b = pair
    L.append("\n#### C. Ni4N5_081: as-annealed vs. after electropolishing (same specimen)\n")
    L.append(f"| Quantity | As-annealed `{a['box_path']}` | Post-EP `{b['box_path']}` |")
    L.append("|---|---|---|")
    def row(name, fa, fb):
        L.append(f"| {name} | {fa} | {fb} |")
    ga, gb, ha, hb = a["grid"], b["grid"], a["header"], b["header"]
    qa, qb = a["quality_all_points"], b["quality_all_points"]
    row("Grid", ga["grid"], gb["grid"])
    row("XSTEP / YSTEP (um)", f"{f(ga['xstep_um'])} / {f(ga['ystep_um'])}", f"{f(gb['xstep_um'])} / {f(gb['ystep_um'])}")
    row("NCOLS_ODD / EVEN / NROWS", f"{ga['ncols_odd']} / {ga['ncols_even']} / {ga['nrows']}",
        f"{gb['ncols_odd']} / {gb['ncols_even']} / {gb['nrows']}")
    row("Map extent x by y (um)", f"{f(ga['ncols_odd'] * ga['xstep_um'])} x {f(ga['nrows'] * ga['ystep_um'])}",
        f"{f(gb['ncols_odd'] * gb['xstep_um'])} x {f(gb['nrows'] * gb['ystep_um'])}")
    row("N points", ga["n_points"], gb["n_points"])
    row("Mapped area (mm^2)", f(ga["mapped_area_mm2"], 8), f(gb["mapped_area_mm2"], 8))
    row("Phase file used for indexing", f"{ha['phases'][0]['MaterialName']} ({ha['phases'][0]['LatticeConstants'].split()[0]} A)",
        f"{hb['phases'][0]['MaterialName']} ({hb['phases'][0]['LatticeConstants'].split()[0]} A)")
    row("hkl families used for indexing", ", ".join(fam(x) for x in ha["phases"][0]["hkl_used_for_indexing"]),
        ", ".join(fam(x) for x in hb["phases"][0]["hkl_used_for_indexing"]))
    row("PC x*, y*, z*", ", ".join(ha["pattern_center_xyz_star"]), ", ".join(hb["pattern_center_xyz_star"]))
    row("Working distance (mm) / kV", f"{ha['working_distance_mm']} / {ha['sem_voltage_kV']}",
        f"{hb['working_distance_mm']} / {hb['sem_voltage_kV']}")
    for name, key in (("CI >= 0.1", "ci_ge_0.1"), ("CI >= 0.2", "ci_ge_0.2"), ("CI < 0", "ci_lt_0"),
                      ("Unindexed (Euler = 4pi)", "unindexed_4pi"), ("CI == 0", "ci_eq_0")):
        row(name, frac(qa, key), frac(qb, key))
    for name, key, nd in (("CI mean", "ci_mean", 6), ("CI median", "ci_median", 6), ("IQ mean", "iq_mean", 3),
                          ("IQ median", "iq_median", 3), ("IQ p5", "iq_p5", 3), ("IQ p95", "iq_p95", 3),
                          ("Fit mean (deg), excl. 4pi", "fit_mean_deg_excl_4pi", 6),
                          ("Fit mean (deg), CI >= 0.1", "fit_mean_deg_ci_ge_0.1", 6)):
        row(name, f(qa[key], nd), f(qb[key], nd))
    ta, tb = a["iq_trend_along_y"], b["iq_trend_along_y"]
    row("IQ vs y Pearson r", f(ta["pearson_r_iq_vs_y"]), f(tb["pearson_r_iq_vs_y"]))
    for r_, lab in ((a, "As-annealed"), (b, "Post-EP")):
        prof = r_["iq_trend_along_y"]["profile_10_row_segments"]
        L.append(f"\n{lab} profile along y in 10 row segments (y range um: CI>=0.1 fraction, CI mean, IQ mean): " + "; ".join(
            f"{f(p['y_range_um'][0])}-{f(p['y_range_um'][1])}: {f(p['frac_ci_ge_0.1'], 4)}, {f(p['ci_mean'], 4)}, {f(p['iq_mean'], 1)}"
            for p in prof))

# 069 region table
for r in files:
    if "iq_region" not in r:
        continue
    rg = r["iq_region"]
    geo = rg["region_geometry"]
    L.append(f"\n#### D. `{r['box_path']}`: all points vs. IQ-defined region\n")
    L.append(f"Otsu T = {f(rg['otsu_threshold_iq'], 3)} (effectiveness {f(rg['otsu_effectiveness'], 4)}); region = {rg['n_region']} points = "
             f"{f(rg['region_area_mm2'], 6)} mm^2; equivalent-circle diameter {f(geo['equivalent_circle_diameter_um'], 1)} um; "
             f"{f(geo['frac_region_within_equivalent_circle'], 4)} of region points lie inside that circle; region touches map edge: "
             f"{geo['touches_map_edge']}; {f(rg['frac_region_points_with_pointwise_iq_below_T'], 4)} of region points have per-point IQ < T.\n")
    L.append("| Subset | N | CI >= 0.1 | CI >= 0.2 | CI < 0 | Unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | Fit mean excl. 4pi |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for lab, q in (("all points", r["quality_all_points"]), ("inside region (7x7 mean IQ >= T)", rg["inside_region"]),
                   ("outside region", rg["outside_region"]), ("per-point IQ >= T", rg["pointwise_iq_ge_T"])):
        L.append(f"| {lab} | {q['n']} | {frac(q, 'ci_ge_0.1')} | {frac(q, 'ci_ge_0.2')} | {frac(q, 'ci_lt_0')} | "
                 f"{frac(q, 'unindexed_4pi')} | {f(q['ci_mean'])} | {f(q['ci_median'])} | {f(q['iq_mean'], 3)} | "
                 f"{f(q['iq_median'], 3)} | {f(q['iq_p5'], 3)} | {f(q['iq_p95'], 3)} | {f(q['fit_mean_deg_excl_4pi'])} |")
    L.append("\nWindow sensitivity (window: region N, CI >= 0.1, CI mean): " + "; ".join(
        f"{s['window_points']}: {s['n']}, {f(s['frac_ci_ge_0.1'])}, {f(s['ci_mean'])}" for s in rg["sensitivity_window"].values()))

open(sys.argv[2], "w").write("\n".join(L) + "\n")
print("wrote", sys.argv[2])
