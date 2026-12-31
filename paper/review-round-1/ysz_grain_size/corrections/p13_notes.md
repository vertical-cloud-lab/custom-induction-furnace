# p13 segmentation: judgment calls

Full-resolution pixel coordinates (x right, y down). 75 hand seeds, 6 cuts and 4 merges give 75 regions; 4 regions are excluded by hand.
The first pass (seeds, cuts 1-4, merges 1-2) is described first; the second pass (cuts 5-6, merges 3-4, exclusions) is at the end.

## Hand placement and seed choices
- Seeds were placed by eye on the raw, flattened and Sato-ridge views, with one seed per grain, including edge grains.
- Small lens grain at a triple junction, about (525-615, 264-321), seed (570,285). Its upper groove and right end are strong. Its left closure near (545,253)-(522,292) is weak (a dark shadow only), so it was kept as a grain on the strength of the upper groove.
- Thin lens grain at (270-350, 705-800), seed (315,748). It is bounded by two grooves, each with a bright highlight, so it was kept as a separate grain.
- The top groove of the "rectangle" grain lies inside the frame at y about 5-10. The rectangle is therefore fully enclosed, and a thin edge sliver above it belongs to the top-edge grain.
- Seeds sitting in small internal texture basins were moved so that the watershed captures the whole grain: seed 37 to (540,720) (textured grain), seed 27 to (1700,480) (grain b), seed 35 to (30,760) (small left-edge loop), and seed 49 to (1800,1080) to get it off the "[1]" label box.

## Streaks treated as intragranular
- Big streaky grain at (1100-1490, 40-410): the parallel wavy bands are relief, and the straight scratch (1250,195)-(1380,280) ends inside the grain. Treated as one grain.
- Parallel diagonal dark lines right of the junction at (680,120), at about (740-880, 40-200): streaks. The 10|11 boundary follows the groove that leaves (680,120).
- Streaky grain at (1010-1295, 1020-1350): striations treated as intragranular.

## Cuts (corrections/p13_corrections.json)
1. 9|14: faint groove (692,445)-(686,520)-(665,578), running under the end tick of the scale bar. The textured grain at (695-990, 365-640) had been flooded from the left.
2. 12|13: a gap in the x≈893 groove at y≈330-370 let grain 13 leak into the textured grain. Cut (893,250)-(886,372), then merged the cut-off part (850,300) into grain 12 (770,330).
3. 20|43: boundary (1543,455)-(1558,572)-(1510,620)-(1418,765). The upper part (x≈1550 groove) and the lower curve are visible. **The link (1558,572)-(1510,620) is inferred** from network closure.
4. b|44: **doubtful**. A weak groove (1688,658)-(1798,585) runs partly under red line [1]. Ridge strength is about 0.2, against about 0.8 for clear boundaries. It was cut because the diagonal boundary ending at (1695,650) otherwise has no third arm. If this is wrong, grain b and grain 44 are a single grain of about 40 µm. Merge: (1685,560)-(1700,480) joins grain b with seed 27's partial region.

## Doubtful or unresolved (not fixed for lack of time)
- 4|9 boundary: the watershed line runs about 20-30 px right of the real groove (338,350)-(255,447)-(178,500), so grain 4 is slightly too large.
- The lower-middle textured area is not reliable. Regions here deviate strongly from the expected grain extents, and the wobbly boundaries cross grain interiors:
  - seed 59 at (690,1100) fills 456-1069 × 822-1301;
  - seed 60 at (840,1380) fills 468-990 × 1243-1536;
  - seed 65 at (1330,1300) has a textured grain reduced to 1134-1343 × 1280-1404, flooded by the regions of seeds 67 and 47;
  - seed 47 at (1380,1060) fills 1064-1630 × 872-1254;
  - seed 42 at (1360,830) fills 1065-1505 × 718-925;
  - wobbly internal loops sit around (1100-1160, 900-950), (960-1030, 1200-1290) and (1250-1350, 1290-1400).
  These need more cuts traced along the real grooves before their areas are used.
- Smaller deviations from the expected extents (about 60-120 px) may be partly my rough estimates. They concern seed 22 (1475-1971 × 148-480), seed 49 (1584-2048 × 846-1227), seed 52 (35-528 × 888-1239) and seed 33 (36-448 × 665-959). Check these on the tiles.

## Second pass (main session, 2026-12-29)
5. **Cut 5 + merge 3, 31|34:** the textured grain at about x 490-755, y 680-873 was split by a wobbly watershed line at x about 550-583; its real left boundary is the groove (512,707)-(489,772)-(515,826)-(556,869). Cut along that groove, and the strip between the groove and the wobbly line was merged into the textured grain.
6. **Cut 6 + merge 4, 43|44:** the smooth grain at about x 1203-1629, y 907-1253 leaked into the textured grain on its left through a faint groove, (1275,900)-(1262,922)-(1229,965)-(1204,1025)-(1197,1040). Cut along it, and the part between the groove and the wobbly line was merged into the textured grain (now x 876-1267, y 816-1045).
7. **Excluded (`exclude` in p13_corrections.json):** the four regions of the lower-middle textured area containing (983,1270), (1140,1190), (1264,1345) and (1380,1287), about x 900-1560, y 1020-1430. Their watershed lines wander through grain interiors and the real grooves could not be traced with confidence, so they are left out of the statistics, as the low-contrast area on p. 14 is.
8. The large smooth grain at about x 450-900, y 870-1250 (the largest counted grain, ECD about 48 um) shows no grooves inside, only faint relief, and is kept as one grain.
9. The 4|9 boundary offset is left as it is. "Grain 4" is the counted grain centred near (240,370); its region includes about half of the dark groove band on its lower-right side (roughly 10 px, 1 um), which enlarges its ECD by a few percent and changes the mean by less than 0.1 um.
