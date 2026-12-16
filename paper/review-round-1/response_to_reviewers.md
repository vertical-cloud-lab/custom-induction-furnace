# Response to reviewers, round 1 (draft for the authors)

This is a working draft of the point-by-point response, prepared alongside
the revised `paper/real_person_paper.tex` and `paper/SI.tex` in this pull
request. The reviewer comments are transcribed verbatim in
[`reviewer_comments.md`](reviewer_comments.md); annotation IDs (A1–A21)
refer to the table at the end of that file.

Each item gives a **draft reply** (wording the authors can send, in the
journal's voice), the **change** made in this revision, and a **status**:

- **Done**: answered with the existing records; no new work needed.
- **Partly done**: the text is revised, but the authors must supply a fact
  marked `\todo{...}` in the source (visible in `make draft`).
- **Needs new data**: requires a measurement or analysis that the repository
  cannot supply.
- **Decision**: the authors need to choose between options.

---

## Decisions and actions for the authors before resubmission

**Scope.** On 2026-12-16, R. Guymon asked (PR 21) that the revision make
only changes that directly address the reviewers' remarks and the
annotations in Reviewer 1's PDF. Every item below cites the remark it
answers. Issues found along the way that no reviewer raised are listed
separately at the end of this file; none of them is changed, except one
deletion that is flagged there.

Ordered by how much they affect the response.

1. **Independent temperature check (decided: not feasible).** Both
   reviewers ask for one where feasible (R1.2, R2.1, A4, A13, A16). The
   furnace has since been disassembled and its parts reused elsewhere
   (R. Guymon, PR 21, 2026-12-16), so no check will be made. The revision
   takes Reviewer 2's stated alternative: every temperature measured in the
   furnace is labeled "pyrometer-indicated", in the main text and the SI,
   and the uncertainty is discussed (Sec. IV; SI Sec. SII.A and Table S1).
   Reviewer 1's main remarks and A4, A13, and A16 also ask for that
   uncertainty estimate. It is built from the pyrometer manual, so it needs
   no new data.
2. **Polished-control EBSD comparison (Needs new data; R1.1, A3).** See
   R1.1 below. The only before/after pair in the Box archive (`Ni4N5_081`)
   cannot serve: the as-annealed scan was indexed against a SiGe phase file
   and the post-electropolish scan is a drifting 5 nm-step line strip at a
   different working distance (`ebsd_quality/EBSD_SUMMARY.md`). Options:
   electropolish half of an annealed specimen that still exists and map both
   halves in one session, or find an older polished scan in the
   uncatalogued Box folders (for example `191116_Ni200_002_side1`,
   `191108_Ni_003b2a_side1`). If neither is possible, the response says so.
3. **Grain-size statistics for Ni and YSZ (Needs new data; R1.3, R2.2,
   A5 item 3, A15).** Grain-size distributions (number of grains,
   mean ± SD, histograms) from comparable pre- and post-anneal micrographs,
   plus the measurement method. The YSZ values in the paper are
   single-micrograph line-intercept estimates (four test lines on the Fig. 7
   micrograph, labeled 865.9, 413.4, 384.4, and 840.3 µm long; intercept
   counts were not recorded). The full-resolution YSZ originals are in the
   lab's YSZ Box folder, which needs a BYU login.
4. **XRD or Raman phase check of the annealed YSZ (optional; R2.2).**
   Reviewer 2 says it "would strengthen" the demonstration. It needs the
   2500 °C specimen, if it still exists.
5. **Cost table (Done; confirm with the editor; R1.4, A1, A18).** Reviewer 1
   asks for actual numbers. The prices were removed from the manuscript and
   SI on 2026-08-13 because RSI does not allow prices in the text (relayed by
   R. Guymon in PR 12). On 2026-12-12, R. Guymon asked (PR 21) for the
   priced BOM to be restored and for the total to be compared with
   commercial induction furnaces at low, medium, and high price points.
   This is now SI Sec. SVI:
   - **Table S5** is the BOM with per-part costs, restored from commit
     `67c995d^`, with new subtotals. The complete build is $37,735
     ($38,285–$38,735 with the optional MFC). The retrofit alone, for a
     lab that owns a generator, is $21,248. The generator package
     ($16,487, matching quote 210203AP of 3 Feb 2021) and the turbopumping
     station make up 80 % of the total.
   - **Table S6** compares the build with ten commercial vacuum induction
     melting furnaces, each with a public source. Low tier: $7.0k–$8.9k
     and $42.4k. Medium tier: $63.5k and $104.5k, from vendor list prices.
     High tier: $371k–$978k, from US federal and UK university contract
     awards, or $1.14M with installation. The provenance is in
     `review-round-1/cost_comparison/`.
   - **Main text.** It quotes no dollar figures. Sec. II summarizes the
     comparison in ratios: 1.7–2.8 times the build cost at the medium tier,
     and 10–26 times at the high tier.

   **Finding the authors should know.** The build is not cheaper than every
   commercial option. The least expensive listings cost 0.19–0.24 times as
   much, and a configured 1 kg melting furnace costs 1.12 times as much.
   As priced, both have only rough vacuum and thermocouple or unstated
   temperature control. Because of this, the Introduction no longer says
   that commercial furnaces are "expensive", and no "small fraction of
   turn-key cost" claim is restored (A18: "qualify the statement").

   **Still to decide:**
   - (a) Confirm with the editor that prices may appear in the
     supplementary material. Reviewer 1's explicit request for a
     supplementary table is the case for it.
   - (b) Decide whether the main-text ratios are acceptable under the
     policy, or should be cut to a bare pointer.
   - (c) Optionally replace the medium-tier list prices with dated
     budgetary quotes from one or two Western vendors. No public purchase
     record for that tier was found.
6. **YSZ survey table in the SI (Decision; R2.2, A19).** The authors decided
   on 2026-08-11 not to include the extreme-temperature YSZ survey table.
   This revision inserts it (SI Table S3), because Reviewer 2 asks for the
   run identifier and specimen linkage of the 2500 °C anneal and Reviewer
   1's annotation A19 asks for evidence behind the failure-mode statement.
   To undo, delete the marked block in `SI.tex`. The tantalum block size is
   left out of the table, because the lab record ("20 mm") and main-text
   Fig. 8 ("25.5 mm") disagree.
7. **Fill in the `\todo{}` facts** (all render in `make draft`), each tied
   to a remark:
   - A6: whether the 1e-6 to 1e-8 Torr figure holds with the hot graphite
     assembly installed, and the pump-down time. The nickel run notes
     already answer both: 2e-5 to 3e-4 Torr before heating, after a few to
     several hours of pumping with the crucible installed (`IFrun036`,
     `IFrun059`, `IFrun073`, `IFrun084`), and up to about 1e-3 Torr during
     heating (`IFrun073`). The authors need only approve switching the text
     to these logged values;
   - A7: argon grade, purifier or getter use, the gas selected on the MFC
     (its label gives an air calibration, 0–20 SCCM), chamber pressure and
     exhaust path during flow, confirmation that no O2/H2O sensor was used;
   - A8 and R2.1: pyrometer working distance (spot size at the target), t90
     setting, emissivity slope K, and aiming method (laser pointer or
     through-lens sight);
   - A9: valid-signal criterion for the open- to closed-loop handover; which
     interlocks live in the VI vs. the generator controller, their
     thresholds, and whether a coolant fault removes RF power;
   - A10: 3D-printed housing material, temperature rating, distance from the
     hot zone;
   - R2.3: what changed between the early runs (IFrun032–040) and the later
     flow runs (IFrun052 onward), and the early runs' atmosphere;
   - R1.1: confirm that `069_s2/Scan1` is the Fig. 4(b) map.
8. **Data deposit (Partly done; A21).** Reviewer 1 asks that the archive
   contain a tagged software version, wiring diagrams, interlock logic,
   calibration data, raw EBSD files, licenses, and a build/run guide. The
   raw `.ang`/`.osc` EBSD scans and most SEM data are only on Box; the
   current branch carries no license file (the SI's licensing sentence was
   removed on 2026-08-12). A new tagged Zenodo version is needed.
9. **Length.** The added material lengthens the main text by about one
   page (the compiled PDF goes from 8 to 9 pages including references).
   Most of the new detail went into the SI; trim if needed. Check the
   abstract against the journal's word limit.

---

## Reviewer 1

### R1.1. Preparation-free EBSD is "largely qualitative" (also A3, A5 item 1)

> The manuscript does not report: 1 EBSD indexing rate, 2 confidence index,
> 3 image quality maps, 4 pattern quality statistics, 5 comparison against
> polished controls …

**Draft reply.** We thank the reviewer for highlighting this result and
agree that it needs numbers. We computed the statistics the reviewer lists directly from the raw
orientation-map files (TSL `.ang`) of the unprepared specimens, with no
data cleanup. In the map of Fig. 4(a), 89 % of points index with a
confidence index (CI) of at least 0.1 (83 % with CI ≥ 0.2; mean CI 0.47;
mean band fit 1.16°; 0.02 % of points without a solution). In a 2.9 by
2.7 mm map of the Fig. 4(b) specimen, 84 % of points on the specimen do
(mean CI 0.37). A 1 mm² map of the specimen of Fig. 3 reaches 93 % (mean
CI 0.65). We also report the scans that indexed poorly: a region chosen
for its rough surface (52 %), a specimen from a separate grooving trial
(34 %), and a scan shadowed by a trial specimen holder (3 %). New SI
Sec. SIII.A and Table S2 list all nine scans, with grid, step size, area,
number of points, CI fractions, mean CI, no-solution fraction, and band
fit. Image-quality values are not compared between sessions because they
depend on detector settings that the files do not record. As an
independent check, the open-source PyEBSDIndex package indexes all nine
saved raw patterns as face-centered cubic nickel (3–8 of 9 bands matched;
mean band fit 0.22–0.62°). On the polished control, our archive holds an
as-annealed map and a post-electropolishing scan of one specimen, but they
are not comparable: the as-annealed map was indexed against a
silicon–germanium phase file, and the electropolished scan is a single
drifting line strip at 5 nm steps taken at a different working distance.
We therefore removed the claim that the patterns rival those of polished
specimens and now state that the values show that unprepared surfaces
index well, not that they match polished ones. [If a polished control is
measured (action item 2), add the comparison here.]

**Change.** Sec. V: new quantitative paragraph (indexed fractions, mean CI, the
poorly indexing scans, no polished control); abstract ("84 to 89 % of map
points indexed with a confidence index of at least 0.1"); new SI
Sec. SIII.A and Table S2 (nine scans), plus the PyEBSDIndex re-indexing;
analysis files in `paper/review-round-1/ebsd_quality/`. The overstated phrase "rivaling that of
high-quality polishing procedures and without scratch artifacts" was
removed.

**Status.** Partly done. Statistics are done. A polished control under identical
conditions is action item 2; the authors should also confirm that the
`069_s2/Scan1` map is the source of Fig. 4(b) (a `\todo` in Sec. V). The
CI ≥ 0.1 criterion now cites D. P. Field, Ultramicroscopy 67, 1–9 (1997)
(checked against Crossref).

### R1.2. Repeatability is not accuracy; quantify the emissivity uncertainty (also A4, A13, A16)

**Draft reply.** We agree. Because the control loop and the measurement
share one pyrometer, our stability and repeatability figures describe the
loop, not the absolute specimen temperature. We now (i) state throughout
that all temperatures are pyrometer-indicated values; (ii) give the
pyrometer's model, channels, optics, and the exact surface it views in each
configuration (Sec. II); and (iii) add an uncertainty budget (Sec. IV and
new SI Sec. SII.A with Table S1). The budget combines the manufacturer's
measurement uncertainty (0.3 % of reading + 2 °C below 1500 °C; 0.6 % of
reading above) with the sensitivity of a two-color instrument to a mismatch
between the emissivities at its 0.9 and 1.05 µm channels (about 14 °C per
1 % at 1200 °C and 35 °C per 1 % at 2500 °C, from the manufacturer's error
table; a Wien-approximation estimate gives 9.5 and 34 °C). For a ±1 %
emissivity-ratio uncertainty, the combined uncertainty is about ±16 °C at
1200 °C and ±38 °C at 2500 °C. We also state the bias direction for bare
metal targets such as the tantalum susceptor (the emissivity ratio of
metals is normally slightly above unity, which makes a graybody reading
high), the clean-window transmittance term (0.13 %, under 5 °C), and the
terms we could not quantify (nongray window deposits; viewed surface vs.
specimen). An independent check against a thermocouple or a fixed point
is no longer feasible, because the furnace has since been disassembled and
its components reused; we therefore report every furnace temperature as
pyrometer-indicated, with the uncertainty budget above.

**Change.** Abstract; Sec. II temperature paragraph; Sec. IV final
paragraph; SI Sec. SII.A and Table S1; "pyrometer-indicated" on every
temperature measured in the furnace (abstract, Secs. II, IV, and V, the
Fig. 5–7 captions, the Conclusions, and the SI text, captions, and tables).

**Status.** Done, without an independent check (not feasible: action item
1). The K setting and working distance are `\todo`s.

### R1.3. YSZ grain growth needs statistics (also A5 item 3, A15, A17)

**Draft reply.** We agree that the 20 → 90 µm values are estimates. They
come from line-intercept measurements on single optical micrographs (the
measurement lines are visible in Fig. 7), and we now say so. We also now
present the box-furnace comparison as a demonstration of what the higher
temperature makes accessible, not as a controlled comparison of growth
rates, since the two anneals differ by 900 °C and in starting grain size.
[Add: grain-size distributions with n, mean ± SD, and histograms for
comparable pre- and post-anneal micrographs; an n-value fit is not possible
from one time point per temperature, which we would state.]

**Change.** Sec. V A (measurement method, cautious framing, pyrometer-
indicated 2500 °C); Conclusions; abstract (box-furnace comparison removed
from the abstract).

**Status.** Partly done; statistics are action item 3.

### R1.4. "Fraction of turn-key cost" without numbers (also A1, A18)

**Draft reply.** We agree that an unquantified cost claim is not useful,
and we have added the numbers as the reviewer suggests. Table S5 of the
supplementary material now gives the bill of materials with the cost of
every part. The complete build cost $37.7k. Of this, $16.5k is the
generator package and $13.6k the turbopumping station. A laboratory that
already owns a compatible generator needs only the retrofit, at $21.2k.

The new Table S6 compares this total with ten commercial vacuum induction
furnaces at three price points. Each entry carries its source and date,
and the table lists each system's maximum temperature, vacuum, capacity,
and temperature control where the source states them. Vendors rarely publish prices, so the entries use
vendor list prices, a marketplace listing, and public contract awards.
None of the systems is an exact equivalent of our instrument: all are
melting furnaces for charges of tens of grams to hundreds of kilograms.

The comparison shows the following. The least expensive systems cost less
than our build or about as much, but as priced they include only rough
vacuum pumps and thermocouple or unstated temperature control. Laboratory
melting furnaces at the medium price point cost 1.7 to 2.8 times as much.
Melting and casting systems bought by US federal laboratories and
universities cost 10 to 26 times as much.

Because some commercial systems cost less than our build, we no longer
describe commercial furnaces as uniformly expensive. Sec. II now states
the comparison in these terms, alongside the capability benchmark
(specimen size, temperature range, ramp times, and atmosphere) and the
minimum requirements a generator must meet to host the retrofit. The
unquantified phrases ("costs far less", "a small fraction of turn-key
cost", "relatively low-cost") remain removed.

**Change.** SI Sec. SVI: Table S5, the priced BOM with subtotals, and the
new Sec. SVI.B with Table S6, the commercial comparison and its sources.
Main text: Sec. I (per-part costs in the SI; "expensive" dropped); Sec. II
capability paragraph (comparison in cost ratios, no dollar figures);
Supplementary Material section. Earlier in this revision: Fig. 1 caption,
Conclusions, and the abstract ("affordable" → "accessible").

**Status.** Done, pending the editor's view on prices in the SI (action
item 5).

---

## Annotations in Reviewer 1's PDF

| ID | Topic | Response / change | Status |
|---|---|---|---|
| A1 | Benchmark vs. commercial furnaces (cost, temperature, chamber size, ramp rate, atmosphere) | Sec. II now states the system's own specifications: specimen size (up to about 14 mm across in the graphite crucible); pyrometer-indicated temperature range (1400–1500 °C for metals, 2500 °C with the ceramic assembly); logged 10–90 % rise times (9–56 min, set by the programmed ramp); and atmosphere (high vacuum or flowing argon). It also summarizes the cost comparison in ratios. SI Table S6 sets the build's cost and specifications beside ten commercial vacuum induction furnaces (price, maximum temperature, vacuum, capacity, and temperature control). Ramp rates are not given by the commercial sources. See R1.4. | Done |
| A2 | Define minimum interface requirements and operating limits | New Sec. II paragraph: five requirements (monotonic 0–5 V or 4–20 mA setpoint; enough RF power, with the 6 kW data point of 2344 °C at 33 % command for the two-block Ta stack; a liquid-cooled head for the chamber-sized coil; isolation of the control input; independent RF-off protection) and what must be re-established when porting. | Done |
| A3 | Quantify preparation-free EBSD | See R1.1. | see R1.1 |
| A4 | Uncertainty budget and independent calibration | See R1.2. Uncertainty budget added; no independent calibration (furnace disassembled; action item 1). | Done (no independent check) |
| A5 | Overall assessment (five principal revisions) | Items 1–4 above; item 5 (safety, calibration, gas purity, interlocks) under A6–A10. | — |
| A6 | Pressure: where measured, gauge type and range, base pressure, pump-down, hot assembly | Sec. II: combined Pirani/inverted-magnetron wide-range gauge, rated 100 to 1e-9 mbar, located between the bellows and the turbopump inlet (pump side, below the hot zone); the 1e-6 to 1e-8 Torr figure is that gauge's reading. Cold vs. hot base pressure and pump-down time are `\todo`. | Partly done |
| A7 | Chamber pressure during flow, gas purity, purifier, MFC accuracy, exhaust, O2/H2O | Sec. II: logged flow stayed within 0.12 SCCM of 20 SCCM over the soaks; MFC range 0–20 SCCM (label photo, `docs/MFC/specs.jpg` on `main`) and rated accuracy 1 % of full scale (Sierra SmartTrak 100L manual); O2/H2O not measured. Argon grade, purifier (an early run log, `IFrun034`, mentions a heated gas purifier), the gas selected on the MFC (the label gives an air calibration), pressure/exhaust during flow are `\todo`. | Partly done |
| A8 | Pyrometer model, bands, spot size, response time, transmission assumptions, alignment, traceability | Sec. II and SI Sec. SII.A: LumaSense IMPAC ISR 6 Advanced, 800–2500 °C, channels 0.9/1.05 µm, distance ratio about 350:1 (spot < 3.5 mm bore below about 1.2 m working distance; 0.9/1.5/2.3 mm at 300/500/800 mm), t90 2 ms–10 s, laser aiming light, factory graybody calibration (bought used; not re-verified), windows' transmission ratio quantified. Actual working distance, t90, K are `\todo`. | Partly done |
| A9 | Open/closed-loop handover, valid-signal criteria, overshoot, interlocks, failure response | Sec. II: overshoot 7–27 °C in the later logged anneals; interlocks end a run on a too-fast temperature rise/drop (also catching a lost pyrometer signal) and on chamber over-pressure (e.g., quartz breach), as documented in the lab's YSZ run summaries and SI Fig. S9. Valid-signal criterion, thresholds, and coolant-fault path are `\todo`. | Partly done |
| A10 | 3D-printed housing: material, rating, distance, outgassing, not part of seal | Sec. III: the housing is outside the vacuum envelope (the quartz disc and O-ring form the seal), carries no vacuum load, cannot outgas into the chamber, and sits at the top end of the tube. Material, rating, distance are `\todo`. | Partly done |
| A11 | Four calibration points and R² are insufficient | Renamed "operating curve" (it is not a temperature calibration). Sec. IV and SI Fig. S4 now give coefficient standard errors (931 ± 24 °C, 632 ± 42 °C/V), residuals (−9.2, +9.5, +2.2, −2.6 °C), residual SD 9.7 °C, 95 % prediction interval ±46–57 °C, the valid domain (0.44–0.74 V, that configuration), and note that two points are short soaks. The closed loop does not depend on it. | Done |
| A12 | Define ±1.3 °C; give n in caption | It is the sample standard deviation of the eight per-run soak means (n = 8, range 1199.8–1204.2 °C, SE of the mean 0.5 °C); the pooled within-run SD is 3.1 °C. Stated in Sec. IV and the SI Fig. S6 caption. | Done |
| A13 | Quantify "absolute temperature still depends on emissivity" | See R1.2 (sensitivity analysis: SI Table S1). | Done |
| A14 | Label mechanisms as hypotheses | "We surmise" → "We hypothesize"; "would" in place of "plausibly keeps"; new sentence saying they remain hypotheses and naming XPS/AES and a vacuum-only vs. argon-flow comparison as the tests. | Done |
| A15 | Grain-size distributions, method, n, pre-anneal data | See R1.3 (YSZ) and action item 3 (Ni and YSZ). | Needs new data |
| A16 | Calibration/uncertainty evidence at 2500 °C | Sec. V A now states that the 2500 °C value is the pyrometer reading of the top tantalum face and carries the largest emissivity-ratio uncertainty (±38 °C for ±1 %; reads high for metals with K = 1); SI Table S1. No fixed-point check (not feasible; action item 1). Authors: confirm that the reading did not sit at the pyrometer's 2500 °C upper range limit, which the revised text now states (A8). | Done (confirm range limit) |
| A17 | Box vs. induction furnace is not a controlled comparison | Reframed as a demonstration (Sec. V A, Conclusions); removed from the abstract. | Done |
| A18 | Cost claim needs numbers | The BOM total and the retrofit-only total are in SI Table S5. The commercial comparison and its basis are in SI Table S6, with a list of sources. The "small fraction of turn-key cost" claim stays removed, because the least expensive commercial systems cost less than the build. See R1.4. | Done (pending editor, item 5) |
| A19 | "Every failure mode was a contact reaction" is too absolute | Now "The failures observed in the tested configurations were associated with contact reactions …, as summarized in the supplementary material", with the run record as SI Table S3. | Done (pending decision 6) |
| A20 | Show power drift and pressure/gas stability over long soaks | Sec. IV and SI Fig. S7: command 1.054 ± 0.019 V (20 h) and 1.104 ± 0.050 V (40 h), drift +0.17 and −0.08 % per hour; flow 20.00–20.10 SCCM; chamber pressure was not logged (stated). Conclusions mention the < 0.2 %/h drift. | Done |
| A21 | Archive contents (tagged software, wiring, interlocks, calibration data, raw EBSD, licenses, build guide) | See action item 8. | Needs author action |

---

## Reviewer 2

### R2.1. Temperature validation

> … clarify the pyrometer wavelengths, spot size, alignment, and the exact
> surface observed in both the Ni/graphite and YSZ/tantalum configurations
> … whether the wavelength-dependent transmission of the quartz and
> sapphire windows, possible window contamination, and the
> spectral-emissivity ratio of the observed surface were considered … An
> independent temperature validation should be provided where feasible …
> Otherwise, the manuscript should consistently use "pyrometer-indicated
> temperature" and discuss the associated uncertainty.

**Draft reply.** We thank the reviewer. The pyrometer is a LumaSense IMPAC
ISR 6 Advanced (800–2500 °C) with channels at 0.9 and 1.05 µm and a distance
ratio of about 350:1 (spot 0.9–2.3 mm at 300–800 mm working distance,
smaller than the 3.5 mm sighting bore below about 1.2 m). It is aligned
with its built-in laser aiming light [authors: confirm] and sights down the chamber axis
through the quartz disc that seals the chamber. In the Ni/graphite
configuration it looks through the 0.5 mm sapphire lid window and down the
3.5 mm lid bore onto the alumina disc that covers the specimen. In the
YSZ/tantalum configuration it views the top face of the upper tantalum
block. In neither case does it view the specimen itself; we now say so in
Sec. II and the SI. We evaluated the window transmission ratio: for clean
fused quartz and sapphire, the Fresnel reflection losses differ between
the two channels by 0.13 %, a shift of less than 5 °C at 2500 °C. Gray
contamination cancels in ratio mode, but a nongray deposit such as
sublimed graphite would not, and we state this as an unquantified term.
The spectral-emissivity ratio is the dominant term, and the new uncertainty
budget (SI Table S1) gives its effect. An independent validation is no
longer feasible: the furnace has since been disassembled and its components
reused. Following the reviewer's alternative, the manuscript and the
supplementary material now label every temperature measured in the furnace
as pyrometer-indicated and discuss the associated uncertainty (Sec. IV; SI
Sec. SII.A and Table S1). [Optional: a cross-sectional schematic
of the optical path, which the reviewer suggested, is not yet drawn; the SI
text describes the path element by element with the dimensions of
SI Fig. S1.]

**Change.** Sec. II temperature paragraph; Sec. IV uncertainty paragraph;
SI Sec. SII.A and Table S1; "pyrometer-indicated" wording.

**Status.** Done, without an independent validation (not feasible; action
item 1). The optional optical-path schematic is not drawn. Working
distance, t90, K, and aiming method are `\todo`s.

### R2.2. YSZ 2500 °C experiment and grain-growth analysis

> … Please provide the temperature-time trace, run identifier,
> atmosphere/pressure conditions, and specimen linkage corresponding to the
> reported 2500 degrees C experiment. … comparable pre- and post-anneal
> micrographs, … grain-size measurement method, … number of grains …
> distribution, and uncertainty. The comparison with 228 h at 1600 degrees C
> should be presented cautiously … A phase check by XRD or Raman …

**Draft reply.** The reviewer is right that Fig. S9 does not document the
2500 °C anneal. Fig. S9 shows separate heat-curve tests of the tantalum
susceptor stack (a two-block ramp to 2344 °C and a timed hold near
2000 °C); we now say so in its caption. The 45 min anneal at a
pyrometer-indicated 2500 °C was run on 11 March 2024 with the sample
assembly Ta / YSZ / Ta / boron nitride stub / alumina rod / Teflon rod.
[Specimen linkage: authors to confirm whether this specimen came from the
31 Jan 2024 run (2000 °C, 24 h), which ended at 20 µm, the starting size
of this run.] It ended when the softened quartz tube sagged onto the
tantalum and was punctured, which tripped the system's interlock. This run
predates systematic retention of temperature traces in the ceramic work,
so no time–temperature trace exists for it; we state this explicitly. We
have added the laboratory record of all extreme-temperature YSZ runs as SI
Table S3, which links each run (identified by date) to its sample assembly,
duration, grain growth, outcome, and retained trace files, including an
8 h run at a pyrometer-indicated 2475 °C with retained traces. [Atmosphere
and pressure for the 2500 °C run: the main text says the ceramic work used
argon flow with the turbopump running; confirm and give the pressure.]
The grain sizes are line-intercept estimates from optical micrographs; we
now state the method and present the box-furnace comparison as a
demonstration, not a rate comparison. [Add statistics and XRD/Raman:
action items 3 and 4.]

**Change.** Sec. V A; SI Fig. S9 caption; new SI Table S3 (decision 6).

**Status.** Partly done (no trace exists; statistics and phase check need
new work).

### R2.3. 0.45–0.75 V (Fig. S4) vs. about 1.6 V at 1300 °C (Fig. S5)

**Draft reply.** We thank the reviewer for catching this. The four points
in Fig. S4 come from early anneals (logs `IFrun032`, `IFrun038`–`IFrun040`)
that carry no gas-flow record. The representative run of Fig. S5
(`IFrun079`), the repeatability cohort, and the long soaks belong to the
later campaign, which ran under a logged constant 20 SCCM argon flow. The
later anneals need much larger commands: 1.55–1.71 V to hold 1200 °C in the
eight repeatability runs (vs. 0.44 V in the early configuration) and
1.0–1.6 V at 1300 °C. The operator's run notes record the other changes.
The 1300 °C point of the operating curve (`IFrun038`) was run under vacuum,
at about 6 × 10⁻⁵ Torr, in a crucible without a lid. The later anneals used
the lidded crucible with its sapphire window, and seven of the eight
1200 °C repeatability runs held two specimens. During the second of those
runs (`IFrun054`), the crucible was lowered relative to the coil, which
alone raised the command needed to hold temperature by about a third. The
flow itself carries away little heat at 20 SCCM, so the shift most likely
reflects the change from an evacuated to an argon-filled chamber, which
adds gas conduction and convection to the quartz wall, together with these
loading and position changes. [Authors to confirm, and to say whether
`IFrun032`, `IFrun039`, and `IFrun040` were also under vacuum in the
lidless crucible and whether any generator settings changed. The PID gains
were changed during `IFrun054`, but they do not set the steady-state
command.] We now describe Fig. S4 as an operating curve valid only for
that configuration, explain the difference in Sec. IV and in the Fig. S5
caption, and state that the curve must be re-established after any change.
The closed-loop control does not depend on it.

**Change.** Sec. IV (new paragraph, now citing the run notes); SI Figs. S4
and S5 captions.

**Status.** Done from the run notes; the authors should confirm the three
early runs without notes.

---

## Provenance of the new numbers

| Quantity | Value | Source |
|---|---|---|
| Operating-curve fit | T = (931 ± 24) + (632 ± 42) V (SE), R² = 0.991, residual SD 9.7 °C, residuals −9.2/+9.5/+2.2/−2.6 °C, 95 % PI ±46–57 °C | Soak means of `IFrun039`, `IFrun040`, `IFrun038`, `IFrun032` (processed CSVs on `main`, soak window ±15 °C after first reach, as in `paper/build_validation_figures.py` on `main`) |
| Repeatability | 1201.2 ± 1.3 °C (sample SD of 8 soak means), range 1199.8–1204.2 °C, SE 0.5 °C, pooled within-run SD 3.1 °C | `IFrun052`, `IFrun054`–`IFrun060` |
| Commands under flow | 1.55–1.71 V at 1200 °C; 1.01 (`IFrun082`), 1.13 (`IFrun083`), 1.61 (`IFrun079`) V at 1300 °C; 2.04 V at 1400 °C (`IFrun072`) | same |
| Long soaks | 20 h: 1326.5 ± 1.5 °C, 1.054 ± 0.019 V, +0.17 %/h; 40 h: 1328.7 ± 7.1 °C, 1.104 ± 0.050 V, −0.08 %/h; flow 20.00–20.10 SCCM | `IFrun081`, `IFrun080` |
| Flow at 20 SCCM setting | within 0.12 SCCM of 20 SCCM (min 20.00, max 20.12) | `IFrun055`–`IFrun083` (`IFrun052`/`IFrun054` logged a constant 21.38 SCCM) |
| Overshoot | 7–27 °C | `IFrun052`–`IFrun083` |
| 10–90 % rise time | 9.3–55.6 min | 19 processed logs, `IFrun032`–`IFrun083` |
| Pyrometer specs | ISR 6 Advanced MB25: 800–2500 °C; 0.9/1.05 µm; uncertainty 0.3 % + 2 °C (< 1500 °C), 0.6 % (> 1500 °C); repeatability 0.15 % + 1 °C; distance ratio about 350:1; t90 < 2 ms to 10 s; K = ε1/ε2 adjustable 0.8–1.2; 1 % error table | `EN-IMPAC-Pyrometer-ISR6-Advanced_Manual.pdf` (repository root) |
| Emissivity-ratio sensitivity (Wien) | 9.5 °C (1200), 11.2 °C (1325), 33.9 °C (2500) per 1 % | λ_eq = λ1λ2/(λ2 − λ1) = 6.3 µm, c2 = 14 388 µm·K |
| Window transmission ratio | τ(0.9)/τ(1.05) = 0.99866 (fused silica 0.99952 × sapphire 0.99913) | Sellmeier dispersion (Malitson 1965; Malitson & Dodge 1972, ordinary ray), Fresnel losses at normal incidence, incoherent slab |
| Gauge | Combined Pirani + inverted magnetron, 100 to 1e-9 mbar | `Edwards_wide_range_gauge_manual.pdf` |
| MFC accuracy | 1 % of full scale | `100L_Sierra_MFC.pdf` |
| MFC range and calibration gas | 0–20 SCCM, air, calibrated 12 Feb 2004 (Sierra C100L) | label photo `docs/MFC/specs.jpg` on `main` |
| Early vs. later configuration | `IFrun038`: open crucible, no lid, 6.1E-5 while heating. `IFrun054`: two specimens, lid with sapphire window, backfills then purge flow, crucible moved below the coils mid-run ("~0.8 instead of ~0.6") | run notes `docs/data_log/IFrun021-040/IFrun038_*.txt`, `IFrun041-060/IFrun054_*.txt` on `main` |
| CI ≥ 0.1 criterion | D. P. Field, Ultramicroscopy 67, 1–9 (1997), doi:10.1016/S0304-3991(96)00104-0 | Crossref record |
| 2500 °C / 45 min YSZ run | 11 Mar 2024; Ta / YSZ / Ta / BN / alumina rod / Teflon rod; 20 → 90 µm; quartz punctured, system stopped; no trace file | `Grain Growth Summary.pdf` p. 14 (repository root) |
| PyEBSDIndex re-indexing | 9/9 patterns indexed as FCC Ni; mean band fit 0.22–0.62° | `paper/kikuchi_indexing/results.csv` |
| EBSD indexing statistics | Fig. 4(a) map (`Ni4N5_034` `reg1`): CI ≥ 0.1 89.0 %, mean CI 0.47; `Ni4N5_069` `069_s2/Scan1` specimen region: 84.0 %, mean CI 0.37 (82.7–85.7 % for 15–85 µm averaging windows); `Ni4N5_028` 1 mm² map: 93.0 %, mean CI 0.65; low cases 52.4 / 34.4 / 3.0 % | `paper/review-round-1/ebsd_quality/ebsd_metrics.json` (raw `.ang` files from the lab's public Box share; SHA-256 recorded) |
| BOM totals (SI Table S5) | GEN $16,487.00; RETRO $20,702.39 without the MFC; CONS $546.00; complete build $37,735.39 ($38,285.39–$38,735.39 with the MFC); retrofit only $21,248.39; GEN + turbo station 79.7 % | `paper/SI.tex` rows from commit `67c995d^`; GEN from East Coast Induction quote 210203AP, 3 Feb 2021 (`docs/quotes/EastCoastInduction-CEIA.docx` on `main`); `review-round-1/cost_comparison/cost_summary.py` |
| New-pyrometer price | USD 5,500 (ISR 6 Advanced, 800–2500 °C) | LumaSense quote 00161403, 28 Apr 2023 (`docs/quotes/` on `main`) |
| Commercial comparison (SI Table S6) | Low: $7,000–$8,900 (CY-SP-25VIM), $42,360 (Across International VIM2000, 1 kg configured). Medium: $63,455 and $104,496 (VIM2000, 3 and 10 kg configured). High: $370,538 to $977,629, or $1,144,829 with installation (four Consarc awards, one Marcon, one Ajax Tocco) | Vendor and marketplace pages (Across International via the Wayback copy of 2026-06-01); USAspending API; UK Contracts Finder API; Federal Reserve H.10 GBP rates; details in `review-round-1/cost_comparison/README.md` |

---

## Found while answering, but not raised by the reviewers

Per the scope above, none of these is changed in the manuscript, except the
deletion in the first item. They are listed so the authors can decide.

1. **Generator behind the nickel results.** The nickel run logs
   (`IFrun001`–`IFrun085`, Nov 2019 to May 2020) predate the 6 kW generator
   quotes (2020–2021); the 2020 records point to the department's older
   vacuum-tube generator. The Conclusions' "On a modern solid-state
   generator, the nickel campaign produced …" was deleted in this revision.
   This is the one deletion no reviewer asked for. It is kept because
   restoring it would put back a statement the records contradict; restore
   it if the authors disagree. The abstract's "Our reference build uses a
   6 kW solid-state generator. Surprisingly, nickel annealed in this system
   …" is unchanged.
2. **Command units.** Records from the nickel campaign give the command in
   mA (0–5 mA), while the figures and text say volts (0–5 V). Unchanged.
3. **DAQ output.** The text says the DAQ's 0–5 V analog output drives the
   loop conditioner, but the USB-6000's data sheet lists no analog output.
   Unchanged.
4. **An unlisted YSZ run.** R. Weber's poster shows YSZ after 3.5 h at
   2500 °C, a run that is not in the laboratory summary or SI Table S3.
   Unchanged.
5. **Reviewed text vs. repository text.** The PDF the reviewers saw is not
   an exact build of commit `a0ac9ef`. It contains "Resistive tube and box
   furnaces" (lost from the repository copy by a comment line, and restored
   in this revision), and it lacks four small wordings that are in
   `a0ac9ef`: "(the specimen, susceptor, and supports inside the chamber)",
   "data-acquisition (DAQ)", "(constant-temperature holds)", and "scanning
   electron microscope" (the reviewed PDF says "SEM"). The tracked-changes
   PDF uses `a0ac9ef` as its base. If the exact submitted source exists, the
   diff should be rebuilt against it.
