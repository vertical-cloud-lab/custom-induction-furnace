"""Estimate the pyrometer lens-to-specimen distance of the nickel-era (Lepel)
setup from the 20 May 2020 photographs, then the measuring-spot size from the
IMPAC ISR 6 Advanced manual (MB25 range).

Inputs (all on `main`, not on this branch):
  docs/lepel furnace pictures/IMG_200520201247483.jpg  overview (Pixel 4 main camera)
  docs/lepel furnace pictures/IMG_200520201737974.jpg  coil + vertical ruler (cm)
Get them with
  git archive origin/main "docs/lepel furnace pictures" | tar -x -C /tmp/main_docs
and run
  python estimate_distance.py "/tmp/main_docs/docs/lepel furnace pictures"

Outputs (next to this script): distance_estimate.json, distance_annotated.png.

Method
  1. Scale (mm per pixel) at the chamber axis in the overview photo, from three
     parts of known size: the quartz tube (outer diameter measured against the
     ruler in IMG_200520201737974), the Edwards WRG gauge body (65 mm diameter,
     Edwards manual Fig. 3), and the KF40 nipple below the top clamp (41 mm
     DN40 tube; a 1.5 in tube would make the quartz tube narrower than its
     35 mm bore, so the metric size is the consistent one).
  2. Vertical pixel distance from the plastic quick clamp that holds the 55 mm
     quartz window (parts list: "set atop overpressure centering ring & use
     plastic clamp") to the middle of the 3-turn work coil.
  3. Add the lens height above the window (not visible; 0-40 mm) and the
     viewed surface's offset below the coil middle (run IFrun054 notes put the
     crucible middle at mid-coil and then lower; 0-20 mm).
  4. Spot size: MB25 table (focused) and the manual's formula for non-focused
     distances (Sec. 3.3.3), because run notes record the focus set to the
     minimum (IFrun073) and the maximum (IFrun076).
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent


def load_gray(path):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    return im, np.asarray(im.convert("L")).astype(float)


def outer_edges(g, y0, y1, xl, xr, bg_pad=8):
    """Outer silhouette of a dark object on a bright wall, by half-maximum
    crossings searched from outside inward. Returns (left, right) in px."""
    row = g[y0:y1].mean(axis=0)
    out = []
    for side, (a, b) in (("L", xl), ("R", xr)):
        seg = row[a:b]
        if side == "L":
            bg = np.median(row[a - bg_pad:a])
            lo = seg.min()
            thr = 0.5 * (bg + lo)
            i = int(np.argmax(seg < thr))           # first crossing from the left
            x = a + i - 1 + (seg[i - 1] - thr) / (seg[i - 1] - seg[i])
        else:
            bg = np.median(row[b:b + bg_pad])
            lo = seg.min()
            thr = 0.5 * (bg + lo)
            rev = seg[::-1]
            i = int(np.argmax(rev < thr))           # first crossing from the right
            j = len(seg) - 1 - i
            x = a + j + (seg[j] - thr) / (seg[j] - seg[j + 1])
        out.append(float(x))
    return out


def vertical_edges(g, x0, x1, y_top, y_bot, pad=6):
    """Top/bottom silhouette of an object against the wall along a column band."""
    col = g[:, x0:x1].mean(axis=1)
    res = []
    for (a, b), from_top in ((y_top, True), (y_bot, False)):
        seg = col[a:b]
        if from_top:
            bg = np.median(col[a - pad:a]); lo = seg.min(); thr = 0.5 * (bg + lo)
            i = int(np.argmax(seg < thr)); y = a + i - 1 + (seg[i - 1] - thr) / (seg[i - 1] - seg[i])
        else:
            bg = np.median(col[b:b + pad]); lo = seg.min(); thr = 0.5 * (bg + lo)
            rev = seg[::-1]; i = int(np.argmax(rev < thr)); j = len(seg) - 1 - i
            y = a + j + (seg[j] - thr) / (seg[j] - seg[j + 1])
        res.append(float(y))
    return res


def ruler_period(g, x_ref, y_ref, slope, y0, y1, off=10.0):
    """Tick period (px per mm) along a line parallel to the ruler edge (FFT)."""
    yy = np.arange(y0, y1, 0.25)
    xx = x_ref + slope * (yy - y_ref) + off
    prof = map_coordinates(g, [yy, xx], order=1)
    prof -= prof.mean()
    ds = 0.25 * np.sqrt(1 + slope ** 2)
    n = len(prof) * 8
    F = np.abs(np.fft.rfft(prof * np.hanning(len(prof)), n=n))
    f = np.fft.rfftfreq(n, d=ds)
    band = (f > 1 / 70) & (f < 1 / 25)
    k = int(np.argmax(F * band))
    return 1.0 / f[k]


def spot_focused(a_mm):
    """MB25 focused spot diameter M (mm) vs distance a (mm), manual table,
    linear interpolation as the manual instructs."""
    a_tab = [210, 300, 500, 800, 1300, 2000, 5000]
    m_tab = [0.6, 0.9, 1.5, 2.3, 3.7, 5.8, 15.0]
    return float(np.interp(a_mm, a_tab, m_tab))


def spot_defocused(a_target, a_focus, D):
    """Manual Sec. 3.3.3: M2 = a2/a (M - D) + D for a2 < a; M1 = a1/a (M + D) - D for a1 > a."""
    M = spot_focused(a_focus)
    if a_target <= a_focus:
        return a_target / a_focus * (M - D) + D
    return a_target / a_focus * (M + D) - D


def main(photo_dir):
    photo_dir = Path(photo_dir)
    ov_path = photo_dir / "IMG_200520201247483.jpg"
    ru_path = photo_dir / "IMG_200520201737974.jpg"
    ov, g = load_gray(ov_path)
    _, gr = load_gray(ru_path)

    # ---- 1. reference widths in the overview (px) -------------------------
    tube = [outer_edges(g, y, y + 10, (2630, 2665), (2690, 2715)) for y in range(1700, 1780, 10)]
    tube_w = float(np.median([r - l for l, r in tube]))
    nip = outer_edges(g, 1445, 1475, (2655, 2680), (2710, 2733))
    nip_w = nip[1] - nip[0]
    gauge = vertical_edges(g, 2555, 2580, (1440, 1470), (1520, 1548))
    gauge_h = gauge[1] - gauge[0]

    # ---- quartz tube OD from the ruler photo --------------------------------
    px_per_mm = ruler_period(gr, 2420, 1900, -0.069, 600, 3600)
    # Tube silhouette edges read on gridded crops of IMG_200520201737974 (px):
    # above the coil (y 600-1000) 630 / 2235; below the coil (y 2700-3100) 472 / 2040.
    tube_px_ruler = [2235 - 630, 2040 - 472]
    tube_od_mm = [w / px_per_mm for w in tube_px_ruler]
    od_c = float(np.mean(tube_od_mm))

    refs = {
        "quartz tube (OD from ruler photo)": (od_c, tube_w),
        "Edwards WRG gauge body (65 mm dia.)": (65.0, gauge_h),
        "KF40 nipple (41 mm DN40 tube)": (41.0, nip_w),
    }
    scales = {k: v[0] / v[1] for k, v in refs.items()}
    s_c = float(np.mean(list(scales.values())))
    # Range: the quartz tube's outer diameter is at least 36 mm (35 mm bore) and
    # at most about 40 mm (it must pass the 3-turn coil, about 50 mm OD); 36 and
    # 40 mm over the tube's width give the bounds below (0.69 and 0.77 mm/px).
    s_lo, s_hi = round(36.0 / tube_w, 2), round(40.0 / tube_w, 2)

    # ---- 2. vertical positions (px) ---------------------------------------
    clamp = vertical_edges(g, 2700, 2740, (1385, 1400), (1405, 1425))
    y_window = 0.5 * (clamp[0] + clamp[1])         # quartz window sits inside the quick clamp
    coil_top, coil_bot = 1818.0, 1857.0             # dark 3-turn band, read on a 6x gridded crop
    y_coil = 0.5 * (coil_top + coil_bot)
    dy = y_coil - y_window

    # ---- 3. distance -------------------------------------------------------
    lens_above_window = (15.0, 0.0, 40.0)           # mm: central, low, high
    surface_below_coil_mid = (5.0, 0.0, 20.0)
    d_c = dy * s_c + lens_above_window[0] + surface_below_coil_mid[0]
    d_lo = dy * s_lo + lens_above_window[1] + surface_below_coil_mid[1]
    d_hi = dy * s_hi + lens_above_window[2] + surface_below_coil_mid[2]

    # ---- 4. spot sizes ------------------------------------------------------
    spots = {}
    for a in (300.0, round(d_c), 400.0):
        spots[str(int(a))] = {
            "focused_mm": round(spot_focused(a), 2),
            "focus_at_max_5000mm_mm": round(spot_defocused(a, 5000.0, 12.0), 1),
            "focus_at_min_210mm_mm": round(spot_defocused(a, 210.0, 16.0), 1),
        }

    res = {
        "overview_photo": ov_path.name,
        "ruler_photo": ru_path.name,
        "ruler_px_per_mm": round(px_per_mm, 2),
        "quartz_tube_od_mm_from_ruler": [round(v, 1) for v in tube_od_mm],
        "reference_px": {"quartz_tube_width": round(tube_w, 1), "kf40_nipple_width": round(nip_w, 1),
                          "gauge_height": round(gauge_h, 1)},
        "scale_mm_per_px": {k: round(v, 3) for k, v in scales.items()},
        "scale_central_mm_per_px": round(s_c, 3),
        "scale_range_mm_per_px": [s_lo, s_hi],
        "y_quartz_window_px": round(y_window, 1),
        "y_coil_middle_px": y_coil,
        "window_to_coil_middle_px": round(dy, 1),
        "window_to_coil_middle_mm": [round(dy * s_lo), round(dy * s_c), round(dy * s_hi)],
        "lens_above_window_mm": lens_above_window,
        "viewed_surface_below_coil_middle_mm": surface_below_coil_mid,
        "lens_to_viewed_surface_mm": {"central": round(d_c), "low": round(d_lo), "high": round(d_hi)},
        "recollection_mm": 400,
        "spot_diameter_mm": spots,
        "lid_bore_mm": 3.5,
        "lid_top_diameter_mm": 13.7,
    }
    (HERE / "distance_estimate.json").write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))

    # ---- annotated image ---------------------------------------------------
    x0, y0, x1, y1 = 2380, 1150, 2980, 1960
    crop = ov.crop((x0, y0, x1, y1))
    k = 1.25
    crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
    W = crop.width + 560
    canvas = Image.new("RGB", (W, crop.height), "white")
    canvas.paste(crop, (0, 0))
    d = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 17)
        fontb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
    except OSError:
        font = fontb = ImageFont.load_default()
    P = lambda x, y: ((x - x0) * k, (y - y0) * k)
    red, cyan, yel, mag = (230, 30, 30), (0, 170, 220), (240, 170, 0), (200, 0, 200)
    # window and coil lines
    for y, col, lab in ((y_window, red, "quartz window (in quick clamp)"), (y_coil, red, "coil middle")):
        a, b = P(2600, y), P(2800, y)
        d.line([a, b], fill=col, width=3)
        tw = d.textlength(lab, font=font)
        d.text((crop.width - tw - 6, b[1] - 24), lab, fill=col, font=font)
    xa = P(2790, 0)[0]
    d.line([(xa, P(0, y_window)[1]), (xa, P(0, y_coil)[1])], fill=red, width=3)
    d.text((xa + 8, P(0, 0.5 * (y_window + y_coil))[1] - 10), f"{dy:.0f} px", fill=red, font=fontb)
    # tube width
    yt = 1740
    l, r = tube[4]
    d.line([P(l, yt), P(r, yt)], fill=cyan, width=3)
    d.text((P(r, yt)[0] - 200, P(r, yt)[1] + 4), f"quartz tube {tube_w:.0f} px", fill=cyan, font=font)
    # nipple width
    d.line([P(nip[0], 1460), P(nip[1], 1460)], fill=yel, width=3)
    d.text((P(nip[1], 1460)[0] + 4, P(0, 1460)[1] - 26), f"KF40 nipple {nip_w:.0f} px", fill=yel, font=font)
    # gauge height
    xg = 2568
    d.line([P(xg, gauge[0]), P(xg, gauge[1])], fill=mag, width=3)
    d.text((P(2440, 0)[0], P(0, gauge[1])[1] + 6), f"gauge {gauge_h:.0f} px (65 mm)", fill=mag, font=font)
    # text panel
    tx = crop.width + 16
    lines = [
        ("Nickel-era (Lepel) setup, 20 May 2020", fontb, (0, 0, 0)),
        (f"photo {ov_path.name}", font, (60, 60, 60)),
        ("", font, (0, 0, 0)),
        ("Scale at the chamber axis (mm/px)", fontb, (0, 0, 0)),
        (f"  quartz tube {od_c:.1f} mm / {tube_w:.0f} px = {scales['quartz tube (OD from ruler photo)']:.3f}", font, cyan),
        (f"  gauge 65 mm / {gauge_h:.0f} px = {scales['Edwards WRG gauge body (65 mm dia.)']:.3f}", font, mag),
        (f"  KF40 41 mm / {nip_w:.0f} px = {scales['KF40 nipple (41 mm DN40 tube)']:.3f}", font, yel),
        (f"  used: {s_c:.3f} (range {s_lo:.2f}-{s_hi:.2f})", font, (0, 0, 0)),
        ("", font, (0, 0, 0)),
        ("Window to coil middle", fontb, (0, 0, 0)),
        (f"  {dy:.0f} px x {s_c:.3f} = {dy*s_c:.0f} mm ({dy*s_lo:.0f}-{dy*s_hi:.0f})", font, red),
        ("  + lens above window 15 mm (0-40)", font, (0, 0, 0)),
        ("  + viewed surface below coil", font, (0, 0, 0)),
        ("    middle 5 mm (0-20)", font, (0, 0, 0)),
        ("", font, (0, 0, 0)),
        (f"Lens to viewed surface: ~{d_c/10:.0f} cm", fontb, red),
        (f"  range {d_lo/10:.0f}-{d_hi/10:.0f} cm (recalled: ~40 cm)", font, (0, 0, 0)),
        ("", font, (0, 0, 0)),
        ("Spot diameter (MB25, manual)", fontb, (0, 0, 0)),
        (f"  focused: {spot_focused(d_c):.1f} mm (0.9-1.2)", font, (0, 0, 0)),
        (f"  focus at max (IFrun076): {spot_defocused(d_c, 5000, 12):.0f} mm", font, (0, 0, 0)),
        (f"  focus at min (IFrun073): {spot_defocused(d_c, 210, 16):.0f} mm", font, (0, 0, 0)),
        ("  lid bore 3.5 mm; lid top 13.7 mm", font, (60, 60, 60)),
        ("", font, (0, 0, 0)),
        ("Perspective: camera ~2.4 m away,", font, (60, 60, 60)),
        ("pitched ~8 deg down; vertical vs.", font, (60, 60, 60)),
        ("horizontal scale differ by ~1 %.", font, (60, 60, 60)),
    ]
    y = 16
    for text, f, col in lines:
        d.text((tx, y), text, fill=col, font=f)
        y += 24
    canvas.save(HERE / "distance_annotated.png")

    # ---- second panel: tube outer diameter against the ruler -----------------
    rim = ImageOps.exif_transpose(Image.open(ru_path)).convert("RGB")
    q = 0.25
    small = rim.resize((int(rim.width * q), int(rim.height * q)), Image.LANCZOS)
    W2 = small.width + 470
    c2 = Image.new("RGB", (W2, small.height), "white")
    c2.paste(small, (0, 0))
    d2 = ImageDraw.Draw(c2)
    for (xl, xr), yy in (((630, 2235), 800), ((472, 2040), 2900)):
        d2.line([(xl * q, yy * q), (xr * q, yy * q)], fill=cyan, width=3)
        d2.text((xl * q + 4, yy * q + 6), f"{(xr - xl) / px_per_mm:.1f} mm", fill=cyan, font=fontb)
    d2.text((small.width + 14, 16), "Quartz tube outer diameter", fill=(0, 0, 0), font=fontb)
    for i, t in enumerate([f"photo {ru_path.name}",
                           f"ruler: {px_per_mm:.2f} px/mm (FFT of the mm ticks,",
                           "  7 cm of ruler beside the coil)",
                           f"tube above coil: {tube_od_mm[0]:.1f} mm",
                           f"tube below coil: {tube_od_mm[1]:.1f} mm",
                           f"used: {od_c:.1f} mm (bore 35 mm)",
                           "The ruler touches the side of the coil,",
                           "so it sits near the tube axis depth."]):
        d2.text((small.width + 14, 50 + 26 * i), t, fill=(0, 0, 0), font=font)
    c2.save(HERE / "tube_od_ruler.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/main_docs/docs/lepel furnace pictures")
