# EBSD quality metrics for unprepared (as-annealed) Ni specimens, from raw TSL/EDAX `.ang` files

Generated 2026-12-11 from files fetched anonymously from the lab's public Box share
`https://byu.box.com/s/myzj1xxrty9phulplxjqhrgzeqg0y32u` (root folder id 56390371269).
Scripts: `scripts/box_fetch.py` (targeted, paginated fetch; reuses `scripts/download_box_docs.py` from `origin/main`),
`scripts/ang_stats.py` (all statistics; numpy only), `scripts/make_summary_tables.py` (tables A to D below from `ebsd_metrics.json`).
Full numbers (unrounded) are in `ebsd_metrics.json`.

Reproduce:
```
python3 -E -P scripts/box_fetch.py --shared-link https://byu.box.com/s/myzj1xxrty9phulplxjqhrgzeqg0y32u --out data <box paths...>
python3 -E -P scripts/ang_stats.py --strip-prefix /tmp/ebsd/data --manifest data/fetch_manifest.json \
    --json ebsd_metrics.json --region-match 200423_Ni4N5_069 --pair <Scan1.ang> <Scan1_as_is_export.ang> <files...>
python3 -E -P scripts/make_summary_tables.py ebsd_metrics.json summary_tables.md
```

## Files analysed (all 9 requested files fetched; sizes equal the Box listing and CATALOG.csv)

| Box path | Box file id | Bytes (= listed) | SHA-256 |
|---|---|---|---|
| `200507_Ni4N5_081/scan1.ang` | 662277413980 | 671015 (match) | `db8a5e86545f4df12a80e7dd01391184c9b1491cb902397a3d34b5f58b6c6860` |
| `200511_Ni4N5_081_postEP/boxscan_001.ang` | 664089760492 | 390822 (match) | `0249bd326da3ec7988792a6590e7a3494b7bf2c3ca6a705f920cd0d90d8e67db` |
| `200303_Ni4N5_034_specialHolder1stTry/reg1.ang` | 628647386729 | 2928184 (match) | `303d34fcacff3b22df5b7e1592ad2cd2b6631d1cddc808954ac3e0e14434889b` |
| `200303_Ni4N5_034_specialHolder1stTry/reg1_otherSide.ang` | 628645257908 | 2939949 (match) | `b868785dc843f990d01cbba35638c04b66737ad6fac5cec618559d4d4c16f76c` |
| `200423_Ni4N5_069/Scan4_lowQualityRegion.ang` | 656961273759 | 2474602 (match) | `072a388ba0b3a1b6373f555d39dfef086df6751b058a155779a127fafb809ccd` |
| `200423_Ni4N5_069_s2/Scan1.ang` | 656965041039 | 28145303 (match) | `f6e12d4c42e87198623404ce791095e7d70c782f0ef2086ba2311460c1d5a663` |
| `200423_Ni4N5_069_s2/Scan1_as_is_export.ang` | 657808871847 | 40231781 (match) | `c50ba24ac6091f5177fe85c71690137640c6f4d4ee064f4237a38091d01add85` |
| `200205_Ni4N5_028_s1/reg1_step5um.ang` | 617383506644 | 4218667 (match) | `bba4a1c599f4ad3ed0fa517b8dc46d15d5089662e4ee023efc621a584b9cb37c` |
| `200305_Ni4N5_033,053_sharpie_grooving/Ni4N5_053_grooves/reg1.ang` | 628636121670 | 6628084 (match) | `57706af7f45c39506836c9f8b01bac26f7eee96227753fed5f7183a626e2299d` |
2026-12-11T15:59:54Z

## Definitions and checks

* Column layout (all 9 files): standard TSL order `phi1 Phi phi2` (rad), `x y` (um), `IQ`, `CI`, `phase ID`, `SEM signal`, `fit` (deg).
  `Scan1_as_is_export.ang` (OIM Analysis export) has the same 10 columns plus 4 extra columns that are all zero.
  Checks passed for every file: x/y lie on the inferred grid for 100 % of points; rows are stored in y order; number of unique (x, y) = N;
  N equals the full-grid count (no truncated scans); `CI` within [-1, 1]; Euler angles within [0, 2pi] x [0, pi] x [0, 2pi] except the
  4pi "no solution" marker; phase ID = 0 for every point (single phase); SEM-signal column = 1 for every point (no detector signal recorded).
  For hex grids, YSTEP/XSTEP = 0.866025 and even rows are offset by XSTEP/2, as expected.
* Grid dimensions: the 8 files written by OIM DC have a `# GRID:` line but no `XSTEP/YSTEP/NCOLS_ODD/NCOLS_EVEN/NROWS` lines, so these were
  inferred from the x/y columns (step = coordinate span / (count - 1)). Only `Scan1_as_is_export.ang` carries the keys
  (XSTEP 5, YSTEP 5, NCOLS_ODD/EVEN 575, NROWS 539); the inferred values match them exactly.
* Mapped area = N x XSTEP x YSTEP (for hex grids YSTEP is the row spacing XSTEP*sqrt(3)/2, so this is the hexagonal cell area).
* Unindexed points: in these raw OIM DC files a point with no indexing solution is written with Euler = (4pi, 4pi, 4pi), fit = 180 deg and
  **CI = 0, not -1**. Therefore "CI < 0" is 0 for every raw file and the column "Unindexed (Euler = 4pi)" is the real no-solution fraction.
  The OIM Analysis export of 069 converts exactly these 1933 points to CI = -1 (verified point by point).
* CI is quantized: every CI value in every file is k/35 (rounded to 3 decimals), i.e. 35 voting triplets. So "CI >= 0.1" is effectively
  CI >= 4/35 = 0.114 and "CI >= 0.2" is CI >= 7/35 = 0.200. CI = 0 means a tied vote or no solution.
* Fit "excl. 4pi" excludes the no-solution markers (fit = 180); the "all" mean is inflated by them (e.g. 069 Scan1: 2.714448 vs 1.601779).
* Percentiles use numpy linear interpolation. Fractions are given with integer counts.

## Summary tables

#### A. Geometry and header facts (step sizes / grid dimensions inferred from x,y unless noted)

| Box path | Grid | XSTEP / YSTEP (um) | NCOLS_ODD / EVEN / NROWS | N points | Mapped area (mm^2) | Phase (indexing hkl) | PC x*, y*, z* | WD (mm) |
|---|---|---|---|---|---|---|---|---|
| `200507_Ni4N5_081/scan1.ang` | HexGrid | 0.25 / 0.216506 | 46 / 45 / 161 | 7326 | 0.000396531 | Silicon Germanium a=5.537 A ({111} / {220} / {400} / {311} / {422}) | 0.459525, 0.610074, 0.733147 | 15.000000 |
| `200511_Ni4N5_081_postEP/boxscan_001.ang` | SqrGrid | 0.005 / 0.005 | 4 / 4 / 1063 | 4252 | 1.063e-07 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.520436, 0.358619, 0.681444 | 25.000000 |
| `200303_Ni4N5_034_specialHolder1stTry/reg1.ang` | HexGrid | 3 / 2.598076 | 167 / 166 / 193 | 32135 | 0.25046754 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.493067, 0.551891, 0.730700 | 20.000000 |
| `200303_Ni4N5_034_specialHolder1stTry/reg1_otherSide.ang` | HexGrid | 3 / 2.598076 | 167 / 166 / 193 | 32135 | 0.25046754 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.496967, 0.450691, 1.089700 | 20.000000 |
| `200423_Ni4N5_069_s2/Scan1.ang` | SqrGrid | 5 / 5 | 575 / 575 / 539 | 309925 | 7.748125 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.449066, 0.335491, 0.674082 | 27.000000 |
| `200423_Ni4N5_069_s2/Scan1_as_is_export.ang` | SqrGrid | 5 / 5 (header) | 575 / 575 / 539 (header) | 309925 | 7.748125 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.449066, 0.335491, 0.674082 | 27.000000 |
| `200423_Ni4N5_069/Scan4_lowQualityRegion.ang` | HexGrid | 1 / 0.866025 | 103 / 102 / 264 | 27060 | 0.02343465 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.520436, 0.358619, 0.681444 | 25.000000 |
| `200205_Ni4N5_028_s1/reg1_step5um.ang` | HexGrid | 5 / 4.330127 | 201 / 200 / 231 | 46316 | 1.00277081 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.529425, 0.650074, 0.712047 | 15.000000 |
| `200305_Ni4N5_033,053_sharpie_grooving/Ni4N5_053_grooves/reg1.ang` | HexGrid | 2 / 1.732051 | 251 / 250 / 289 | 72395 | 0.25078364 | Nickel a=3.560 A ({111} / {200} / {220} / {311}) | 0.459525, 0.610074, 0.733147 | 15.000000 |

#### B. Indexing-rate proxies and pattern quality, all points (fraction (count))

| Box path | CI >= 0.1 | CI >= 0.2 | CI < 0 | Unindexed (Euler = 4pi, fit 180) | CI == 0 | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | Fit mean (deg), excl. 4pi | Fit mean (deg), all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `200507_Ni4N5_081/scan1.ang` | 0.685504 (5022) | 0.57098 (4183) | 0 (0) | 0 (0) | 0.096779 (709) | 0.296014 | 0.229 | 40441.677 | 39430.791 | 22468.065 | 60949.023 | 1.571018 | 1.571018 |
| `200511_Ni4N5_081_postEP/boxscan_001.ang` | 0.585842 (2491) | 0.340781 (1449) | 0 (0) | 0.000235183 (1) | 0.07032 (299) | 0.155751 | 0.114 | 37945.203 | 38598.155 | 29066.994 | 44611.633 | 1.617897 | 1.65985 |
| `200303_Ni4N5_034_specialHolder1stTry/reg1.ang` | 0.890151 (28605) | 0.828038 (26609) | 0 (0) | 0.000155594 (5) | 0.036098 (1160) | 0.472496 | 0.457 | 33132.272 | 33468.969 | 23557.718 | 40663.417 | 1.161719 | 1.189545 |
| `200303_Ni4N5_034_specialHolder1stTry/reg1_otherSide.ang` | 0.03003 (965) | 0.013412 (431) | 0 (0) | 0.008402 (270) | 0.622188 (19994) | 0.024783 | 0 | 94116.753 | 96027.43 | 69000.34 | 112465.157 | 1.959607 | 3.455512 |
| `200423_Ni4N5_069_s2/Scan1.ang` | 0.59666 (184920) | 0.51154 (158539) | 0 (0) | 0.006237 (1933) | 0.240545 (74551) | 0.261953 | 0.2 | 17759.503 | 19096.293 | 7990.622 | 27346.971 | 1.601779 | 2.714448 |
| `200423_Ni4N5_069_s2/Scan1_as_is_export.ang` | 0.59666 (184920) | 0.51154 (158539) | 0.006237 (1933) | 0.006237 (1933) | 0.234308 (72618) | 0.255716 | 0.2 | 17759.503 | 19096.3 | 7990.62 | 27346.96 | 1.601779 | 2.714448 |
| `200423_Ni4N5_069/Scan4_lowQualityRegion.ang` | 0.524464 (14192) | 0.510495 (13814) | 0 (0) | 0.007502 (203) | 0.335661 (9083) | 0.398761 | 0.229 | 72049.578 | 66182.109 | 34568.543 | 121472.25 | 1.447051 | 2.786528 |
| `200205_Ni4N5_028_s1/reg1_step5um.ang` | 0.929506 (43051) | 0.900207 (41694) | 0 (0) | 0.000302271 (14) | 0.026859 (1244) | 0.652037 | 0.771 | 64282.752 | 66732.399 | 36249.721 | 84229.127 | 1.031225 | 1.085322 |
| `200305_Ni4N5_033,053_sharpie_grooving/Ni4N5_053_grooves/reg1.ang` | 0.344388 (24932) | 0.227902 (16499) | 0 (0) | 0.001202 (87) | 0.211313 (15298) | 0.112996 | 0.086 | 101115.465 | 99974.391 | 80288.223 | 127698.534 | 1.804458 | 2.018602 |

#### C. Ni4N5_081: as-annealed vs. after electropolishing (same specimen)

| Quantity | As-annealed `200507_Ni4N5_081/scan1.ang` | Post-EP `200511_Ni4N5_081_postEP/boxscan_001.ang` |
|---|---|---|
| Grid | HexGrid | SqrGrid |
| XSTEP / YSTEP (um) | 0.25 / 0.216506 | 0.005 / 0.005 |
| NCOLS_ODD / EVEN / NROWS | 46 / 45 / 161 | 4 / 4 / 1063 |
| Map extent x by y (um) | 11.5 x 34.857526 | 0.02 x 5.315 |
| N points | 7326 | 4252 |
| Mapped area (mm^2) | 0.000396531 | 1.063e-07 |
| Phase file used for indexing | Silicon Germanium (5.537 A) | Nickel (3.560 A) |
| hkl families used for indexing | {111}, {220}, {400}, {311}, {422} | {111}, {200}, {220}, {311} |
| PC x*, y*, z* | 0.459525, 0.610074, 0.733147 | 0.520436, 0.358619, 0.681444 |
| Working distance (mm) / kV | 15.000000 / 20.000000 | 25.000000 / 20.000000 |
| CI >= 0.1 | 0.685504 (5022) | 0.585842 (2491) |
| CI >= 0.2 | 0.57098 (4183) | 0.340781 (1449) |
| CI < 0 | 0 (0) | 0 (0) |
| Unindexed (Euler = 4pi) | 0 (0) | 0.000235183 (1) |
| CI == 0 | 0.096779 (709) | 0.07032 (299) |
| CI mean | 0.296014 | 0.155751 |
| CI median | 0.229 | 0.114 |
| IQ mean | 40441.677 | 37945.203 |
| IQ median | 39430.791 | 38598.155 |
| IQ p5 | 22468.065 | 29066.994 |
| IQ p95 | 60949.023 | 44611.633 |
| Fit mean (deg), excl. 4pi | 1.571018 | 1.617897 |
| Fit mean (deg), CI >= 0.1 | 1.405451 | 1.514787 |
| IQ vs y Pearson r | -0.047348 | -0.681478 |

As-annealed profile along y in 10 row segments (y range um: CI>=0.1 fraction, CI mean, IQ mean): 0-3.4641: 0.7494, 0.3264, 43746.1; 3.68061-6.9282: 0.7019, 0.322, 41995.3; 7.14471-10.3923: 0.6497, 0.2773, 39868.9; 10.60881-13.85641: 0.6223, 0.2596, 37516.5; 14.07291-17.32051: 0.6786, 0.278, 39235.9; 17.53701-20.78461: 0.658, 0.2778, 39125.1; 21.00112-24.24871: 0.7335, 0.3345, 41540.1; 24.46522-27.71281: 0.7088, 0.3015, 41552; 27.92932-31.17691: 0.6786, 0.2926, 39071.5; 31.39342-34.64102: 0.6703, 0.2885, 40556.7

Post-EP profile along y in 10 row segments (y range um: CI>=0.1 fraction, CI mean, IQ mean): 0-0.53: 0.7196, 0.1811, 42213.6; 0.535-1.06: 0.7264, 0.1804, 42479.8; 1.065-1.59: 0.7712, 0.21, 42146.3; 1.595-2.125: 0.7453, 0.1902, 42415.5; 2.13-2.655: 0.7476, 0.1856, 41775; 2.66-3.185: 0.3113, 0.0829, 30426.8; 3.19-3.72: 0.4346, 0.1193, 34188.7; 3.725-4.25: 0.5165, 0.1498, 34639.5; 4.255-4.78: 0.4623, 0.1369, 33234.1; 4.785-5.31: 0.4222, 0.1211, 35885.7

#### D. `200423_Ni4N5_069_s2/Scan1.ang`: all points vs. IQ-defined region

Otsu T = 16541.303 (effectiveness 0.7846); region = 210912 points = 5.2728 mm^2; equivalent-circle diameter 2591 um; 0.8962 of region points lie inside that circle; region touches map edge: True; 0.1349 of region points have per-point IQ < T.

| Subset | N | CI >= 0.1 | CI >= 0.2 | CI < 0 | Unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | Fit mean excl. 4pi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all points | 309925 | 0.59666 (184920) | 0.51154 (158539) | 0 (0) | 0.006237 (1933) | 0.261953 | 0.2 | 17759.503 | 19096.293 | 7990.622 | 27346.971 | 1.601779 |
| inside region (7x7 mean IQ >= T) | 210912 | 0.839568 (177075) | 0.722638 (152413) | 0 (0) | 0.000298703 (63) | 0.36577 | 0.343 | 21344.955 | 21642.275 | 13361.258 | 28079.413 | 1.401503 |
| outside region | 99013 | 0.079232 (7845) | 0.061871 (6126) | 0 (0) | 0.018886 (1870) | 0.040809 | 0 | 10121.971 | 9438.643 | 7319.129 | 16266.754 | 2.036479 |
| per-point IQ >= T | 187109 | 0.890139 (166553) | 0.774639 (144942) | 0 (0) | 3.74113e-05 (7) | 0.392576 | 0.371 | 22470.227 | 22245.438 | 17440.206 | 28290.982 | 1.35818 |

Window sensitivity (window: region N, CI >= 0.1, CI mean): 3x3: 201919, 0.856804, 0.37467; 5x5: 207892, 0.845122, 0.368584; 11x11: 214081, 0.83283, 0.36229; 17x17: 216086, 0.826972, 0.359271

#### D. `200423_Ni4N5_069_s2/Scan1_as_is_export.ang`: all points vs. IQ-defined region

Otsu T = 16541.319 (effectiveness 0.7846); region = 210912 points = 5.2728 mm^2; equivalent-circle diameter 2591 um; 0.8962 of region points lie inside that circle; region touches map edge: True; 0.1349 of region points have per-point IQ < T.

| Subset | N | CI >= 0.1 | CI >= 0.2 | CI < 0 | Unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | Fit mean excl. 4pi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all points | 309925 | 0.59666 (184920) | 0.51154 (158539) | 0.006237 (1933) | 0.006237 (1933) | 0.255716 | 0.2 | 17759.503 | 19096.3 | 7990.62 | 27346.96 | 1.601779 |
| inside region (7x7 mean IQ >= T) | 210912 | 0.839568 (177075) | 0.722638 (152413) | 0.000298703 (63) | 0.000298703 (63) | 0.365471 | 0.343 | 21344.955 | 21642.3 | 13361.285 | 28079.39 | 1.401503 |
| outside region | 99013 | 0.079232 (7845) | 0.061871 (6126) | 0.018886 (1870) | 0.018886 (1870) | 0.021922 | 0 | 10121.971 | 9438.6 | 7319.16 | 16266.76 | 2.036479 |
| per-point IQ >= T | 187109 | 0.890139 (166553) | 0.774639 (144942) | 3.74113e-05 (7) | 3.74113e-05 (7) | 0.392539 | 0.371 | 22470.227 | 22245.4 | 17440.18 | 28290.96 | 1.35818 |

Window sensitivity (window: region N, CI >= 0.1, CI mean): 3x3: 201919, 0.856804, 0.374507; 5x5: 207892, 0.845122, 0.368324; 11x11: 214081, 0.83283, 0.361921; 17x17: 216086, 0.826972, 0.358748

#### D. `200423_Ni4N5_069/Scan4_lowQualityRegion.ang`: all points vs. IQ-defined region

Otsu T = 73636.894 (effectiveness 0.8674); region = 13884 points = 0.012024 mm^2; equivalent-circle diameter 123.7 um; 0.3966 of region points lie inside that circle; region touches map edge: True; 0.1065 of region points have per-point IQ < T.

| Subset | N | CI >= 0.1 | CI >= 0.2 | CI < 0 | Unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | Fit mean excl. 4pi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all points | 27060 | 0.524464 (14192) | 0.510495 (13814) | 0 (0) | 0.007502 (203) | 0.398761 | 0.229 | 72049.578 | 66182.109 | 34568.543 | 121472.25 | 1.447051 |
| inside region (7x7 mean IQ >= T) | 13884 | 0.954336 (13250) | 0.93813 (13025) | 0 (0) | 0.000216076 (3) | 0.731802 | 0.886 | 99772.051 | 103812.047 | 59907.19 | 125366.642 | 0.886807 |
| outside region | 13176 | 0.071494 (942) | 0.059882 (789) | 0 (0) | 0.015179 (200) | 0.047825 | 0 | 42837.464 | 41277.623 | 31125.427 | 65035.497 | 2.046368 |
| per-point IQ >= T | 12910 | 0.993106 (12821) | 0.983269 (12694) | 0 (0) | 0 (0) | 0.777203 | 0.886 | 104234.483 | 105572.527 | 79046.721 | 125793.411 | 0.819784 |

Window sensitivity (window: region N, CI >= 0.1, CI mean): 3x3: 13364, 0.980096, 0.756966; 5x5: 13626, 0.968002, 0.744015; 11x11: 14301, 0.935739, 0.715386; 17x17: 14723, 0.913401, 0.697944

## Caveats

1. **No cleanup detected in any analysed file.** No header line mentions cleanup or processing. Identical-Euler in-row neighbour pairs
   (both CI > 0) are 0 to 0.0051 of pairs, so no grain dilation or neighbour orientation correlation was applied. Identical-CI neighbour
   pairs are 0.053 to 0.47, which is consistent with the 35-level CI quantization; grain-CI standardization would make most within-grain
   neighbour pairs identical. The highest value, 0.469 for 034 `reg1_otherSide`, is because 62.2 % of its CI values are exactly 0.
   `Scan1_as_is_export.ang` is a faithful re-export of `Scan1.ang`. After sorting both by (y, x), Euler angles, x, y, phase, SEM signal and fit
   are identical, IQ differs only by rounding (<= 0.05; 1 decimal in the export), and CI differs only at the 1933 no-solution points (0 -> -1).
   The 121 rows that differ before sorting are adjacent within-row pairs that OIM DC wrote out of x order. Raw files contain 0 to 79 such
   swaps, which does not affect the statistics. `_Mod` files were not analysed.
   The 053 Box folder also contains `IPF_original.bmp` and `IPF_cleaned.bmp` (names only; not downloaded). If a published 053 map was
   cleaned, the numbers here describe the uncleaned data.
2. **IQ is not comparable across sessions.** The `.ang` headers record only pattern centre, working distance, kV, phase and indexing tolerances.
   Camera gain/exposure/binning, Hough settings, beam current and dwell time are not in the `.ang` (they may be in the `.osc`/`.ohp`, not analysed).
   IQ medians range from 19096 (069) to 99974 (053), so compare IQ only within a scan or between scans with identical settings.
3. **Pattern-centre values were reused across sessions.** The 081 as-annealed `scan1.ang` (2020-05-07) has PC (0.459525, 0.610074, 0.733147)
   at WD 15 mm, identical to six decimals to the 053 `reg1.ang` from 2020-03-05. The 081 post-EP `boxscan_001.ang` (2020-05-11) has PC
   (0.520436, 0.358619, 0.681444) at WD 25 mm, identical to the 069 `Scan4_lowQualityRegion.ang` (2020-04-23). The `.ang` files cannot show
   whether these calibrations matched the actual geometry. A mismatch would lower CI.
4. **The Ni4N5_081 pair is not a like-for-like polished control.**
   (a) The as-annealed scan was indexed with a **Silicon Germanium** phase (diamond cubic, a = 5.537 A, indexing reflectors {111}, {220},
   {400}, {311}, {422}, with no {200}). The post-EP scan used Nickel (a = 3.560 A; {111}, {200}, {220}, {311}). Both are cubic (symmetry 43),
   so orientations can still be found, but votes, CI and fit are not computed against the same band set.
   (b) The geometries differ by orders of magnitude. The as-annealed scan is a 0.25 um hex map, 46/45 x 161 points, 11.5 x 34.86 um,
   0.000396531 mm^2. The post-EP scan is a 4-column x 1063-row strip at **0.005 um (5 nm)** square steps, 0.02 x 5.315 um, 1.063e-07 mm^2. That is
   effectively a line scan whose neighbouring points overlap far more than the beam interaction volume allows them to be independent.
   (c) WD differs (15 vs 25 mm), and so does PC (see 3).
   (d) The post-EP strip has a step change at y of about 2.66 um. Segments at y < 2.655 um have CI >= 0.1 of 0.7196 to 0.7712 and IQ of about
   42k; segments beyond have 0.3113 to 0.5165 and IQ of 30.4k to 35.9k (Pearson r(IQ, y) = -0.681478). The folder's `comments.txt`
   reports "some kind of deflection or drift" with the mini-clamp, and the folder holds `boxscan_001andRepeat_IQvsYpos.png` and an unanalysed
   `boxscan_001_repeat.ang`. A grain boundary crossing (`GB.tif`) is also possible.
   On the numbers as computed, the post-EP strip does **not** show better CI than the as-annealed map (CI >= 0.1: 0.585842 vs 0.685504; mean CI
   0.155751 vs 0.296014). Because of (a) to (d), this pair cannot support a quantitative "unprepared vs polished" claim in either direction.
5. **Ni4N5_069 masking.** In `200423_Ni4N5_069_s2/Scan1.ang` the IQ histogram is bimodal: a background mode near 8.7k and a specimen mode near
   21k. The region criterion is an Otsu threshold T = 16541.303 on per-point IQ, applied to the 7 x 7-point (35 x 35 um) box-mean IQ, so
   low-IQ points inside the specimen (grain boundaries, 13.49 % of region points) are kept rather than dropped. A per-point threshold would
   bias CI upward (that variant is shown for comparison). The region is roughly circular: equivalent diameter 2591 um, with 89.6 % of its
   points inside the equivalent circle. It touches the map edge, so part of the specimen may lie outside the map or edge artefacts may be
   included. In-region CI >= 0.1 is 0.839568 and varies from 0.826972 to 0.856804 for 3 x 3 to 17 x 17 windows. Over all points it is 0.596660.
   **This analysis does not determine which 069 file is the source of Fig. 4(b).**
6. **`200423_Ni4N5_069/Scan4_lowQualityRegion.ang` is not a masked map.** The committed overlay
   (`docs/SEM/200423_Ni4N5_069/Scan4_ETD_OIM_overlay.JPG`) shows that the unindexed middle band is rough specimen surface. The IQ split there
   gives two bands, not a disc (only 39.66 % of "region" points lie inside the equivalent circle). Use the all-points numbers
   (CI >= 0.1 = 0.524464). The region numbers only describe the good bands.
7. **034 `reg1_otherSide.ang` barely indexes.** CI >= 0.1 is 0.030030 and 62.2 % of points have CI = 0, despite high IQ. Its PC z* is 1.089700
   versus 0.730700 for `reg1.ang`, and the folder (`specialHolder1stTry`) README and `OIM_shadowing_*.JPG` discuss shadowing with the special
   holder. `reg1.ang` gives CI >= 0.1 = 0.890151. Both IPF bitmaps are committed in the repo. This analysis does not check which one is in Fig. 4(a).
8. **CATALOG.csv is incomplete.** Box serves folder listings 20 items per page, and `download_box_docs.py` (which produced the catalog) reads
   only page 1. Missing from the catalog are 13 top-level folders, 22 root files and page-2 files in sub-folders. Uncatalogued items relevant
   here are listed below (names and sizes only; none were downloaded):
   * `200423_Ni4N5_069/`: unmodified `Scan1.ang` (58011 B), `Scan2.ang` (899387 B), `Scan3.ang` (20915892 B; the raw counterpart of
     `Scan3_1_Mod`/`Scan3_2_Mod`), `200423_Ni4N5_069.txt` (974 B notes), plus `.osc`/`.ohp`/ExtraSlns files.
   * `200511_Ni4N5_081_postEP/`: `boxscan_001_ExtraSlns.txt`, `boxscan_001.JPG`, `boxscan_001_repeat.osc`, `CCD_sideview.tif`, `GB_overview.tif`, `GB_001_repeat.tif`.
   * `200305_.../Ni4N5_053_grooves/`: `IPF_original.bmp`, `IPF_cleaned.bmp`, `Ni4N5_053_grooves.oim`, `CCD_tilt70_EBSD_det.tif`.
   * Root files include `EBSD_SOP.docx`, two OIM manuals, and `.nb`/`.pptx` shadowing studies.
   * Uncatalogued top-level folders: `200203_Ni4N5_028_s1`, `191231_Ni4N5_007_s2`, `191204_Ni4N5_001a_side1`, `200215_Ni4N5_038`,
     `191119_Ni4N5_001_side1`, `191108_Ni_003b2a_side1`, `191116_Ni200_002_side1`, `191026_Ni_003b1a`, `191031_Ni_003b1a`,
     `191021_Si_004_SOP`, `191018_Si_004_SOP`, `EBSD - Sterling Baird (Shared Data)`, `EBSD - Sterling Baird (SEM-OIM)`.
     Some of these (for example the non-Ni4N5 Ni specimens) might contain a better polished-control dataset. They were not explored.

## Appendix: per-file detail tables (generated by `ang_stats.py --md`)

### `200507_Ni4N5_081/scan1.ang`

| Quantity | Value |
|---|---|
| Grid | HexGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 0.25 / 0.216506 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 46 / 45 / 161 |
| Data points (expected for full grid) | 7326 (7326) |
| Mapped area, N x cell (mm^2) | 0.000396531 |
| Map extent x by y (um) | 11.5 x 34.857526 |
| Phase(s) | Silicon Germanium (SiGe), sym 43, a=5.537 A, indexing hkl: 1 -1 -1, 0 -2 2, 0 -4 0, 1 -3 -1, 2 -4 -2 |
| PC x*, y*, z* / WD (mm) / kV | 0.459525, 0.610074, 0.733147 / 15.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 7326 |
| CI >= 0.1 | 0.685504 (5022) |
| CI >= 0.2 | 0.57098 (4183) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.096779 (709) |
| Unindexed, Euler = 4pi marker (fit 180) | 0 (0) |
| CI mean / median | 0.296014 / 0.229 |
| IQ mean / median | 40441.677 / 39430.791 |
| IQ p5 / p95 | 22468.065 / 60949.023 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 1.571018 / 1.571018 / 1.405451 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.053392 / 0 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | -0.047348; 43905.117 / 40564.251 |

### `200511_Ni4N5_081_postEP/boxscan_001.ang`

| Quantity | Value |
|---|---|
| Grid | SqrGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 0.005 / 0.005 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 4 / 4 / 1063 |
| Data points (expected for full grid) | 4252 (4252) |
| Mapped area, N x cell (mm^2) | 1.063e-07 |
| Map extent x by y (um) | 0.02 x 5.315 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.520436, 0.358619, 0.681444 / 25.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 4252 |
| CI >= 0.1 | 0.585842 (2491) |
| CI >= 0.2 | 0.340781 (1449) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.07032 (299) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.000235183 (1) |
| CI mean / median | 0.155751 / 0.114 |
| IQ mean / median | 37945.203 / 38598.155 |
| IQ p5 / p95 | 29066.994 / 44611.633 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 1.65985 / 1.617897 / 1.514787 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.097517 / 0 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | -0.681478; 42222.487 / 35885.651 |

### `200303_Ni4N5_034_specialHolder1stTry/reg1.ang`

| Quantity | Value |
|---|---|
| Grid | HexGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 3 / 2.598076 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 167 / 166 / 193 |
| Data points (expected for full grid) | 32135 (32135) |
| Mapped area, N x cell (mm^2) | 0.25046754 |
| Map extent x by y (um) | 501 x 501.428706 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.493067, 0.551891, 0.730700 / 20.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 32135 |
| CI >= 0.1 | 0.890151 (28605) |
| CI >= 0.2 | 0.828038 (26609) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.036098 (1160) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.000155594 (5) |
| CI mean / median | 0.472496 / 0.457 |
| IQ mean / median | 33132.272 / 33468.969 |
| IQ p5 / p95 | 23557.718 / 40663.417 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 1.189545 / 1.161719 / 1.081827 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.123618 / 0 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | 0.050214; 32303.937 / 32657.972 |

### `200303_Ni4N5_034_specialHolder1stTry/reg1_otherSide.ang`

| Quantity | Value |
|---|---|
| Grid | HexGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 3 / 2.598076 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 167 / 166 / 193 |
| Data points (expected for full grid) | 32135 (32135) |
| Mapped area, N x cell (mm^2) | 0.25046754 |
| Map extent x by y (um) | 501 x 501.428706 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.496967, 0.450691, 1.089700 / 20.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 32135 |
| CI >= 0.1 | 0.03003 (965) |
| CI >= 0.2 | 0.013412 (431) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.622188 (19994) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.008402 (270) |
| CI mean / median | 0.024783 / 0 |
| IQ mean / median | 94116.753 / 96027.43 |
| IQ p5 / p95 | 69000.34 / 112465.157 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 3.455512 / 1.959607 / 1.55818 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.469414 / 0.003083 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | -0.322301; 94494.595 / 85410.723 |

### `200423_Ni4N5_069_s2/Scan1.ang`

| Quantity | Value |
|---|---|
| Grid | SqrGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 5 / 5 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 575 / 575 / 539 |
| Data points (expected for full grid) | 309925 (309925) |
| Mapped area, N x cell (mm^2) | 7.748125 |
| Map extent x by y (um) | 2875 x 2695 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.449066, 0.335491, 0.674082 / 27.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 309925 |
| CI >= 0.1 | 0.59666 (184920) |
| CI >= 0.2 | 0.51154 (158539) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.240545 (74551) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.006237 (1933) |
| CI mean / median | 0.261953 / 0.2 |
| IQ mean / median | 17759.503 / 19096.293 |
| IQ p5 / p95 | 7990.622 / 27346.971 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 2.714448 / 1.601779 / 1.320342 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.090552 / 1.92358e-05 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | -0.022357; 13805.994 / 12016.84 |

Region criterion: Otsu threshold T on per-point IQ (256-bin histogram); specimen region = points whose mean IQ over the 7x7 grid neighbourhood (NaN-aware box filter) is >= T. T = 16541.303, Otsu effectiveness = 0.7846; region = 210912 points (5.2728 mm^2).

| Subset | N | CI>=0.1 | CI>=0.2 | CI<0 | unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | fit mean (excl. 4pi) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all points | 309925 | 0.59666 | 0.51154 | 0 | 0.006237 | 0.261953 | 0.2 | 17759.503 | 19096.293 | 7990.622 | 27346.971 | 1.601779 |
| inside region | 210912 | 0.839568 | 0.722638 | 0 | 0.000298703 | 0.36577 | 0.343 | 21344.955 | 21642.275 | 13361.258 | 28079.413 | 1.401503 |
| outside region | 99013 | 0.079232 | 0.061871 | 0 | 0.018886 | 0.040809 | 0 | 10121.971 | 9438.643 | 7319.129 | 16266.754 | 2.036479 |
| per-point IQ >= T | 187109 | 0.890139 | 0.774639 | 0 | 3.74113e-05 | 0.392576 | 0.371 | 22470.227 | 22245.438 | 17440.206 | 28290.982 | 1.35818 |

Window sensitivity (inside-region N, CI>=0.1, CI mean): 3x3: 201919, 0.856804, 0.37467; 5x5: 207892, 0.845122, 0.368584; 11x11: 214081, 0.83283, 0.36229; 17x17: 216086, 0.826972, 0.359271

### `200423_Ni4N5_069_s2/Scan1_as_is_export.ang`

| Quantity | Value |
|---|---|
| Grid | SqrGrid (GRID key present) |
| XSTEP / YSTEP (um) [header] | 5 / 5 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 575 / 575 / 539 |
| Data points (expected for full grid) | 309925 (309925) |
| Mapped area, N x cell (mm^2) | 7.748125 |
| Map extent x by y (um) | 2875 x 2695 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.449066, 0.335491, 0.674082 / 27.000000 / None |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit extra11 extra12 extra13 extra14 |
| N | 309925 |
| CI >= 0.1 | 0.59666 (184920) |
| CI >= 0.2 | 0.51154 (158539) |
| CI < 0 | 0.006237 (1933) |
| CI == 0 | 0.234308 (72618) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.006237 (1933) |
| CI mean / median | 0.255716 / 0.2 |
| IQ mean / median | 17759.503 / 19096.3 |
| IQ p5 / p95 | 7990.62 / 27346.96 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 2.714448 / 1.601779 / 1.320342 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.090547 / 1.92244e-05 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | -0.022357; 13805.994 / 12016.84 |

Region criterion: Otsu threshold T on per-point IQ (256-bin histogram); specimen region = points whose mean IQ over the 7x7 grid neighbourhood (NaN-aware box filter) is >= T. T = 16541.319, Otsu effectiveness = 0.7846; region = 210912 points (5.2728 mm^2).

| Subset | N | CI>=0.1 | CI>=0.2 | CI<0 | unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | fit mean (excl. 4pi) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all points | 309925 | 0.59666 | 0.51154 | 0.006237 | 0.006237 | 0.255716 | 0.2 | 17759.503 | 19096.3 | 7990.62 | 27346.96 | 1.601779 |
| inside region | 210912 | 0.839568 | 0.722638 | 0.000298703 | 0.000298703 | 0.365471 | 0.343 | 21344.955 | 21642.3 | 13361.285 | 28079.39 | 1.401503 |
| outside region | 99013 | 0.079232 | 0.061871 | 0.018886 | 0.018886 | 0.021922 | 0 | 10121.971 | 9438.6 | 7319.16 | 16266.76 | 2.036479 |
| per-point IQ >= T | 187109 | 0.890139 | 0.774639 | 3.74113e-05 | 3.74113e-05 | 0.392539 | 0.371 | 22470.227 | 22245.4 | 17440.18 | 28290.96 | 1.35818 |

Window sensitivity (inside-region N, CI>=0.1, CI mean): 3x3: 201919, 0.856804, 0.374507; 5x5: 207892, 0.845122, 0.368324; 11x11: 214081, 0.83283, 0.361921; 17x17: 216086, 0.826972, 0.358748

### `200423_Ni4N5_069/Scan4_lowQualityRegion.ang`

| Quantity | Value |
|---|---|
| Grid | HexGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 1 / 0.866025 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 103 / 102 / 264 |
| Data points (expected for full grid) | 27060 (27060) |
| Mapped area, N x cell (mm^2) | 0.02343465 |
| Map extent x by y (um) | 103 x 228.630705 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.520436, 0.358619, 0.681444 / 25.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 27060 |
| CI >= 0.1 | 0.524464 (14192) |
| CI >= 0.2 | 0.510495 (13814) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.335661 (9083) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.007502 (203) |
| CI mean / median | 0.398761 / 0.229 |
| IQ mean / median | 72049.578 / 66182.109 |
| IQ p5 / p95 | 34568.543 / 121472.25 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 2.786528 / 1.447051 / 0.859808 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.145899 / 6.61376e-05 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | 0.305913; 94899.458 / 96561.875 |

Region criterion: Otsu threshold T on per-point IQ (256-bin histogram); specimen region = points whose mean IQ over the 7x7 grid neighbourhood (NaN-aware box filter) is >= T. T = 73636.894, Otsu effectiveness = 0.8674; region = 13884 points (0.012024 mm^2).

| Subset | N | CI>=0.1 | CI>=0.2 | CI<0 | unindexed (4pi) | CI mean | CI median | IQ mean | IQ median | IQ p5 | IQ p95 | fit mean (excl. 4pi) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all points | 27060 | 0.524464 | 0.510495 | 0 | 0.007502 | 0.398761 | 0.229 | 72049.578 | 66182.109 | 34568.543 | 121472.25 | 1.447051 |
| inside region | 13884 | 0.954336 | 0.93813 | 0 | 0.000216076 | 0.731802 | 0.886 | 99772.051 | 103812.047 | 59907.19 | 125366.642 | 0.886807 |
| outside region | 13176 | 0.071494 | 0.059882 | 0 | 0.015179 | 0.047825 | 0 | 42837.464 | 41277.623 | 31125.427 | 65035.497 | 2.046368 |
| per-point IQ >= T | 12910 | 0.993106 | 0.983269 | 0 | 0 | 0.777203 | 0.886 | 104234.483 | 105572.527 | 79046.721 | 125793.411 | 0.819784 |

Window sensitivity (inside-region N, CI>=0.1, CI mean): 3x3: 13364, 0.980096, 0.756966; 5x5: 13626, 0.968002, 0.744015; 11x11: 14301, 0.935739, 0.715386; 17x17: 14723, 0.913401, 0.697944

### `200205_Ni4N5_028_s1/reg1_step5um.ang`

| Quantity | Value |
|---|---|
| Grid | HexGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 5 / 4.330127 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 201 / 200 / 231 |
| Data points (expected for full grid) | 46316 (46316) |
| Mapped area, N x cell (mm^2) | 1.00277081 |
| Map extent x by y (um) | 1005 x 1000.259337 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.529425, 0.650074, 0.712047 / 15.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 46316 |
| CI >= 0.1 | 0.929506 (43051) |
| CI >= 0.2 | 0.900207 (41694) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.026859 (1244) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.000302271 (14) |
| CI mean / median | 0.652037 / 0.771 |
| IQ mean / median | 64282.752 / 66732.399 |
| IQ p5 / p95 | 36249.721 / 84229.127 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 1.085322 / 1.031225 / 0.966381 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.134434 / 0 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | -0.062675; 67359.802 / 65160.537 |

### `200305_Ni4N5_033,053_sharpie_grooving/Ni4N5_053_grooves/reg1.ang`

| Quantity | Value |
|---|---|
| Grid | HexGrid (GRID key present) |
| XSTEP / YSTEP (um) [inferred from x/y (absent from header)] | 2 / 1.732051 |
| NCOLS_ODD / NCOLS_EVEN / NROWS | 251 / 250 / 289 |
| Data points (expected for full grid) | 72395 (72395) |
| Mapped area, N x cell (mm^2) | 0.25078364 |
| Map extent x by y (um) | 502 x 500.562681 |
| Phase(s) | Nickel (Ni), sym 43, a=3.560 A, indexing hkl: 1 -1 -1, 0 -2 0, 0 -2 2, 1 -3 -1 |
| PC x*, y*, z* / WD (mm) / kV | 0.459525, 0.610074, 0.733147 / 15.000000 / 20.000000 |
| Columns | phi1 Phi phi2 x y IQ CI phase sem_signal fit |
| N | 72395 |
| CI >= 0.1 | 0.344388 (24932) |
| CI >= 0.2 | 0.227902 (16499) |
| CI < 0 | 0 (0) |
| CI == 0 | 0.211313 (15298) |
| Unindexed, Euler = 4pi marker (fit 180) | 0.001202 (87) |
| CI mean / median | 0.112996 / 0.086 |
| IQ mean / median | 101115.465 / 99974.391 |
| IQ p5 / p95 | 80288.223 / 127698.534 |
| Fit mean (deg): all / excl. 4pi / CI>=0.1 | 2.018602 / 1.804458 / 1.546147 |
| CI quantum (CI values are k/N) | N = 35 |
| Identical-CI / identical-Euler in-row neighbour pairs (CI>0) | 0.296003 / 0.005126 |
| IQ vs y: Pearson r; mean IQ first / last 10% rows | 0.074881; 101825.831 / 103109.745 |
