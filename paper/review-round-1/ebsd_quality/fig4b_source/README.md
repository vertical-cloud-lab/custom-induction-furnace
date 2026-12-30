# Source of main-text Fig. 4(b) and its indexing statistics

Answers the `\todo` "confirm that this scan, 069_s2/Scan1, is the source of
Fig. 4(b)" (R1.1, A3). It is not.

- `docs/SEM/200423_Ni4N5_069/IPF.png` (the Fig. 4(b) panel, built by
  `paper/build_ebsd_figure.py`) is byte-identical to `IPF.png` in the Box
  folder `200423_Ni4N5_069`, the side-1 folder (it also holds `side1.oim`).
  SHA-256 `939db906…7100`.
- Its specimen outline matches `200423_Ni4N5_069/Scan3.ang` (437 × 525 points
  at 5 µm, 2.2 × 2.6 mm; intersection over union 0.965 at zero shift), not
  `200423_Ni4N5_069_s2/Scan1.ang` (side 2, 2.9 × 2.7 mm; 0.70 at best shift).
  See `fig4b_source_comparison.png`.

| Map | Region | Area (mm²) | Points | CI ≥ 0.1 | CI ≥ 0.2 | Mean CI | No solution | Fit (°) |
|---|---|---|---|---|---|---|---|---|
| Side 1, `Scan3` (= Fig. 4(b)) | outline, 35 µm window | 3.99 | 159 676 | 79.0 % (77.0–79.6 %) | 73.4 % | 0.48 | 0.17 % | 1.23 |
| Side 1, `Scan3` | all points | 5.74 | 229 425 | 55.5 % | 51.4 % | 0.34 | 0.66 % | 1.49 |
| Side 2, `069_s2/Scan1` | outline, 35 µm window | 5.61 | 224 537 | 81.8 % (80.8–82.1 %) | 70.3 % | 0.36 | 0.07 % | 1.42 |

The outline region is the filled envelope of the CI ≥ 0.1 points after a
morphological closing and opening (ranges: 25 and 55 µm windows). The earlier
region (`ang_stats.py --region-match`: locally averaged IQ ≥ Otsu threshold)
leaves low-IQ points inside the specimen out of the region and reads higher:
85.6 % for side 1 (3.29 mm²; 82.6–90.7 % over 15–85 µm windows) and 84.0 % for
side 2 (`iq_threshold_region.json`). The manuscript and SI Table S2 now use the
outline region.

The exported IPF images show fewer black (unindexed) pixels than the raw files:
2.7 % of the specimen interior in Fig. 4(b), against 21 % of raw `Scan3`
points below CI 0.1 inside the outline; Fig. 4(a)'s `reg1_IPF.bmp` shows 0.25 %
against 11 %. The Fig. 4 caption now says so.

Reproduce (raw `.ang` files from the lab's public Box share; not committed):

```
python3 -E -P ../scripts/box_fetch.py ...   # see ../README.md
python3 -E -P fig4b_source_check.py --data DIR --figure docs/SEM/200423_Ni4N5_069/IPF.png \
    --json fig4b_source.json --overlay fig4b_source_comparison.png
python3 -E -P ../scripts/ang_stats.py --region-match Scan3 --region-match Scan1 \
    DIR/200423_Ni4N5_069/Scan3.ang DIR/200423_Ni4N5_069_s2/Scan1.ang
```
