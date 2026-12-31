# Before/after EBSD of raw and annealed nickel foil: protocol (draft for R. Guymon)

**Question.** How does a 4N5 foil that was never annealed index, and what
grain size does it have, when it is mapped in the same session and with the
same settings as a furnace-annealed foil? This is a before/after comparison.
It is **not** the polished control R1.1 asked for, and it cannot show whether
polishing would have indexed better. Report the result whichever way it
comes out. If the raw foil also indexes well (the 2019 `Ni200_002` scan
indexed 97.9 %, see `ebsd_quality/raw_foil_2019/`), the paper's suggestion
that the anneal removes a deformed surface layer has to be reworded.

## Specimens

- **Raw foil.** Use a 4N5 piece with no logged anneal, and confirm the label
  on the bag against the run log before scanning. Candidates, in order:
  `Ni4N5_043` (the `IFrun054` notes say it was miscut and not used), then
  `Ni4N5_082`, `Ni4N5_037`–`039` and `Ni4N5_003`–`005`, then whichever of
  `Ni4N5_083`/`085` was not annealed (`IFrun083`'s log file names 083, its
  notes name 085), then uncut stock of the same foil.
- **What the run log shows, and what it doesn't.** The full run log in the
  lab's Box folder (`data_log/`) covers `IFrun001`–`085`, including the
  runs whose files are missing from `main` (`IFrun010`–`015`, `021`–`031`,
  `033`, `041`–`048`, `050`, `051`, `053` and `061`–`070`). No run file
  name or note names `Ni4N5_003`–`005`, `037`–`039` or `082`, and `043`
  appears only in the `IFrun054` note as miscut and not used (checked
  31 Dec 2026 against all 68 notes and every file name). That still isn't
  proof that a piece was never heated: a run's file name gives only the
  specimens its operator recorded, and Box also has Feb 2020 SEM folders
  for 038 (images) and 039 (detector photos), whose purpose isn't recorded.
  Look at a candidate under the SEM before mapping it: grain-boundary
  grooves, or grains much larger than the 2019 raw-foil scans (mean
  equivalent diameter 7 to 19 µm, `ebsd_quality/raw_foil_2019/`), mean it
  was annealed.
- **Annealed foil, if one survives.** Prefer a specimen already in the
  paper: `Ni4N5_034` (Fig. 4(a)), `Ni4N5_069` (Fig. 4(b)) or `Ni4N5_028`
  (Fig. 3). Map the side that was mapped before, if it is known. If none
  survives, map the raw foil alone with the settings below and record that
  there is no same-session partner.

## Handling

- Nitrile gloves; plastic-tipped tweezers; hold by the edge. Do not bend or
  flatten the foil, since bending deforms the surface.
- **No preparation of either piece:** no grinding, polishing,
  electropolishing or etching. Remove dust with dry air or nitrogen only.
  If a piece must be cleaned, rinse both the same way (for example ethanol,
  air-dried) and write it down.
- Mount both on the same holder in one load, flat, with the scanned side
  recorded. Photograph the holder with both pieces and their labels.

## Settings: set once, change nothing between pieces

- 20 kV; one probe current (record it; the 2019 session used 1.6 nA);
  same aperture; WD about 15 mm (record actual); 70° tilt.
- Same detector insertion, binning (8 × 8 in 2019), gain and exposure.
  Collect the background the same way on each piece.
- Same Hough settings, pattern-centre calibration and indexing settings.
  Index with the **Nickel** phase file (fcc, a = 3.56 Å). Do not use the
  silicon or SiGe files, which three of the 2019 scans and the `Ni4N5_081`
  scan used.
- Hexagonal grid, 1 µm step.

## Scan areas

- First image each piece in SE at low magnification (about 100×) and at
  about 1000×, before and after tilting, to record the surface and any
  grain-boundary grooves (a sign of a high-temperature anneal).
- Choose two areas per piece at low magnification, before looking at any
  patterns, at least 0.5 mm from the edges and away from visible scratches
  and folds. Map 200 × 200 µm at each (about 46 000 points, about 1 h at
  the 2019 rate of 12 points/s). Alternate the pieces: raw 1, annealed 1,
  raw 2, annealed 2.
- If time allows, add one 1 × 1 mm map per piece at a 5 µm step, the step
  of the Fig. 4(b) map and of the `Ni4N5_028` map in SI Table S2.

## Record (text file in the Box folder)

Specimen labels as written, side, cleaning, date, operator, SEM and
software versions, kV, probe current, WD, tilt, magnification, binning,
gain, exposure, background method, Hough settings, phase file,
pattern-centre values, step, grid, map size, points per second, scan time,
and anything unusual. Take a screenshot of the OIM scan and camera panels
for each map, as in the 2019 `reg1_step1_OIMscreenshot.JPG`.

## Files to save

- The `.osc` file and an `.ang` file **written with no cleanup** (no CI
  standardization, neighbour correlation or grain dilation) for every map.
- Saved patterns (`.up2`) if disk space allows, otherwise ten patterns per
  map, good and poor points, for later re-indexing.
- SEM images as TIFF with the data bar, and the photographs of the holder.
- One Box folder per piece, named like the 2019 folders, for example
  `YYMMDD_Ni4N5_043_raw` and `YYMMDD_Ni4N5_034_annealed`.

## Analysis

Run `ebsd_quality/scripts/ang_stats.py` (all points, CI ≥ 0.1 and ≥ 0.2,
mean CI, band fit) and `ebsd_quality/scripts/grain_size_ang.py` (5°
grains, equivalent-circle diameter) on the raw `.ang` files. Tabulate raw
and annealed side by side, with the published values for the annealed
specimen.
