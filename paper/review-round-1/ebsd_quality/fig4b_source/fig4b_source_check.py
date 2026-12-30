#!/usr/bin/env python3
"""Which scan is shown in main-text Fig. 4(b), and its indexing statistics.

Fig. 4(b) is built (paper/build_ebsd_figure.py) from docs/SEM/200423_Ni4N5_069/IPF.png.
This script
  1. checks that file against the IPF.png in the Box folder 200423_Ni4N5_069 (SHA-256),
  2. compares its specimen outline with the point grids of 200423_Ni4N5_069/Scan3.ang and
     200423_Ni4N5_069_s2/Scan1.ang (intersection over union of the specimen masks after
     scaling each grid to the image width), and
  3. computes indexing statistics of both maps over the specimen outline: every point inside
     the filled envelope of the points with CI >= 0.1, after a morphological closing and
     opening (7 x 7 points = 35 x 35 um; 5 x 5 and 11 x 11 as a sensitivity check). Unlike the
     IQ-threshold region of SI Table S2 (ang_stats.py --region-match), this region does not
     select points by pattern quality, so pits and low-IQ patches inside the specimen count.

The raw .ang files are fetched from the lab's public Box share with
paper/review-round-1/ebsd_quality/scripts/box_fetch.py; they are not committed.

Usage:
  python3 -E -P fig4b_source_check.py --data DIR --figure docs/SEM/200423_Ni4N5_069/IPF.png \
      --json OUT.json --overlay OUT.png
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def read_ang(path):
    rows = []
    with open(path, 'r', encoding='latin-1') as fh:
        for line in fh:
            if line.startswith('#'):
                continue
            p = line.split()
            if len(p) >= 10:
                rows.append([float(v) for v in p[:10]])
    return np.array(rows)  # phi1 Phi phi2 x y IQ CI phase sem fit

def grid(d):
    x, y = d[:, 3], d[:, 4]
    step = float(np.median(np.diff(np.unique(np.round(x, 4)))))
    ix = np.round((x - x.min()) / step).astype(int)
    iy = np.round((y - y.min()) / step).astype(int)
    return ix, iy, step, (int(iy.max()) + 1, int(ix.max()) + 1)

def ipf_z(d):
    phi1, Phi, phi2 = d[:, 0], d[:, 1], d[:, 2]
    h = np.stack([np.sin(Phi) * np.sin(phi2), np.sin(Phi) * np.cos(phi2), np.cos(Phi)], 1)
    a = np.sort(np.abs(h), 1)
    rgb = np.stack([a[:, 2] - a[:, 1], a[:, 1] - a[:, 0], a[:, 0] * np.sqrt(3)], 1)
    rgb /= np.maximum(rgb.max(1, keepdims=True), 1e-9)
    return np.sqrt(np.clip(rgb, 0, 1))

def largest(m):
    lab, n = ndi.label(m)
    if n == 0:
        return m
    return lab == 1 + int(np.argmax(ndi.sum(m, lab, range(1, n + 1))))

def outline_region(ci_img, size):
    m = ci_img >= 0.1
    st = np.ones((size, size), bool)
    m = ndi.binary_opening(ndi.binary_closing(m, st), st)
    return ndi.binary_fill_holes(largest(m))

def stats(d, sel):
    ci, fit = d[sel, 6], d[sel, 9]
    nosol = d[sel, 0] > 12  # Euler = 4*pi marks "no solution"
    return {"n_points": int(sel.sum()),
            "frac_ci_ge_0.1": float((ci >= 0.1).mean()),
            "frac_ci_ge_0.2": float((ci >= 0.2).mean()),
            "ci_mean": float(ci.mean()),
            "frac_no_solution": float(nosol.mean()),
            "fit_mean_deg_excl_no_solution": float(fit[~nosol].mean())}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--figure', required=True)
    ap.add_argument('--json', required=True)
    ap.add_argument('--overlay', required=True)
    a = ap.parse_args()
    data = Path(a.data)
    out = {"figure_file": a.figure,
           "figure_sha256": hashlib.sha256(Path(a.figure).read_bytes()).hexdigest()}
    box_png = data / '200423_Ni4N5_069' / 'IPF.png'
    if box_png.exists():
        out["box_200423_Ni4N5_069_IPF_png_sha256"] = hashlib.sha256(box_png.read_bytes()).hexdigest()
    fig = np.asarray(Image.open(a.figure).convert('RGB')).astype(float) / 255
    H, W = fig.shape[:2]
    out["figure_px"] = [W, H]
    figmask = fig.max(2) > 0.15
    figmask[H - 45:, :240] = False  # scale-bar box
    st9 = np.ones((9, 9), bool)
    F = largest(ndi.binary_opening(ndi.binary_closing(figmask, st9), st9))
    scans = {"200423_Ni4N5_069/Scan3.ang": "Scan3 (folder 200423_Ni4N5_069)",
             "200423_Ni4N5_069_s2/Scan1.ang": "Scan1 (folder 200423_Ni4N5_069_s2)"}
    out["scans"] = {}
    overlays = []
    for rel in scans:
        p = data / rel
        dd = read_ang(p)
        ix, iy, step, shape = grid(dd)
        rec = {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "grid_points": [shape[1], shape[0]],
               "step_um": step, "extent_mm": [shape[1] * step / 1000, shape[0] * step / 1000],
               "aspect_w_over_h": shape[1] / shape[0], "figure_aspect_w_over_h": W / H}
        m = np.zeros(shape, bool); m[iy[dd[:, 6] >= 0.1], ix[dd[:, 6] >= 0.1]] = True
        im = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize(
            (W, int(round(shape[0] * W / shape[1]))), Image.NEAREST)) > 127
        A = np.zeros((H, W), bool); h = min(H, im.shape[0]); A[:h] = im[:h]; A[H - 45:, :240] = False
        S = largest(ndi.binary_opening(ndi.binary_closing(A, st9), st9))
        best = (0.0, 0, 0)
        for dy in range(-12, 13, 2):
            for dx in range(-12, 13, 2):
                Ss = np.roll(np.roll(S, dy, 0), dx, 1)
                iou = float((Ss & F).sum() / (Ss | F).sum())
                if iou > best[0]:
                    best = (iou, dx, dy)
        rec["specimen_mask_iou_with_figure"] = best[0]
        rec["best_shift_px"] = [int(best[1]), int(best[2])]
        ci_img = np.zeros(shape); ci_img[iy, ix] = dd[:, 6]
        idx = np.full(shape, -1); idx[iy, ix] = np.arange(len(dd))
        rec["all_points"] = stats(dd, np.ones(len(dd), bool))
        rec["all_points"]["area_mm2"] = len(dd) * step * step / 1e6
        rec["outline_region"] = {}
        for size in (5, 7, 11):
            reg = outline_region(ci_img, size)
            sel = np.zeros(len(dd), bool); sel[idx[reg & (idx >= 0)]] = True
            r = stats(dd, sel); r["area_mm2"] = float(sel.sum() * step * step / 1e6)
            r["equivalent_circle_diameter_mm"] = float(2 * np.sqrt(r["area_mm2"] / np.pi))
            rec["outline_region"][f"{size}x{size}"] = r
        out["scans"][rel] = rec
        # overlay image for the record
        rgb = np.zeros(shape + (3,)); ok = dd[:, 6] >= 0.1
        rgb[iy[ok], ix[ok]] = ipf_z(dd[ok])
        reg = outline_region(ci_img, 7)
        edge = reg ^ ndi.binary_erosion(reg, np.ones((3, 3)))
        rgb[edge] = [1, 0, 1]
        overlays.append(Image.fromarray((rgb * 255).astype(np.uint8)).resize(
            (int(round(shape[1] * 600 / shape[0])), 600), Image.NEAREST))
    figim = Image.open(a.figure).convert('RGB')
    figim = figim.resize((int(round(W * 600 / H)), 600))
    tiles = [figim] + overlays
    head = 34
    canvas = Image.new('RGB', (sum(t.width for t in tiles) + 20 * (len(tiles) - 1), 600 + head), (255, 255, 255))
    from PIL import ImageDraw, ImageFont
    dr = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype('DejaVuSans.ttf', 18)
    except OSError:
        font = ImageFont.load_default()
    titles = ['Fig. 4(b) panel (IPF.png)'] + [
        f"{rel} (CI >= 0.1), IoU {out['scans'][rel]['specimen_mask_iou_with_figure']:.2f}"
        for rel in out['scans']]
    xo = 0
    for t, ttl in zip(tiles, titles):
        canvas.paste(t, (xo, head)); dr.text((xo + 4, 7), ttl, fill=(0, 0, 0), font=font); xo += t.width + 20
    canvas.save(a.overlay)
    Path(a.json).write_text(json.dumps(out, indent=1))
    for rel, rec in out["scans"].items():
        o = rec["outline_region"]["7x7"]
        print(f"{rel}: IoU with Fig. 4(b) {rec['specimen_mask_iou_with_figure']:.3f}; outline (7x7) "
              f"{o['area_mm2']:.2f} mm2, CI>=0.1 {o['frac_ci_ge_0.1']:.3f}, CI>=0.2 {o['frac_ci_ge_0.2']:.3f}, "
              f"mean CI {o['ci_mean']:.3f}, no solution {o['frac_no_solution']:.4f}, fit {o['fit_mean_deg_excl_no_solution']:.2f}; "
              f"5x5 {rec['outline_region']['5x5']['frac_ci_ge_0.1']:.3f}, 11x11 {rec['outline_region']['11x11']['frac_ci_ge_0.1']:.3f}; "
              f"all points {rec['all_points']['frac_ci_ge_0.1']:.3f}")

if __name__ == '__main__':
    main()
