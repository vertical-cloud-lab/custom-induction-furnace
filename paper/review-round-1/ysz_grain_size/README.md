# YSZ grain-size statistics (round-1 review: R1.3, R2.2, A5 item 3, A15)

> **Correction (31 Dec 2026).** In this README and in `corrections/`, "by hand",
> "hand seeds", "hand-corrected" and "hand-excluded" mean entered one by one by
> the AI agent (Claude Opus 5.5, run 52588256417), not by a person. No person
> has checked them, and S. Baird decided on 31 Dec 2026 (PR 21) that there will
> be no separate human check; see [`../ai_disclosure/README.md`](../ai_disclosure/README.md).


Grain-size statistics measured on the two YSZ micrographs in the
laboratory record, for the round-1 revision (SI Sec. SIV.A and Fig. S11;
main-text Sec. V A and Fig. 7). The annealed induction-furnace specimens no
longer exist (C. Nyborg and R. Weber, email of 2026-12-17), so these two
fields of view are the only data. All YSZ was 8 mol% substrate from one
supplier (MTI Corporation).

![Histograms](figures/ysz_grain_size_histograms.png)

## Source images

| Page of `Grain Growth Summary.pdf` (repository root) | Run | Image | Scale bar |
|---|---|---|---|
| 13 | 2000 °C, 24 h, 31 Jan 2024 (record: "Grain Growth: 10um - 20um") | 2048 × 1536 px | 50 µm |
| 14 | 2500 °C, 45 min, 11 Mar 2024 (record: "Grain Growth: 20um - 90um") | 1920 × 1440 px | 100 µm |

Temperatures are pyrometer-indicated. The p. 14 image is pixel-identical to
main-text Fig. 7 (`paper/figures/fig_grain_growth.png`). The images are
extracted at their embedded resolution with `pdfimages -png`
([`scripts/extract_images.sh`](scripts/extract_images.sh), which also
prints SHA-256 checksums) into `work/`, which is not committed.

No micrograph of the 1600 °C / 228 h box-furnace specimen was found
anywhere in the repository (all branches, the "Key Takeaways" PDF, whose
1920 × 1440 image duplicates p. 14, `docs/YSZ/`, and the 2019 optical
images under `docs/optical/`), so the box-furnace values (about 10 → 80 µm)
remain the laboratory's estimates. No micrograph of an unannealed substrate
is in the record either. R. Weber's poster (`RyanWeber.pdf`, Fig. 2) shows
"thermally etched YSZ with an average grain size of ~10 microns"; whether
that is as-received MTI material is not recorded, so it was not measured.

## Results

Grain size = equivalent-circle diameter, ECD = √(4A/π), of each traced
grain lying wholly inside the field (grains touching the image edge, a
white label box, or the hand-excluded area are left out).

| | 2000 °C / 24 h (p. 13) | 2500 °C / 45 min (p. 14) |
|---|---|---|
| Image, scale | 2048 × 1536 px, 0.09833 µm/px | 1920 × 1440 px, 0.5168 µm/px |
| Field of view | 201 × 151 µm | 992 × 744 µm |
| Regions traced / grains counted | 75 / **36** | 224 / **160** |
| Left out: edge, label box, by hand | 33, 2, 4 | 57, 7, 1 |
| **Mean ECD ± SD** | **21.5 ± 10.1 µm** | **52.6 ± 28.5 µm** |
| 95 % CI of the mean (bootstrap) | 18.3–24.8 µm | 48.3–57.2 µm |
| Median (95 % CI) | 22.5 (17.7–25.0) µm | 45.0 (41.5–48.5) µm |
| Interquartile range | 14.3–26.7 µm | 34.0–62.2 µm |
| Min–max | 5.8–48.0 µm | 11.4–175.5 µm |
| Coefficient of variation | 0.47 | 0.54 |
| Lognormal fit: geometric mean, σ(ln) | 18.9 µm, 0.55 | 46.4 µm, 0.50 |
| Edge-corrected mean ECD | 23.0 µm | 55.4 µm |
| Area counted | 0.016 mm² | 0.449 mm² |
| Grid test lines, spacing | 24, 14.7 µm | 33, 51.7 µm |
| Mean lineal intercept L̄ (95 % CI) | 18.1 (15.9–20.4) µm | 54.8 (52.2–58.8) µm |

The edge-corrected mean weights each counted grain by the inverse of the
fraction of the field in which a grain with its bounding box would lie
wholly inside (it corrects the bias against large grains that comes from
dropping edge grains). It is reported as a bias check; the paper uses the
plain mean.

## Which size definition reproduces the recorded 20 and 90 µm?

| Size definition | 2000 °C / 24 h | 2500 °C / 45 min |
|---|---|---|
| **Laboratory record** (`Grain Growth Summary.pdf`) | **20 µm** | **90 µm** |
| Mean ECD (number-weighted; used in the paper) | 21.5 | 52.6 |
| Median ECD | 22.5 | 45.0 |
| Area-weighted mean ECD | 29.8 | 87.6 |
| Mean lineal intercept L̄ (grid) | 18.1 | 54.8 |
| 1.56 × L̄ (Mendelson 1969) | 28.3 | 85.5 |
| L/P along the operator's own red lines | 21.1 | 78.3 |

**The intercept length along the operator's own lines comes closest to
both recorded values** (about 21 and 78 µm against 20 and 90 µm), which is
consistent with the record's values being intercept estimates from those
few lines (19 and 32 crossings). **Over the whole field, no single
definition reproduces both.** The record's 90 µm for the 2500 °C specimen
is reproduced by 1.56 × L̄ (the conversion of the mean lineal intercept to
a mean three-dimensional grain size for space-filling grains; M. I.
Mendelson, J. Am. Ceram. Soc. 52, 443–446 (1969),
doi:10.1111/j.1151-2916.1969.tb11975.x) and by the area-weighted mean ECD,
but those definitions overshoot the record's 20 µm for the 2000 °C
specimen, which is closest to the plain (number-weighted) mean ECD. The
paper therefore uses the number-weighted mean ECD over the whole field
throughout and quotes the record's values only as the laboratory's
estimates.

Crossings counted along the operator's own red measurement lines (end
points located from the "x" markers; see calibration below):

| Image | Line | Labelled length (µm) | Crossings P | L/P (µm) |
|---|---|---|---|---|
| p13 | [1] | 94.2 | 4 | 23.5 |
| p13 | [2] | 150.2 | 7 | 21.5 |
| p13 | [3] | 155.9 | 8 | 19.5 |
| p14 | [1] | 384.5 | 3 | 128.2 |
| p14 | [2] | 413.4 | 7 | 59.1 |
| p14 | [3] | 840.3 | 9 | 93.4 |
| p14 | [4] | 865.9 | 13 | 66.6 |

The operator's intercept counts were not recorded, and the microscope
software's "multi-grain size" calculation is not documented, so these
counts are only indicative. On p. 14, line [1]'s start marker is hidden
under its label box; that end point was rebuilt from the visible end, the
line's axis, and its labelled length.

## Method

1. **Calibration** ([`scripts/calibrate.py`](scripts/calibrate.py) →
   [`results/calibration.json`](results/calibration.json)). Scale bar
   length = distance between the centres of its two end ticks: p. 13,
   508.5 px = 50 µm (0.09833 µm/px); p. 14, 193.5 px = 100 µm
   (0.5168 µm/px). A ±1 px error at each tick is ±0.28 % and ±0.73 %.
   Cross-check: the operator's labelled line lengths, with end points at
   the centres of the "x" markers, give 10.163 px/µm (p. 13, −0.07 %) and
   1.939 px/µm (p. 14, +0.22 %; lines [2]–[4]).
2. **Segmentation** ([`scripts/segment.py`](scripts/segment.py) →
   `results/<page>_labels.npz`, `results/<page>_boundaries.png`). The red
   annotations and white label boxes are masked and filled from their
   surroundings; the background is flattened; boundaries are enhanced
   with a Sato ridge filter (bright ridges on p. 14, dark thermal grooves
   on p. 13); marker-controlled watershed on the smoothed ridge map.
   - p. 14: automatic h-minima markers (h = 0.05), then adjacent regions
     are merged while the median boundary strength along their shared
     border is below 0.19.
   - p. 13: the relief texture inside grains defeats automatic markers, so
     one seed per grain was placed by hand
     ([`corrections/p13_seeds.json`](corrections/p13_seeds.json)).
   - Hand corrections ([`corrections/`](corrections/)): `cut` polylines
     along boundaries the watershed missed, `merge` point pairs, and
     `exclude` points for areas whose boundaries cannot be traced. p. 14:
     five cuts and one excluded low-contrast area near the scale bar
     (about 0.25 × 0.15 mm). p. 13: 75 hand seeds, six cuts, four merges of false splits, and one
     excluded textured area in the lower middle (about 65 × 40 µm, four
     regions) where the relief hides the grooves; see
     [`corrections/p13_notes.md`](corrections/p13_notes.md).
   - Regions below 100 µm² (p. 14) or 20 µm² (p. 13) (pores, specks,
     slivers) are merged into the neighbour with the longest shared border.
3. **Statistics** ([`scripts/grain_stats.py`](scripts/grain_stats.py)).
   Per-grain table `results/<page>_grains.csv` (area, ECD, centroid,
   bounding box, and why a grain was left out); summary
   [`results/summary.json`](results/summary.json); 95 % confidence
   intervals from 10,000 bootstrap resamples (seed 20261229).
4. **Line-intercept cross-check** (same script →
   `results/<page>_intercepts.csv`). Heyn lineal intercept (ASTM E112):
   boundary crossings P along a grid of horizontal and vertical lines
   (every 150 px on p. 13, every 100 px on p. 14), skipping label boxes
   and excluded areas; L̄ = ΣL/ΣP; 95 % CI from the line-to-line scatter of
   P/L.
5. **Overlays** for checking every boundary: `figures/p13_overlay.jpg`,
   `figures/p14_overlay.jpg` (yellow boundaries, counted grains numbered as
   in the CSV, uncounted grains hatched gray). The SI figure is
   `paper/figures/fig_ysz_grain_stats.png`.

## Uncertainty

- **Sampling within the field**: the bootstrap CIs above.
- **Segmentation** ([`scripts/sensitivity.py`](scripts/sensitivity.py) →
  [`results/sensitivity.json`](results/sensitivity.json)):

| Image | Variant | n | Mean ECD (µm) | Median ECD (µm) | L̄ (µm) |
|---|---|---|---|---|---|
| p13 | final (hand seeds + corrections) | 36 | 21.5 | 22.5 | 18.1 |
| p13 | hand seeds only, no corrections | 38 | 20.9 | 19.7 | 16.7 |
| p13 | boundary map smoothed 1 px (2 px used) | 38 | 21.0 | 20.6 | 16.6 |
| p13 | boundary map smoothed 3 px | 34 | 22.2 | 22.7 | 19.4 |
| p13 | small-region merge below 10 um2 (20 used) | 37 | 21.0 | 22.3 | 17.8 |
| p13 | small-region merge below 40 um2 | 34 | 22.4 | 22.8 | 18.4 |
| p14 | final (hand-corrected, merge 0.19) | 160 | 52.6 | 45.0 | 54.8 |
| p14 | automatic only, merge 0.19 | 155 | 51.6 | 44.0 | 56.5 |
| p14 | automatic only, merge 0.16 | 168 | 51.4 | 44.4 | 54.5 |
| p14 | automatic only, merge 0.22 | 140 | 50.7 | 43.8 | 61.1 |
| p14 | hand-corrected, merge 0.16 | 172 | 50.9 | 43.9 | 53.2 |
| p14 | hand-corrected, merge 0.22 | 144 | 51.8 | 44.4 | 58.4 |
| p14 | small-region merge below 50 um2 (100 used) | 170 | 50.0 | 43.6 | 54.5 |
| p14 | small-region merge below 200 um2 | 155 | 53.8 | 45.9 | 55.7 |

- **Calibration**: below 1 % (above).
- **Edge bias**: dropping edge grains lowers the mean; the edge-corrected
  means above show by how much.
- **Not covered**: variation across a specimen (one field each),
  sectioning effects (2-D sections of 3-D grains), and the unknown focus
  and polish state of the recorded images.

## Limits

- One micrograph per specimen. The p. 13 field (201 × 151 µm) holds only
  36 complete, traceable grains.
- The specimens no longer exist: no further fields, cross-sections, or
  XRD/Raman phase check.
- One time point per temperature: no grain-growth exponent (n-value) fit.
- Whether the 2500 °C run reused the 2000 °C / 24 h specimen is not known
  (C. Nyborg to confirm); nothing here assumes either.

## Rerun

```bash
cd paper/review-round-1/ysz_grain_size
bash scripts/extract_images.sh          # needs poppler-utils (pdfimages)
python scripts/calibrate.py
python scripts/segment.py               # both pages; or: segment.py p13
python scripts/grain_stats.py --paper   # also writes paper/figures/fig_ysz_grain_stats.png
python scripts/sensitivity.py
```

Python 3 with numpy, scipy, scikit-image, matplotlib, and Pillow.
