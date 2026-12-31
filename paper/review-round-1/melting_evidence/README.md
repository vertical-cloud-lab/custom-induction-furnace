# Melting observations in the nickel run notes (R1.2, R2.1, A4)

S. Baird asked (PR #21, 31 Dec 2026) whether contact with the graphite
crucible could explain why nickel specimens melted at pyrometer readings
below the melting point of nickel. The Edison search for this was at first
refused (insufficient balance), so the literature below was checked
directly against the sources by the AI agent of that run; **that check is
not an Edison result.** The Edison report arrived later the same day (task
`798aea16`, run outside the repository); it and the check of its
citations are in [`../graphite_melting_query/`](../graphite_melting_query/).

**Update, 31 Dec 2026 (third request).** The paper now gives the Ni–C
eutectic as 1326–1329 °C (Greenidge et al., Carbon 184, 669 (2021), checked
in full text: 1326 °C; Yamada et al. 2001: 1329 °C) and computes the
with-carbon bounds from **1326 °C**: 1326 − peak, rounded down, gives
**112, 15, 15 and 12 °C** for `IFrun014`, `IFrun018`, `IFrun038` and
`IFrun084` ("at least 12 to 112 °C"; with 1329 °C, 15 to 115 °C). The
bounds apply only to the melted region and assume no other contaminant.
`IFrun061` (peak 1207.8 °C; notes: "I may have melted the samples") and
`IFrun081` (peak 1334.2 °C; the `IFrun082` notes lower the setpoint "to try
to prevent too much surface melting") are listed with `IFrun023` as
uncertain in SI Table S7 and are not counted among the eight. The
`eutectic_C` and `min_above_1329` fields of `melting_runs.json` still refer
to 1329 °C; the peak readings, which the bounds use, do not depend on it.

## Short answer

- **Contact with graphite:** nickel that touches graphite takes up carbon and
  melts at the nickel–carbon eutectic, 1329 °C, about 126 °C below pure
  nickel. Carbon diffuses through a 50 µm foil in seconds at 1300 °C, so a
  specimen in contact would melt almost as soon as it passed 1329 °C.
- **Without contact:** sublimed carbon is far too dilute to matter, and the
  CO/CO2 cycle supplies too little. Graphite dust (seen on a specimen in
  IFrun015) or carbon monoxide splitting on the nickel surface in long
  vacuum runs can't be ruled out.
- **Alumina:** does not lower the melting point of nickel. Nickel
  fixed-point cells are made in alumina crucibles because nickel reacts
  with graphite, and they melt at 1454.1 ± 0.9 °C. Aluminium freed by
  carbothermal reduction of alumina could only form liquid above about
  1362 °C, and only at 20–25 at.% Al.
- **Consequence for the paper:** the 1329 °C eutectic is a safe lower
  bound whatever the contact (unless another impurity, such as silicon,
  reached a specimen; none is recorded). That gives "at least 15 to 115 °C
  hotter than the reading" for the four specimens that melted at peak
  readings of 1214–1313 °C. Without carbon, the eight melted specimens give
  at least 81–241 °C. IFrun031 (no melting in 1 h at a reading of about
  1400 °C) caps the difference in that configuration at about 45 °C.

## Sources checked

| Claim | Source (checked) | Used in |
|---|---|---|
| Ni–C eutectic 1329 °C | Y. Yamada *et al.*, Metrologia 38, 213 (2001), doi:10.1088/0026-1394/38/3/3, abstract ("nickel-carbon (1329 °C)"); NIST TN 2278, doi:10.6028/NIST.TN.2278, Table 3 (1602.17 K, U = 0.28 K); BIPM/CCT guide to specialized fixed points above 0 °C (2022), Table 3 | main text, SI |
| Older phase-diagram value 1326.5 °C | BIPM working document CCT/01-27, Table 1, citing Massalski (1986). Using it would lower the with-carbon bounds by 2.5 °C (to 13–112 °C) | not used; noted here |
| Carbon diffusion in Ni: ln D = 0.909 − 20 200/T (cm²/s), D = 6.6×10⁻⁶ cm²/s at 1300 °C; x²/D = 3.8 s for 50 µm | J. J. Lander, H. E. Kern, A. L. Beach, J. Appl. Phys. 23, 1305 (1952), doi:10.1063/1.1702064 (Crossref record checked); activation energy agrees with Massaro and Petersen, doi:10.1063/1.1659976 | SI |
| Carbon solubility in solid Ni about 2–2.7 at.% near 1200–1300 °C | Lander *et al.* (1952); Bradley, ORNL/TM-6282, Table 6.5 | here only |
| Ni melts at 1454.1 ± 0.9 °C in alumina crucibles | Y.-G. Kim and S. Kim, Metrologia 57, 035011 (2020), doi:10.1088/1681-7575/ab7d56, abstract (Crossref record checked) | SI |
| Ni fixed points use alumina "because Ni and Pd react with graphite" | BIPM/CCT guide (2022), Sec. 4.4 | here only |
| Ni–Al eutectic 1362–1385 °C at about 24–25 at.% Al | Lee (1993), OSTI 10116325, Table 1 | here only |
| Pure Ni 1728 K (1454.85 °C); Ni200 1435–1446 °C | NIST-JANAF table Ni-004; Special Metals SMC-061, Table 2 | main text, SI |
| Ni–Si eutectic 1143 °C (21.4 at.% Si) | Cao, Cochrane, Mullis, Metall. Mater. Trans. A (2015), doi:10.1007/s11661-015-3070-6, Table 1 | caveat only |

Not verified: Singleton and Nash (1989) Ni–C assessment (paywalled).

Our own estimates (JANAF data; not from a paper, so not used in the
manuscript): total carbon vapour pressure over graphite about 3.5×10⁻¹⁶ bar
at 1573 K, giving at most about 10¹³ C atoms cm⁻² in 40 h against about
10¹⁹ cm⁻² needed to saturate a 50 µm foil; the CO/CO2 cycle gives at most
about 2×10¹⁵ cm⁻² in 40 h. CO at 10⁻⁴ Torr striking the foil could
saturate it in about 25 min if every molecule left its carbon; no sticking
efficiency at 1300 °C was found, so this route stays open for long vacuum
runs.

## What the run notes say (full Box run log, fetched 31 Dec 2026)

[`melting_runs.py`](melting_runs.py) reads the raw logs and writes
[`melting_runs.json`](melting_runs.json) (peak reading, time near the
setpoint, maximum command, for 35 runs). The fetch manifests list every
note and log by Box file ID. The per-run table is SI Table S7.

- Melted (eight logged anneals): IFrun014 (Ni4N5_009, peak 1214.0 °C, no
  alumina recorded, "melted inside the graphite crucible"), IFrun018
  (Ni4N5_011, 1311.0 °C, two corners), IFrun025 (Ni4N5_017, 1361.2 °C,
  corner), IFrun026 (Ni4N5_018, 1368.5 °C, two alumina plates and powder;
  two pellets; "evaporated carbon on the external (crucible-facing)
  surfaces"), IFrun034 (Ni4N5_024, 1373.1 °C, crucible failed), IFrun038
  (Ni4N5_025, 1310.9 °C), IFrun080 (Ni200_017, 1349.9 °C, 40 h, "Some
  surface/edge melting"), IFrun084 (Ni4N5_086, 1313.3 °C, "The sample
  melted").
- Unclear: IFrun023 (1362.8 °C, "melting or sagging (it's not completely
  clear)"); IFrun061 (1207.8 °C, "I may have melted the samples"); IFrun081
  (1334.2 °C; see the update above).
- Melted without a bound: IFrun032 (reading overshot to 1458.6 °C under
  about 10 Torr of gas); Ni4N5_029 (IFrun044 notes: high power set by
  mistake; no logged reading).
- Did not melt: IFrun030 (1 h, peak 1357.5 °C, "didn't exactly melt");
  IFrun031 (1 h, peak 1410.1 °C, hole "'ripped' rather than melted").
- No melting recorded: IFrun066, IFrun067 (12 h, 1358.8 °C), IFrun070,
  IFrun082, IFrun083. Outcome not recorded: IFrun071, IFrun072 (their notes
  exist and mention alumina plates).
- Contact: IFrun055 notes say Ni4N5_040 (IFrun052) touched the graphite;
  IFrun015 notes report graphite dust on the specimen.

Bounds are rounded down. With carbon: 1326 − peak (was 1329 − peak until
the third request of 31 Dec 2026) for melted specimens with peaks below the
eutectic. Without carbon: 1455 °C (1435 °C for Ni200) −
peak. Upper bound for IFrun031: 1455 − 1410.1 = 44.9 °C.

## What the observations cannot settle

Which case applied where the support was not recorded; whether melting
happened at the logged peak or at another time; whether corners and edges
ran hotter than the rest of the foil; and whether an impurity other than
carbon reached any specimen.
