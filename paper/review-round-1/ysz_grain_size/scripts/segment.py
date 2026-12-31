#!/usr/bin/env python3
"""Segment grains in the two YSZ micrographs (marker-controlled watershed).

For each image (``work/p13.png``, ``work/p14.png``):

1. Annotation mask: the operator's red lines, arrowheads, end markers and
   scale bar, plus the white label boxes (dilated by 2 px).
2. Grayscale (mean of R, G, B). Annotation pixels are filled by normalized
   Gaussian interpolation from their surroundings; slow illumination changes
   are removed (minus a 40 px Gaussian background); light smoothing
   (Gaussian, 0.8 px).
3. Boundary-strength map: Sato ridge filter, scales 1-2.5 px (bright ridges
   on p. 14, where boundaries are bright lines; dark ridges on p. 13, where
   they are dark thermal grooves), scaled to its 99.5th percentile. Inside a
   6 px dilation of the annotations the map is re-filled from its
   surroundings, so boundaries that cross a red line are bridged and the
   line edges leave no false ridges.
4. Markers:
   - p. 14 (automatic): regional minima of the smoothed map (2 px) deeper
     than ``h``; watershed; then adjacent regions are merged while the mean
     boundary strength along their shared border is below ``merge_below``.
   - p. 13 (by hand): one seed per grain from ``corrections/p13_seeds.json``
     (the relief texture inside these grains defeats automatic markers).
5. Watershed; every pixel belongs to a grain (no watershed line), so grain
   areas tile the image.
6. Hand corrections, ``corrections/<key>_corrections.json`` (coordinates in
   full-resolution pixels, x right, y down):
   - ``merge``: pairs of points; the two regions they fall in are one grain;
   - ``cut``: polylines traced along a boundary the watershed missed; the
     region(s) they cross are split along them.
   Then regions smaller than ``min_area_um2`` (pores, specks, slivers) are
   merged into the neighbour they share the longest border with.

Outputs: ``results/<key>_labels.npz`` (int32 label image) and
``results/<key>_boundaries.png`` (1-bit boundary map).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from skimage import filters, morphology, segmentation

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = ROOT / "work"
RESULTS = ROOT / "results"
CORR = ROOT / "corrections"
sys.path.insert(0, str(HERE))
from calibrate import red_mask, white_box_mask  # noqa: E402

PARAMS = {
    "p14": {"black_ridges": False, "auto_markers": True, "h": 0.05,
            "merge_below": 0.19, "min_area_um2": 100.0, "elev_sigma": 2.0},
    "p13": {"black_ridges": True, "auto_markers": False, "h": None,
            "merge_below": None, "min_area_um2": 20.0, "elev_sigma": 2.0},
}
SIGMAS = [1, 1.5, 2, 2.5]


def annotation_mask(rgb: np.ndarray) -> np.ndarray:
    return (ndi.binary_dilation(red_mask(rgb), iterations=2)
            | ndi.binary_dilation(white_box_mask(rgb), iterations=2))


def fill_from_surroundings(img: np.ndarray, mask: np.ndarray) -> np.ndarray:
    valid = (~mask).astype(float)
    out = img.astype(float).copy()
    done = np.zeros_like(mask)
    for s in (2, 4, 8, 16, 32):
        num = ndi.gaussian_filter(out * valid, s)
        den = ndi.gaussian_filter(valid, s)
        ok = mask & ~done & (den > 1e-3)
        out[ok] = (num / np.maximum(den, 1e-9))[ok]
        done |= ok
    return out


def boundary_strength(key: str, rgb: np.ndarray, ann: np.ndarray) -> np.ndarray:
    gray = fill_from_surroundings(rgb.astype(float).mean(2), ann)
    flat = ndi.gaussian_filter(gray - ndi.gaussian_filter(gray, 40), 0.8)
    r = filters.sato(flat, sigmas=SIGMAS, black_ridges=PARAMS[key]["black_ridges"])
    r = r / np.percentile(r, 99.5)
    return fill_from_surroundings(r, ndi.binary_dilation(ann, iterations=6))


def relabel(lab: np.ndarray) -> np.ndarray:
    out, _, _ = segmentation.relabel_sequential(lab)
    return out.astype(np.int32)


def border_pairs(lab: np.ndarray, edge: np.ndarray):
    """Median edge strength along the shared border of each adjacent pair."""
    A, B, V = [], [], []
    h, w = lab.shape
    for dy, dx in ((0, 1), (1, 0)):
        a, b = lab[:h - dy, :w - dx], lab[dy:, dx:]
        m = a != b
        v = np.maximum(edge[:h - dy, :w - dx][m], edge[dy:, dx:][m])
        A.append(np.minimum(a[m], b[m]))
        B.append(np.maximum(a[m], b[m]))
        V.append(v)
    A, B, V = (np.concatenate(x) for x in (A, B, V))
    key = A.astype(np.int64) * 1_000_000 + B
    order = np.argsort(key, kind="stable")
    key, V = key[order], V[order]
    uniq, start, count = np.unique(key, return_index=True, return_counts=True)
    med = np.array([np.median(V[i:i + c]) for i, c in zip(start, count)])
    return uniq // 1_000_000, uniq % 1_000_000, med, count


def median_merge(lab: np.ndarray, edge: np.ndarray, thresh: float) -> np.ndarray:
    """Merge neighbours whose shared border has median strength < thresh.

    The median (not the mean) is used so that bright specks lying on a
    spurious watershed line do not keep it alive.
    """
    a, b, med, _ = border_pairs(lab, edge)
    parent = np.arange(lab.max() + 1)

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j, m in zip(a, b, med):
        if i > 0 and j > 0 and m < thresh:
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[rj] = ri
    roots = np.array([find(i) for i in range(len(parent))])
    return relabel(roots[lab])


def merge_small(lab: np.ndarray, min_area_px: float) -> np.ndarray:
    lab = lab.copy()
    for _ in range(6):
        ids, counts = np.unique(lab, return_counts=True)
        small = [i for i, c in zip(ids, counts) if i > 0 and c < min_area_px]
        if not small:
            break
        objs = ndi.find_objects(lab)
        for i in small:
            sl = objs[i - 1]
            if sl is None:
                continue
            sl = tuple(slice(max(0, s.start - 2), s.stop + 2) for s in sl)
            sub = lab[sl]
            m = sub == i
            if not m.any():
                continue
            ring = ndi.binary_dilation(m, np.ones((3, 3))) & ~m
            nb, nc = np.unique(sub[ring], return_counts=True)
            keep = (nb > 0) & (nb != i)
            if keep.any():
                sub[m] = nb[keep][np.argmax(nc[keep])]
    return relabel(lab)


def polyline_mask(shape, pts, width: int = 3) -> np.ndarray:
    im = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(im).line([tuple(map(float, p)) for p in pts], fill=255,
                            width=width, joint="curve")
    return np.asarray(im) > 0


def extend_ends(pts, by: float = 12.0):
    """Extend a polyline by ``by`` px at both ends so it meets the boundaries
    it is drawn to (an overshoot into a neighbour does not split it)."""
    p = np.asarray(pts, float)
    if len(p) < 2:
        return p
    d0 = p[0] - p[1]
    d1 = p[-1] - p[-2]
    p0 = p[0] + by * d0 / max(np.hypot(*d0), 1e-9)
    p1 = p[-1] + by * d1 / max(np.hypot(*d1), 1e-9)
    return np.vstack([p0, p, p1])


def apply_cut(lab: np.ndarray, pts) -> np.ndarray:
    cut = polyline_mask(lab.shape, extend_ends(pts))
    nxt = lab.max() + 1
    for rid in np.unique(lab[cut]):
        region = (lab == rid) & ~cut
        comp, n = ndi.label(region)  # 4-connected: a 3 px line separates
        if n < 2:
            continue
        sizes = ndi.sum(np.ones_like(comp), comp, index=np.arange(1, n + 1))
        order = np.argsort(sizes)[::-1]
        for k in order[1:]:
            lab[comp == k + 1] = nxt
            nxt += 1
    # give the cut pixels to the nearest grain
    holes = cut.copy()
    if holes.any():
        tmp = np.where(holes, 0, lab)
        _, (iy, ix) = ndi.distance_transform_edt(tmp == 0, return_indices=True)
        lab[holes] = tmp[iy[holes], ix[holes]]
    return lab


def segment(key: str, use_corrections: bool = True, overrides: dict | None = None):
    p = dict(PARAMS[key], **(overrides or {}))
    rgb = np.asarray(Image.open(WORK / f"{key}.png").convert("RGB"))
    ann = annotation_mask(rgb)
    r = boundary_strength(key, rgb, ann)
    corr_path = CORR / f"{key}_corrections.json"
    corr = json.loads(corr_path.read_text()) if (use_corrections and corr_path.exists()) else {}
    elev = ndi.gaussian_filter(r, p["elev_sigma"])
    if p["auto_markers"]:
        markers, _ = ndi.label(morphology.h_minima(elev, p["h"]))
        lab = segmentation.watershed(elev, markers)
        lab = median_merge(lab, ndi.gaussian_filter(r, 1.0), p["merge_below"])
    else:
        seeds = json.loads((CORR / f"{key}_seeds.json").read_text())["seeds"]
        markers = np.zeros(r.shape, np.int32)
        for i, (x, y) in enumerate(seeds, start=1):
            yy, xx = int(round(y)), int(round(x))
            markers[max(0, yy - 3):yy + 4, max(0, xx - 3):xx + 4] = i
        lab = segmentation.watershed(elev, markers)
    lab = lab.astype(np.int32)
    for pts in corr.get("cut", []):
        lab = apply_cut(lab, pts)
    for (x1, y1), (x2, y2) in corr.get("merge", []):
        a = lab[int(round(y1)), int(round(x1))]
        b = lab[int(round(y2)), int(round(x2))]
        if a != b:
            lab[lab == b] = a
    um_per_px = json.loads((RESULTS / "calibration.json").read_text())[key]["um_per_px"]
    lab = merge_small(relabel(lab), p["min_area_um2"] / um_per_px**2)
    return rgb, ann, r, lab


def main(keys):
    RESULTS.mkdir(exist_ok=True)
    for key in keys:
        rgb, ann, r, lab = segment(key)
        np.savez_compressed(RESULTS / f"{key}_labels.npz", labels=lab)
        b = segmentation.find_boundaries(lab, mode="inner")
        Image.fromarray((b * 255).astype(np.uint8)).convert("1").save(
            RESULTS / f"{key}_boundaries.png")
        print(key, "regions:", int(lab.max()))


if __name__ == "__main__":
    main(sys.argv[1:] or ["p13", "p14"])
