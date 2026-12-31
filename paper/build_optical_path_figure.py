#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Vertical Cloud Lab @ BYU
"""Draw the pyrometer optical-path schematic (not to scale) for the SI.

Output: paper/figures/fig_optical_path.png (7.0 in wide, 300 dpi).
Panel (a) is the graphite-crucible configuration of the nickel anneals and
panel (b) the tantalum-susceptor (ceramic, YSZ) configuration; both share
the pyrometer, housing, quartz disc, quartz tube, and work coil.

Every element and number is taken from the manuscript text; nothing is
scaled from photographs. SI = paper/SI.tex, MT = paper/real_person_paper.tex
(line numbers as of 31 Dec 2026, commit fc7b012 plus working-tree edits).

- Two-color pyrometer, LumaSense IMPAC ISR 6 Advanced, channels 0.9 and
  1.05 um: SI 199-201 (Sec. SII.A), MT 337-340.
- Through-the-lens viewfinder: SI 208, MT 346-347.
- Sight line down the chamber axis: SI 229-231, MT 344-346, 548.
- Lens 0.30 to 0.39 m above the viewed surface (central estimate 0.33 m),
  from photographs, nickel anneals; focused spot there 0.9 to 1.2 mm:
  SI 208-212.
- 3D-printed housing ending in a KF40-sized fitting; 55 mm quartz disc
  pressed against an O-ring at that joint: MT 545-549. Disc 55 mm, 1.5 mm
  thick, fused quartz, seals the top of the chamber: SI 230-231.
- Fused-quartz tube forming the chamber: MT 259-260. Liquid-cooled copper
  work coil: MT 251-252, 256 (turn count schematic); centered on the
  crucible position: MT 430, 541-542.
- Panel (a): sapphire window 9.5 mm (dia.), 0.5 mm thick, seated in the
  lid, then the 3.5 mm lid bore, ending on the alumina disc that covers the
  specimen: SI 232-234, MT 351-353; Fig. S1 caption, SI 136-137 (14 mm
  alumina disc; window) and 145-147 (3.5 mm bore; crucible 13 mm tall
  assembled); stepped lid and cup drawn after SI 137-147, unlabeled;
  specimen between two alumina discs, lid on top, window closes the bore:
  MT 498-500; alumina support tube: MT 504-505. Lid note: MT 638-640 and
  SI 461-464.
- Panel (b): the same path through the quartz disc ends on the top face of
  the upper tantalum susceptor block, which covers the YSZ specimen:
  SI 234-237, MT 354-355, 1040. Stack top to bottom Ta / YSZ / Ta / BN stub
  / alumina: SI 684-685 and 720 (Table S3, 45 min run at 2500 C) and
  MT 1090-1095 (Fig. 8 caption, which calls the support a tube).

Left unlabeled because the text gives no value, or conflicting values
(SI 665-667): the distance and spot in (b) (not recorded), the lens-to-disc and disc-to-
coil distances, tube length, coil size, tantalum block and BN stub sizes,
and the disc, specimen, and lid-step thicknesses. The column between the
quartz disc and the hot zone is drawn with a break.

Usage::

    python3 paper/build_optical_path_figure.py
"""
from __future__ import annotations

import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.patheffects as pe  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle, Wedge  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures", "fig_optical_path.png")

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Liberation Sans", "Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8,
    "hatch.linewidth": 0.4,
})

# Figure coordinates are inches; the drawing itself is not to scale.
FIG_W, FIG_H = 7.0, 5.85
PANEL_W = FIG_W / 2
LABEL_FS = 8
NOTE_FS = 7.5

ACCENT = "#D55E00"      # sight line, the only color
INK = "black"
LW = 0.6                # outline width, pt
LEADER_LW = 0.45

QUARTZ = "0.88"
SAPPHIRE = "0.78"
GRAPHITE = "0.30"
ALUMINA = "0.97"
NICKEL = "0.55"
TANTALUM = "0.66"
YSZ = "1.0"
BN = "0.86"
COPPER = "0.80"
PRINTED = "0.94"

# Shared top part (inches from the bottom of the figure).
Y_EYE_TOP, Y_EYE_BOT = 5.67, 5.58
Y_BODY_TOP = 5.58
Y_LENS = 4.95                    # lens center; the body sits just above
Y_BODY_BOT = Y_LENS + 0.02
BODY_HW = 0.36
SLEEVE_TOP = 5.20
SLEEVE_IN, SLEEVE_OUT = 0.40, 0.47
FIT_TOP, FIT_BOT = 4.51, 4.45    # housing's KF40-sized fitting
DISC_TOP, DISC_BOT = 4.45, 4.405
ORING_Y, ORING_R, ORING_X = 4.386, 0.018, 0.56
FLG_TOP, FLG_BOT = 4.367, 4.305
FLANGE_HW = 0.66
TUBE_IN, TUBE_OUT = 0.47, 0.50
BREAK_HI, BREAK_LO = 4.27, 4.15  # column break just below the top joint
BREAK_HW = 0.58
Y_BOTTOM = 0.62                  # column truncated here
COL_X = 1.17                     # column axis, from the panel's left edge
LABEL_DX = 0.72                  # label column, from the axis

# Hot zone. Schematic coil: 7 turns per side, offset by half a pitch, as
# for the 6.5-turn coil of the 6 kW build (MT 252-254); the text does not
# describe the earlier generator's coil used for the nickel anneals.
Y_COIL = 2.05
COIL_PITCH, COIL_R, COIL_RIN, COIL_X = 0.185, 0.06, 0.033, 0.585

# Crucible (panel a), inches above its bottom. Diameters follow Fig. S1 at
# one common (unstated) scale; heights are stretched to show thin layers.
CRU_HW = 0.38                      # 20.30 mm OD
CAV_HW = CRU_HW * 14.55 / 20.30    # cavity and lid shoulder
STEP_HW = CRU_HW * 13.70 / 20.30   # lid upper step
REC_HW = CRU_HW * 9.75 / 20.30     # window seat
WIN_HW = CRU_HW * 9.50 / 20.30     # sapphire window
BORE_HW = CRU_HW * 3.50 / 20.30    # sighting bore
DISC_HW = CRU_HW * 14.0 / 20.30    # alumina discs
SPEC_HW = 0.17
H_BASE, H_LDISC, H_SPEC, H_UDISC = 0.08, 0.05, 0.045, 0.05
H_CUP, H_CRU = 0.42, 0.78
H_REC, H_WIN = 0.05, 0.03
H_VIEW = H_BASE + H_LDISC + H_SPEC + H_UDISC   # viewed surface
# Put the viewed surface in a gap of the left coil turns, so its extension
# line passes between them (shifts the crucible 0.03 in off center).
Y0_CRU = Y_COIL - 0.75 * COIL_PITCH - H_VIEW

# Ceramic stack (panel b). Sizes are not stated (SI 665-667), so the widths
# only echo the order and look of main-text Fig. 8.
TA_HW, YSZ_HW, BN_HW = 0.36, 0.33, 0.40
H_TA, H_YSZ, H_BN = 0.34, 0.04, 0.42
Y0_STACK = Y_COIL - H_TA - H_YSZ / 2

TEXTS = []      # (text artist, panel index) for the layout check


def rect(ax, x0, y0, w, h, fc, ec=INK, lw=LW, z=2, **kw):
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor=fc, edgecolor=ec,
                           linewidth=lw, zorder=z, **kw))


def walls(ax, xc, hw_in, hw_out, y_lo, y_hi, fc, ec=INK, z=2, **kw):
    """Both walls of a tube or ring cut through its axis."""
    for x0 in (xc - hw_out, xc + hw_in):
        rect(ax, x0, y_lo, hw_out - hw_in, y_hi - y_lo, fc, ec=ec, z=z, **kw)


def text(ax, panel, x, y, s, **kw):
    kw.setdefault("fontsize", LABEL_FS)
    t = ax.text(x, y, s, zorder=20, **kw)
    TEXTS.append((t, panel))
    return t


def label(ax, panel, s, target, xy_text, color=INK):
    """Left-aligned label at xy_text with a straight leader to target."""
    x, y = xy_text
    halo = [pe.withStroke(linewidth=1.8, foreground="white")]
    ax.plot([x - 0.03, target[0]], [y, target[1]], color=color,
            lw=LEADER_LW, zorder=15, solid_capstyle="butt", path_effects=halo)
    ax.plot(*target, marker="o", ms=2.6, mfc="white", mec=color, mew=0.6,
            zorder=16)
    return text(ax, panel, x, y, s, ha="left", va="center", color=color,
                linespacing=1.15)


def zigzag(xa, xb, y, amp=0.035, n=6):
    xs = [xa + (xb - xa) * i / (2 * n) for i in range(2 * n + 1)]
    ys = [y + (0 if i in (0, 2 * n) else (amp if i % 2 else -amp))
          for i in range(2 * n + 1)]
    return xs, ys


def draw_break(ax, xc, y_lo, y_hi):
    """Pair of break lines; everything between them is omitted."""
    lo_x, lo_y = zigzag(xc - BREAK_HW, xc + BREAK_HW, y_lo)
    hi_x, hi_y = zigzag(xc - BREAK_HW, xc + BREAK_HW, y_hi)
    poly = list(zip(lo_x, lo_y)) + list(zip(hi_x[::-1], hi_y[::-1]))
    ax.add_patch(Polygon(poly, closed=True, facecolor="white",
                         edgecolor="none", zorder=8))
    ax.plot(lo_x, lo_y, color=INK, lw=0.7, zorder=9)
    ax.plot(hi_x, hi_y, color=INK, lw=0.7, zorder=9)


def draw_end(ax, xc, y):
    """Single break line where the drawing of the column stops."""
    xs, ys = zigzag(xc - BREAK_HW, xc + BREAK_HW, y)
    ax.add_patch(Polygon(list(zip(xs, ys)) + [(xc + BREAK_HW, y - 0.2),
                                              (xc - BREAK_HW, y - 0.2)],
                         closed=True, facecolor="white", edgecolor="none",
                         zorder=8))
    ax.plot(xs, ys, color=INK, lw=0.7, zorder=9)


def draw_top(ax, xc):
    """Pyrometer and housing, quartz disc on its O-ring, top flange."""
    rect(ax, xc - 0.10, Y_EYE_BOT, 0.20, Y_EYE_TOP - Y_EYE_BOT, "0.85", z=4)
    rect(ax, xc - BODY_HW, Y_BODY_BOT, 2 * BODY_HW, Y_BODY_TOP - Y_BODY_BOT,
         "white", z=4, lw=0.8)
    ax.add_patch(Ellipse((xc, Y_LENS), 0.32, 0.05, facecolor="0.80",
                         edgecolor=INK, linewidth=LW, zorder=5))
    walls(ax, xc, SLEEVE_IN, SLEEVE_OUT, FIT_TOP, SLEEVE_TOP, PRINTED, z=3,
          hatch="////")
    walls(ax, xc, TUBE_IN, FLANGE_HW, FIT_BOT, FIT_TOP, PRINTED, z=3,
          hatch="////")
    rect(ax, xc - FLANGE_HW, DISC_BOT, 2 * FLANGE_HW, DISC_TOP - DISC_BOT,
         QUARTZ, z=3)
    for s in (-1, 1):
        ax.add_patch(Circle((xc + s * ORING_X, ORING_Y), ORING_R,
                            facecolor="0.15", edgecolor="none", zorder=3))
    walls(ax, xc, TUBE_IN, FLANGE_HW, FLG_BOT, FLG_TOP, "0.75", z=3)
    walls(ax, xc, TUBE_IN, TUBE_OUT, BREAK_HI - 0.03, FLG_BOT, "white",
          ec="0.35")


def draw_tube_and_coil(ax, xc):
    walls(ax, xc, TUBE_IN, TUBE_OUT, Y_BOTTOM - 0.1, BREAK_LO + 0.03, QUARTZ,
          ec="0.35")
    for k in range(7):
        for s, start in ((-1, -3.25), (1, -2.75)):
            y = Y_COIL + (start + k) * COIL_PITCH
            ax.add_patch(Wedge((xc + s * COIL_X, y), COIL_R, 0, 360,
                               width=COIL_R - COIL_RIN, facecolor=COPPER,
                               edgecolor="0.35", linewidth=0.5, zorder=2))


def draw_cone(ax, xc, y_view, a=0.15, spot=0.022):
    """Measuring cone from the lens narrowing to the spot, and its axis."""
    poly = [(xc - a, Y_LENS), (xc + a, Y_LENS), (xc + spot, y_view),
            (xc - spot, y_view)]
    ax.add_patch(Polygon(poly, closed=True, facecolor=ACCENT, alpha=0.20,
                         edgecolor="none", zorder=6))
    for s in (-1, 1):
        ax.plot([xc + s * a, xc + s * spot], [Y_LENS, y_view], color=ACCENT,
                lw=0.5, alpha=0.9, zorder=6)
    ax.plot([xc, xc], [Y_LENS, y_view], color=ACCENT, lw=1.0, zorder=7)
    rect(ax, xc - spot, y_view, 2 * spot, 0.014, ACCENT, ec="none", z=7)


def draw_crucible(ax, xc, y0):
    """Graphite cup and stepped lid with window and bore, discs, specimen."""
    z = 3
    rect(ax, xc - CRU_HW, y0, 2 * CRU_HW, H_CUP, GRAPHITE, z=z)
    rect(ax, xc - CAV_HW, y0 + H_BASE, 2 * CAV_HW, H_CUP - H_BASE, "white",
         ec="none", z=z)
    y = y0 + H_BASE
    rect(ax, xc - DISC_HW, y, 2 * DISC_HW, H_LDISC, ALUMINA, z=z)
    y += H_LDISC
    rect(ax, xc - SPEC_HW, y, 2 * SPEC_HW, H_SPEC, NICKEL, z=z)
    y += H_SPEC
    rect(ax, xc - DISC_HW, y, 2 * DISC_HW, H_UDISC, ALUMINA, z=z)
    y_view = y0 + H_VIEW
    lid = [(xc - CAV_HW, y_view), (xc + CAV_HW, y_view),
           (xc + CAV_HW, y0 + H_CUP), (xc + STEP_HW, y0 + H_CUP),
           (xc + STEP_HW, y0 + H_CRU), (xc - STEP_HW, y0 + H_CRU),
           (xc - STEP_HW, y0 + H_CUP), (xc - CAV_HW, y0 + H_CUP)]
    ax.add_patch(Polygon(lid, closed=True, facecolor=GRAPHITE, edgecolor=INK,
                         linewidth=LW, zorder=z))
    y_rec = y0 + H_CRU - H_REC
    rect(ax, xc - REC_HW, y_rec, 2 * REC_HW, H_REC + 0.002, "white",
         ec="none", z=z + 0.1)
    rect(ax, xc - BORE_HW, y_view, 2 * BORE_HW, y_rec - y_view + 0.002,
         "white", ec="none", z=z + 0.1)
    for s in (-1, 1):
        ax.plot([xc + s * BORE_HW] * 2, [y_view, y_rec], color=INK, lw=LW,
                zorder=z + 0.2)
        ax.plot([xc + s * BORE_HW, xc + s * REC_HW, xc + s * REC_HW],
                [y_rec, y_rec, y0 + H_CRU], color=INK, lw=LW, zorder=z + 0.2)
    rect(ax, xc - WIN_HW, y_rec, 2 * WIN_HW, H_WIN, SAPPHIRE, z=z + 0.3)
    walls(ax, xc, 0.20, 0.25, Y_BOTTOM - 0.1, y0, ALUMINA)   # support tube
    return y_view, y_rec


def draw_stack(ax, xc, y0):
    """Ta / YSZ / Ta on the BN stub and the alumina support tube."""
    rect(ax, xc - BN_HW, y0 - H_BN, 2 * BN_HW, H_BN, BN, z=3)
    rect(ax, xc - TA_HW, y0, 2 * TA_HW, H_TA, TANTALUM, z=3)
    rect(ax, xc - YSZ_HW, y0 + H_TA, 2 * YSZ_HW, H_YSZ, YSZ, z=3)
    rect(ax, xc - TA_HW, y0 + H_TA + H_YSZ, 2 * TA_HW, H_TA, TANTALUM, z=3)
    walls(ax, xc, 0.20, 0.25, Y_BOTTOM - 0.1, y0 - H_BN, ALUMINA)
    return y0 + 2 * H_TA + H_YSZ


def build():
    fig = plt.figure(figsize=(FIG_W, FIG_H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, FIG_W)
    ax.set_ylim(0, FIG_H)
    ax.set_aspect("equal")
    ax.axis("off")

    xa, xb = COL_X, PANEL_W + COL_X
    lx_a, lx_b = xa + LABEL_DX, xb + LABEL_DX
    coil_top = (Y_COIL + 3.25 * COIL_PITCH + 0.7 * COIL_R)   # right side
    for xc in (xa, xb):
        draw_top(ax, xc)
        draw_tube_and_coil(ax, xc)
    y0 = Y0_CRU
    yv_a, y_rec = draw_crucible(ax, xa, y0)
    yv_b = draw_stack(ax, xb, Y0_STACK)
    for xc, yv in ((xa, yv_a), (xb, yv_b)):
        draw_cone(ax, xc, yv)
        draw_break(ax, xc, BREAK_LO, BREAK_HI)
        draw_end(ax, xc, Y_BOTTOM)

    for i, x in enumerate((0.03, PANEL_W + 0.03)):
        text(ax, i, x, FIG_H - 0.04, "(a)" if i == 0 else "(b)",
             fontsize=9, fontweight="bold", ha="left", va="top")
    text(ax, 1, FIG_W - 0.03, FIG_H - 0.04, "Not to scale", style="italic",
         ha="right", va="top")

    # ---- panel (a): nickel anneals, graphite crucible ----
    P = 0
    label(ax, P, "Through-the-lens viewfinder",
          (xa + 0.10, (Y_EYE_TOP + Y_EYE_BOT) / 2), (lx_a, Y_EYE_TOP - 0.03))
    label(ax, P, "Two-color (ratio) pyrometer\n(LumaSense IMPAC\n"
          "ISR 6 Advanced)", (xa + BODY_HW, 5.31), (lx_a, 5.31))
    text(ax, P, xa, 5.27, "0.9 and\n1.05 µm", fontsize=7, ha="center",
         va="center", linespacing=1.1)
    label(ax, P, "Lens", (xa + 0.16, Y_LENS), (lx_a, Y_LENS - 0.02))
    label(ax, P, "3D-printed housing\n(KF40-sized fitting)",
          (xa + SLEEVE_OUT - 0.02, 4.75), (lx_a, 4.69))
    label(ax, P, "Fused-quartz disc\n(55 mm, 1.5 mm thick),\n"
          "pressed against an O-ring;\nseals the top of the chamber",
          (xa + 0.62, (DISC_TOP + DISC_BOT) / 2), (lx_a, 4.16))
    label(ax, P, "Sight line, straight down\nthe chamber axis", (xa, 3.58),
          (lx_a, 3.58), color=ACCENT)
    label(ax, P, "Fused-quartz tube (chamber)", (xa + TUBE_OUT, 3.24),
          (lx_a, 3.24))
    label(ax, P, "Liquid-cooled copper\nwork coil",
          (xa + COIL_X + 0.7 * COIL_R, coil_top), (lx_a, 2.97))
    label(ax, P, "Sapphire window\n(9.5 mm dia., 0.5 mm thick)",
          (xa + 0.12, y_rec + H_WIN / 2), (lx_a, 2.66))
    label(ax, P, "Graphite lid", (xa + 0.21, y0 + 0.62), (lx_a, 2.43))
    label(ax, P, "3.5 mm sighting bore", (xa + BORE_HW, y0 + 0.44),
          (lx_a, 2.26))
    label(ax, P, "Alumina disc (14 mm dia.) on\nthe specimen: viewed surface",
          (xa + 0.21, yv_a - H_UDISC / 2), (lx_a, 2.03))
    label(ax, P, "Ni specimen, between\ntwo alumina discs",
          (xa + 0.10, y0 + H_BASE + H_LDISC + H_SPEC / 2), (lx_a, 1.72))
    label(ax, P, "Graphite crucible body\n(assembled height 13 mm)",
          (xa + CRU_HW - 0.05, y0 + 0.04), (lx_a, 1.40))
    label(ax, P, "Alumina support tube", (xa + 0.25, 1.06), (lx_a, 1.06))

    # Working distance, stated only for the nickel anneals.
    xd = 0.47
    ext = dict(color="0.45", lw=0.4, zorder=1)
    ax.plot([xd - 0.06, xa - SLEEVE_OUT], [Y_LENS, Y_LENS], **ext)
    ax.plot([xd - 0.06, xa - CRU_HW], [yv_a, yv_a], ls=(0, (2, 1.5)), **ext)
    ax.annotate("", xy=(xd, yv_a), xytext=(xd, Y_LENS),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.6, color=INK,
                                shrinkA=0, shrinkB=0, mutation_scale=6),
                zorder=10)
    text(ax, P, xd - 0.05, (Y_LENS + yv_a) / 2,
         "Lens to viewed surface (nickel anneals):\n"
         "0.30 to 0.39 m (central estimate 0.33 m)\n"
         "Focused spot there: 0.9 to 1.2 mm across",
         rotation=90, ha="right", va="center", multialignment="center",
         linespacing=1.2)
    text(ax, P, 0.05, 0.40,
         "Drawn: lidded crucible with sapphire window (later anneals).\n"
         "The 1300 °C operating-curve point used a crucible without a lid.",
         fontsize=NOTE_FS, ha="left", va="top", color="0.2", linespacing=1.2)

    # ---- panel (b): ceramic (YSZ) configuration ----
    P = 1
    xbr = xb + FLANGE_HW + 0.06
    ax.plot([xbr - 0.04, xbr, xbr, xbr - 0.04],
            [Y_EYE_TOP, Y_EYE_TOP, FLG_BOT, FLG_BOT], color=INK, lw=0.5,
            zorder=10)
    text(ax, P, xbr + 0.06, (Y_EYE_TOP + FLG_BOT) / 2,
         "Pyrometer, housing,\nand quartz disc\nas in (a)", ha="left",
         va="center", linespacing=1.15)
    label(ax, P, "Sight line", (xb, 3.58), (lx_b, 3.58), color=ACCENT)
    label(ax, P, "Fused-quartz tube", (xb + TUBE_OUT, 3.24), (lx_b, 3.24))
    label(ax, P, "Work coil", (xb + COIL_X + 0.7 * COIL_R, coil_top),
          (lx_b, 2.97))
    label(ax, P, "Upper tantalum susceptor\nblock; its top face is the\n"
          "viewed surface", (xb + 0.20, yv_b - 0.10), (lx_b, 2.58))
    label(ax, P, "YSZ specimen", (xb + 0.18, Y0_STACK + H_TA + H_YSZ / 2),
          (lx_b, 2.14))
    label(ax, P, "Lower tantalum\nsusceptor block",
          (xb + 0.20, Y0_STACK + H_TA / 2), (lx_b, 1.86))
    label(ax, P, "Boron nitride stub\n(diffusion barrier)",
          (xb + 0.30, Y0_STACK - H_BN / 2), (lx_b, 1.48))
    label(ax, P, "Alumina support tube", (xb + 0.25, 1.06), (lx_b, 1.06))
    text(ax, P, PANEL_W + 0.05, 0.40,
         "Lens-to-surface distance and spot size:\n"
         "not recorded for this configuration.",
         fontsize=NOTE_FS, ha="left", va="top", color="0.2", linespacing=1.2)
    return fig


def check_layout(fig):
    """List text that overlaps other text or leaves its panel or the page."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    dpi = fig.dpi
    boxes = [(t, p, t.get_window_extent(r)) for t, p in TEXTS]
    problems = []
    for t, p, bb in boxes:
        x0, x1, y0, y1 = bb.x0 / dpi, bb.x1 / dpi, bb.y0 / dpi, bb.y1 / dpi
        if x0 < 0.02 or y0 < 0.02 or x1 > FIG_W - 0.02 or y1 > FIG_H - 0.02:
            problems.append(f"outside figure: {t.get_text()!r}")
        lo, hi = p * PANEL_W + 0.02, (p + 1) * PANEL_W - 0.05
        if t.get_text() != "Not to scale" and (x0 < lo or x1 > hi):
            problems.append(f"outside panel {p}: {t.get_text()!r} "
                            f"({x0:.2f}-{x1:.2f} in)")
    for i, (ti, _, bi) in enumerate(boxes):
        for tj, _, bj in boxes[i + 1:]:
            if bi.overlaps(bj):
                problems.append(f"overlap: {ti.get_text()!r} / "
                                f"{tj.get_text()!r}")
    return problems


def main():
    fig = build()
    problems = check_layout(fig)
    for p in problems:
        print("LAYOUT:", p, file=sys.stderr)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    fig.savefig(OUT, dpi=300, facecolor="white")
    plt.close(fig)
    print(f"wrote {os.path.relpath(OUT, os.path.dirname(HERE))}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
