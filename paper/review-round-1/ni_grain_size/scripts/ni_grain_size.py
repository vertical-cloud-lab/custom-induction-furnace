#!/usr/bin/env python3
"""ni_grain_size.py - grain-size statistics of the annealed nickel EBSD maps.

Purpose (PR #21, 2026-12-31): Reviewer 1, annotation A15, asks for grain-size
distributions, the measurement method, the number of grains, mean/median and
spread. This script computes them from the raw TSL/EDAX OIM ``.ang`` files
behind main-text Fig. 4 and the other maps listed in
``../ebsd_quality/ebsd_metrics.json``. The analysis was run by an AI agent
(Claude Code); see ``../README.md``.

Method (numpy/scipy only; no OIM software involved):

1. Points: every scan point with an indexing solution and confidence index
   CI >= ``ci_min`` is *valid*. Points with no solution (Euler angles of 4 pi)
   or lower CI belong to no grain.
2. Specimen region: the filled envelope of the CI >= 0.1 points after a
   morphological closing and opening (7 x 7 points), as in
   ``../ebsd_quality/fig4b_source/fig4b_source_check.py``. For a map that
   lies wholly on the specimen this is the whole map; for the masked
   Ni4N5_069 specimen it is the circular unmasked area.
3. Grains: valid neighbouring points in the region (hexagonal grid: 6
   neighbours; square grid: 4) are joined when their misorientation, taken
   over the 24 proper rotations of the cubic group, is below ``tol`` degrees.
   Grains are the connected components.
4. Optional cleanup (``--cleanup dilation``): points of grains smaller than
   the minimum size and region points that are not valid are handed, in
   repeated passes, to the neighbouring grain that holds most of their
   neighbours (as in OIM's "grain dilation"). Off by default.
5. Sigma3 twins: a boundary point pair is Sigma3 when its misorientation is
   within the Brandon criterion (15 deg / sqrt(3) = 8.66 deg) of 60 deg about
   <111>. Two adjacent grains are merged when at least half of the point pairs
   on their shared boundary are Sigma3 ("twins merged"). Without merging,
   twin boundaries count as grain boundaries ("twins counted").
6. Whole grains: grains with fewer than ``min_points`` points are dropped, and
   so is every grain with a point within ``edge_width`` points of the map
   border or of the region outline ("cut by the map edge").
7. Sizes: area = points x cell area; equivalent-circle diameter (ECD) =
   2 sqrt(area / pi). The mean lineal intercept along the scan rows, counting
   each change of grain between successive retained points, is a cross-check
   that needs no edge exclusion.

Usage:
    python3 -I ni_grain_size.py --data DIR --out RESULTS_DIR [--figures FIG_DIR]
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

# --------------------------------------------------------------------------
# Maps analysed. role: "paper" = shown in the manuscript; "other" = also
# listed in ebsd_metrics.json. Thermal histories from SI Table S4.
MAPS = [
    dict(key="034_reg1", path="200303_Ni4N5_034_specialHolder1stTry/reg1.ang",
         specimen="Ni4N5_034", label="Fig. 4(a)", role="paper",
         history="IFrun049, 1200 C, 12 h, no flow"),
    dict(key="069_scan3", path="200423_Ni4N5_069/Scan3.ang",
         specimen="Ni4N5_069", label="Fig. 4(b), side 1", role="paper",
         history="IFrun066, 1300 C, 12 h, flow"),
    dict(key="081_scan1", path="200507_Ni4N5_081/scan1.ang",
         specimen="Ni4N5_081", label="Fig. 6 specimen, as annealed", role="paper",
         history="IFrun082, 1300 C, 20 h, flow"),
    dict(key="081_postEP", path="200511_Ni4N5_081_postEP/boxscan_001.ang",
         specimen="Ni4N5_081", label="Fig. 6 specimen, after electropolishing",
         role="paper", history="IFrun082, 1300 C, 20 h, flow"),
    dict(key="069_s2_scan1", path="200423_Ni4N5_069_s2/Scan1.ang",
         specimen="Ni4N5_069", label="Fig. 4(b) specimen, side 2", role="other",
         history="IFrun066, 1300 C, 12 h, flow"),
    dict(key="034_otherside", path="200303_Ni4N5_034_specialHolder1stTry/reg1_otherSide.ang",
         specimen="Ni4N5_034", label="Fig. 4(a) specimen, shadowed by trial holder",
         role="other", history="IFrun049, 1200 C, 12 h, no flow"),
    dict(key="028_reg1", path="200205_Ni4N5_028_s1/reg1_step5um.ang",
         specimen="Ni4N5_028", label="Specimen of Fig. 3", role="other",
         history="IFrun043, 1200 C, 15 h (nominal, from the Box log file name; not in SI Table S4)"),
    dict(key="053_reg1", path="200305_Ni4N5_033,053_sharpie_grooving/Ni4N5_053_grooves/reg1.ang",
         specimen="Ni4N5_053", label="Grooving-trial specimen", role="other",
         history="IFrun059, 1200 C, 12 h, flow"),
    dict(key="069_scan4", path="200423_Ni4N5_069/Scan4_lowQualityRegion.ang",
         specimen="Ni4N5_069", label="Fig. 4(b) specimen, rough-surface region",
         role="other", history="IFrun066, 1300 C, 12 h, flow"),
]

BASE = dict(tol=5.0, ci_min=0.1, min_points=5, edge_width=2, cleanup="none", hole_min=50, hole_halfwidth=4.0,
            bridge=2)
HOLES = [(0, 4.0), (50, 3.0), (50, 5.0)]  # (min points, min half-width in steps); 0 = none
TOLS = [2.0, 5.0, 10.0, 15.0]
CIS = [0.0, 0.05, 0.1, 0.2]
MINPTS = [2, 5, 10, 25]
BRANDON_SIGMA3 = 15.0 / math.sqrt(3.0)


# ------------------------------------------------------------------ reading
def read_ang(path: Path):
    hdr: dict[str, str] = {}
    rows = []
    for line in path.read_bytes().decode("latin-1").splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            body = s[1:].strip()
            if ":" in body:
                k, v = body.split(":", 1)
                hdr.setdefault(k.strip(), v.strip())
            continue
        rows.append([float(t) for t in s.split()[:10]])
    ncol = min(len(r) for r in rows)
    a = np.asarray([r[:ncol] for r in rows])
    return hdr, a


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ------------------------------------------------------------- orientation
def euler_to_quat(phi1, Phi, phi2):
    c, s = np.cos(Phi / 2.0), np.sin(Phi / 2.0)
    return np.stack([c * np.cos((phi1 + phi2) / 2.0), s * np.cos((phi1 - phi2) / 2.0),
                     s * np.sin((phi1 - phi2) / 2.0), c * np.sin((phi1 + phi2) / 2.0)], axis=-1)


def qmul(a, b):
    w1, x1, y1, z1 = np.moveaxis(a, -1, 0)
    w2, x2, y2, z2 = np.moveaxis(b, -1, 0)
    return np.stack([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
                     w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
                     w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
                     w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2], axis=-1)


def qconj(q):
    return q * np.array([1.0, -1.0, -1.0, -1.0])


def cubic_ops() -> np.ndarray:
    r = math.sqrt(0.5)
    ops = [(1.0, 0.0, 0.0, 0.0)]
    for ax in range(3):
        for w, v in ((r, r), (0.0, 1.0), (r, -r)):
            q = [w, 0.0, 0.0, 0.0]
            q[1 + ax] = v
            ops.append(tuple(q))
    for sx in (1, -1):
        for sy in (1, -1):
            for sz in (1, -1):
                ops.append((0.5, 0.5 * sx, 0.5 * sy, 0.5 * sz))
    for a, b in ((1, 2), (1, 3), (2, 3)):
        for sb in (1, -1):
            q = [0.0, 0.0, 0.0, 0.0]
            q[a], q[b] = r, r * sb
            ops.append(tuple(q))
    out = np.asarray(ops)
    assert out.shape == (24, 4)
    return out


OPS = cubic_ops()


def _unique_rots(qs: np.ndarray) -> np.ndarray:
    qs = qs * np.where(qs[:, :1] < 0, -1.0, 1.0)
    keep: list[np.ndarray] = []
    for q in qs:
        if not any(abs(abs(float(np.dot(q, k))) - 1.0) < 1e-9 for k in keep):
            keep.append(q)
    return np.asarray(keep)


# Rotations equivalent to the Sigma3 misorientation (60 deg about <111>):
_s = math.sin(math.radians(30.0)) / math.sqrt(3.0)
SIGMA3 = np.array([math.cos(math.radians(30.0)), _s, _s, _s])
T_SIGMA3 = _unique_rots(np.asarray([qmul(qmul(sj, qconj(SIGMA3)), si) for si in OPS for sj in OPS]))


def delta_q(q1, q2):
    return qmul(qconj(q1), q2)


def angle_to_set_deg(dq: np.ndarray, T: np.ndarray, chunk: int = 200000) -> np.ndarray:
    """min over t in T of rotation angle of (t * dq), in degrees."""
    out = np.empty(len(dq))
    Tc = qconj(T)  # scalar part of t*dq = dq . conj(t)
    for k in range(0, len(dq), chunk):
        m = np.abs(dq[k:k + chunk] @ Tc.T).max(axis=1)
        out[k:k + chunk] = np.degrees(2.0 * np.arccos(np.clip(m, -1.0, 1.0)))
    return out


def misorientation_deg(q1, q2):
    return angle_to_set_deg(delta_q(q1, q2), OPS)


def ipf_z_rgb(phi1, Phi, phi2):
    """Inverse-pole-figure colour of the specimen normal (Z), cubic."""
    h = np.stack([np.sin(phi2) * np.sin(Phi), np.cos(phi2) * np.sin(Phi), np.cos(Phi)], axis=-1)
    h = np.sort(np.abs(h), axis=-1)  # a <= b <= c ; [001] corner when c dominates
    a, b, c = h[..., 0], h[..., 1], h[..., 2]
    rgb = np.stack([c - b, b - a, a * math.sqrt(3.0)], axis=-1)
    rgb = rgb / np.maximum(rgb.max(axis=-1, keepdims=True), 1e-12)
    return np.clip(rgb, 0, 1) ** 0.6


# --------------------------------------------------------------------- grid
class Grid:
    def __init__(self, hdr, a):
        self.hex = hdr.get("GRID", "HexGrid").lower().startswith("hex")
        x, y = a[:, 3], a[:, 4]
        xs = np.unique(np.round(x, 5))
        ys = np.unique(np.round(y, 5))
        if self.hex:
            dx = float(np.min(np.diff(xs)))  # half step (rows offset by half a step)
            self.xstep = 2.0 * dx
            self.ystep = float(np.min(np.diff(ys)))
            self.col = np.rint(x / dx).astype(int)
            offs = [(2, 0), (-2, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
        else:
            self.xstep = float(np.min(np.diff(xs)))
            self.ystep = float(np.min(np.diff(ys))) if len(ys) > 1 else self.xstep
            self.col = np.rint(x / self.xstep).astype(int)
            offs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        self.row = np.rint(y / self.ystep).astype(int)
        self.cell = self.xstep * self.ystep
        self.n = len(a)
        self.ncols = int(self.col.max()) + 1
        self.nrows = int(self.row.max()) + 1
        P = 8
        lut = -np.ones((self.nrows + 2 * P, self.ncols + 2 * P), dtype=np.int64)
        lut[self.row + P, self.col + P] = np.arange(self.n)
        self.lut = lut
        self.offs = offs

        def look(dc, dr):
            return lut[self.row + P + dr, self.col + P + dc]

        nb = np.empty((self.n, len(offs)), dtype=np.int64)
        for k, (dc, dr) in enumerate(offs):
            nb[:, k] = look(dc, dr)
        self.nb = nb  # -1 = off the map
        fwd = [k for k, (dc, dr) in enumerate(offs) if (dr > 0) or (dr == 0 and dc > 0)]
        pi, pj = [], []
        for k in fwd:
            ok = nb[:, k] >= 0
            pi.append(np.nonzero(ok)[0])
            pj.append(nb[ok, k])
        self.pi = np.concatenate(pi)
        self.pj = np.concatenate(pj)
        # collinear 1st/2nd/3rd neighbours along each forward direction, for
        # bridging gaps of one or two non-valid points (see Segmenter.segment)
        self.lines = [(look(dc, dr), look(2 * dc, 2 * dr), look(3 * dc, 3 * dr))
                      for k, (dc, dr) in enumerate(offs) if k in fwd]

    def raster(self, values, fill=np.nan):
        """Image of a per-point quantity. Hex grids use half-step columns (each
        point covers two adjacent raster columns), so pixel aspect = ystep / (xstep/2)."""
        v = np.asarray(values)
        shape = (self.nrows, self.ncols + 1) + v.shape[1:]
        img = np.full(shape, fill, dtype=float)
        if self.hex:
            img[self.row, self.col] = v
            img[self.row, self.col + 1] = v
        else:
            img[self.row, self.col] = v
        return img

    def extent(self):
        w = (self.ncols + 1) * (self.xstep / 2.0 if self.hex else self.xstep)
        return [0.0, w, self.nrows * self.ystep, 0.0]


def specimen_region(g: Grid, ci, size: int = 7) -> np.ndarray:
    img = g.raster((ci >= 0.1).astype(float), fill=0.0) > 0.5
    st = np.ones((size, 2 * size if g.hex else size), bool)
    pr, pc = st.shape
    pad = np.pad(img, ((pr, pr), (pc, pc)), mode="edge")  # keep the map border
    m = ndi.binary_opening(ndi.binary_closing(pad, st), st)[pr:-pr, pc:-pc]
    lab, n = ndi.label(m)
    if n:
        m = lab == 1 + int(np.argmax(ndi.sum(m, lab, range(1, n + 1))))
    m = ndi.binary_fill_holes(m)
    return m[g.row, g.col]


def excluded_areas(g: Grid, region: np.ndarray, valid: np.ndarray, min_points: int,
                   min_halfwidth_steps: float = 2.0) -> np.ndarray:
    """Unindexed patches inside the region (debris, holes, shadowed areas):
    connected clusters of non-valid points with >= min_points points that are
    at least about 2 x min_halfwidth_steps steps wide somewhere. Thin features
    (one- or two-point bands along boundaries, fine scratches) do not count;
    gaps that thin are bridged in Segmenter.segment instead. Grains touching
    an excluded area count as cut."""
    bad = region & ~valid
    if min_points <= 0 or not bad.any():
        return np.zeros(g.n, bool)
    img = g.raster(bad.astype(float), fill=0.0) > 0.5
    samp = (g.ystep, g.xstep / 2.0) if g.hex else (g.ystep, g.xstep)
    edt = ndi.distance_transform_edt(img, sampling=samp)
    lab, n = ndi.label(img, structure=np.ones((3, 3), bool))
    if n == 0:
        return np.zeros(g.n, bool)
    ids = np.arange(1, n + 1)
    npts = ndi.sum(img, lab, ids) / (2.0 if g.hex else 1.0)
    width = ndi.maximum(edt, lab, ids)
    keep = ids[(npts >= min_points) & (width >= min_halfwidth_steps * g.xstep)]
    flag = np.isin(lab, keep)
    return flag[g.row, g.col] & bad


def edge_zone(g: Grid, region: np.ndarray, width: int, holes=None) -> np.ndarray:
    nbr_ok = (g.nb >= 0)
    inside = region if holes is None else (region & ~holes)
    nbr_in = np.where(nbr_ok, inside[np.clip(g.nb, 0, None)], False)
    zone = region & ~(nbr_in.all(axis=1))  # touches map border, region outline or an excluded area
    for _ in range(max(width - 1, 0)):
        grow = np.zeros(g.n, bool)
        for k in range(g.nb.shape[1]):
            j = g.nb[:, k]
            ok = j >= 0
            grow[ok] |= zone[j[ok]]
        zone = region & (zone | grow)
    return zone


# --------------------------------------------------------------- segmenting
class Segmenter:
    def __init__(self, path: Path):
        self.hdr, a = read_ang(path)
        self.a = a
        self.g = Grid(self.hdr, a)
        phi1, Phi, phi2 = a[:, 0], a[:, 1], a[:, 2]
        self.ci = a[:, 6]
        self.solved = phi1 < 12.0  # 4*pi (12.566) marks "no solution"
        self.q = euler_to_quat(phi1, Phi, phi2)
        self.rgb = ipf_z_rgb(phi1, Phi, phi2)
        self.region = specimen_region(self.g, self.ci)
        g = self.g
        self.mis = misorientation_deg(self.q[g.pi], self.q[g.pj])
        self.sigma3_dev = angle_to_set_deg(delta_q(self.q[g.pi], self.q[g.pj]), T_SIGMA3)
        self._zones: dict = {}

    def zone(self, width, ci_min, hole_min, hole_hw=None):
        hole_hw = BASE["hole_halfwidth"] if hole_hw is None else hole_hw
        key = (width, ci_min, hole_min, hole_hw)
        if key not in self._zones:
            valid = self.solved & (self.ci >= ci_min) & self.region
            holes = excluded_areas(self.g, self.region, valid, hole_min, hole_hw)
            self._zones[key] = edge_zone(self.g, self.region, width, holes)
        return self._zones[key]

    def segment(self, tol, ci_min, bridge=2):
        """Connected components of valid points joined below ``tol``. Valid
        points separated along a grid line by up to ``bridge`` non-valid points
        are compared too, so thin unindexed bands (scratches, boundary
        points) do not split a grain; a band between two different grains
        still separates them because their misorientation exceeds ``tol``."""
        g = self.g
        valid = self.solved & (self.ci >= ci_min) & self.region
        ok = valid[g.pi] & valid[g.pj] & (self.mis < tol)
        I, J = [g.pi[ok]], [g.pj[ok]]
        for j1, j2, j3 in g.lines:
            v1 = np.where(j1 >= 0, valid[np.clip(j1, 0, None)], False)
            v2 = np.where(j2 >= 0, valid[np.clip(j2, 0, None)], False)
            v3 = np.where(j3 >= 0, valid[np.clip(j3, 0, None)], False)
            in1 = np.where(j1 >= 0, self.region[np.clip(j1, 0, None)], False)
            in2 = np.where(j2 >= 0, self.region[np.clip(j2, 0, None)], False)
            cands = []
            if bridge >= 1:
                cands.append((valid & in1 & ~v1 & v2, j2))
            if bridge >= 2:
                cands.append((valid & in1 & in2 & ~v1 & ~v2 & v3, j3))
            for c, jj in cands:
                ii = np.nonzero(c)[0]
                if len(ii):
                    mm = misorientation_deg(self.q[ii], self.q[jj[ii]]) < tol
                    I.append(ii[mm])
                    J.append(jj[ii][mm])
        I, J = np.concatenate(I), np.concatenate(J)
        m = coo_matrix((np.ones(len(I)), (I, J)), shape=(g.n, g.n))
        _, lab = connected_components(m, directed=False)
        lab = np.where(valid, lab, -1)
        return lab

    def dilate(self, lab, min_points):
        """Grain dilation: points of small grains and invalid region points are
        assigned to the neighbouring grain holding most of their neighbours."""
        g = self.g
        lab = lab.copy()
        ids, cnt = np.unique(lab[lab >= 0], return_counts=True)
        small = set(ids[cnt < min_points].tolist())
        if small:
            lab[np.isin(lab, list(small))] = -1
        todo = self.region & (lab < 0)
        for _ in range(500):
            if not todo.any():
                break
            idx = np.nonzero(todo)[0]
            nl = np.where(g.nb[idx] >= 0, lab[np.clip(g.nb[idx], 0, None)], -1)
            best = np.full(len(idx), -1)
            bestn = np.zeros(len(idx), int)
            for k in range(nl.shape[1]):
                cand = nl[:, k]
                n_k = (nl == cand[:, None]).sum(axis=1)
                better = (cand >= 0) & (n_k > bestn)
                best[better], bestn[better] = cand[better], n_k[better]
            assign = best >= 0
            if not assign.any():
                break
            lab[idx[assign]] = best[assign]
            todo[idx[assign]] = False
        return lab

    def merge_twins(self, lab):
        g = self.g
        li, lj = lab[g.pi], lab[g.pj]
        b = (li >= 0) & (lj >= 0) & (li != lj)
        a_, c_ = np.minimum(li[b], lj[b]), np.maximum(li[b], lj[b])
        s3 = self.sigma3_dev[b] <= BRANDON_SIGMA3
        if not len(a_):
            return lab.copy(), dict(n_boundary_pairs=0)
        key = a_.astype(np.int64) * (lab.max() + 1) + c_
        uk, inv = np.unique(key, return_inverse=True)
        tot = np.bincount(inv)
        s3n = np.bincount(inv, weights=s3.astype(float))
        merge = s3n >= 0.5 * tot
        n = int(lab.max()) + 1
        A = uk[merge] // (lab.max() + 1)
        C = uk[merge] % (lab.max() + 1)
        m = coo_matrix((np.ones(len(A)), (A, C)), shape=(n, n))
        _, root = connected_components(m, directed=False)
        out = np.where(lab >= 0, root[np.clip(lab, 0, None)], -1)
        return out, dict(n_boundary_pairs=int(b.sum()), frac_pairs_sigma3=float(s3.mean()),
                         n_grain_pairs=int(len(uk)), n_grain_pairs_merged=int(merge.sum()))

    def grains(self, lab, min_points, edge_width, ci_min, hole_min, hole_hw=None):
        """Per-grain table of whole grains, plus bookkeeping of the cut ones."""
        g = self.g
        zone = self.zone(edge_width, ci_min, hole_min, hole_hw)
        sel = lab >= 0
        ids, inv, cnt = np.unique(lab[sel], return_inverse=True, return_counts=True)
        cut = np.bincount(inv, weights=zone[sel].astype(float)) > 0
        big = cnt >= min_points
        whole = big & ~cut
        area = cnt * g.cell
        ecd = 2.0 * np.sqrt(area / math.pi)
        res = dict(ids=ids, n_points=cnt, area=area, ecd=ecd, whole=whole, cut=cut & big,
                   small=~big)
        return res

    def intercept(self, lab, keep_ids):
        """Mean lineal intercept along scan rows. Points outside retained grains
        are skipped; each change of grain between successive retained points on
        a row counts one intercept. Line length = retained points x xstep."""
        g = self.g
        keep = np.isin(lab, keep_ids) & self.region
        order = np.lexsort((g.col, g.row))
        r, l, k = g.row[order], lab[order], keep[order]
        r, l = r[k], l[k]
        same_row = r[1:] == r[:-1]
        changes = int(((l[1:] != l[:-1]) & same_row).sum())
        length = float(k.sum() * g.xstep)
        return length / changes if changes else float("nan"), changes, length


def stats(ecd, area):
    if len(ecd) == 0:
        return dict(n=0)
    out = dict(n=int(len(ecd)), mean=float(ecd.mean()), median=float(np.median(ecd)),
               sd=float(ecd.std(ddof=1)) if len(ecd) > 1 else float("nan"),
               min=float(ecd.min()), max=float(ecd.max()),
               area_weighted_mean=float((ecd * area).sum() / area.sum()),
               p10=float(np.percentile(ecd, 10)), p90=float(np.percentile(ecd, 90)))
    if len(ecd) >= 10:
        rng = np.random.default_rng(0)
        bs = rng.choice(ecd, size=(4000, len(ecd)), replace=True).mean(axis=1)
        out["mean_ci95"] = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    return out


def run_one(seg: Segmenter, tol, ci_min, min_points, edge_width, cleanup, twins, hole_min=None,
            hole_hw=None, bridge=None):
    hole_min = BASE["hole_min"] if hole_min is None else hole_min
    hole_hw = BASE["hole_halfwidth"] if hole_hw is None else hole_hw
    bridge = BASE["bridge"] if bridge is None else bridge
    lab = seg.segment(tol, ci_min, bridge=bridge)
    if cleanup == "dilation":
        lab = seg.dilate(lab, min_points)
    info = {}
    if twins == "merged":
        lab, info = seg.merge_twins(lab)
    gr = seg.grains(lab, min_points, edge_width, ci_min, hole_min if cleanup == "none" else 0, hole_hw)
    w = gr["whole"]
    s = stats(gr["ecd"][w], gr["area"][w])
    keep_ids = gr["ids"][~gr["small"]]
    L, nint, length = seg.intercept(lab, keep_ids)
    reg_area = float(seg.region.sum() * seg.g.cell)
    s.update(dict(
        tol_deg=tol, ci_min=ci_min, min_points=min_points, edge_width=edge_width,
        cleanup=cleanup, twins=twins, hole_min=hole_min, hole_halfwidth_steps=hole_hw, bridge=bridge,
        n_grains_cut_by_edge=int(gr["cut"].sum()),
        n_grains_below_min=int(gr["small"].sum()),
        frac_region_area_in_whole_grains=float(gr["area"][w].sum() / reg_area) if reg_area else float("nan"),
        frac_region_area_in_cut_grains=float(gr["area"][gr["cut"]].sum() / reg_area) if reg_area else float("nan"),
        largest_cut_grain_ecd=float(gr["ecd"][gr["cut"]].max()) if gr["cut"].any() else float("nan"),
        mean_lineal_intercept=L, n_intercepts=nint, intercept_line_length_um=length,
    ))
    s.update({k: v for k, v in info.items()})
    return s, lab, gr


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True, help="folder holding the Box paths of MAPS")
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--no-sensitivity", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    summary, sens = [], []
    for mp in MAPS:
        if args.only and mp["key"] not in args.only:
            continue
        p = Path(args.data) / mp["path"]
        seg = Segmenter(p)
        g = seg.g
        rec = dict(mp)
        rec.update(sha256=sha256(p), grid="hex" if g.hex else "square", step_um=g.xstep,
                   n_points=int(g.n), extent_um=[float((g.ncols - 1) * (g.xstep / 2 if g.hex else g.xstep)),
                                                 float((g.nrows - 1) * g.ystep)],
                   cell_area_um2=g.cell, region_points=int(seg.region.sum()),
                   region_area_mm2=float(seg.region.sum() * g.cell / 1e6),
                   frac_region_valid_ci01=float((seg.solved & (seg.ci >= 0.1) & seg.region).sum() / max(seg.region.sum(), 1)))
        res = {}
        for twins in ("counted", "merged"):
            s, lab, gr = run_one(seg, BASE["tol"], BASE["ci_min"], BASE["min_points"],
                                 BASE["edge_width"], BASE["cleanup"], twins)
            res[twins] = s
            np.savez_compressed(out / f"{mp['key']}_labels_{twins}.npz", labels=lab.astype(np.int32),
                                row=g.row.astype(np.int32), col=g.col.astype(np.int32))
            with open(out / f"{mp['key']}_grains_{twins}.csv", "w", newline="") as fh:
                wtr = csv.writer(fh)
                wtr.writerow(["grain_id", "n_points", "area_um2", "ecd_um", "status"])
                for i in range(len(gr["ids"])):
                    st = "whole" if gr["whole"][i] else ("cut_by_edge" if gr["cut"][i] else "below_min_size")
                    wtr.writerow([int(gr["ids"][i]), int(gr["n_points"][i]), f"{gr['area'][i]:.3f}",
                                  f"{gr['ecd'][i]:.3f}", st])
        rec["baseline"] = res
        summary.append(rec)
        print(f"{mp['key']}: {rec['grid']} {g.xstep:g} um, region {rec['region_area_mm2']:.4f} mm2, "
              f"whole grains {res['counted']['n']} (twins counted) / {res['merged']['n']} (merged); "
              f"mean {res['counted'].get('mean', float('nan')):.1f} / {res['merged'].get('mean', float('nan')):.1f} um; "
              f"cut {res['counted']['n_grains_cut_by_edge']} / {res['merged']['n_grains_cut_by_edge']}; "
              f"MLI {res['counted']['mean_lineal_intercept']:.1f} / {res['merged']['mean_lineal_intercept']:.1f}")
        if args.no_sensitivity:
            continue
        for tol in TOLS:
            for ci_min in CIS:
                for mpts in MINPTS:
                    for cleanup in ("none", "dilation"):
                        for twins in ("counted", "merged"):
                            s, _, _ = run_one(seg, tol, ci_min, mpts, BASE["edge_width"], cleanup, twins)
                            s["key"] = mp["key"]
                            sens.append(s)
        for ew in (1, 3, 5):
            for twins in ("counted", "merged"):
                s, _, _ = run_one(seg, BASE["tol"], BASE["ci_min"], BASE["min_points"], ew, "none", twins)
                s["key"] = mp["key"]
                sens.append(s)
        for hm, hw in HOLES:
            for twins in ("counted", "merged"):
                s, _, _ = run_one(seg, BASE["tol"], BASE["ci_min"], BASE["min_points"], BASE["edge_width"],
                                  "none", twins, hole_min=hm, hole_hw=hw)
                s["key"] = mp["key"]
                sens.append(s)
        for br in (0, 1):
            for twins in ("counted", "merged"):
                s, _, _ = run_one(seg, BASE["tol"], BASE["ci_min"], BASE["min_points"], BASE["edge_width"],
                                  "none", twins, bridge=br)
                s["key"] = mp["key"]
                sens.append(s)
    (out / "summary.json").write_text(json.dumps(dict(base=BASE, brandon_sigma3_deg=BRANDON_SIGMA3,
                                                      maps=summary), indent=1))
    if sens:
        (out / "sensitivity.json").write_text(json.dumps(sens, indent=0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
