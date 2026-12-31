#!/usr/bin/env python3
"""How much do the statistics depend on the segmentation choices?

Reruns the segmentation of each image with and without the hand
corrections and, for the automatic p. 14 markers, with the border-merge
threshold at 0.16, 0.19 (used) and 0.22 and with the small-region merge size
halved or doubled; for the hand-seeded p. 13 image, with the boundary map
smoothed by 1 or 3 px instead of 2 px and with the small-region merge size
halved or doubled. Each variant recomputes the interior-grain
ECD statistics and the grid mean lineal intercept. The spread across these
variants is reported as the segmentation uncertainty.

Output: ``results/sensitivity.json``.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grain_stats as G  # noqa: E402
import segment as S  # noqa: E402

VARIANTS = {
    "p14": [("final (hand-corrected, merge 0.19)", True, {}),
            ("automatic only, merge 0.19", False, {}),
            ("automatic only, merge 0.16", False, {"merge_below": 0.16}),
            ("automatic only, merge 0.22", False, {"merge_below": 0.22}),
            ("hand-corrected, merge 0.16", True, {"merge_below": 0.16}),
            ("hand-corrected, merge 0.22", True, {"merge_below": 0.22}),
            ("small-region merge below 50 um2 (100 used)", True, {"min_area_um2": 50.0}),
            ("small-region merge below 200 um2", True, {"min_area_um2": 200.0})],
    "p13": [("final (hand seeds + corrections)", True, {}),
            ("hand seeds only, no corrections", False, {}),
            ("boundary map smoothed 1 px (2 px used)", True, {"elev_sigma": 1.0}),
            ("boundary map smoothed 3 px", True, {"elev_sigma": 3.0}),
            ("small-region merge below 10 um2 (20 used)", True, {"min_area_um2": 10.0}),
            ("small-region merge below 40 um2", True, {"min_area_um2": 40.0})],
}


def main():
    out = {}
    for key, variants in VARIANTS.items():
        out[key] = []
        for name, use_corr, ov in variants:
            rgb, ann, r, lab = S.segment(key, use_corrections=use_corr, overrides=ov)
            _, rgb2, cal, corr = G.load(key)
            if not use_corr:
                corr = {}
            rows = G.grain_table(lab, rgb2, cal, corr)
            s = G.summarize(rows, cal, lab.shape)
            _, isumm = G.intercepts(key, lab, rgb2, cal, corr, rows)
            rec = {"variant": name, "n_regions": s["n_regions"], "n_included": s["n_included"],
                   "ecd_mean_um": round(s["ecd_mean_um"], 2), "ecd_sd_um": round(s["ecd_sd_um"], 2),
                   "ecd_median_um": round(s["ecd_median_um"], 2),
                   "mean_lineal_intercept_um": round(isumm["mean_lineal_intercept_um"], 2)}
            out[key].append(rec)
            print(key, rec)
        for q in ("ecd_mean_um", "ecd_median_um", "mean_lineal_intercept_um"):
            vals = [v[q] for v in out[key]]
            out[key + "_range_" + q] = [min(vals), max(vals)]
    (G.RESULTS / "sensitivity.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
