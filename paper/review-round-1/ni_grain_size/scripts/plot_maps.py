#!/usr/bin/env python3
"""plot_maps.py - inspection maps and the SI figure for the nickel grain sizes.

For each map key given, writes ``<fig>/<key>_inspect.png``: (left) IPF-Z
colours of the valid points with grain boundaries (black: other boundaries;
red: Sigma3 within the Brandon criterion), (right) the baseline grains
(twins counted): whole grains in random colours, grains cut by the map edge
or region outline in grey, and points that belong to no retained grain in
white. ``--si`` writes the SI figure (maps of Fig. 4(a) and 4(b) and the
ECD histograms with twins counted and merged).

Usage:
    python3 -E -P plot_maps.py --data DIR --results RESULTS_DIR --fig FIG_DIR [--si] KEY [KEY ...]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ni_grain_size as N  # noqa: E402


def boundary_points(seg, lab):
    g = seg.g
    li, lj = lab[g.pi], lab[g.pj]
    b = (li >= 0) & (lj >= 0) & (li != lj)
    s3 = b & (seg.sigma3_dev <= N.BRANDON_SIGMA3)
    other = b & ~s3
    pt_s3 = np.zeros(g.n, bool)
    pt_ot = np.zeros(g.n, bool)
    pt_s3[g.pi[s3]] = True
    pt_s3[g.pj[s3]] = True
    pt_ot[g.pi[other]] = True
    pt_ot[g.pj[other]] = True
    return pt_ot, pt_s3


def status_rgb(seg, lab, gr, seed=1):
    rng = np.random.default_rng(seed)
    rgb = np.ones((seg.g.n, 3))
    idx = {int(i): k for k, i in enumerate(gr["ids"])}
    hsv = np.stack([rng.random(len(gr["ids"])), 0.45 + 0.4 * rng.random(len(gr["ids"])),
                    0.65 + 0.3 * rng.random(len(gr["ids"]))], axis=1)
    colours = matplotlib.colors.hsv_to_rgb(hsv)
    sel = lab >= 0
    kk = np.array([idx[int(v)] for v in lab[sel]])
    col = np.where(gr["whole"][kk][:, None], colours[kk], np.where(gr["cut"][kk][:, None], 0.80, 1.0))
    rgb[sel] = col
    return rgb


def ipf_panel(seg, lab):
    valid = seg.solved & (seg.ci >= N.BASE["ci_min"]) & seg.region
    rgb = np.where(valid[:, None], seg.rgb, 1.0)
    ot, s3 = boundary_points(seg, lab)
    rgb[ot] = 0.0
    rgb[s3] = [0.85, 0.0, 0.0]
    return rgb


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--results", required=True)
    ap.add_argument("--fig", required=True)
    ap.add_argument("--si", action="store_true")
    ap.add_argument("keys", nargs="*")
    args = ap.parse_args()
    figdir = Path(args.fig)
    figdir.mkdir(parents=True, exist_ok=True)
    maps = {m["key"]: m for m in N.MAPS}
    if args.si:
        return si_figure(args, maps)
    segs = {}
    for key in args.keys:
        mp = maps[key]
        seg = N.Segmenter(Path(args.data) / mp["path"])
        segs[key] = seg
        s, lab, gr = N.run_one(seg, N.BASE["tol"], N.BASE["ci_min"], N.BASE["min_points"],
                               N.BASE["edge_width"], N.BASE["cleanup"], "counted")
        g = seg.g
        fig, ax = plt.subplots(1, 2, figsize=(13, 6.5 * g.nrows * g.ystep / max(1e-9, g.extent()[1])))
        for a, rgb, title in ((ax[0], ipf_panel(seg, lab), "IPF-Z, CI>=0.1; black: boundaries >=5 deg; red: Sigma3"),
                              (ax[1], status_rgb(seg, lab, gr), f"whole grains (n={s['n']}); grey: cut; white: none")):
            a.imshow(g.raster(rgb, fill=1.0), extent=g.extent(), interpolation="nearest")
            a.set_title(f"{key}: {title}", fontsize=8)
            a.set_xlabel("x (um)")
        fig.tight_layout()
        fig.savefig(figdir / f"{key}_inspect.png", dpi=130)
        plt.close(fig)
        print("wrote", figdir / f"{key}_inspect.png")
    return 0


def si_figure(args, maps) -> int:
    """SI figure: grain maps of Fig. 4(a) and Fig. 4(b) (twins counted) and
    ECD histograms (twins counted and, where quoted, merged)."""
    plt.rcParams.update({"font.size": 8, "font.family": "sans-serif"})
    keys = [("034_reg1", "(a)", "Ni4N5_034, Fig. 4(a)"), ("069_scan3", "(b)", "Ni4N5_069, Fig. 4(b)")]
    fig = plt.figure(figsize=(7.0, 6.4))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.25, 1.0], hspace=0.32, wspace=0.22)
    res = {}
    for col, (key, letter, title) in enumerate(keys):
        seg = N.Segmenter(Path(args.data) / maps[key]["path"])
        s, lab, gr = N.run_one(seg, N.BASE["tol"], N.BASE["ci_min"], N.BASE["min_points"],
                               N.BASE["edge_width"], N.BASE["cleanup"], "counted")
        sm, labm, grm = N.run_one(seg, N.BASE["tol"], N.BASE["ci_min"], N.BASE["min_points"],
                                  N.BASE["edge_width"], N.BASE["cleanup"], "merged")
        res[key] = (gr, grm)
        rgb = status_rgb(seg, lab, gr)
        ot, s3 = boundary_points(seg, lab)
        rgb[s3] = [0.80, 0.0, 0.0]
        ax = fig.add_subplot(gs[0, col])
        g = seg.g
        ex = g.extent()
        ax.imshow(g.raster(rgb, fill=1.0), extent=[ex[0] / 1000, ex[1] / 1000, ex[2] / 1000, ex[3] / 1000],
                  interpolation="nearest")
        ax.set_xlabel("x (mm)")
        ax.set_ylabel("y (mm)")
        ax.set_title(f"{title}: {s['n']} whole grains", fontsize=8)
        ax.text(-0.18, 1.04, letter, transform=ax.transAxes, fontsize=9, fontweight="bold", va="bottom")
    # histograms
    for col, (key, letter, title) in enumerate(keys):
        gr, grm = res[key]
        ax = fig.add_subplot(gs[1, col])
        e = gr["ecd"][gr["whole"]]
        bins = np.arange(0, 200 + 1e-9, 5 if key.startswith("034") else 10)
        ax.hist(e, bins=bins, histtype="stepfilled", color="0.55", alpha=0.85, label=f"twins counted (n = {len(e)})")
        if key.startswith("069"):
            em = grm["ecd"][grm["whole"]]
            bins_m = np.arange(0, 300 + 1e-9, 10)
            ax.hist(em, bins=bins_m, histtype="step", color="#c00000", lw=1.3,
                    label=f"$\\Sigma$3 twins merged (n = {len(em)})")
        ax.set_xlabel("Equivalent-circle diameter (\u00b5m)")
        ax.set_ylabel("Grains")
        ax.legend(frameon=False, fontsize=7)
        ax.text(-0.18, 1.04, "(c)" if col == 0 else "(d)", transform=ax.transAxes, fontsize=9,
                fontweight="bold", va="bottom")
    out = Path(args.fig) / "fig_ni_grain_stats.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print("wrote", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
