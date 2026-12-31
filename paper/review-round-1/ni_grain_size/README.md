# Nickel grain sizes from the raw EBSD maps (A15)

Reviewer 1's annotation A15 asks for grain-size distributions, the
measurement method, the number of grains, mean and median, the spread, and
representative pre-anneal data. This folder computes them for the nickel
specimens from the raw TSL/EDAX OIM `.ang` files listed in
[`../ebsd_quality/ebsd_metrics.json`](../ebsd_quality/ebsd_metrics.json)
(plus `200423_Ni4N5_069/Scan3.ang`, the Fig. 4(b) map identified in
[`../ebsd_quality/fig4b_source/`](../ebsd_quality/fig4b_source/README.md)).
The results go into SI Sec. SX (Table S8, Fig. S13).

**Who did it.** An AI agent (Claude Code, `claude-opus-5-5`, run
53047734717, 31 Dec 2026) wrote the scripts, chose the settings below, ran
them, and inspected every grain map in `figures/` before using its numbers.
No person retraced or checked the grains.

**Both counts kept.** S. Baird decided on 31 Dec 2026 (PR 21, sixth
request) that Table S8 keeps both ways of counting, with twins counted
and with Σ3 twins merged.

## Method ([`scripts/ni_grain_size.py`](scripts/ni_grain_size.py))

numpy/scipy only; no OIM software, no cleanup of the data in the baseline.

1. **Valid points:** an indexing solution and confidence index CI >= 0.1
   (the threshold used for the indexing statistics in SI Table S2). Other
   points belong to no grain.
2. **Specimen region:** the filled envelope of the CI >= 0.1 points after a
   7-point closing and opening (as in `fig4b_source_check.py`). It is the
   whole map for maps that lie on the specimen, and the circular unmasked area
   of Ni4N5_069.
3. **Grains:** neighbouring valid points (6 on the hexagonal grids, 4 on the
   square ones) are joined when their misorientation, over the 24 rotations of
   the cubic group, is below **5°**. Valid points separated along a grid line
   by one or two non-valid points are compared too, so a thin unindexed band
   (a scratch, or boundary points) does not split a grain; a band between two
   different grains still separates them.
4. **Whole grains:** grains of at least **5 points** that do not come within
   **2 points** of the map border, the region outline, or an unindexed patch
   (a cluster of non-valid points at least 50 points in size and about 8
   steps wide somewhere, e.g. the debris spots on Ni4N5_069 and the central
   patch of Ni4N5_028). Everything else is "cut" or "below the minimum".
5. **Twins:** a boundary point pair is Σ3 when it lies within the Brandon
   criterion (15°/√3 = 8.66°) of 60° about ⟨111⟩. "Twins counted" treats Σ3
   boundaries as grain boundaries. "Σ3 twins merged" joins two adjacent grains
   when at least half of the point pairs on their shared boundary are Σ3
   (chains of twins merge into one grain).
6. **Size:** equivalent-circle diameter, ECD = 2√(A/π), with A = points ×
   cell area, as for the YSZ micrographs (SI Sec. SIV.A). The mean lineal
   intercept along the scan rows (no edge exclusion) is a cross-check.

## Results (baseline settings)

| Map | Anneal (pyrometer-indicated) | Grid, step | Twins | Whole grains | Cut | Mean ± SD ECD (µm) | Median (µm) | 95 % CI of mean | Area in whole grains | Mean lineal intercept (µm) |
|---|---|---|---|---:|---:|---|---:|---|---:|---:|
| Ni4N5_034, Fig. 4(a) (`reg1`) | 1200 °C, 12 h | hex, 3 µm | counted | 283 | 86 | 21.9 ± 16.5 | 16.4 | 20.2–23.9 | 67 % | 20.4 |
| | | | merged | 43 | 35 | (40.8 ± 40.9, not quoted) | (27.5) | | 44 % | 51.3 |
| Ni4N5_069 side 1, Fig. 4(b) (`Scan3`) | 1300 °C, 12 h | square, 5 µm | counted | 1275 | 226 | 43.3 ± 27.3 | 35.7 | 41.9–44.8 | 66 % | 36.4 |
| | | | merged | 315 | 129 | 85.4 ± 47.6 | 79.2 | 80.2–90.8 | 59 % | 71.4 |
| Ni4N5_069 side 2 (`069_s2/Scan1`) | 1300 °C, 12 h | square, 5 µm | counted | 1848 | 271 | 44.1 ± 27.1 | 37.0 | 42.8–45.3 | 69 % | 39.2 |
| | | | merged | 475 | 145 | 84.1 ± 48.5 | 76.9 | 79.8–88.6 | 63 % | 77.9 |
| Ni4N5_028, Fig. 3 specimen (`reg1_step5um`) | 1200 °C, 15 h (nominal, from the name of the IFrun043 log on Box; not in SI Table S4) | hex, 5 µm | counted | 457 | 132 | 36.8 ± 22.3 | 31.1 | 34.8–38.9 | 66 % | 33.3 |
| | | | merged | 104 | 67 | (63.1 ± 43.8, not quoted) | (52.8) | | 48 % | 72.2 |

Bootstrap 95 % confidence intervals (4000 resamples) cover sampling only, not
the settings. Area fractions are of the specimen region.

**Not quoted.** With twins merged, the whole grains of the Ni4N5_034 map
(500 µm field) and of the Ni4N5_028 map cover less than half of the region:
the larger merged grains are the ones the map edge cuts (the largest cut
grains are 138 µm and 240 µm across), so the whole-grain mean is biased low,
and for Ni4N5_034 it moves between 33 and 49 µm with the settings. Their
counts and intercepts are given; their mean ECD is not.

**Not usable (no whole grains, or no grain structure):**

| Map | Why |
|---|---|
| Ni4N5_081 as annealed (`scan1`, Fig. 6 specimen) | 11 × 35 µm field at 0.25 µm, inside one or two grains of a specimen whose grains are far larger (Fig. 6). The 17 "grains" of about 1 µm that the segmentation finds are clusters of misindexed points (the map was indexed with a SiGe phase file). No whole grain. |
| Ni4N5_081 after electropolishing (`boxscan_001`) | a 4-point-wide strip (0.015 × 5.3 µm). No grain. |
| Ni4N5_034, other side (`reg1_otherSide`) | 3 % of points index (shadowed by the trial holder); 0 whole grains. |
| Ni4N5_069 rough-surface region (`Scan4`) | 0.01 mm² of usable region; 0 whole grains. |
| Ni4N5_053 grooving trial (`reg1`) | 34 % of points index at CI >= 0.1; the grains break into fragments, and none is whole by the rules above. |
| `200423_Ni4N5_069_s2/Scan1_as_is_export.ang` | a re-export of `Scan1`; not analysed separately. |

## How much the numbers depend on the settings

`results/sensitivity.json` holds every combination of misorientation
threshold (2, 5, 10, 15°) × CI filter (none, 0.05, 0.1, 0.2) × minimum size
(2, 5, 10, 25 points) × cleanup (none; grain dilation) × twins (counted;
merged), plus edge widths of 1, 3 and 5 points, three unindexed-patch
settings and no bridging or one-point bridging.

Range of the mean ECD over threshold 2–15° and CI filter none–0.2 (minimum
5 points, no cleanup):

| Map | Twins counted | Σ3 twins merged |
|---|---|---|
| Ni4N5_034, Fig. 4(a) | 21.8–22.5 µm (259–307 grains) | 33.4–49.1 µm (30–50 grains), not quoted |
| Ni4N5_069 side 1, Fig. 4(b) | 40.0–45.4 µm (1086–1602) | 77.4–95.7 µm (227–389) |
| Ni4N5_069 side 2 | 41.1–47.0 µm (1330–2155) | 70.4–102.2 µm (328–512) |
| Ni4N5_028 | 34.6–40.5 µm (373–528) | 56.8–82.2 µm (55–136), not quoted |

- **Minimum grain size** moves the twins-counted mean most, because the
  small-grain tail is at the resolution limit: from 2 to 25 points the mean
  goes 19.3 → 31.8 µm (034), 37.0 → 56.7 µm (069 side 1), 37.7 → 56.3 µm
  (side 2) and 27.9 → 49.4 µm (028). Five points is 7 µm ECD on the 3 µm
  grid and 12–13 µm on the 5 µm grids, so the 034 and 069 means are not on
  the same footing.
- **Grain dilation** (cleanup) raises the twins-counted means by 8–15 %
  (034: 23.9, 069 side 1: 49.7, side 2: 49.8, 028: 39.6 µm).
- **Bridging** of one- or two-point gaps: without it, the 069 means drop by
  9–11 % (twins counted) and 19–22 % (merged), because fragments of one
  grain separated by unindexed points count as separate grains.
- **Edge width and unindexed patches** change the quoted means by less than
  2 %.
- **Σ3 merging** is the least robust step: it depends on enough indexed
  points along each twin boundary, so it moves with the CI filter and the
  threshold (table above).

## Caveats (also in the SI)

- **One map per specimen**, except Ni4N5_069 (both sides, whose means agree within
  2 %).
- **Step size:** twin lamellae and grains narrower than a few steps are lost
  or merged into neighbours, more so on the 5 µm grids.
- **Field of view:** grains comparable to the field are cut preferentially, so
  whole-grain means are biased low where whole grains cover little of the
  region (the merged values of 034 and 028 above).
- **Sheet thickness:** the one thickness on record is 53 µm before annealing
  (IFrun038 notes, Ni4N5_025). Many grains are wider than that, and Fig. 5
  shows boundaries crossing the full sheet, so these are sizes of the sheet
  surface, not three-dimensional grain sizes, and grains this large in a thin
  sheet need not grow as they would in bulk.
- **Pre-anneal data:** no map of unannealed 4N5 foil in this set is usable
  for grain size; the 2019 scans of foil with no logged anneal are discussed
  (and set aside) in
  [`../ebsd_quality/raw_foil_2019/README.md`](../ebsd_quality/raw_foil_2019/README.md).

## Files

- `scripts/ni_grain_size.py`: segmentation, statistics and sensitivity grid.
- `scripts/plot_maps.py`: inspection maps (`figures/<key>_inspect.png`: IPF-Z
  colours with boundaries, and the whole/cut grains) and the SI figure
  (`../../figures/fig_ni_grain_stats.png`).
- `results/summary.json`: baseline results per map, with the SHA-256 of each
  `.ang` file (they match `ebsd_metrics.json` and `fig4b_source.json`).
- `results/<key>_grains_{counted,merged}.csv`: every grain (points, area,
  ECD, status). `results/<key>_labels_*.npz`: the grain label of every scan
  point.
- `results/sensitivity.json`, `results/fetch_manifest.json` (Box IDs, sizes,
  SHA-256 of the fetched files).

## Rerun

```bash
python3 -E -P ../ebsd_quality/scripts/box_fetch.py --shared-link https://byu.box.com/s/myzj1xxrty9phulplxjqhrgzeqg0y32u \
    --out /tmp/ebsd_ni/data --max-bytes 0 <paths listed in scripts/ni_grain_size.py MAPS>
python3 -E -P scripts/ni_grain_size.py --data /tmp/ebsd_ni/data --out results
python3 -E -P scripts/plot_maps.py --data /tmp/ebsd_ni/data --results results --fig figures 034_reg1 069_scan3 ...
python3 -E -P scripts/plot_maps.py --data /tmp/ebsd_ni/data --results results --fig ../../figures --si
```

(`box_fetch.py` imports `download_box_docs.py` from `main`; copy it next to
the script first.) The raw files are also in the raw-data Zenodo record
(10.5281/zenodo.25837268) once it is published.
