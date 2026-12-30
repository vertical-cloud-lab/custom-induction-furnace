# Pyrometer working distance in the nickel anneals (A8, R2.1)

This folder answers the reviewers' request for the pyrometer's working distance
and spot size at the target. S. Baird recalled about 40 cm (PR 21,
2026-12-29), and the distance is estimated here from photographs of the
nickel-era setup.

**Result.** The lens sat about **33 cm** above the viewed surface, with a range
of 30–39 cm. A distance of 40 cm is at the upper edge of that range. At 33 cm,
the focused measuring spot is **1.0 mm** across (0.9–1.2 mm). With the focus
set away from the target, as the run notes record only for two 20 h anneals
(`IFrun081` and `IFrun084`), the measured area is 12 mm at maximum focus and
10 mm at minimum focus (7.7–15.6 mm across the distance range). The notes of
the other long anneals don't mention focus. The lid bore is 3.5 mm and the
standard lid top is 13.7 mm across.

![annotated overview](distance_annotated.png)

## Inputs

The photographs were taken on 20 May 2020 and are on `main` in
`docs/lepel furnace pictures/`. They are not on this branch.

- `IMG_200520201247483.jpg` is the overview of the chamber, pyrometer, and
  coil (Pixel 4 main camera).
- `IMG_200520201737974.jpg` shows the coil with a centimeter ruler held
  beside it.

The analysis assumes that the setup in these photographs is the one used
for the anneals.

## Method

1. **Tube diameter.** The quartz tube's outer diameter is measured in the
   ruler photograph. The ruler gives 43.11 px/mm (FFT of the millimeter
   ticks), and the tube measures 37.2 mm above the coil and 36.4 mm below
   it, so 36.8 mm is used (the bore is 35 mm). See `tube_od_ruler.png`.
2. **Scale at the chamber axis.** The overview photograph is scaled at the
   chamber axis by three parts of known size:

   | Reference | Size | Width in photo | Scale |
   |---|---|---|---|
   | Quartz tube | 36.8 mm (step 1) | 52.3 px | 0.704 mm/px |
   | Edwards WRG gauge body | 65 mm (manual Fig. 3) | 89 px | 0.730 mm/px |
   | KF40 tube | 41 mm (DN40) | 56.2 px | 0.729 mm/px |

   The mean is 0.721 mm/px, and the range used is 0.69–0.76 mm/px. The camera
   was about 2.4 m away and pitched about 8° down, so the vertical and
   horizontal scales differ by about 1 %.
3. **Window to coil.** From the plastic quick clamp that holds the quartz
   window to the middle of the work coil is 433 px, or 312 mm
   (299–329 mm).
4. **Offsets.** The lens height above the window is not visible and is taken
   as 15 mm (0–40 mm). The viewed surface lies 5 mm (0–20 mm) below the coil
   middle: the `IFrun054` notes put the crucible middle at mid-coil and
   then lower.
5. **Spot size.** The focused spot is linearly interpolated in the manual's
   MB25 table (210 mm: 0.6 mm; 300 mm: 0.9 mm; 500 mm: 1.5 mm). Away from
   focus, the manual's formula (Sec. 3.3.3) applies, with effective aperture
   D = 12 mm when focused far and 16 mm when focused near:
   - M2 = (a2/a)(M − D) + D for a2 < a;
   - M1 = (a1/a)(M + D) − D for a1 > a.

   The run notes record the focus at its minimum, 210 mm (`IFrun073`), then at
   its maximum, 5000 mm (`IFrun076`), and later describe the pyrometer as out
   of focus or defocused (`IFrun081`, `IFrun084`).

## Files

- `estimate_distance.py`: the measurements and calculation.
- `distance_estimate.json`: every number above.
- `distance_annotated.png`: the overview photograph with the references and
  distances marked.
- `tube_od_ruler.png`: the tube-diameter measurement.

## Reproduce

From this folder:

```
git archive origin/main "docs/lepel furnace pictures" | tar -x -C /tmp/main_docs
python3 -E -P estimate_distance.py "/tmp/main_docs/docs/lepel furnace pictures"
```

## Related facts from the manual

The emissivity slope K and the response time t90 are parameters stored in the
pyrometer. They can be changed only through its software or RS485 interface;
the factory settings are K = 1 and the shortest t90. Their values during the
nickel anneals were not recorded. A known K other than 1 could be corrected
afterward from the logged temperatures. The t90 setting only smooths the
reading, so it does not change soak means.
