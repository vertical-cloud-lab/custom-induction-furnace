#!/usr/bin/env python3
"""grain_size_ang.py - rough grain sizes from raw TSL/EDAX OIM ``.ang`` files.

Purpose (PR #21, 2026-12-31): check whether the 2019 scans of nickel foil
(``191116_Ni200_002_side1``, ``191119_Ni4N5_001_side1``,
``191204_Ni4N5_001a_side1``) look unannealed, by comparing their grain size
and shape with two annealed maps from the paper (Fig. 4(a) specimen
``Ni4N5_034`` and the ``Ni4N5_028`` map of Fig. 3's specimen). It is a
screening tool, not the grain-size statistics Reviewer 1 asked for (A5).

Method (numpy only, no cleanup of the data):

* points with CI >= 0.1 are kept; the rest are left out of every grain;
* neighbours on the scan grid (hexagonal: 6 neighbours; square: 4) are
  joined when their misorientation, with the 24 cubic symmetry operators,
  is below ``--tol`` degrees (default 5, the OIM default grain tolerance);
  twin boundaries therefore count as grain boundaries;
* grains with fewer than ``--min-points`` points (default 5) are dropped, and
  so are grains that touch the edge of the map;
* for each grain: area = points x cell area, equivalent-circle diameter
  (ECD), and aspect ratio sqrt(l1/l2) from the second moments of its point
  coordinates.

Note that a coarse step cannot resolve grains smaller than a few steps, so
the mean ECD of a 5 um map is biased upward relative to a 1 um map.

Usage:
    python3 -E -P grain_size_ang.py --json OUT.json FILE.ang [FILE.ang ...]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np


def read_ang(path: Path):
    hdr: dict[str, str] = {}
    rows = []
    for line in path.read_bytes().decode("latin-1").splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            body = s[1:].strip()
            if ":" in body and body.split(":")[0].strip().isupper():
                k, v = body.split(":", 1)
                hdr.setdefault(k.strip(), v.strip())
            else:
                parts = body.split(None, 1)
                if len(parts) == 2:
                    hdr.setdefault(parts[0], parts[1].strip())
            continue
        rows.append([float(x) for x in s.split()[:8]])
    a = np.asarray(rows)
    return hdr, a


def euler_to_quat(phi1, Phi, phi2):
    """Bunge Euler angles (rad) -> unit quaternions (w, x, y, z)."""
    c = np.cos(Phi / 2.0)
    s = np.sin(Phi / 2.0)
    return np.stack([c * np.cos((phi1 + phi2) / 2.0),
                     s * np.cos((phi1 - phi2) / 2.0),
                     s * np.sin((phi1 - phi2) / 2.0),
                     c * np.sin((phi1 + phi2) / 2.0)], axis=-1)


def cubic_ops() -> np.ndarray:
    r = math.sqrt(0.5)
    ops = [(1, 0, 0, 0)]
    for ax in range(3):  # 90, 180, 270 deg about <100>
        for w, v in ((r, r), (0.0, 1.0), (r, -r)):
            q = [w, 0.0, 0.0, 0.0]
            q[1 + ax] = v
            ops.append(tuple(q))
    for sx in (1, -1):  # 120 / 240 deg about <111>
        for sy in (1, -1):
            for sz in (1, -1):
                ops.append((0.5, 0.5 * sx, 0.5 * sy, 0.5 * sz))
    for a, b in ((1, 2), (1, 3), (2, 3)):  # 180 deg about <110>
        for sb in (1, -1):
            q = [0.0, 0.0, 0.0, 0.0]
            q[a] = r
            q[b] = r * sb
            ops.append(tuple(q))
    out = np.asarray(ops, dtype=float)
    assert out.shape == (24, 4)
    return out


OPS = cubic_ops()
# scalar part of (dq (x) s) = dq . (s0, -s1, -s2, -s3)
OPS_DOT = OPS * np.array([1.0, -1.0, -1.0, -1.0])


def misorientation_deg(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
    w1, x1, y1, z1 = (q1[:, i] for i in range(4))
    w2, x2, y2, z2 = (q2[:, i] for i in range(4))
    # dq = conj(q1) (x) q2
    dq = np.stack([w1 * w2 + x1 * x2 + y1 * y2 + z1 * z2,
                   w1 * x2 - x1 * w2 - y1 * z2 + z1 * y2,
                   w1 * y2 + x1 * z2 - y1 * w2 - z1 * x2,
                   w1 * z2 - x1 * y2 + y1 * x2 - z1 * w2], axis=-1)
    m = np.abs(dq @ OPS_DOT.T).max(axis=1)
    return np.degrees(2.0 * np.arccos(np.clip(m, -1.0, 1.0)))


def find(parent, i):
    root = i
    while parent[root] != root:
        root = parent[root]
    while parent[i] != root:
        parent[i], i = root, parent[i]
    return root


def analyse(path: Path, tol: float, min_points: int) -> dict:
    hdr, a = read_ang(path)
    phi1, Phi, phi2, x, y, iq, ci = (a[:, i] for i in range(7))
    grid = hdr.get("GRID", "HexGrid")
    xs = np.unique(np.round(x, 4))
    ys = np.unique(np.round(y, 4))
    if grid.lower().startswith("hex"):
        xstep = float(np.min(np.diff(xs))) * 2.0  # x values come in half steps
        ystep = float(np.min(np.diff(ys)))
        col = np.rint(2.0 * x / xstep).astype(int)  # half-step units
        row = np.rint(y / ystep).astype(int)
        nbr = [(2, 0), (1, 1), (-1, 1)]  # forward neighbours (dcol, drow)
        cell = xstep * ystep
    else:
        xstep = float(np.min(np.diff(xs)))
        ystep = float(np.min(np.diff(ys)))
        col = np.rint(x / xstep).astype(int)
        row = np.rint(y / ystep).astype(int)
        nbr = [(1, 0), (0, 1)]
        cell = xstep * ystep
    n = len(a)
    index = {(c, r): i for i, (c, r) in enumerate(zip(col.tolist(), row.tolist()))}
    good = ci >= 0.1
    q = euler_to_quat(phi1, Phi, phi2)
    pairs_i, pairs_j = [], []
    for dc, dr in nbr:
        for i in range(n):
            j = index.get((col[i] + dc, row[i] + dr))
            if j is not None and good[i] and good[j]:
                pairs_i.append(i)
                pairs_j.append(j)
    pi = np.asarray(pairs_i)
    pj = np.asarray(pairs_j)
    mis = misorientation_deg(q[pi], q[pj]) if len(pi) else np.zeros(0)
    parent = list(range(n))
    for i, j in zip(pi[mis < tol].tolist(), pj[mis < tol].tolist()):
        ri, rj = find(parent, i), find(parent, j)
        if ri != rj:
            parent[rj] = ri
    roots = np.asarray([find(parent, i) for i in range(n)])
    cmin, cmax, rmin, rmax = col.min(), col.max(), row.min(), row.max()
    edge_step = 2 if grid.lower().startswith("hex") else 1
    on_edge = (col <= cmin + edge_step - 1) | (col >= cmax - edge_step + 1) | (row == rmin) | (row == rmax)
    grains = []
    for r in np.unique(roots[good]):
        members = np.where((roots == r) & good)[0]
        if len(members) < min_points:
            continue
        if on_edge[members].any():
            continue
        area = len(members) * cell
        ecd = 2.0 * math.sqrt(area / math.pi)
        xy = np.stack([x[members], y[members]], axis=1)
        cov = np.cov(xy.T) if len(members) > 2 else np.eye(2)
        ev = np.sort(np.linalg.eigvalsh(cov))
        aspect = math.sqrt(ev[1] / ev[0]) if ev[0] > 0 else float("nan")
        grains.append((area, ecd, aspect))
    g = np.asarray(grains) if grains else np.zeros((0, 3))
    hagb = float(np.mean(mis >= 15.0)) if len(mis) else float("nan")
    near60 = float(np.mean((mis >= 55.0) & (mis <= 62.8))) if len(mis) else float("nan")
    res = {
        "file": str(path),
        "grid": grid,
        "xstep_um": xstep if not grid.lower().startswith("hex") else xstep,
        "row_spacing_um": ystep,
        "n_points": int(n),
        "frac_ci_ge_0.1": float(good.mean()),
        "map_extent_um": [float(x.max() - x.min()), float(y.max() - y.min())],
        "tol_deg": tol,
        "min_points": min_points,
        "n_neighbour_pairs": int(len(mis)),
        "frac_pairs_ge_15deg": hagb,
        "frac_pairs_55_to_62.8deg": near60,
        "n_interior_grains": int(len(g)),
    }
    if len(g):
        area = g[:, 0]
        ecd = g[:, 1]
        res.update({
            "ecd_mean_um": float(ecd.mean()),
            "ecd_median_um": float(np.median(ecd)),
            "ecd_sd_um": float(ecd.std(ddof=1)) if len(ecd) > 1 else float("nan"),
            "ecd_area_weighted_mean_um": float((ecd * area).sum() / area.sum()),
            "ecd_max_um": float(ecd.max()),
            "aspect_median": float(np.nanmedian(g[:, 2])),
            "aspect_mean": float(np.nanmean(g[:, 2])),
        })
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", required=True)
    ap.add_argument("--tol", type=float, default=5.0)
    ap.add_argument("--min-points", type=int, default=5)
    ap.add_argument("--strip-prefix", default="")
    args = ap.parse_args()
    out = []
    for f in args.files:
        r = analyse(Path(f), args.tol, args.min_points)
        if args.strip_prefix and r["file"].startswith(args.strip_prefix):
            r["file"] = r["file"][len(args.strip_prefix):]
        out.append(r)
        print(f"{r['file']}: {r['grid']} step {r['xstep_um']:.3g} um, N={r['n_points']}, "
              f"grains {r['n_interior_grains']}, ECD mean {r.get('ecd_mean_um', float('nan')):.1f} "
              f"median {r.get('ecd_median_um', float('nan')):.1f} area-wtd {r.get('ecd_area_weighted_mean_um', float('nan')):.1f} um, "
              f"aspect median {r.get('aspect_median', float('nan')):.2f}, "
              f"pairs >=15 deg {r['frac_pairs_ge_15deg']:.3f}, 55-62.8 deg {r['frac_pairs_55_to_62.8deg']:.4f}")
    Path(args.json).write_text(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
