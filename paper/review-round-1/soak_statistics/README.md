# Soak statistics: one definition for the 40 h soak

S. Baird asked (PR 21, 2026-12-30) that the 40 h soak (`IFrun080`) be reported
with one definition, **every soak reading, with no temperature band**, in
Sec. IV, SI Fig. S7 and SI Table S4, recomputed from the log, and that the
other soaks be checked under the same definition and reported without
changing them. This folder does that from the raw LabVIEW logs on `main`.

## Definition

The setpoint comes from the file name (for example `_1325C_`).

| Name | Readings used |
|---|---|
| **no band** (now used for the long soaks) | every reading from the first to the last reading at or above setpoint − 15 °C |
| band15 (submitted Sec. IV, Figs. S4–S7) | readings after the first reading at or above setpoint − 15 °C that lie within ±15 °C of the setpoint |
| band10 (most "Logged soak T" entries in Table S4) | the same within ±10 °C |

Times come from the logged timestamps. Durations and drifts therefore don't
depend on the uniform time axis that `build_run_traces.py` rebuilds for the
processed CSVs.

## Result for the 40 h soak (`IFrun080`)

| | Submitted | Now |
|---|---|---|
| Temperature | 1328.7 ± 7.1 °C (band15, processed CSV); 1326.3 °C in Table S4 (band10) | **1330.7 ± 8.3 °C** (1330.67 ± 8.31; n = 14 410 over 40.03 h) |
| Power command | 1.104 ± 0.050 mA | **1.107 ± 0.049 mA** |
| Command drift | −0.08 % per hour | **−0.07 % per hour** |
| Argon flow | 20.00–20.10 SCCM (both soaks) | 20.03–20.09 SCCM for this soak (caption unchanged) |

- **Window.** From index 333 (17.46 h into the file, first reading
  1310.8 °C) to index 14 742 (57.48 h, 1316.2 °C). The readings span 1302.3
  to 1349.9 °C, and the largest interval between them is 10 s.
- **n = 14 410, not 14 412.** The 14 412 quoted on 2026-12-29 came from a
  ±30 °C band on the processed CSV. That band also kept the first two
  cool-down readings after the soak, 1307.4 and 1296.8 °C. The mean and SD
  are the same to the quoted precision.
- **Why the bands matter here.** The reading dithered by about ±25 °C (the
  run notes say about 1310 to 1340 °C, at a 10 s time step). The ±15 °C band
  dropped 15 % of the soak's readings (2200 above 1340 °C, 9 below 1310 °C)
  and the ±10 °C band 37 % (5030 above 1335 °C, 283 below 1315 °C).
- **The log's time axis.** The raw log has 10 s intervals throughout the
  soak. The one gap, 16.5 h long, comes before the soak, after a first
  heat-up that reached 922 °C. The response draft's earlier remark that "logging changed
  to 100 s intervals at about 27.8 h" was wrong. The processed CSV stores
  every value to four significant figures. Its elapsed time therefore steps
  in 100 s above 100 000 s (27.8 h), and its temperatures are whole degrees
  above 1000 °C. That rounding also moves the band15 count (12 437 in the
  processed CSV vs. 12 201 in the raw log). It doesn't affect the no-band
  numbers.
- **Statements that depend on these numbers.** The Conclusions' "drifted by
  less than 0.2 % per hour" still holds (+0.17 % and −0.07 % per hour). The
  Table S4 alt text now says the logged soak temperatures agree with the
  nominal targets "to within 6 degrees Celsius". The largest deviation is
  now 5.7 °C, for this run.

## The other soaks under the same definition (reported, not changed)

Temperatures are in °C and commands in mA. The drift is the least-squares
slope of the command over the soak, as a percentage of its mean.
"Table S4" is the value printed in SI Table S4. Δ is the no-band mean
rounded to 0.1 °C, minus the Table S4 value.

| Run | Setpoint | n (no band) | No band | band15 (n) | band10 | Table S4 | Δ | Command (no band) | Drift (%/h) |
|---|---|---|---|---|---|---|---|---|---|
| `IFrun039` | 1200 | 43 419 | 1200.02 ± 4.91 | 1200.36 ± 3.94 (42 756) | 1200.38 | 1200.4 | −0.4 | 0.440 ± 0.006 | −0.26 |
| `IFrun040` | 1250 | 33 393 | 1249.99 ± 2.42 | 1249.99 ± 2.41 (33 384) | 1250.03 | 1250.0 | 0.0 | 0.489 ± 0.006 | −0.47 |
| `IFrun038` | 1300 | 868 | 1298.20 ± 6.35 | 1299.42 ± 4.28 (815) | 1299.95 | 1299.9 | −1.7 | 0.579 ± 0.026 | (7 min soak) |
| `IFrun032` | 1400 | 334 | 1403.45 ± 13.63 | 1399.43 ± 4.12 (302) | 1399.63 | 1399.6 | +3.8 | 0.747 ± 0.034 | (11 min soak) |
| `IFrun079` | 1300 | 43 265 | 1302.08 ± 3.01 | 1302.08 ± 3.01 (43 263) | 1302.09 | 1302.1 | 0.0 | 1.614 ± 0.051 | +0.49 |
| `IFrun052` | 1200 | 43 208 | 1199.84 ± 2.13 | 1199.84 ± 2.12 (43 198) | 1199.85 | 1199.8 | 0.0 | 1.711 ± 0.040 | +0.44 |
| `IFrun054` | 1200 | 43 310 | 1200.52 ± 9.24 | 1201.50 ± 4.37 (42 291) | 1201.24 | 1201.5 | −1.0 | 1.681 ± 0.196 | +1.09 |
| `IFrun055` | 1200 | 42 366 | 1204.21 ± 5.12 | 1204.20 ± 4.89 (41 908) | 1203.18 | 1204.2 | 0.0 | 1.605 ± 0.052 | +0.66 |
| `IFrun056` | 1200 | 42 862 | 1200.64 ± 2.46 | 1200.65 ± 2.40 (42 822) | 1200.68 | 1200.6 | 0.0 | 1.697 ± 0.029 | +0.33 |
| `IFrun057` | 1200 | 42 937 | 1201.24 ± 2.55 | 1201.25 ± 2.53 (42 923) | 1201.27 | 1201.2 | 0.0 | 1.554 ± 0.015 | −0.05 |
| `IFrun058` | 1200 | 42 936 | 1200.94 ± 2.62 | 1200.96 ± 2.54 (42 882) | 1200.98 | 1201.0 | −0.1 | 1.639 ± 0.029 | +0.20 |
| `IFrun059` | 1200 | 42 959 | 1200.35 ± 2.08 | 1200.36 ± 2.06 (42 941) | 1200.38 | 1200.3 | 0.0 | 1.699 ± 0.018 | +0.14 |
| `IFrun060` | 1200 | 43 047 | 1200.85 ± 2.25 | 1200.85 ± 2.23 (43 032) | 1200.88 | 1200.9 | −0.1 | 1.582 ± 0.031 | +0.31 |
| `IFrun081` (20 h) | 1325 | 71 886 | 1326.49 ± 1.46 | identical | 1326.49 | 1326.5 | 0.0 | 1.054 ± 0.019 | +0.17 |
| `IFrun080` (40 h) | 1325 | 14 410 | 1330.67 ± 8.31 | 1328.50 ± 7.01 (12 201) | 1326.15 | now 1330.7 | changed | 1.107 ± 0.049 | −0.07 |
| `IFrun049` | 1200 | 8 648 | 1200.06 ± 9.05 | 1199.89 ± 8.46 (8 264) | 1199.96 | 1200.0 | +0.1 | 0.658 ± 0.034 | −0.03 |
| `IFrun082` | 1300 | 68 417 | 1301.49 ± 1.44 | identical | 1301.49 | 1301.4 | +0.1 | 1.014 ± 0.018 | −0.02 |
| `IFrun016` | 1200 | 3 668 | 1200.43 ± 2.87 | identical | 1200.49 | 1199.9 | +0.5 | 0.403 ± 0.007 | +0.32 |
| `IFrun019` | 1200 | 3 679 | 1199.84 ± 4.13 | 1199.90 ± 4.01 (3 668) | 1199.99 | 1199.6 | +0.2 | 0.436 ± 0.007 | −0.88 |

Cohort values in the text, under each definition:

| Quantity (where) | In the text (band15) | No band |
|---|---|---|
| 20 h soak (Sec. IV, Fig. S7, Table S4) | 1326.5 ± 1.5 °C; 1.054 ± 0.019 mA; +0.17 %/h | the same |
| Representative 1300 °C / 12 h, `IFrun079` (Sec. IV, Fig. S5) | 1302.1 ± 3.0 °C; 1.61 ± 0.05 mA; −0.02 °C/h | the same |
| Repeatability, eight runs at 1200 °C (Sec. IV, Fig. S6) | mean 1201.2 °C; run-to-run SD 1.3 °C; range 1199.8–1204.2 °C; pooled within-run SD 3.1 °C | mean 1201.1 °C; SD 1.3 °C; range unchanged; **pooled within-run SD 4.3 °C** |
| Operating curve, four early runs (Sec. IV, Fig. S4) | T = 931 + 632 I, R² = 0.991; 0.44–0.74 mA | **T = 927 + 640 I, R² = 0.992; 0.44–0.75 mA** |

The changes come from disturbances inside the soak that a band drops but the
no-band definition keeps:

- **`IFrun054`.** A dip to 1094 °C, 0.4 h into the soak. This is the run in
  which the crucible was lowered relative to the coil. This run alone raises
  the pooled within-run SD from 3.1 to 4.3 °C.
- **`IFrun032`.** An overshoot to 1459 °C, 2 min into its 11 min soak.
- **`IFrun038`.** A dip to 1273 °C, 3 min into a soak that lasted only about
  7 min before the reading fell away. The run notes say the specimen melted
  a few minutes into the soak, "probably" at a sudden dip in the reading.
  The submitted SI table called this point a 1 h soak, from the file name.
  Corrected to about 7 min on 2026-12-31 (SI Table S4 and the Fig. S4
  caption). `IFrun040`'s 1250 °C soak, given as 6 h, lasted 5.0 h after
  about 1.4 h at 1200 °C, and is corrected in the same table.
- **`IFrun039`.** Oscillations down to 1146 °C in the last minutes of the
  soak.

The submitted repeatability and operating-curve numbers are reproduced from
the raw logs with band15 (1201.20, 1.32, 3.06 °C; 931.2 + 632.7 I,
R² = 0.9914). The text keeps them.

## Files and rerun

- `soak_stats.py`: computes every definition for every run above and the
  cohort values.
- `soak_stats.json`: its output (unrounded).

```
git worktree add /tmp/main origin/main          # the raw .xlsx logs live on main
pip install python-calamine numpy
python3 paper/review-round-1/soak_statistics/soak_stats.py \
    --data-dir /tmp/main/docs/data_log > paper/review-round-1/soak_statistics/soak_stats.json
```

SI Fig. S7 is redrawn by `paper/build_power_figures.py` (function
`fig_longsoak`), using the no-band definition for both legends. It reads the
processed CSVs of `IFrun080` and `IFrun081`, copied unchanged from `main` to
`docs/data_log/processed/csv/`. Its legend values (1326.5 ± 1.5 and
1330.7 ± 8.3 °C) match the raw-log values above.

## `IFrun066` (Table S4, Ni4N5_069 row; added 2026-12-31)

Table S4 said the log of Ni4N5_069, the specimen of main-text Fig. 4(b),
was not available. It is `IFrun066` (`Ni4N5_068,069_1300C_12h`), in the
laboratory's Box `data_log` folder and the raw-data deposit, not on `main`.
[`ifrun066_soak.py`](ifrun066_soak.py) applies the definitions above to it:
1299.3 ± 2.9 °C (n = 8641) over 12.0 h with no band and with the ±15 °C
band alike, command 2.05 mA, 20.0–20.1 SCCM indicated. The fetch record,
with the file's SHA-256, is
[`../melting_evidence/box_fetch_manifest_round3.json`](../melting_evidence/box_fetch_manifest_round3.json).

