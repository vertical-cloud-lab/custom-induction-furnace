#!/usr/bin/env python3
"""Calibrate the two YSZ micrographs from their burned-in scale bars.

Inputs are the PNGs written by ``extract_images.sh`` (``work/p13.png`` and
``work/p14.png``, extracted from ``Grain Growth Summary.pdf``, PDF pages 13
and 14).

Primary calibration: the microscope software's red scale bar (50 um on
p. 13, 100 um on p. 14). Its length is taken between the centres of the two
end ticks.

Cross-check: the operator's red measurement lines carry their lengths as
labels (e.g. "[4]865.944um"). Each line's end points are the centres of the
small "x" markers the software draws where the operator clicked. On p. 13
the arrowheads point outward and their tips sit on the markers; on p. 14 the
arrowheads point inward, with a dashed extension beyond them, so the outer
end of the red trace is NOT the end point. The marker centres are found by
correlating the thin red strokes with an "x" template near each end.
Lines whose end marker is hidden under a label box are reported but not
used.

Output: ``results/calibration.json``.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = ROOT / "work"
RESULTS = ROOT / "results"

# Approximate geometry, read off the images by eye (full-resolution pixels).
# Only used to pick out each object; all lengths are measured from the image.
CONFIG = {
    "p13": {
        "bar_um": 50.0,
        "bar_box": (150, 480, 720, 620),  # x0, y0, x1, y1 around the scale bar
        "lines": {  # label: (approx start, approx end, labelled length in um)
            "[1]": ((1584, 142), (1896, 1049), 94.1861),
            "[2]": ((889, 135), (1763, 1385), 150.2141),
            "[3]": ((571, 110), (1338, 1495), 155.9497),
        },
    },
    "p14": {
        "bar_um": 100.0,
        "bar_box": (1650, 1300, 1900, 1400),
        "lines": {
            "[1]": ((436, 1019), (1053, 1413), 384.493),
            "[2]": ((466, 359), (878, 1077), 413.429),
            "[3]": ((192, 1234), (1845, 1145), 840.343),
            "[4]": ((590, 126), (1769, 1344), 865.944),
        },
    },
}


def red_mask(rgb: np.ndarray) -> np.ndarray:
    r, g, b = (rgb[..., i].astype(int) for i in range(3))
    return (r - np.maximum(g, b)) > 80


def white_box_mask(rgb: np.ndarray) -> np.ndarray:
    """Label boxes: large connected near-white areas (with their text)."""
    w = (rgb.min(axis=2) > 235)
    lab, n = ndi.label(ndi.binary_closing(w, np.ones((5, 5))))
    sizes = ndi.sum(np.ones_like(lab), lab, index=np.arange(1, n + 1))
    keep = np.isin(lab, 1 + np.nonzero(sizes > 400)[0])
    return ndi.binary_fill_holes(keep)


def scale_bar(rgb: np.ndarray, box) -> dict:
    x0, y0, x1, y1 = box
    m = red_mask(rgb[y0:y1, x0:x1])
    rows = m.sum(1)
    peak = int(np.argmax(rows))
    bar_rows = np.nonzero(rows > 0.6 * rows[peak])[0]
    thick = bar_rows.max() - bar_rows.min() + 1
    cols = np.nonzero(m[bar_rows.min():bar_rows.max() + 1].any(0))[0]
    left, right = cols.min(), cols.max()
    # vertical red extent of each column; ticks extend above/below the bar
    ext = np.zeros(m.shape[1], int)
    for c in range(m.shape[1]):
        r = np.nonzero(m[:, c])[0]
        ext[c] = (r.max() - r.min() + 1) if r.size else 0
    is_tick = ext > thick + 4
    # left tick: tick columns within 12 px of the left end; right likewise
    lt = [c for c in range(left, left + 12) if is_tick[c]]
    rt = [c for c in range(right - 11, right + 1) if is_tick[c]]
    lc, rc = float(np.mean(lt)), float(np.mean(rt))
    return {
        "bar_row_px": int(y0 + bar_rows.min()),
        "outer_extent_px": int(right - left + 1),
        "left_tick_centre_x": x0 + lc,
        "right_tick_centre_x": x0 + rc,
        "tick_to_tick_px": rc - lc,
    }


def x_template(size: int = 11) -> np.ndarray:
    t = np.zeros((size, size))
    for i in range(size):
        t[i, i] = 1
        t[i, size - 1 - i] = 1
    return t - t.mean()


def marker_centre(thin: np.ndarray, approx: np.ndarray, axis_d: np.ndarray,
                  search: int = 30) -> tuple[float, float, float]:
    """Centre of the 'x' marker nearest ``approx`` (x, y) via template match."""
    x, y = int(round(approx[0])), int(round(approx[1]))
    y0, y1 = max(0, y - search), min(thin.shape[0], y + search + 1)
    x0, x1 = max(0, x - search), min(thin.shape[1], x + search + 1)
    win = thin[y0:y1, x0:x1].astype(float)
    resp = ndi.correlate(win, x_template(), mode="constant")
    iy, ix = np.unravel_index(np.argmax(resp), resp.shape)
    # sub-pixel refinement: centroid of the response in a 3x3 neighbourhood
    sl = (slice(max(0, iy - 1), iy + 2), slice(max(0, ix - 1), ix + 2))
    w = np.clip(resp[sl], 0, None)
    gy, gx = np.mgrid[sl]
    if w.sum() > 0:
        cy, cx = (gy * w).sum() / w.sum(), (gx * w).sum() / w.sum()
    else:
        cy, cx = iy, ix
    return x0 + float(cx), y0 + float(cy), float(resp.max())


def measure_lines(rgb: np.ndarray, lines: dict) -> list[dict]:
    red = red_mask(rgb)
    # thin strokes = red minus its morphological opening (thick parts)
    thick = ndi.binary_opening(red, structure=np.ones((4, 4)))
    thin = red & ~ndi.binary_dilation(thick, iterations=1)
    boxes = white_box_mask(rgb)
    out = []
    for name, (p0, p1, L_um) in lines.items():
        p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
        d = (p1 - p0) / np.linalg.norm(p1 - p0)
        c0 = marker_centre(thin, p0, d)
        c1 = marker_centre(thin, p1, d)
        L_px = float(np.hypot(c1[0] - c0[0], c1[1] - c0[1]))
        # is either marker hidden under / touching a label box?
        hidden = []
        for c in (c0, c1):
            yy, xx = int(round(c[1])), int(round(c[0]))
            win = boxes[max(0, yy - 8):yy + 9, max(0, xx - 8):xx + 9]
            hidden.append(bool(win.any()))
        rec = None
        if any(hidden) and not all(hidden):
            # One end marker is hidden under its label box: rebuild that end
            # from the visible one, the line's direction (principal axis of
            # its red pixels) and the labelled length at the scale-bar
            # calibration. Used only to place the intercept count, not for
            # the calibration cross-check.
            ys, xs = np.nonzero(thick)
            rel = np.stack([xs - p0[0], ys - p0[1]], 1)
            t = rel @ d
            u = rel @ np.array([-d[1], d[0]])
            sel = (np.abs(u) < 8) & (t > -40) & (t < np.linalg.norm(p1 - p0) + 40)
            P = np.stack([xs[sel], ys[sel]], 1).astype(float)
            _, _, vt = np.linalg.svd(P - P.mean(0), full_matrices=False)
            axis = vt[0] if vt[0] @ d > 0 else -vt[0]
            rec = {"bar_px_per_um": None}
            if hidden[0]:
                c0 = (c1[0] - axis[0] * 1.0, c1[1] - axis[1] * 1.0, 0.0)
                rec["end"] = "start"
            else:
                c1 = (c0[0] + axis[0] * 1.0, c0[1] + axis[1] * 1.0, 0.0)
                rec["end"] = "end"
            rec["axis"] = [float(axis[0]), float(axis[1])]
        out.append({
            "line": name,
            "labelled_um": L_um,
            "start_xy": [round(c0[0], 2), round(c0[1], 2)],
            "end_xy": [round(c1[0], 2), round(c1[1], 2)],
            "length_px": round(L_px, 2),
            "px_per_um": round(L_px / L_um, 5),
            "marker_near_label_box": hidden,
            "reconstruct": rec,
        })
    return out


def main() -> None:
    RESULTS.mkdir(exist_ok=True)
    report = {}
    for key, cfg in CONFIG.items():
        rgb = np.asarray(Image.open(WORK / f"{key}.png").convert("RGB"))
        bar = scale_bar(rgb, cfg["bar_box"])
        px_per_um = bar["tick_to_tick_px"] / cfg["bar_um"]
        lines = measure_lines(rgb, cfg["lines"])
        usable = [l["px_per_um"] for l in lines
                  if not any(l["marker_near_label_box"])]
        for l in lines:  # rebuild a hidden end at the scale-bar calibration
            rec = l.pop("reconstruct")
            if rec:
                L_px = l["labelled_um"] * px_per_um
                ax_, ay_ = rec["axis"]
                if rec["end"] == "start":
                    ex, ey = l["end_xy"]
                    l["start_xy"] = [round(ex - ax_ * L_px, 2), round(ey - ay_ * L_px, 2)]
                else:
                    sx, sy = l["start_xy"]
                    l["end_xy"] = [round(sx + ax_ * L_px, 2), round(sy + ay_ * L_px, 2)]
                l["length_px"] = None
                l["px_per_um"] = None
                l["note"] = (f"{rec['end']} marker hidden under its label box; that end rebuilt from "
                             "the visible end, the line axis and the labelled length; not used "
                             "for the calibration cross-check")
        report[key] = {
            "image_size_px": list(rgb.shape[1::-1]),
            "scale_bar_um": cfg["bar_um"],
            "scale_bar": bar,
            "px_per_um": round(px_per_um, 5),
            "um_per_px": round(1 / px_per_um, 6),
            # +/-1 px on each tick centre
            "um_per_px_rel_uncertainty": round(np.sqrt(2) / bar["tick_to_tick_px"], 4),
            "field_of_view_um": [round(rgb.shape[1] / px_per_um, 1),
                                 round(rgb.shape[0] / px_per_um, 1)],
            "measurement_lines": lines,
            "lines_px_per_um_mean_usable": round(float(np.mean(usable)), 5) if usable else None,
            "lines_vs_bar_rel_diff": round(float(np.mean(usable)) / px_per_um - 1, 5) if usable else None,
        }
        print(f"{key}: bar {bar['tick_to_tick_px']:.1f} px = {cfg['bar_um']} um "
              f"-> {px_per_um:.4f} px/um; lines (usable) "
              f"{report[key]['lines_px_per_um_mean_usable']} px/um "
              f"({100*report[key]['lines_vs_bar_rel_diff']:+.2f} %)")
        for l in lines:
            print("   ", l)
    (RESULTS / "calibration.json").write_text(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
