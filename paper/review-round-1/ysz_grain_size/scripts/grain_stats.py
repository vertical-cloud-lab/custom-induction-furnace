#!/usr/bin/env python3
"""Grain-size statistics for the two segmented YSZ micrographs.

Reads ``results/<key>_labels.npz`` (from ``segment.py``),
``results/calibration.json`` (from ``calibrate.py``) and the hand
exclusions in ``corrections/<key>_corrections.json``.

Per grain: area and equivalent-circle diameter, ECD = sqrt(4 A / pi).
A grain is left out of the statistics when it touches the image border
(its true size is unknown), touches one of the white label boxes that hide
part of the micrograph, or lies in a region excluded by hand.

Cross-check, Heyn lineal intercept (ASTM E112): a systematic grid of
horizontal and vertical test lines; P = number of grain-boundary crossings
(label changes) on the parts of each line outside the label boxes and the
hand-excluded regions; mean lineal intercept = L / P. The same count is made
along the operator's own red measurement lines (end points from the
calibration step), to see which size definition reproduces the values in
the laboratory record.

Outputs: ``results/<key>_grains.csv``, ``results/<key>_intercepts.csv``,
``results/summary.json``, ``figures/<key>_overlay.jpg`` and
``figures/ysz_grain_size_histograms.png``; with ``--paper`` also
``paper/figures/fig_ysz_grain_stats.png`` (SI figure).
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
from scipy import stats as sstats
from skimage import segmentation

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK, RESULTS, FIGS, CORR = (ROOT / d for d in ("work", "results", "figures", "corrections"))
PAPER_FIGS = ROOT.parent.parent / "figures"
sys.path.insert(0, str(HERE))
from calibrate import white_box_mask  # noqa: E402

COND = {
    "p13": {"label": "2000 °C, 24 h (31 Jan 2024)", "short": "2000 °C / 24 h",
            "grid_px": 150, "color": "#257de0"},
    "p14": {"label": "2500 °C, 45 min (11 Mar 2024)", "short": "2500 °C / 45 min",
            "grid_px": 100, "color": "#f47230"},
}
RNG = np.random.default_rng(20261229)
N_BOOT = 10000
MENDELSON = 1.56  # mean grain size = 1.56 x mean lineal intercept (space-filling tetrakaidecahedra)


def load(key):
    lab = np.load(RESULTS / f"{key}_labels.npz")["labels"]
    rgb = np.asarray(Image.open(WORK / f"{key}.png").convert("RGB"))
    cal = json.loads((RESULTS / "calibration.json").read_text())[key]
    corr_p = CORR / f"{key}_corrections.json"
    corr = json.loads(corr_p.read_text()) if corr_p.exists() else {}
    return lab, rgb, cal, corr


def grain_table(lab, rgb, cal, corr):
    um = cal["um_per_px"]
    H, W = lab.shape
    boxes = ndi.binary_dilation(white_box_mask(rgb), iterations=3)
    excluded_ids = {int(lab[int(y), int(x)]) for x, y in corr.get("exclude", [])}
    ids = np.arange(1, lab.max() + 1)
    area = ndi.sum(np.ones_like(lab), lab, index=ids)
    cy, cx = np.array(ndi.center_of_mass(np.ones_like(lab), lab, ids)).T
    objs = ndi.find_objects(lab)
    on_box = set(np.unique(lab[boxes]).tolist())
    rows = []
    for i, gid in enumerate(ids):
        sl = objs[gid - 1]
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        edge = y0 == 0 or x0 == 0 or y1 == H or x1 == W
        rows.append({
            "grain_id": int(gid),
            "area_px": int(area[i]),
            "area_um2": float(area[i] * um**2),
            "ecd_um": float(np.sqrt(4 * area[i] / np.pi) * um),
            "centroid_x_px": round(float(cx[i]), 1),
            "centroid_y_px": round(float(cy[i]), 1),
            "bbox_w_px": int(x1 - x0), "bbox_h_px": int(y1 - y0),
            "touches_edge": bool(edge),
            "touches_label_box": bool(gid in on_box),
            "excluded_by_hand": bool(gid in excluded_ids),
        })
    for r in rows:
        r["included"] = not (r["touches_edge"] or r["touches_label_box"] or r["excluded_by_hand"])
    return rows


def boot_ci(x, fn, n=N_BOOT):
    idx = RNG.integers(0, len(x), size=(n, len(x)))
    vals = fn(x[idx], axis=1)
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def summarize(rows, cal, shape):
    d = np.array([r["ecd_um"] for r in rows if r["included"]])
    n = len(d)
    H, W = shape
    inc = [r for r in rows if r["included"]]
    # Miles-Lantuejoul weights: correct the size bias of dropping edge grains
    w = np.array([(W * H) / ((W - r["bbox_w_px"]) * (H - r["bbox_h_px"])) for r in inc])
    log_d = np.log(d)
    return {
        "n_regions": len(rows),
        "n_included": n,
        "n_edge": sum(r["touches_edge"] for r in rows),
        "n_label_box": sum(r["touches_label_box"] and not r["touches_edge"] for r in rows),
        "n_excluded_by_hand": sum(r["excluded_by_hand"] for r in rows),
        "ecd_mean_um": float(d.mean()),
        "ecd_sd_um": float(d.std(ddof=1)),
        "ecd_sem_um": float(d.std(ddof=1) / np.sqrt(n)),
        "ecd_mean_ci95_um": boot_ci(d, np.mean),
        "ecd_median_um": float(np.median(d)),
        "ecd_median_ci95_um": boot_ci(d, np.median),
        "ecd_q25_um": float(np.percentile(d, 25)),
        "ecd_q75_um": float(np.percentile(d, 75)),
        "ecd_min_um": float(d.min()), "ecd_max_um": float(d.max()),
        "ecd_cv": float(d.std(ddof=1) / d.mean()),
        "ecd_lognormal_geomean_um": float(np.exp(log_d.mean())),
        "ecd_lognormal_sigma": float(log_d.std(ddof=1)),
        "ecd_area_weighted_mean_um": float((d * d**2).sum() / (d**2).sum()),
        "ecd_edge_corrected_mean_um": float((w * d).sum() / w.sum()),
        "calibration_rel_uncertainty": cal["um_per_px_rel_uncertainty"],
        "analysed_area_mm2": float(sum(r["area_um2"] for r in inc) / 1e6),
    }


def crossings_along(lab, valid, xs, ys):
    """Boundary crossings and valid length along a sampled path (1 px steps)."""
    xi = np.clip(np.round(xs).astype(int), 0, lab.shape[1] - 1)
    yi = np.clip(np.round(ys).astype(int), 0, lab.shape[0] - 1)
    l = lab[yi, xi]
    v = valid[yi, xi]
    step = np.hypot(np.diff(xs), np.diff(ys))
    ok = v[:-1] & v[1:]
    P = int(((l[:-1] != l[1:]) & ok).sum())
    L = float((step * ok).sum())
    return P, L


def intercepts(key, lab, rgb, cal, corr, rows):
    um = cal["um_per_px"]
    H, W = lab.shape
    boxes = ndi.binary_dilation(white_box_mask(rgb), iterations=3)
    excl = np.isin(lab, [r["grain_id"] for r in rows if r["excluded_by_hand"]])
    valid = ~(boxes | excl)
    g = COND[key]["grid_px"]
    out = []
    for y in range(g // 2, H, g):
        xs = np.arange(0, W, 1.0)
        P, L = crossings_along(lab, valid, xs, np.full_like(xs, y))
        out.append({"line": f"h{y}", "kind": "grid", "P": P, "L_um": L * um})
    for x in range(g // 2, W, g):
        ys = np.arange(0, H, 1.0)
        P, L = crossings_along(lab, valid, np.full_like(ys, x), ys)
        out.append({"line": f"v{x}", "kind": "grid", "P": P, "L_um": L * um})
    # the operator's measurement lines (end points = 'x' marker centres)
    for ln in cal["measurement_lines"]:
        (x0, y0), (x1, y1) = ln["start_xy"], ln["end_xy"]
        n = int(np.hypot(x1 - x0, y1 - y0)) + 1
        xs, ys = np.linspace(x0, x1, n), np.linspace(y0, y1, n)
        P, _ = crossings_along(lab, np.ones_like(valid), xs, ys)
        out.append({"line": f"operator {ln['line']}", "kind": "operator", "P": P,
                    "L_um": ln["labelled_um"], "marker_hidden": any(ln["marker_near_label_box"])})
    for o in out:
        o["L_over_P_um"] = o["L_um"] / o["P"] if o["P"] else None
    grid = [o for o in out if o["kind"] == "grid" and o["L_um"] > 0]
    Ltot = sum(o["L_um"] for o in grid)
    Ptot = sum(o["P"] for o in grid)
    NL = np.array([o["P"] / o["L_um"] for o in grid])  # per-line boundary density
    mlI = Ltot / Ptot
    # 95 % CI of the mean lineal intercept from the line-to-line scatter of N_L
    t = sstats.t.ppf(0.975, len(NL) - 1)
    nl_mean, nl_se = NL.mean(), NL.std(ddof=1) / np.sqrt(len(NL))
    op = [o for o in out if o["kind"] == "operator"]
    op_ok = [o for o in op if not o.get("marker_hidden")]
    summ = {
        "grid_spacing_um": g * um,
        "n_test_lines": len(grid),
        "total_length_um": Ltot,
        "total_crossings": Ptot,
        "mean_lineal_intercept_um": mlI,
        "mean_lineal_intercept_ci95_um": [1 / (nl_mean + t * nl_se), 1 / (nl_mean - t * nl_se)],
        "mendelson_1p56_x_intercept_um": MENDELSON * mlI,
        "operator_lines_sum_L_over_sum_P_um": (sum(o["L_um"] for o in op) / sum(o["P"] for o in op)),
        "operator_lines_sum_L_over_sum_P_um_markers_visible": (
            sum(o["L_um"] for o in op_ok) / sum(o["P"] for o in op_ok)) if op_ok else None,
        "operator_lines": [{k: o[k] for k in ("line", "P", "L_um", "L_over_P_um")} for o in op],
    }
    return out, summ


def font(size):
    try:
        from matplotlib import font_manager
        return ImageFont.truetype(font_manager.findfont("DejaVu Sans"), size)
    except Exception:
        return ImageFont.load_default()


def overlay(key, lab, rgb, rows, path, ids=True, scale=1.0):
    """Boundaries in yellow; grains left out of the statistics hatched gray."""
    img = rgb.astype(float).copy()
    out_ids = [r["grain_id"] for r in rows if not r["included"]]
    m = np.isin(lab, out_ids)
    img[m] = img[m] * 0.55 + np.array([40, 40, 40]) * 0.45
    hatch = ((np.add.outer(np.arange(lab.shape[0]), np.arange(lab.shape[1])) // 6) % 4 == 0)
    img[m & hatch] = img[m & hatch] * 0.5 + 255 * 0.5
    b = segmentation.find_boundaries(lab, mode="inner")
    b = ndi.binary_dilation(b, iterations=1)
    img[b] = [255, 230, 0]
    im = Image.fromarray(img.astype(np.uint8))
    if ids:
        d = ImageDraw.Draw(im)
        f = font(13 if key == "p14" else 18)
        for r in rows:
            if r["included"]:
                d.text((r["centroid_x_px"], r["centroid_y_px"]), str(r["grain_id"]),
                       fill=(0, 0, 0), font=f, anchor="mm", stroke_width=2,
                       stroke_fill=(255, 255, 255))
    if scale != 1.0:
        im = im.resize((int(im.size[0] * scale), int(im.size[1] * scale)), Image.LANCZOS)
    im.save(path, quality=90)
    return im


def histogram_figure(summary, ecd, path, with_micrographs=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.ticker  # noqa: F401
    ink, ink2, grid = "#191919", "#666666", "#e6e6e6"
    plt.rcParams.update({"font.size": 8.5, "axes.edgecolor": ink2, "axes.labelcolor": ink,
                         "xtick.color": ink2, "ytick.color": ink2, "font.family": "DejaVu Sans"})
    keys = ["p13", "p14"]
    if with_micrographs:
        fig = plt.figure(figsize=(7.0, 5.6))
        gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 0.82], hspace=0.32, wspace=0.18)
        axes_img = [fig.add_subplot(gs[0, i]) for i in range(2)]
        axes = [fig.add_subplot(gs[1, i]) for i in range(2)]
        for ax, k, letter in zip(axes_img, keys, "ab"):
            ax.imshow(with_micrographs[k])
            ax.set_axis_off()
            ax.set_title(f"({letter}) {COND[k]['short']}", loc="left", fontsize=9, color=ink)
        letters = "cd"
    else:
        fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.7))
        letters = "ab"
    bins = np.logspace(np.log10(5), np.log10(400), 29)
    for ax, k, letter in zip(axes, keys, letters):
        s = summary[k]["ecd"]
        d = ecd[k]
        counts, _, _ = ax.hist(d, bins=bins, color=COND[k]["color"], edgecolor="white", linewidth=0.8)
        ax.set_ylim(0, counts.max() * 1.85)  # headroom so the summary text clears the bars
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        ax.set_xscale("log")
        ax.set_xlim(5, 400)
        ax.set_xticks([5, 10, 20, 50, 100, 200, 400])
        ax.set_xticklabels(["5", "10", "20", "50", "100", "200", "400"])
        ax.minorticks_off()
        ax.yaxis.grid(True, color=grid, linewidth=0.6)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        top = counts.max() * 1.1  # stop the lines below the summary text
        ax.vlines(s["ecd_mean_um"], 0, top, color=ink, lw=1.0)
        ax.vlines(s["ecd_median_um"], 0, top, color=ink, lw=1.0, ls=(0, (3, 2)))
        ax.set_xlabel("Equivalent-circle diameter (µm, log scale)")
        ax.set_ylabel("Number of grains")
        ax.set_title(f"({letter}) {COND[k]['short']}", loc="left", fontsize=9, color=ink)
        txt = (f"n = {s['n_included']}\n"
               f"mean ± SD = {s['ecd_mean_um']:.1f} ± {s['ecd_sd_um']:.1f} µm\n"
               f"median = {s['ecd_median_um']:.1f} µm\n"
               f"solid line: mean; dashed: median")
        ax.text(0.98, 0.97, txt, transform=ax.transAxes, ha="right", va="top", fontsize=7.5,
                color=ink, linespacing=1.35)
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    paper = "--paper" in sys.argv
    RESULTS.mkdir(exist_ok=True)
    FIGS.mkdir(exist_ok=True)
    summary, ecd, thumbs = {}, {}, {}
    for key in ("p13", "p14"):
        lab, rgb, cal, corr = load(key)
        rows = grain_table(lab, rgb, cal, corr)
        with open(RESULTS / f"{key}_grains.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            for r in rows:
                w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
        s = summarize(rows, cal, lab.shape)
        ints, isumm = intercepts(key, lab, rgb, cal, corr, rows)
        with open(RESULTS / f"{key}_intercepts.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["line", "kind", "P", "L_um", "L_over_P_um"])
            w.writeheader()
            for o in ints:
                w.writerow({k: (round(o[k], 3) if isinstance(o.get(k), float) else o.get(k))
                            for k in w.fieldnames})
        summary[key] = {"condition": COND[key]["label"], "um_per_px": cal["um_per_px"],
                        "field_of_view_um": cal["field_of_view_um"], "ecd": s, "intercept": isumm}
        ecd[key] = np.array([r["ecd_um"] for r in rows if r["included"]])
        overlay(key, lab, rgb, rows, FIGS / f"{key}_overlay.jpg")
        thumbs[key] = np.asarray(overlay(key, lab, rgb, rows, Path("/tmp") / f"{key}_thumb.png",
                                         ids=False, scale=0.5))
        print(f"{key}: n={s['n_included']} (of {s['n_regions']}), ECD mean {s['ecd_mean_um']:.1f} "
              f"± {s['ecd_sd_um']:.1f} um, median {s['ecd_median_um']:.1f}, CI {s['ecd_mean_ci95_um']}, "
              f"edge-corrected {s['ecd_edge_corrected_mean_um']:.1f}; intercept {isumm['mean_lineal_intercept_um']:.1f} um "
              f"(x1.56 = {isumm['mendelson_1p56_x_intercept_um']:.1f}); operator lines L/P "
              f"{isumm['operator_lines_sum_L_over_sum_P_um']:.1f}")
        for o in isumm["operator_lines"]:
            print("    ", o)
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=2))
    histogram_figure(summary, ecd, FIGS / "ysz_grain_size_histograms.png")
    if paper:
        histogram_figure(summary, ecd, PAPER_FIGS / "fig_ysz_grain_stats.png", with_micrographs=thumbs)


if __name__ == "__main__":
    main()
