# 2019 EBSD scans of nickel foil with no logged anneal (R1.1)

S. Baird asked (PR 21, 2026-12-31) whether five 2019 scans in the lab's Box
SEM share, which appear to predate any furnace anneal, could serve as the
"before" half of a before/after comparison. This folder recomputes them with
the method used for the paper's maps (`../scripts/ang_stats.py`, all points,
no cleanup) and checks what is known about their state.

Recommendation: **use them in neither the paper nor the response letter as
evidence.** If the new same-session measurement in
[`../../ebsd_before_after_protocol.md`](../../ebsd_before_after_protocol.md)
is made, it replaces them. The reasons are listed at the end.

## Indexing statistics (all points, no cleanup)

These reproduce S. Baird's numbers exactly.

| Box folder / scan | Phase file used for indexing | Grid, step | Map | Points | CI ≥ 0.1 | CI ≥ 0.2 | Mean CI | Band fit (°) | WD (mm) |
|---|---|---|---|---|---|---|---|---|---|
| `191116_Ni200_002_side1/reg1_step1um` | Nickel | hex, 1 µm | 184 × 204 µm | 43 654 | 97.9 % | 96.1 % | 0.65 | 0.81 | 25 |
| `191116_Ni200_002_side1/reg1_coarse` | Nickel | hex, 5 µm | 180 × 225 µm | 1 935 | 97.6 % | 95.6 % | 0.63 | 0.84 | 25 |
| `191119_Ni4N5_001_side1/reg1` | Nickel | hex, 3 µm | 96 × 244 µm | 3 088 | 28.3 % | 21.5 % | 0.13 | 1.81 | 25 |
| `191119_Ni4N5_001_side1/Scan2` | **Silicon** (a = 5.43 Å) | square, 2 µm | 100 × 100 µm | 2 601 | 71.0 % | 60.0 % | 0.34 | 1.30 | 14 |
| `191204_Ni4N5_001a_side1/reg1` | **Silicon** | hex, 5 µm | 500 × 498 µm | 11 658 | 44.9 % | 30.5 % | 0.15 | 1.78 | 15 |
| `191204_Ni4N5_001a_side1/reg2` | **Silicon** | hex, 3.5 µm | 249 × 221 µm | 5 231 | 32.9 % | 19.5 % | 0.11 | 1.86 | 15 |

Band fit is the mean over points with a solution. All six files give
20 kV in their headers. Full numbers: `raw_foil_2019_metrics.json`; Box file
IDs, sizes and SHA-256: `fetch_manifest.json`. The `.ang` files are not
committed.

## Acquisition settings found with the scans

- **`Ni200_002`, 16 Nov 2019.** The OIM screenshot in the folder
  (`reg1_step1_OIMscreenshot.JPG`) shows SEM magnification 1602×, a
  hexagonal 1 µm grid of 48 524 planned points, 8 × 8 binning
  (174 × 130 px), gain 369, exposure 28 ms, 11.9 points/s, phase "Nickel",
  sample ID `Ni200_002`. The screenshot was taken at 87 % complete; the
  saved file holds 43 654 points, so the scan was stopped at about 90 %.
  The SEM image behind the scan area shows a featureless surface at 1602×.
- **`Ni4N5_001a`, 4 Dec 2019.** The SEM screenshots
  (`reg1_SEM_screenshot.JPG`, `reg2_SEM_screenshot.JPG`) show 20.00 kV,
  1.6 nA, WD 15.0 mm, 70° tilt, 200× and 150×. The `reg1.ang` header
  contains the line `INFO: 2 x 15 s electropolishing, 40 V`.
- **`Ni4N5_001`, 19 Nov 2019.** No screenshot or note. The two scans were
  indexed with different phase files (nickel, then silicon) and different
  pattern-centre calibrations and working distances (25 and 14 mm).

## Were they unannealed?

- **Logs.** No run log names `Ni200_002`, `Ni4N5_001` or `Ni4N5_001a`. The
  first logged 4N5 anneal is `IFrun006` (`Ni4N5_001b`, 5 Dec 2019), the day
  after `Ni4N5_001a` was scanned. `IFrun001`–`IFrun005` (from 11 Nov 2019)
  all name `Ni200_001`. This suggests, but does not prove, that the three
  pieces were not annealed in the furnace.
- **Grooves.** None seen. The `Ni4N5_001a` SEM views at 150× and 200× show a
  wavy surface texture and no grain-boundary groove network; neither does
  the `Ni200_002` SEM view. The optical
  images of `Ni4N5_001` (2 Dec 2019) and `Ni4N5_001a` (4 Dec 2019) in
  `docs/optical/CB121/1912##_Ni4N5/` on `main` show no grain structure.
  Electropolishing could have removed shallow grooves from `Ni4N5_001a`,
  so this is weaker evidence for that piece.
- **Grain size.** `../scripts/grain_size_ang.py` (5° grains, CI ≥ 0.1,
  twins counted as boundaries, edge grains dropped; `grain_size_screen.json`)
  gives grains a half to a third the size of two annealed maps at a
  similar step size. This is a screen, not grain-size statistics.

  | Map | Step | Interior grains | Mean ECD | Area-weighted mean ECD |
  |---|---|---|---|---|
  | `Ni200_002` reg1 | 1 µm | 549 | 7.0 µm | 13 µm |
  | `Ni4N5_001a` reg2 | 3.5 µm | 66 | 12.6 µm | 18 µm |
  | `Ni4N5_001a` reg1 | 5 µm | 171 | 18.9 µm | 32 µm |
  | Annealed `Ni4N5_034` (Fig. 4(a), 1200 °C, 12 h) | 3 µm | 297 | 22.2 µm | 51 µm |
  | Annealed `Ni4N5_028` (Fig. 3 specimen) | 5 µm | 506 | 36.3 µm | 66 µm |

  The `Ni4N5_001` scans have too few grains (10 and 23) to compare.
- **Not deformed.** `Ni200_002` indexes 97.9 % of points, and 7.9 % of
  neighbouring point pairs are 55–63° apart, as expected for annealing
  twins. The foil was therefore already recrystallized, presumably as
  supplied. "Unannealed" here means "not annealed in this furnace", not
  "cold-worked". The supplier's temper is not recorded.

No contrary evidence was found.

## Why not use them

1. **Phase file.** Three of the five scans (`Ni4N5_001` Scan2 and both
   `Ni4N5_001a` maps) were indexed against a silicon phase file, not
   nickel. The confidence index then depends on a different set of
   reflectors ({111}, {220}, {400}, {311}, {422}), so it cannot be compared
   with the nickel-indexed annealed maps. The `Ni4N5_081` scan rejected
   earlier as a polished control has the same problem (SiGe).
2. **Preparation.** `Ni4N5_001a` was electropolished (2 × 15 s at 40 V), so
   it is not an unprepared surface. The preparation of `Ni200_002` and
   `Ni4N5_001` is not recorded. A sprint slide from that period says that
   electropolishing a 100 µm 4N5 sample "didn't give great EBSD quality",
   which fits the low 4N5 values.
3. **Material and session.** `Ni200_002` is Ni200, not the 4N5 of most
   annealed maps. The six files come from three sessions with different
   working distances (25, 14, 15 mm), pattern-centre calibrations and step
   sizes (1–5 µm), and detector settings were not recorded for most of them.
4. **The best scan points the other way.** `Ni200_002` indexes better than
   any annealed map in the paper (97.9 % against 79–93 %). Leaving it out
   would be selective. Putting it in would invite the question of why an
   unannealed foil indexes so well, which this archive cannot answer.

The `Ni200_002` result does bear on the paper's first hypothesis (Sec. V:
the long anneal "would remove the deformed near-surface layer that
polishing normally exists to remove"). If a raw foil mapped under the
protocol also indexes well, that hypothesis needs rewording, because the
as-supplied surface would then have no such layer to remove. Nothing in the
paper is changed on this basis now.

## Rerun

```
python3 -I ../scripts/box_fetch.py \
    --shared-link https://byu.box.com/s/myzj1xxrty9phulplxjqhrgzeqg0y32u --out /tmp/ebsd2019/data \
    191116_Ni200_002_side1/reg1_step1um.ang 191116_Ni200_002_side1/reg1_coarse.ang \
    191119_Ni4N5_001_side1/reg1.ang 191119_Ni4N5_001_side1/Scan2.ang \
    191204_Ni4N5_001a_side1/reg1.ang 191204_Ni4N5_001a_side1/reg2.ang \
    200303_Ni4N5_034_specialHolder1stTry/reg1.ang 200205_Ni4N5_028_s1/reg1_step5um.ang
python3 -E -P ../scripts/ang_stats.py --strip-prefix /tmp/ebsd2019/data/ --json raw_foil_2019_metrics.json /tmp/ebsd2019/data/191*/*.ang
python3 -E -P ../scripts/grain_size_ang.py --strip-prefix /tmp/ebsd2019/data/ --json grain_size_screen.json <the eight .ang files>
```

`box_fetch.py` imports `download_box_docs.py` from the same directory; copy
it from the repository root on `main` first. The two annealed files match
the SHA-256 values in `../EBSD_SUMMARY.md`.
