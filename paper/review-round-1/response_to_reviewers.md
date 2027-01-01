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
answers. The exceptions are author corrections: the generator behind the
nickel results and the unit of the nickel-era power command, which
S. Baird confirmed on 2026-12-29 (PR 21), and, since 2026-12-31, the full
scale of that command, two soak times that the raw logs contradict, and the
40 h soak value (declared as the fourth correction), and, since the sixth
request of 2026-12-31, the fitting between the quartz tube and the
pyrometer housing (the fifth).
They are in their own section below.
Other issues found along the way that no reviewer raised are listed
separately at the end of this file and are not changed.

Ordered by how much they affect the response.

1. **Independent temperature check (settled: none will be made).** Both
   reviewers ask for one where feasible (R1.2, R2.1, A4, A13, A16). The
   furnace has since been disassembled and its parts reused elsewhere
   (R. Guymon, PR 21, 2026-12-16), so no check will be made. S. Baird
   approved the alternative on 2026-12-29 (PR 21): "pyrometer-indicated"
   plus the uncertainty budget stands in place of an independent check. The
   two-color discussion he suggested is already in the text (Sec. II: the
   ratio cancels gray losses that are equal at both wavelengths, but not an
   emissivity or window-transmittance difference between them, and the
   pyrometer views a cover rather than the specimen, except in the lidless
   `IFrun038`; SI Sec. SII.A quotes the manual), so nothing was added. The revision
   takes Reviewer 2's stated alternative: every temperature measured in the
   furnace is labeled "pyrometer-indicated", in the main text and the SI,
   and the uncertainty is discussed (Sec. IV; SI Sec. SII.A and Table S1).
   Reviewer 1's main remarks and A4, A13, and A16 also ask for that
   uncertainty estimate. It is built from the pyrometer manual, so it needs
   no new data. Added 2026-12-31 (S. Baird's request): the rough checks in
   the run notes, a temperature-indicating crayon test and nickel
   specimens that melted, in eight logged anneals, at readings below their
   melting temperatures (corrected 2026-12-31 from the full run log on Box;
   the first draft said five).
   They show that parts of the specimen can be hotter than the reading by
   more than the ±16 °C budget term (Sec. IV; SI Sec. SII.A); since
   2026-12-31 the bounds use the lower reported Ni–C eutectic value,
   1326 °C, and apply only to the melted region. The sentence that no
   independent check was made now says that, beyond these rough checks, the
   readings were not compared with a thermocouple or a calibrated fixed
   point.
2. **Polished-control EBSD comparison (declined for now; R1.1, A3).**
   S. Baird decided on 2026-12-31 (PR 21) to decline it for now. The
   specimens are thin foils (53 µm for the one on record), the furnace has
   been disassembled, and the claim that the patterns rival those of
   polished specimens has been removed. The only pair of scans before and
   after electropolishing in the Box archive (`Ni4N5_081`) cannot serve:
   the as-annealed scan was indexed against a SiGe phase file and the
   post-electropolish scan is a drifting 5 nm-step line strip at a
   different working distance (`ebsd_quality/EBSD_SUMMARY.md`). The reply
   under R1.1 now declines it.
   **Optional before/after comparison.** R. Guymon could map a raw foil
   that was never annealed and, if one survives, an annealed foil in one
   session with identical settings:
   [`ebsd_before_after_protocol.md`](ebsd_before_after_protocol.md). This
   shows what the anneal changed. It is not a polished control and must not
   be presented as one. A bracketed paragraph under R1.1 adds it to the
   reply only if it is measured. The five 2019 scans in the Box share of
   foil with no logged anneal (`Ni200_002`, `Ni4N5_001`, `Ni4N5_001a`) were
   recomputed and are not used, in either the paper or the letter: three
   were indexed against a silicon phase file, `Ni4N5_001a` was
   electropolished, the preparation of the other two is not recorded, and
   they come from three sessions at different working distances and step
   sizes ([`ebsd_quality/raw_foil_2019/`](ebsd_quality/raw_foil_2019/)).
   They do show that the foil was already recrystallized before any anneal
   (grains a half to a third the size of the annealed maps, with twins),
   and `Ni200_002` indexes 97.9 %, better than any annealed map in the
   paper (79–93 %). If a new raw-foil map also indexes well, Sec. V's
   hypothesis that the anneal removes a deformed surface layer needs
   rewording. **S. Baird:** find a raw 4N5 foil (`Ni4N5_043` first; label
   caveats in the protocol) and, if one survives, an annealed specimen.
3. **Grain-size statistics (YSZ done; Ni done from the EBSD maps; R1.3,
   R2.2, A5 item 3, A15).** YSZ: measured on the two micrographs in the
   laboratory record (`Grain Growth Summary.pdf` pp. 13 and 14), since the
   annealed specimens no longer exist (C. Nyborg and R. Weber, email of
   2026-12-17). See R1.3 for the numbers, SI Sec. SIV.A and Fig. S11 for
   the method and histograms, and [`ysz_grain_size/`](ysz_grain_size/) for
   the scripts, the agent's individual corrections (no separate human
   check, by S. Baird's decision of 2026-12-31), per-grain tables, and
   overlays. Still
   open for YSZ:
   - (a) **C. Nyborg:** did the 2500 °C run (2024-03-11) reuse the specimen
     from the 2000 °C / 24 h run (2024-01-31), or start from an unannealed
     substrate? Neither is stated as fact (`\todo` in Sec. V A).
   - (b) **C. Nyborg:** the heating ramp rate to 2500 °C for that run
     (`\todo` in Sec. V A). No heating profile was found.
   - (c) Optional, **C. Nyborg:** does the micrograph of thermally etched
     YSZ (about 10 µm) in R. Weber's poster (Fig. 2) show an as-received
     MTI substrate that was only thermally etched? If so, it can be
     measured the same way as a pre-anneal reference (A15, R2.2).
   - (d) Optional: the one unannealed specimen left is under 90 nm of
     platinum; measuring it needs variable-pressure EBSD, or thermal
     etching and optical microscopy. Not assumed.
   - (e) Optional: a micrograph of a surviving box-furnace specimen would
     put the 1600 °C / 228 h value on the same size definition.

   Ni (done 2026-12-31, fifth request; S. Baird: "Compute from EBSD"): the
   AI agent segmented the raw `.ang` files listed in
   `ebsd_quality/ebsd_metrics.json` and the Fig. 4(b) scan (5° threshold,
   CI ≥ 0.1, at least five points, no cleanup, grains cut by the map edge,
   the specimen outline or an unindexed patch excluded; Σ3 twins counted
   and merged). New SI Sec. SX, Table S8 and Fig. S13. Fig. 4(a)
   (Ni4N5_034): 283 whole grains, mean ECD 21.9 ± 16.5 µm (median 16.4);
   Fig. 4(b) (Ni4N5_069, side 1): 1275 grains, 43.3 ± 27.3 µm (median 35.7),
   or 315 grains and 85.4 ± 47.6 µm with Σ3 twins merged; side 2 and
   Ni4N5_028 also given. The merged means of Ni4N5_034 and Ni4N5_028 are
   not quoted (whole grains cover less than half of the map). The maps of
   the Fig. 6 specimen (Ni4N5_081) contain no whole grain, and no usable
   map of unannealed foil exists, so there are no pre-anneal statistics.
   Sensitivity, caveats and files: [`ni_grain_size/`](ni_grain_size/README.md).
   **Decided 2026-12-31 (S. Baird, sixth request):** Table S8 keeps both
   ways of counting, with twins counted and with Σ3 twins merged.
4. **XRD or Raman phase check of the annealed YSZ (not possible; R2.2).**
   Reviewer 2 says it "would strengthen" the demonstration. The annealed
   induction-furnace specimens, including the 2500 °C one, no longer exist
   (C. Nyborg, 2026-12-17), so no phase check can be made. Sec. V A says
   so plainly. No statement about which phases to expect at 2500 °C or
   after fast cooling was added, because it would need a checked citation.
5. **Cost table (Done; prices stay in the SI by S. Baird's decision of
   2026-12-31; R1.4, A1, A18).** Reviewer 1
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

   **Decided 2026-12-31 (S. Baird, PR 21):** the price tables (S5, S6)
   stay in the SI, and the main text stays free of prices. This is the
   authors' decision under RSI's policy that prices may not be "quoted
   anywhere in the text"; the editor was not asked and has not approved it.
   The draft question to the editor was withdrawn.

   **Still to decide:**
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
   Fig. 8 ("25.5 mm") disagree; the record does not settle it, so it is a
   `\todo` for C. Nyborg at the Fig. 8 caption (2026-12-31, sixth request),
   with the supports: the table now says "alumina tube / Teflon tube", as
   the main text does, where the laboratory summary says "rod".
7. **Fill in the `\todo{}` facts** (all render in `make draft`), each tied
   to a remark:
   - A6: whether the 1e-6 to 1e-8 Torr figure holds with the hot graphite
     assembly installed, and the pump-down time. The nickel run notes
     already answer both: 2e-5 to 3e-4 Torr before heating, after a few to
     several hours of pumping with the crucible installed (`IFrun036`,
     `IFrun059`, `IFrun073`, `IFrun084`), and up to about 1e-3 Torr during
     heating (`IFrun073`). The authors need only approve switching the text
     to these logged values;
   - A6, also: gauge location. **Nickel anneals: done.** S. Baird recalls
     the gauge above the tube, on a cross and off to the left (PR 21,
     2026-12-30), as in the 20 May 2020 photographs
     ([`pyrometer_distance/distance_annotated.png`](pyrometer_distance/distance_annotated.png)).
     Sec. II now says that in the nickel anneals the gauge sat on the cross
     above the quartz tube. **Later layout: still a `\todo`** (**C. Nyborg
     or R. Guymon**). Main-text Fig. 1 and SI Fig. S3(a) show the gauge
     below the hot zone, on a side arm of the fitting at the base of the
     vacuum column, with the turbopump on another arm. They don't show it
     "between the bellows and the turbopump inlet", as an earlier draft of
     this revision said. Sec. II now keeps only "below the hot zone, on the
     pump side", and
     the `\todo` asks where it sits relative to the bellows and the
     turbopump inlet;
   - A7: **done** from S. Baird's answers (2026-12-29); see the A7 row;
   - A8 and R2.1: **done**. Aiming is through the lens. The working
     distance is estimated from photographs, and K and t90 were not
     recorded; see the A8 row;
   - A9: the handover criterion is **done** from the logs, and the nickel-era
     shut-offs are described. Still a `\todo`: for the 6 kW era, which
     interlocks live in the VI and which in the generator controller, their
     thresholds, and how a coolant fault removes RF power (**C. Nyborg or
     R. Guymon**);
   - A10: 3D-printed housing material, temperature rating, distance from the
     hot zone;
   - R2.3: **done** (the early runs' atmosphere was not recorded; the
     generator settings were not changed);
   - R1.1: **done**. Fig. 4(b) is not `069_s2/Scan1` but side 1 of the same
     specimen (`200423_Ni4N5_069/Scan3`); the numbers are corrected (R1.1).
8. **Data deposit (Partly done; A21).** Reviewer 1 asks that the archive
   contain a tagged software version, wiring diagrams, interlock logic,
   calibration data, raw EBSD files, licenses, and a build/run guide. The
   raw `.ang`/`.osc` EBSD scans and most SEM data are only on Box. The
   repository does carry a license file: `LICENSE` at its root (MIT,
   "Copyright (c) 2026 Vertical Cloud Lab @ BYU", on this branch and on
   `main`; corrected 2026-12-31, the earlier draft said there was none).
   **Licenses decided (S. Baird, 2026-12-31, fifth request):** code stays
   MIT; the design files the lab made (CAD, wiring, drawings) are CC BY 4.0.
   A new `LICENSE-DESIGN.md` at the repository root lists the covered files
   and the third-party files that neither license covers (vendor manuals,
   datasheets, quotes and pinouts, the supplier's KF40 STEP model, the
   supplier's PLC wiring diagram in `docs/temp-control-modification/`, and
   mixed decks with vendor images); the README names what each license
   covers, and SI Sec. SVII now states the licenses and labels the STEP
   model and the wiring diagram as the supplier's. The repository has no
   lab-made native CAD. The Microsoft Office stock icons in the schematic
   decks are excluded. Everything else stays under `LICENSE` as before.
   **Raw-data deposit (2026-12-31):** S. Baird prepared an unpublished
   Zenodo draft with reserved DOI `10.5281/zenodo.25837268`, separate from
   the repository snapshot (`10.5281/zenodo.20878017`, which stays). It
   holds the raw EBSD scans, the full nickel `data_log` folder
   (`IFrun001`–`085`, including `IFrun069`), the four Kikuchi archives
   (`191031_Ni_003b1a.zip` is truncated on Box; 37,812 patterns were
   recovered from it, 72,017 are in the others; one text note was left out
   of the deposited `191231-200212.zip`, so the archives are not all
   deposited complete, and the Fig. S8 caption no longer calls them
   "intact"), the two YSZ micrographs,
   and the tantalum heat curves. Data Availability, the SI opening
   paragraph, the Table S4 and S7 notes, the Fig. S8 caption and the clean
   letter (A21) now name it. **The DOI does not resolve until the record is
   published**; a `\todo` asks S. Baird to publish it before submission.
   **Data license: CC BY 4.0, confirmed by S. Baird on 2026-12-31** (PR 21,
   fourth request). Data Availability and the clean letter (A21) now state
   it. It covers the raw-data record only; the license for the design files
   is still open. Not in the deposit
   and not found in the Box folders searched: the seven YSZ heating logs
   named in SI Table S3 (a `\todo` for C. Nyborg in Data Availability and
   a comment at the Table S3 caption). A new tagged release of the
   repository is still needed for the rest of A21; the checklist is in
   [`journal_requirements.md`](journal_requirements.md).
9. **Length.** The added material lengthens the main text by about one
   and a half pages (the compiled PDF goes from 8 to 10 pages including
   references; page 10 holds only references, and the answers of
   2026-12-29 added about half a page). Most of the new detail went into
   the SI; trim if needed. Check the
   abstract against the journal's word limit.
10. **Alt text (journal requirement; draft done, please review).** AIP
   asks for alt text for every figure in a separate Word or text file,
   numbered in sequence, and for alt text under each caption in the SI.
   [`alt_text.docx`](alt_text.docx) lists main-text Figures 1–8 and, in a
   separate section, SI Figures S1–S11 and Tables S1–S6. The SI entries are
   the `\alttext{}` lines under the SI captions; the main-text entries are
   new (the main text had none). Regenerate with
   `python alt_text/make_alt_text_docx.py` after any caption change. While
   drafting it, SI alt texts that misdescribed their figures were corrected
   (Figs. S5, S6, S10 and Tables S2, S3), and "pyrometer-indicated" was
   added where they give furnace temperatures.

---

## Author corrections (not raised by the reviewers)

S. Baird confirmed the generator and the unit on 2026-12-29 (PR 21); the
full scale and the soak times were checked against the records on
2026-12-31, at his request, and the 40 h soak value was added to the
declared corrections on 2026-12-31 (third request). All are corrected
throughout this revision and declared in the cover letter
([`response_letter_clean.md`](response_letter_clean.md)).
Suggested wording:

> While revising, we found and corrected five errors of our own. (1) The
> nickel anneals reported in Secs. IV and V were run on an earlier 10 kW
> vacuum-tube RF generator, not on the 6 kW solid-state generator of the
> reference build; the retrofit was moved to the 6 kW unit afterward. The
> abstract, Secs. I, II, and IV, the Conclusions, and the supplementary
> captions now say so. (2) For those anneals, the power command was a
> current, in milliamperes, sent to that generator's remote power-control
> input. The submitted Sec. IV and Figs. S4, S5, and S7 gave it in volts
> by mistake. The values are unchanged and only the unit is corrected. For
> example, the operating curve is now T = (931 ± 24) + (632 ± 42) I_P,
> with I_P in mA, valid for 0.44 to 0.74 mA. Because our records disagree
> on the full scale of that input, we removed the percentages of full
> scale given for these commands. (3) The submitted supplementary table
> gave the soak times of two operating-curve runs from their file names.
> The logs show that the 1300 °C soak lasted about 7 min, not 1 h, and the
> 1250 °C soak 5 h, not 6 h; both are corrected, and the fit is unchanged.
> (4) The submitted mean of the 40 h soak, 1328.7 ± 7.1 °C, was computed
> only from readings within ±15 °C of the setpoint. Because the reading
> dithered by about ±25 °C, mostly on the hot side, that band left out 15 %
> of the soak's readings (the submitted Table S4 gave 1326.3 °C, from a
> ±10 °C band). The revised value uses every reading of the soak
> in the raw log: 1330.7 ± 8.3 °C (n = 14 410 over 40 h), with a power
> command of 1.107 ± 0.049 mA and a command drift of −0.07 % per hour
> (submitted: 1.104 ± 0.050 mA and −0.08 % per hour). Sec. IV, Fig. S7,
> and Table S4 now give these values. The statement that the command
> drifted by less than 0.2 % per hour is unchanged. (5) The submitted
> Sec. III said that the upper end of the quartz tube mates to the
> pyrometer housing. In fact a KF40 tee sits between them, and in the
> nickel anneals a KF40 cross that carried the vacuum gauge; Sec. III now
> says so.

- **Top of the column (2026-12-31, sixth request).** Fig. 1(b)
  (`fig_furnace_photo.jpg`) shows, from the top down, the printed housing,
  the black quick clamp that holds the quartz disc, a KF40 tee with the
  vent valve on its side arm, and the KF clamp and collar on the tube. The
  20 May 2020 photograph (`IMG_200520201247483.jpg` on `main`) shows the
  same clamp and disc above a KF40 nipple and a KF40 cross with the gauge
  on its left arm. The submitted sentence came from a July 2026 wording
  pass (`e199a6b`). The seal itself (disc on an O-ring, printed part
  outside the vacuum) is unchanged.
- **Generator.** The nickel logs run from Nov 2019 to May 2020, and the 6 kW
  CEIA package was quoted on 3 Feb 2021. The earlier generator's nameplate
  (photo of 20 May 2020, `docs/lepel furnace pictures/` on `main`) reads
  model T-10-3-KC-F1, 25.4 kVA, 460 V, 3-phase. The paper calls it "an
  earlier 10 kW vacuum-tube RF generator" (the nameplate rating) and does
  not name it. Nothing in the text claims that every YSZ run used the 6 kW
  unit; only the Fig. S9 heat curves are tied to it, as before.
- **Units.** The raw logs head the column "Power Control (mA)" (from
  `IFrun038`). The SOP of 1 Sep 2020 says the DAQ "generates a current
  between 0 and 5 mA, corresponding to 'off' and 'full power'". The front
  panel of 18 Feb 2020 (`frontPanel_200219.PNG`) gives the ramp and
  cool-down setpoints in mA, and the run notes say "~0.5 mA of current"
  (`IFrun073`), "ramp to 1 mA" (`IFrun074`), and "up to 0.5 mA"
  (`IFrun076`). The numbers carry over one to one: the regenerated
  Figs. S4 and S5 give the same fit (931.4 + 632.3 I, R² = 0.9914), the
  same soak means (0.440, 0.489, 0.578, 0.744 mA), and 1.61 mA for the
  representative soak. The full scale is not settled (R2.3, Status), so
  the percentages are removed (submitted: "9 to 15 % of full scale" in
  Sec. IV and "32 %" in the Fig. S5 caption).
- **Soak times (2026-12-31).** From the raw logs: `IFrun038` held within
  15 °C of 1300 °C for about 7 min (03:43:53–03:51:07, 22 Jan 2020), not
  the 1 h of its file name, and its specimen melted a few minutes into the
  soak. `IFrun040` reached 1250 °C after about 1.4 h at 1200 °C and held it
  for 5.0 h, not 6 h. Corrected in SI Table S4 and the Fig. S4 caption.
  Without `IFrun038`, the fit is T = 931 + 631 I_P (n = 3, R² = 0.992);
  that point lies 2 °C from the four-point line, so the operating curve
  stands, with wider uncertainty. The 0–5 V and 4–20 mA wording
  is kept where it describes the 6 kW generator's own input (Sec. II and
  the BOM). The script is now
  [`paper/build_power_figures.py`](../build_power_figures.py) (renamed from
  `build_power_figures_volts.py`; its docstring records the history).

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
mean band fit 1.16°; 0.02 % of points without a solution). In the 2.2 by
2.6 mm map of Fig. 4(b), 79 % of the points on the specimen do (mean CI
0.48), and a map of the same specimen's other side reaches 82 %. A 1 mm²
map of the specimen of Fig. 3 reaches 93 % (mean
CI 0.65). We also report the scans that indexed poorly: a region chosen
for its rough surface (52 %), a specimen from a separate grooving trial
(34 %), and a scan shadowed by a trial specimen holder (3 %). New SI
Sec. SIII.A and Table S2 list all nine scans, with grid, step size, area,
number of points, CI fractions, mean CI, no-solution fraction, and band
fit. Image-quality values are not compared between sessions because they
depend on detector settings that the files do not record. As an
independent check, the open-source PyEBSDIndex package indexes all nine
saved raw patterns as face-centered cubic nickel (3–8 of 9 bands matched;
mean band fit 0.22–0.62°). We agree that a polished control mapped under
identical conditions would make this comparison quantitative, but we could
not add one. The annealed nickel specimens are thin foils (53 µm before
annealing for the one whose thickness was recorded), so the usual grinding
and polishing sequence would consume them, and the furnace has since been
disassembled, so a new specimen cannot be annealed for the purpose. Our
archive holds an as-annealed map and a post-electropolishing scan of one
specimen, but they are not comparable: the as-annealed map was indexed
against a silicon–germanium phase file, and the electropolished scan is a
single drifting line strip at 5 nm steps taken at a different working
distance. We therefore report the raw-file statistics without a polished
reference. We removed the statement that the patterns rival those of
polished specimens, and the manuscript now says that the values show that
the unprepared surfaces index well, not that they match a polished
surface.

[Add only if the before/after maps are measured (action item 2; protocol in
`ebsd_before_after_protocol.md`). Do not call them a polished control.]
"As an additional test, we mapped a foil from the same stock that was never
annealed (`[ID]`) and an annealed specimen (`[ID]`) in one session with
identical settings ([kV], [nA], 1 µm step, [exposure], nickel phase
file). The raw foil indexed [x] % of points at CI ≥ 0.1 (mean CI [y];
mean grain diameter [z] µm), and the annealed foil [x′] % ([y′]; [z′] µm).
This compares the surface before and after the anneal. It does not show
how a polished surface would index."

**Decided 2026-12-31: declined for now (S. Baird, PR 21).** The options
weighed before the decision are kept below for the record.

**Recommendation on the polished control (for S. Baird; not for the
letter).** Standard mechanical preparation is ruled out: it starts with SiC
grinding, and a 53 µm foil (`IFrun038` notes) cannot survive the grinding
steps. Starting at a fine step, as S. Baird suggests, leaves these options:

- **Vibratory polishing with colloidal silica only.** Removal is very low;
  the polish runs from one hour to overnight under the specimen's own
  weight ([Metkon EBSD guide](https://www.metkon.com/ebsd-sample-preparation)).
  Measured vibratory rates with colloidal silica on ceramics are
  0.04–0.06 µm/h over 24 h runs (alumina and zirconia;
  [US 5,228,886, Table II](https://patents.google.com/patent/US5228886A/en)).
  No measured rate for nickel was found, and metals polish faster. A
  Sandia guide treats it as a good final step for metals
  ([J. R. Michael, OSTI 1140408](https://www.osti.gov/servlets/purl/1140408),
  slides 10 and 17: 2 h + 2 h for a duplex steel). Drawbacks: the foil
  must be mounted flat, and a few hours would not remove the thermal
  grooves, so the "polished" surface would keep the as-annealed relief.
- **Brief electropolish of half a specimen (recommended).** Mask half with
  lacquer, electropolish the other half, and map both halves in one
  session with identical settings: the same grains and session, with only
  the surface differing. A published EBSD recipe for pure nickel is Struers
  A2 (a perchloric-acid electrolyte) at 30 V for 20 s
  ([arXiv:2608.22931](https://arxiv.org/pdf/2608.22931)). The charge passed
  sets the removal: by Faraday's law it is at most 0.34 µm per C/cm² for
  nickel (Ni → Ni²⁺, 100 % current efficiency; M = 58.69 g/mol,
  ρ = 8.908 g/cm³). Removing 1–2 µm therefore needs 3–6 C/cm², which
  takes off the near-surface layer and keeps almost all of the foil.
  Needs a surviving specimen and an electropolishing setup approved for
  perchloric-acid electrolytes.
- **Decline**, with the wording above, if neither is available (chosen).

**Change.** Sec. V: new quantitative paragraph (indexed fractions, mean CI, the
poorly indexing scans, no polished control); abstract ("79 to 89 % of map
points indexed with a confidence index of at least 0.1"); Fig. 4 caption
(the maps are the vendor exports, which show fewer unindexed points than
the raw files); new SI
Sec. SIII.A and Table S2 (nine scans), plus the PyEBSDIndex re-indexing;
analysis files in `paper/review-round-1/ebsd_quality/`. The overstated phrase "rivaling that of
high-quality polishing procedures and without scratch artifacts" was
removed.

**Status.** Done. Statistics are done; the polished control is declined
for now (action item 2). The optional before/after maps are drafted as a
protocol for R. Guymon. **Fig. 4(b) correction:** the panel is not
`069_s2/Scan1`. The committed `docs/SEM/200423_Ni4N5_069/IPF.png` is
byte-identical to `IPF.png` in the Box folder `200423_Ni4N5_069`
(side 1), and its specimen outline matches `Scan3.ang` of that folder
(intersection over union 0.965) rather than `069_s2/Scan1` (0.70). The
text, abstract, and SI Table S2 now give `Scan3`'s statistics (79.0 %,
mean CI 0.48) and keep side 2 (81.8 %) as a second map of the same
specimen. The specimen region is now the filled outline of the indexed
points. The earlier image-quality threshold left low-quality points inside
the specimen out of the region and read high (85.6 % for side 1 and 84.0 %
for side 2). The exported images also show fewer unindexed points than the
raw files (2.7 % black pixels in Fig. 4(b) against 21 % of raw points below
CI 0.1; 0.25 % against 11 % for Fig. 4(a)), so the caption now says so.
Files: [`ebsd_quality/fig4b_source/`](ebsd_quality/fig4b_source/). The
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
high), the clean-window transmittance term (at most 0.13 %, under 2 °C), and the
terms we could not quantify (nongray window deposits; viewed surface vs.
specimen). The operator's run notes also show that parts of the specimen
can be hotter than the reading by more than the ±16 °C of the budget, and we now
say so (Sec. IV; SI Sec. SII.A and new Table S7). In an early test,
temperature-indicating crayon rated to melt at 1204 °C melted inside the
crucible while the pyrometer read at most 1115 °C on the lid. Nickel
specimens melted, wholly or only at corners or edges, in eight logged
anneals whose readings peaked at 1214–1373 °C, below the melting point of
nickel (1455 °C). The specimens were generally held between alumina plates
inside the graphite crucible, but the notes record no alumina in the
earliest runs and do not record the support for every run, so carbon from
the graphite may have reached some of them, and nickel that has taken up
carbon melts at the nickel–carbon eutectic, reported at 1326–1329 °C.
Even so, taking the lower value, the melted regions of the four specimens
whose readings peaked at 1214–1313 °C were at least 12–112 °C hotter than
the reading; if no carbon reached them, the melted regions of all eight
were at least 81–241 °C hotter. These bounds apply to the regions that
melted, not to the whole specimen, and they assume that no other
contaminant lowered the melting point. Other specimens did not melt in 1 h at
readings of 1350 and 1400 °C, so in that configuration the specimen ran
at most about 45 °C above the reading. The crucible, the specimen support,
and the viewing geometry changed between runs, so the size of the
difference depends on the configuration. Beyond these rough checks, a check against a
thermocouple or a calibrated fixed point is no longer feasible, because
the furnace has since been disassembled and its components reused; we
therefore report every furnace temperature as pyrometer-indicated, with
the uncertainty budget and these bounds.

**Change.** Abstract (2026-12-31: "and the specimen can be hotter than
the reading" added, eight words net); Sec. II temperature paragraph; Sec. IV
final paragraphs (including the run-note bounds, 2026-12-31); SI Sec. SII.A
(new paragraph on the crayon test and the melted specimens) and Table S1
(last row); "pyrometer-indicated" on every
temperature measured in the furnace (abstract, Secs. II, IV, and V, the
Fig. 5–7 captions, the Conclusions, and the SI text, captions, and tables).

**Status.** Done, without an independent check (settled, action item 1).
The melting and crayon bounds use the run notes and raw logs of the full
run log in the laboratory's Box `data_log` folder (fetched 2026-12-31: 68
notes and 38 logs, including runs and notes that `main` lacks), tabulated
in SI Table S7 and [`melting_evidence/`](melting_evidence/); the
melting temperatures are checked against NIST-JANAF (nickel, 1728 K),
Special Metals (Ni200, 1435–1446 °C), and Yamada et al. 2001 (Ni–C
eutectic, 1329 °C). Updated 2026-12-31 (third request): the Edison
literature report on graphite and melting (task `798aea16`,
[`graphite_melting_query/`](graphite_melting_query/)) supports bounding
with the eutectic; the text now gives the eutectic as 1326–1329 °C
(Greenidge et al. 2021, checked in full text: 1326 °C, Sec. 3.1, p. 671,
stated without a source; Yamada et al. 2001: 1329 °C) and the bounds use
1326 °C (12–112 °C with carbon, was 15–115 °C). The text says the bounds
apply only to the melted region; the SI adds that they assume no other
contaminant (for example silicon from the quartz tube) and that alumina
plates do not rule out carbon, and it keeps "evaporated carbon"
(`IFrun026`) as the operator's description. `IFrun061` ("I may have
melted the samples") and `IFrun081` (the `IFrun082` notes lower the
setpoint "to try to prevent too much surface melting") join `IFrun023` in
a "melting uncertain" group of Table S7, outside the count of eight. The K and t90 settings were not recorded (now stated in SI Sec. SII.A); the
working distance is estimated from photographs (A8).

### R1.3. YSZ grain growth needs statistics (also A5 item 3, A15, A17)

**Draft reply.** We agree that the 20 → 90 µm values were estimates, and
we have replaced them with measured statistics. The annealed specimens no
longer exist, so we analyzed the two optical micrographs in the laboratory
record: the specimen of Fig. 7, annealed for 45 min at a
pyrometer-indicated 2500 °C, and a specimen annealed for 24 h at a
pyrometer-indicated 2000 °C. In each image we traced the grain boundaries
(marker-controlled watershed segmentation; the markers and corrections
were entered individually by the AI agent named in the statement on AI
use at the end of Sec. IV, and SI Fig. S11 overlays the traced boundaries on the
micrographs) and computed the equivalent-circle diameter (ECD)
of every grain lying wholly inside the field. After 45 min at 2500 °C,
160 grains have a mean ECD of 52.6 ± 28.5 µm (mean ± standard deviation;
95 % confidence interval of the mean 48.3–57.2 µm; median 45.0 µm). After
24 h at 2000 °C, 36 grains have 21.5 ± 10.1 µm (95 %
confidence interval 18.3–24.8 µm; median 22.5 µm). The new SI
Fig. S11 shows the traced boundaries and the histograms, and the new SI
Sec. SIV.A gives the method, a line-intercept cross-check, and the
uncertainty. The laboratory's 20 and 90 µm are closest to intercept
lengths along the operator's own few measurement lines (21 and 78 µm);
over the whole field, 90 µm is close to 1.56 times the mean lineal
intercept (85 µm) and 20 µm to the mean ECD. We use the mean ECD over the
whole field throughout. A
fit of the grain-growth exponent is not possible, with one micrograph and
one time point per temperature, and we say so. The box-furnace comparison
is presented as a demonstration of what the higher temperature makes
accessible, not as a controlled comparison of growth rates, and its grain
sizes are identified as laboratory estimates that were not remeasured (no micrograph of that specimen is archived).

**Change.** Sec. V A (measured statistics, method, limits, specimens no
longer available, cautious framing); Fig. 7 caption; Conclusions ("In the
laboratory's records, comparable coarsening took more than 228 h …");
abstract unchanged (box-furnace comparison already removed); new SI
Sec. SIV.A and Fig. S11; SI Table S3 (measured values next to the
recorded ones). Analysis in [`ysz_grain_size/`](ysz_grain_size/).

**Status.** Done for YSZ from the existing micrographs. The AI agent
placed the markers and boundary corrections, and S. Baird decided on
2026-12-31 (PR 21, fourth request) that no person will check the tracings
separately: the paper, SI and letter say that the agent did this work and
that Fig. S11 shows the traced boundaries, and nothing says or implies a
human check. Open: whether the 2500 °C run reused the 2000 °C specimen
(C. Nyborg; action item 3). Nickel statistics: action item 3.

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

**Status.** Done. The price tables stay in the SI: S. Baird's decision
of 2026-12-31 (PR 21), not the editor's approval; the editor has not been
asked (action item 5). The main text gives ratios only, and the clean
letter tells the editor that prices appear only in the SI tables.

---

## Annotations in Reviewer 1's PDF

| ID | Topic | Response / change | Status |
|---|---|---|---|
| A1 | Benchmark vs. commercial furnaces (cost, temperature, chamber size, ramp rate, atmosphere) | Sec. II now states the system's own specifications: specimen size (up to about 14 mm across in the graphite crucible); pyrometer-indicated temperature range (1400–1500 °C for metals, 2500 °C with the ceramic assembly); logged 10–90 % rise times (9–56 min, set by the programmed ramp); and atmosphere (high vacuum or flowing argon). It also summarizes the cost comparison in ratios. SI Table S6 sets the build's cost and specifications beside ten commercial vacuum induction furnaces (price, maximum temperature, vacuum, capacity, and temperature control). Ramp rates are not given by the commercial sources. See R1.4. | Done |
| A2 | Define minimum interface requirements and operating limits | New Sec. II paragraph: five requirements (monotonic 0–5 V or 4–20 mA setpoint; enough RF power, with the 6 kW data point of 2344 °C at 33 % command for the two-block Ta stack; a liquid-cooled head for the chamber-sized coil; isolation of the control input; independent RF-off protection) and what must be re-established when porting. With the generator correction, the abstract and Sec. I also say that the nickel anneals ran on an earlier 10 kW vacuum-tube generator and that the retrofit then moved to the 6 kW unit, which is the case for portability that A2 asks about. | Done |
| A3 | Quantify preparation-free EBSD | See R1.1. Statistics added; polished control declined for now (action item 2); optional before/after maps drafted. | Done (polished control declined) |
| A4 | Uncertainty budget and independent calibration | See R1.2. Uncertainty budget added. Rough lower bounds from the run notes (a crayon test and specimens that melted in eight logged anneals; SI Table S7) show that parts of the specimen can be hotter than the reading by more than the budget (melted regions at least 12–112 °C hotter with carbon, using the lower reported eutectic value, 1326 °C); Sec. IV and SI Sec. SII.A. No thermocouple or fixed-point calibration (furnace disassembled; action item 1). | Done (no independent check) |
| A5 | Overall assessment (five principal revisions) | Items 1–4 above; item 5 (safety, calibration, gas purity, interlocks) under A6–A10. | — |
| A6 | Pressure: where measured, gauge type and range, base pressure, pump-down, hot assembly | Sec. II: combined Pirani/inverted-magnetron wide-range gauge, rated 100 to 1e-9 mbar. Location: in the nickel anneals, on the cross above the quartz tube (S. Baird, 2026-12-30, and the 20 May 2020 photographs); in the later layout of Fig. 1, below the hot zone, on the pump side; in neither position does it read the gas around the specimen. This revision's earlier "between the bellows and the turbopump inlet" was removed, because Fig. 1 and SI Fig. S3(a) don't show it; the exact later position is a `\todo`. The 1e-6 to 1e-8 Torr figure is that gauge's reading. Cold vs. hot base pressure and pump-down time are `\todo`; the run notes answer both (action item 7). | Partly done (approve logged values; confirm the later-layout gauge position) |
| A7 | Chamber pressure during flow, gas purity, purifier, MFC accuracy, exhaust, O2/H2O | Sec. II: logged flow stayed within 0.12 SCCM of 20 SCCM over the soaks; MFC range 0–20 SCCM (label photo, `docs/MFC/specs.jpg` on `main`) and rated accuracy 1 % of full scale (Sierra SmartTrak 100L manual). New, from S. Baird (2026-12-29) and the run notes: the flows are as indicated; the label gives an air calibration and the gas selected on the controller was not recorded, so if it was left on air the true argon flow was 1.4 times the indicated value (the manual's argon K-factor 1.398, App. F); argon of high purity (about 99.99 %); during the flow anneals both pumps were off and the argon left through them to the room's exhaust canopy, so the chamber sat near atmospheric pressure (`IFrun073`: "atmospheric pressure runs"; `IFrun060`: exhaust tubing on the roughing pump), which was not logged; O2/H2O not measured. The purifier is left out, as S. Baird asked; the supplier is not given. | Done |
| A8 | Pyrometer model, bands, spot size, response time, transmission assumptions, alignment, traceability | Sec. II and SI Sec. SII.A: LumaSense IMPAC ISR 6 Advanced, 800–2500 °C, channels 0.9/1.05 µm, distance ratio about 350:1 (spot < 3.5 mm bore below about 1.2 m working distance; 0.9/1.5/2.3 mm at 300/500/800 mm), t90 from below 2 ms to 10 s (main text and SI now use the same wording, from the manual's technical data; corrected 2026-12-31), factory graybody calibration (bought used; not re-verified), windows' transmission ratio quantified. New: aimed through its through-the-lens viewfinder (S. Baird). Lens 0.30–0.39 m above the viewed surface in the nickel anneals (central 0.33 m), from the 20 May 2020 photographs scaled by three parts of known size (S. Baird recalled about 0.4 m, at the top of the range); focused spot 0.9–1.2 mm. The notes record two focus trials, at minimum (`IFrun073`) and then maximum (`IFrun076`) focus, and describe the pyrometer as out of focus in only two 20 h anneals (`IFrun081`, 1325 °C, "out of focus"; `IFrun084`, 1300 °C, "defocused"). By the manual's non-focused formula, the measured area in those two was 8–16 mm, wider than the 3.5 mm lid bore. The notes of the other long anneals (`IFrun079`, `IFrun080`, `IFrun082`, `IFrun083`) don't mention focus, and the text now says so (corrected 2026-12-30; the earlier draft applied the defocus to all the later 1300 °C anneals). K and t90 are device parameters set only through the instrument's software interface, and their values were not recorded (factory: K = 1, shortest t90). A known K ≠ 1 could be corrected afterward from the logged temperatures; t90 only smooths the reading. Method: [`pyrometer_distance/`](pyrometer_distance/). | Done |
| A9 | Open/closed-loop handover, valid-signal criteria, overshoot, interlocks, failure response | Sec. II: overshoot 7–27 °C in the later logged anneals; interlocks end a run on a too-fast temperature rise/drop (also catching a lost pyrometer signal) and on chamber over-pressure (e.g., quartz breach), as documented in the lab's YSZ run summaries and SI Fig. S9; the text now says these come from the later ceramic work. New: in every logged nickel anneal (30 runs, `IFrun032`–`IFrun084`), the handover came at the first reading of 850 °C or above (850.0–857.1 °C, 50 °C above the pyrometer floor). In the nickel anneals, the run notes record automatic shut-offs by the earlier generator's own protection, one traced to its cooling-water flow (`IFrun082`; also `IFrun057`, `IFrun084`, causes not recorded). The VI has a PID output limit, which caps the command but does not end a run: 0.1–2.5 mA on the only saved front panel (18 Feb 2020), not logged per run (`IFrun080` exceeded it). This matches S. Baird's recollection of a maximum-current setting, but it is not a shut-off. Still a `\todo`: the 6 kW-era interlock locations, thresholds, and coolant-fault path. | Partly done (6 kW interlocks) |
| A10 | 3D-printed housing: material, rating, distance, outgassing, not part of seal | Sec. III: the housing is outside the vacuum envelope (the quartz disc and O-ring form the seal), carries no vacuum load, cannot outgas into the chamber, and sits above the top of the tube, past a KF40 tee (a cross carrying the gauge in the nickel anneals; author correction, 2026-12-31). Material, rating, distance are `\todo`. The two Formlabs print files on Box (`pyrometer_holder.form`, `pyrometer_holder_v2.form`; PreForm 3.1.2) were checked on 2026-12-31: neither holds a readable resin name or material code, so they do not settle the material. Opening either in PreForm would show the resin selected for the print. | Partly done |
| A11 | Four calibration points and R² are insufficient | Renamed "operating curve" (it is not a temperature calibration). Sec. IV and SI Fig. S4 now give coefficient standard errors (931 ± 24 °C, 632 ± 42 °C/mA), residuals (−9.2, +9.5, +2.2, −2.6 °C), residual SD 9.7 °C, 95 % prediction interval ±46–57 °C, the valid domain (0.44–0.74 mA, that configuration), and note that two points are short soaks, of about 7 min at 1300 °C and 10 min at 1400 °C. The 1300 °C soak, given as 1 h before, is corrected from the raw log, and its specimen melted; without it the fit is T = 931 + 631 I_P (n = 3). The closed loop does not depend on it. | Done |
| A12 | Define ±1.3 °C; give n in caption | It is the sample standard deviation of the eight per-run soak means (n = 8, range 1199.8–1204.2 °C, SE of the mean 0.5 °C); the pooled within-run SD is 3.1 °C. Stated in Sec. IV and the SI Fig. S6 caption. | Done |
| A13 | Quantify "absolute temperature still depends on emissivity" | See R1.2 (sensitivity analysis: SI Table S1). | Done |
| A14 | Label mechanisms as hypotheses | "We surmise" → "We hypothesize"; "would" in place of "plausibly keeps"; new sentence saying they remain hypotheses and naming XPS/AES and a vacuum-only vs. argon-flow comparison as the tests. | Done |
| A15 | Grain-size distributions, method, n, pre-anneal data | YSZ: see R1.3 (distributions, method, n, mean and median, spread for both micrographs; SI Sec. SIV.A, Fig. S11). No pre-anneal micrograph is in the record (action item 3). Ni: from the raw EBSD maps (SI Sec. SX, Table S8, Fig. S13; action item 3); no usable pre-anneal map. | Done (no pre-anneal data for either material) |
| A16 | Calibration/uncertainty evidence at 2500 °C | Sec. V A now states that the 2500 °C value is the pyrometer reading of the top tantalum face and carries the largest emissivity-ratio uncertainty (±38 °C for ±1 %; reads high for metals with K = 1); SI Table S1. No fixed-point check (not feasible; action item 1). Authors: confirm that the reading did not sit at the pyrometer's 2500 °C upper range limit, which the revised text now states (A8). | Done (confirm range limit) |
| A17 | Box vs. induction furnace is not a controlled comparison | Reframed as a demonstration (Sec. V A, Conclusions); removed from the abstract. The box-furnace sizes are now identified as laboratory estimates that were not remeasured. | Done |
| A18 | Cost claim needs numbers | The BOM total and the retrofit-only total are in SI Table S5. The commercial comparison and its basis are in SI Table S6, with a list of sources. The "small fraction of turn-key cost" claim stays removed, because the least expensive commercial systems cost less than the build. See R1.4. | Done (pending editor, item 5) |
| A19 | "Every failure mode was a contact reaction" is too absolute | Now "The failures observed in the tested configurations were associated with contact reactions …, as summarized in the supplementary material", with the run record as SI Table S3. | Done (pending decision 6) |
| A20 | Show power drift and pressure/gas stability over long soaks | Sec. IV and SI Fig. S7: command 1.054 ± 0.019 mA (20 h) and 1.107 ± 0.049 mA (40 h; unit corrected from V), drift +0.17 and −0.07 % per hour, over every reading of each soak (one definition since 2026-12-30; see the end of this file, item 6); flow 20.00–20.10 SCCM; chamber pressure was not logged (stated). Conclusions mention the < 0.2 %/h drift. | Done |
| A21 | Archive contents (tagged software, wiring, interlocks, calibration data, raw EBSD, licenses, build guide) | See action item 8. Raw EBSD files, run logs and notes, Kikuchi archives, YSZ micrographs and tantalum heat curves are in the Zenodo draft `10.5281/zenodo.25837268` (unpublished; the DOI resolves only after S. Baird publishes it), now named in Data Availability with its CC BY 4.0 license (confirmed by S. Baird, 2026-12-31). One text note is not in the deposited `191231-200212.zip`. Licenses decided by S. Baird (2026-12-31, fifth request): code MIT (`LICENSE`), the lab's design files CC BY 4.0 (new `LICENSE-DESIGN.md`, which lists them and the third-party files it does not cover), stated in the README and SI Sec. SVII. Still open: publishing the record and the tagged release. | Partly done; needs author action |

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
smaller than the 3.5 mm sighting bore below about 1.2 m when focused). It
is aimed through its through-the-lens viewfinder and sights down the
chamber axis through the quartz disc that seals the chamber. For the
nickel anneals, photographs of the setup put the lens 0.30–0.39 m above
the viewed surface, where the focused spot is 0.9–1.2 mm across. The run
notes describe the pyrometer as out of focus in two of the 20 h anneals,
at 1325 and 1300 °C. For those two, the manufacturer's formula for
non-focused distances gives a measured area of 8 to 16 mm, wider than the
lid bore, so their readings averaged over the top of the crucible around
the bore. The notes do not record the focus for the other long anneals. We
state this in Sec. II and SI Sec. SII.A. The emissivity slope and response time are stored in the
instrument, and their values during the nickel anneals were not recorded;
we say so. In the Ni/graphite
configuration it looks through the 0.5 mm sapphire lid window and down the
3.5 mm lid bore onto the alumina disc that covers the specimen. In the
YSZ/tantalum configuration it views the top face of the upper tantalum
block. In neither case does it view the specimen itself; we now say so in
Sec. II. Sec. IV and the SI also note the one lidless early run in which
the specimen lay uncovered and the run notes say the pyrometer was focused
mostly on it (`IFrun038`; the SI's earlier "never views the specimen
itself" was corrected on 2026-12-31, and Sec. IV gained the exception the
same day, sixth request). We evaluated the window transmission ratio: for
the clean quartz disc and sapphire window of the Ni/graphite path, the
Fresnel reflection losses differ between the two channels by 0.13 %, which
lowers the reading by 1.3 °C at 1200 °C; the YSZ/tantalum path has only
the quartz disc, whose losses differ by 0.05 %, or 1.6 °C at 2500 °C. Gray
contamination cancels in ratio mode, but a nongray deposit such as
sublimed graphite would not, and we state this as an unquantified term.
The spectral-emissivity ratio is the dominant term, and the new uncertainty
budget (SI Table S1) gives its effect. The run notes provide rough checks:
a temperature-indicating crayon melted at a reading at least about 90 °C
below its rating, and nickel specimens melted in eight logged anneals at
readings below the melting point of nickel. Even if carbon from the
graphite lowered their melting point, the melted regions of four of them
were at least 12–112 °C hotter than the reading (SI Table S7). Parts of the
specimen can therefore be hotter than the reading by more than the
budget's ±16 °C, and Sec. IV and SI Sec. SII.A now say so and give the
bounds. A validation against a thermocouple or a calibrated fixed point
is no longer feasible: the furnace has since been disassembled and its
components reused. Following the reviewer's alternative, the manuscript and the
supplementary material now label every temperature measured in the furnace
as pyrometer-indicated and discuss the associated uncertainty (Sec. IV; SI
Sec. SII.A and Table S1). As the reviewer suggests, a cross-sectional
schematic of the optical path for both sample assemblies is now SI
Fig. S12 (Sec. SIX).

**Change.** Sec. II temperature paragraph; Sec. IV uncertainty paragraph
and the new paragraph on the run-note bounds; SI Sec. SII.A and Table S1;
"pyrometer-indicated" wording.

**Status.** Done, without an independent validation (settled, action
item 1). The optical-path schematic the reviewer suggests is now SI
Fig. S12 (new Sec. SIX), drawn by the AI agent from the elements and
dimensions in SI Sec. SII.A and Fig. S1. S. Baird checked it on
2026-12-31 (sixth request): in the usual nickel setup the pyrometer looked
down onto an alumina disc on top of the specimen, as drawn. Aiming method
(S. Baird), working distance (photographs), and the unrecorded K and t90
are now in Sec. II and SI Sec. SII.A.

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
assembly Ta / YSZ / Ta / boron nitride stub / alumina tube / Teflon tube
(the laboratory summary says "rod"; tube as in the main text, C. Nyborg
to confirm; corrected 2026-12-31, sixth request).
All YSZ specimens were 8 mol% substrates from a single supplier (MTI
Corporation). [Specimen linkage: C. Nyborg to confirm whether this
specimen came from the 31 Jan 2024 run (2000 °C, 24 h), whose record gives
20 µm, the recorded starting size of this run, or from an unannealed
substrate.] The anneal ended when the softened quartz tube sagged onto the
tantalum and was punctured; the chamber-pressure interlock then shut off
the furnace, so the specimen cooled quickly. This run predates systematic
retention of temperature traces in the ceramic work, so no time–temperature
trace exists for it; we state this explicitly. [Ramp rate to 2500 °C:
C. Nyborg to reconstruct.] We
have added the laboratory record of all extreme-temperature YSZ runs as SI
Table S3, which links each run (identified by date) to its sample assembly,
duration, grain growth, outcome, and retained trace files, including an
8 h run at a pyrometer-indicated 2475 °C with retained traces. [Atmosphere
and pressure for the 2500 °C run: the main text says the ceramic work used
argon flow with the turbopump running; confirm and give the pressure.]
We have measured the grain size on the two micrographs in the laboratory
record (see our reply to Reviewer 1, R1.3): 160 grains after the 2500 °C
anneal have a mean equivalent-circle diameter of 52.6 ± 28.5 µm (median
45.0 µm), and 36 grains after 24 h at 2000 °C have 21.5 ±
10.1 µm. The new SI Sec. SIV.A and Fig. S11 give the method, the
distributions, and the uncertainty. The record contains no micrograph of
an unannealed specimen, so the pre-anneal size remains the laboratory's
estimate. The annealed specimens no longer exist, so we cannot add further
fields of view or the XRD or Raman phase check that the reviewer suggests;
Sec. V A states this. The comparison with 228 h at 1600 °C is presented as
a demonstration, not a rate comparison, and its grain sizes are identified
as laboratory estimates that were not remeasured (no micrograph of that specimen is archived).

**Change.** Sec. V A; Fig. 7 caption; SI Fig. S9 caption; new SI Table S3
(decision 6) with the measured values; new SI Sec. SIV.A and Fig. S11.

**Status.** Partly done. No trace exists, and the phase check is not
possible because the specimens no longer exist. Open: specimen linkage and
ramp rate (C. Nyborg; action item 3), atmosphere and pressure.

### R2.3. 0.45–0.75 V (Fig. S4) vs. about 1.6 V at 1300 °C (Fig. S5)

**Draft reply.** We thank the reviewer for catching this. We must first
correct the unit. The submitted Figs. S4 and S5 labeled the power command
in volts by mistake; for the nickel anneals it was a current, in
milliamperes, sent to the remote power-control input of the earlier
vacuum-tube generator that ran them (see the author corrections in the
cover letter). The values are unchanged. Our records disagree on the full
scale of that input, so the percentages of full scale given in the
submitted Sec. IV and Fig. S5 caption are removed. Fig. S4 spans 0.44–0.74 mA over 1200–1400 °C, and the
representative run of Fig. S5 held 1300 °C at 1.61 ± 0.05 mA. The
difference itself is real. The four points in Fig. S4 come from early
anneals (logs `IFrun032`, `IFrun038`–`IFrun040`) that carry no gas-flow
record. The representative run of Fig. S5 (`IFrun079`), the repeatability
cohort, and the long soaks belong to the later campaign, which ran under a
logged constant 20 SCCM argon flow at near atmospheric pressure. The later
anneals need much larger commands: 1.55–1.71 mA to hold 1200 °C in the
eight repeatability runs (vs. 0.44 mA in the early configuration) and
1.0–1.6 mA at 1300 °C. The operator's run notes record the other changes.
The 1300 °C point of the operating curve (`IFrun038`) was run under vacuum,
at about 6 × 10⁻⁵ Torr, in a crucible without a lid. The notes do not
record the atmosphere of the other three early anneals or whether their
crucible had its lid. The
later anneals used the lidded crucible with its sapphire window, and seven
of the eight 1200 °C repeatability runs held two specimens. During the
second of those runs (`IFrun054`), the crucible was lowered relative to the
coil, which alone raised the command needed to hold temperature by about a
third. The notes describe the pyrometer as out of focus in two later 20 h
anneals, but they do not record its focus in the other later anneals,
including those that set the 1200 and 1300 °C commands, so defocus is not a
known cause of the larger commands. The
generator's own settings were not changed between the campaigns. The flow
itself carries away little heat at 20 SCCM, so the shift most likely
reflects the change from an evacuated to an argon-filled chamber, which
adds gas conduction and convection to the quartz wall, together with these
crucible, loading, and position changes. The PID gains were changed during
`IFrun054`, but they do not set the steady-state command. We now describe
Fig. S4 as an operating curve valid only for that configuration, explain
the difference in Sec. IV and in the Fig. S5 caption, and state that the
curve must be re-established after any change. The closed-loop control
does not depend on it.

**Change.** Sec. IV (unit corrected to mA; the paragraph cites the run
notes and now covers the early runs without notes, the unchanged generator
settings, and the two anneals recorded as out of focus); SI Figs. S4, S5, and S7 (regenerated in mA
by `paper/build_power_figures.py`; captions and alt text). Percentages of
full scale removed for the nickel runs (Sec. IV; Fig. S4, whose top axis
is gone; Fig. S5 caption).

**Status.** Done. **Full scale (2026-12-31):** not settled. The SOP of
1 Sep 2020 gives 0 to 5 mA as off to full power. The `IFrun069` notes (not
in this repository) say the maximum current was changed from 5 to 10 mA
and that "20 mA is considered full power", and that run's logged command
tops out at exactly 5 mA (S. Baird). The VI drives an NI 9265 module
(0–20 mA output), and no log on `main` exceeds 4.47 mA (`IFrun080`). The
generator manual (Lepel, 1974) predates the lab's remote input, which the
SOP says was added in Aug 2019, and the front panel shows no maximum
setting. The mA values stand; the 6 kW unit's 33 % is unaffected.
S. Baird (2026-12-29): the atmosphere and lid of
`IFrun032`, `IFrun039`, and `IFrun040` are not remembered, and the notes do
not record them, so the text says only what `IFrun038`'s notes show. He
recalls no change of generator settings, and no note records one. The
focus history is from the notes (`IFrun073` minimum, `IFrun076` maximum,
`IFrun081` "out of focus", `IFrun084` "defocused"); no note mentions focus
for `IFrun079`, `IFrun080`, `IFrun082`, or `IFrun083`, and none records
refocusing. The earlier draft listed defocus among the changes for all the
later 1300 °C anneals. On S. Baird's correction (2026-12-30) it is limited
to `IFrun081` and `IFrun084`, and it is no longer offered as a cause of the
1300 °C commands, which come from `IFrun079`, `IFrun082`, and `IFrun083`
(Sec. II, Sec. IV, SI Sec. SII.A, and the Fig. S5 caption).

---

## Provenance of the new numbers

| Quantity | Value | Source |
|---|---|---|
| Operating-curve fit | T = (931 ± 24) + (632 ± 42) I_P, I_P in mA (SE), R² = 0.991, residual SD 9.7 °C, residuals −9.2/+9.5/+2.2/−2.6 °C, 95 % PI ±46–57 °C. Without `IFrun038`: T = (931 ± 33) + (631 ± 58) I_P, R² = 0.992, residuals −8.6/+10.2/−1.6 °C, residual SD 13.4 °C (1 dof) | Soak means of `IFrun039`, `IFrun040`, `IFrun038`, `IFrun032` (processed CSVs on `main`, soak window ±15 °C after first reach, as in `paper/build_validation_figures.py` on `main`) |
| Operating-curve soak times | `IFrun038` 7.2 min at 1300 °C (readings ≥ 1285 °C from 03:43:53 to 03:51:07, 22 Jan 2020), file name 1 h; `IFrun040` 5.0 h at 1250 °C after about 1.4 h at 1200 °C, file name 6 h; `IFrun032` about 11 min (10 min nominal) | raw logs on `main`; [`soak_statistics/soak_stats.json`](soak_statistics/soak_stats.json) |
| Crayon test | `IFrun036` (21 Jan 2020): crayon rated 1204 °C above, between, and below the alumina plates, melted at all three positions; pyrometer focused on the bottom of a blind hole in the lid; reading held at 1100 °C for 6 min, peak 1114.8 °C. `IFrun037`: repeat, crucible inverted, peak 1112.0 °C, bottom and middle melted, top largely unmelted | run notes and raw logs, `docs/data_log/IFrun021-040/` on `main` |
| Melted specimens (peak reading) | Melted, wholly or at corners or edges (eight logged anneals): `IFrun014` 1214.0 °C (no alumina recorded), `IFrun018` 1311.0 °C (no alumina recorded), `IFrun025` 1361.2 °C, `IFrun026` 1368.5 °C (two alumina plates and powder; two pellets), `IFrun034` 1373.1 °C (crucible failed; support not recorded), `IFrun038` 1310.9 °C, `IFrun080` 1349.9 °C (40 h), `IFrun084` 1313.3 °C. Uncertain (Table S7, not counted): `IFrun023` 1362.8 °C ("melting or sagging"), `IFrun061` 1207.8 °C ("I may have melted the samples"), `IFrun081` 1334.2 °C (the `IFrun082` notes lower the setpoint "to try to prevent too much surface melting"). Melted without a bound: `IFrun032` (reading overshot to 1458.6 °C), Ni4N5_029 (`IFrun044` notes; high command set by mistake, no logged reading). Did not melt: `IFrun030` (1 h, peak 1357.5 °C, "didn't exactly melt"), `IFrun031` (1 h, peak 1410.1 °C; at most 45 °C above the reading). No melting recorded: `IFrun067` (12 h, peak 1358.8 °C), `IFrun066`, `IFrun070`, `IFrun082`, `IFrun083`. Outcome not recorded: `IFrun071`, `IFrun072` (their notes exist and mention alumina plates; corrected 2026-12-31, the first draft said there were no notes). Contact: `IFrun055` notes say Ni4N5_040 (`IFrun052`) touched the graphite. | full run log (notes and logs) in the laboratory's Box `data_log` folder, fetched 2026-12-31; [`melting_evidence/melting_runs.json`](melting_evidence/melting_runs.json) (peaks, from [`melting_evidence/melting_runs.py`](melting_evidence/melting_runs.py)); SI Table S7 |
| Melting temperatures | Ni 1455 °C (1728 K); Ni200 1435–1446 °C; Ni–C eutectic 1326–1329 °C (bounds use 1326 °C since 2026-12-31) | NIST-JANAF table Ni-001 (Chase 1998); Special Metals, Nickel 200 & 201, SMC-061 (2006); Yamada et al., Metrologia 38, 213–219 (2001), doi:10.1088/0026-1394/38/3/3 (Crossref record), 1329 °C; Greenidge, Price & Erlebacher, Carbon 184, 669–679 (2021), doi:10.1016/j.carbon.2021.08.037, Sec. 3.1, p. 671 (full text, NSF Public Access Repository): "a eutectic composition and temperature of Ni92C8 and 1326 °C", stated without a source |
| Edison literature report (graphite and melting) | Supports bounding with the Ni–C eutectic; alumina plates do not rule out carbon; no Ni–Al₂O₃ eutectic below 1455 °C; bounds hold only for the melted region and assume no other depressant (e.g. Si) | Edison task `798aea16-9751-44e4-a288-c011b218fd0a` (`job-futurehouse-paperqa3`, 2026-12-31), [`graphite_melting_query/`](graphite_melting_query/); citations checked in that README |
| Table S4, Ni4N5_069 row | `IFrun066`: 1299.3 ± 2.9 °C over 12.0 h (n = 8641; no band and ±15 °C band agree), 20.0–20.1 SCCM indicated | raw log `data_log/IFrun061-080/IFrun066_Ni4N5_068,069_1300C_12h.xlsx` (Box; SHA-256 `ccffe8f1…`), [`soak_statistics/ifrun066_soak.py`](soak_statistics/ifrun066_soak.py) |
| Repeatability | 1201.2 ± 1.3 °C (sample SD of 8 soak means), range 1199.8–1204.2 °C, SE 0.5 °C, pooled within-run SD 3.1 °C | `IFrun052`, `IFrun054`–`IFrun060` |
| Commands under flow | 1.55–1.71 mA at 1200 °C; 1.01 (`IFrun082`), 1.13 (`IFrun083`), 1.61 (`IFrun079`) mA at 1300 °C; 2.04 mA at 1400 °C (`IFrun072`) | same |
| Long soaks | every reading from the first to the last at or above 1310 °C (no band). 20 h: 1326.5 ± 1.5 °C (n = 71 886), 1.054 ± 0.019 mA, +0.17 %/h; 40 h: 1330.7 ± 8.3 °C (n = 14 410), 1.107 ± 0.049 mA, −0.07 %/h; flow 20.00–20.10 SCCM | raw logs `IFrun081`, `IFrun080`; [`soak_statistics/`](soak_statistics/) |
| Command unit (nickel anneals) | mA; full scale not settled (0–5 mA in the SOP; 20 mA "considered full power" in the `IFrun069` notes; NI 9265 module 0–20 mA; highest logged command 4.47 mA, `IFrun080`) | raw-log column "Power Control (mA)" (`docs/data_log/` on `main`); SOP of 1 Sep 2020; `frontPanel_200219.PNG`; notes of `IFrun073`, `IFrun074`, `IFrun076`; VI in `code/` on `main` (DAQmx current output on `cDAQ1Mod2/ao0`); NI 9265 datasheet; `IFrun069` notes and log (S. Baird; not in the repository) |
| Generator (nickel anneals) | earlier 10 kW vacuum-tube RF generator, nameplate T-10-3-KC-F1, 25.4 kVA, 460 V, 3-phase; logs Nov 2019 to May 2020; 6 kW package quoted 3 Feb 2021 | nameplate photograph of 20 May 2020 (`docs/lepel furnace pictures/` on `main`); quote 210203AP; S. Baird (PR 21, 2026-12-29) |
| Open- to closed-loop handover | first reading ≥ 850 °C in all 30 logged runs whose reading left the 800 °C floor (850.0–857.1 °C; 7–139 s after the reading first left the floor) | processed logs `IFrun032`–`IFrun084` on `main` |
| PID output limit (nickel anneals) | 0.1–2.5 mA | `frontPanel_200219.PNG` (saved 18 Feb 2020); `IFrun080` reached 4.47 mA with readings above 850 °C, so the limit was not in force for every run |
| Argon K-factor for an air-calibrated MFC | 1.398 | Sierra SmartTrak 100L manual, App. F (`100L_Sierra_MFC.pdf`) |
| Pyrometer working distance (nickel anneals) | lens to viewed surface 332 mm (299–389 mm); scale 0.721 mm/px (0.69–0.76) from the quartz tube (36.8 mm OD, measured against a ruler), the wide-range gauge body (65 mm), and the KF40 tube (41 mm); focused spot 1.0 mm (0.9–1.2); focus at maximum 12.2 mm, at minimum 10.2 mm (7.7–15.6) | `pyrometer_distance/distance_estimate.json`; photographs of 20 May 2020; spot table and non-focused formula from the ISR 6 manual (pp. 19–20); gauge size from the Edwards manual (Fig. 3) |
| Flow at 20 SCCM setting | within 0.12 SCCM of 20 SCCM (min 20.00, max 20.12) | `IFrun055`–`IFrun083` (`IFrun052`/`IFrun054` logged a constant 21.38 SCCM) |
| Overshoot | 7–27 °C | `IFrun052`–`IFrun083` |
| 10–90 % rise time | 9.3–55.6 min | 19 processed logs, `IFrun032`–`IFrun083` |
| Pyrometer specs | ISR 6 Advanced MB25: 800–2500 °C; 0.9/1.05 µm; uncertainty 0.3 % + 2 °C (< 1500 °C), 0.6 % (> 1500 °C); repeatability 0.15 % + 1 °C; distance ratio about 350:1; focus 210–5000 mm; t90 < 2 ms to 10 s; K = ε1/ε2 adjustable 0.8–1.2 (both set through InfraWin or the RS485 interface; factory K = 1, t90 = min); 1 % error table | `EN-IMPAC-Pyrometer-ISR6-Advanced_Manual.pdf` (repository root) |
| Emissivity-ratio sensitivity (Wien) | 9.5 °C (1200), 11.2 °C (1325), 33.9 °C (2500) per 1 % | λ_eq = λ1λ2/(λ2 − λ1) = 6.3 µm, c2 = 14 388 µm·K |
| Window transmission ratio | Nickel path (quartz disc and sapphire window): τ(0.9)/τ(1.05) = 0.99866 (fused silica 0.99952 × sapphire 0.99913), −1.3 °C at 1200 °C, −1.5 °C at 1325 °C. Ceramic path (quartz disc alone): 0.99952, −1.6 °C at 2500 °C (corrected 2026-12-31, sixth request; the earlier −4.5 °C assumed both windows) | Sellmeier dispersion (Malitson 1965; Malitson & Dodge 1972, ordinary ray), Fresnel losses at normal incidence, incoherent slab; [`window_term/window_term.py`](window_term/window_term.py) |
| Gauge | Combined Pirani + inverted magnetron, 100 to 1e-9 mbar | `Edwards_wide_range_gauge_manual.pdf` |
| MFC accuracy | 1 % of full scale | `100L_Sierra_MFC.pdf` |
| MFC range and calibration gas | 0–20 SCCM, air, calibrated 12 Feb 2004 (Sierra C100L) | label photo `docs/MFC/specs.jpg` on `main` |
| Early vs. later configuration | `IFrun038`: open crucible, no lid, 6.1E-5 while heating. `IFrun054`: two specimens, lid with sapphire window, backfills then purge flow, crucible moved below the coils mid-run ("~0.8 instead of ~0.6") | run notes `docs/data_log/IFrun021-040/IFrun038_*.txt`, `IFrun041-060/IFrun054_*.txt` on `main` |
| CI ≥ 0.1 criterion | D. P. Field, Ultramicroscopy 67, 1–9 (1997), doi:10.1016/S0304-3991(96)00104-0 | Crossref record |
| 2500 °C / 45 min YSZ run | 11 Mar 2024; Ta / YSZ / Ta / BN / alumina tube / Teflon tube (summary: "rod"); 20 → 90 µm (recorded); quartz punctured, system stopped; no trace file | `Grain Growth Summary.pdf` p. 14 (repository root) |
| YSZ specimens | 8 mol% YSZ from one supplier (MTI Corporation); the induction-furnace specimens, including the 2500 °C one, no longer exist; some box-furnace specimens probably do; one unannealed specimen left, under 90 nm Pt; the 2500 °C run ended when the quartz failed and the pressure interlock shut the furnace off (fast cooling); no heating profile found | C. Nyborg and R. Weber, email of 2026-12-17, relayed by S. Baird (PR 21, 2026-12-29) |
| YSZ image calibration | p. 13 (2000 °C / 24 h): 508.5 px = 50 µm, 0.09833 µm/px; p. 14 (2500 °C / 45 min, = main-text Fig. 7): 193.5 px = 100 µm, 0.5168 µm/px; the operator's line labels agree to −0.07 % and +0.22 % | `ysz_grain_size/results/calibration.json` |
| YSZ grain statistics | 2500 °C: n = 160 of 224 traced, mean ECD 52.6 ± 28.5 µm, 95 % CI 48.3–57.2, median 45.0, mean lineal intercept 54.8 µm (× 1.56 = 85.5); 2000 °C: n = 36 of 75 traced, mean ECD 21.5 ± 10.1 µm, 95 % CI 18.3–24.8, median 22.5, mean lineal intercept 18.1 µm (× 1.56 = 28.3); intercepts along the operator's lines 21 (2000 °C) and 78 µm (2500 °C) | `ysz_grain_size/results/summary.json`, `*_grains.csv`, `sensitivity.json` |
| 1.56 × mean intercept | M. I. Mendelson, J. Am. Ceram. Soc. 52, 443–446 (1969), doi:10.1111/j.1151-2916.1969.tb11975.x | Crossref record |
| PyEBSDIndex re-indexing | 9/9 patterns indexed as FCC Ni; mean band fit 0.22–0.62° | `paper/kikuchi_indexing/results.csv` |
| EBSD indexing statistics | Fig. 4(a) map (`Ni4N5_034` `reg1`): CI ≥ 0.1 89.0 %, mean CI 0.47; `Ni4N5_028` 1 mm² map: 93.0 %, mean CI 0.65; low cases 52.4 / 34.4 / 3.0 % | `paper/review-round-1/ebsd_quality/ebsd_metrics.json` (raw `.ang` files from the lab's public Box share; SHA-256 recorded) |
| Fig. 4(b) source and statistics | `200423_Ni4N5_069/Scan3` (side 1): `IPF.png` byte-identical to the committed figure (SHA-256 `939db906…7100`); outline IoU 0.965 (vs. 0.702 for `069_s2/Scan1`); specimen outline 3.99 mm², 79.0 % indexed (77.0–79.6 % for 25–55 µm windows), mean CI 0.48; side 2 (`069_s2/Scan1`) 81.8 % over 5.61 mm² (80.8–82.1 %); the earlier IQ-threshold region gave 85.6 % and 84.0 %; exported maps 2.7 % black pixels vs. 21 % raw CI < 0.1 (Fig. 4(b)), 0.25 % vs. 11 % (Fig. 4(a)) | `ebsd_quality/fig4b_source/fig4b_source.json`, `iq_threshold_region.json` |
| Faraday removal for nickel | 0.341 µm per C/cm² (Ni → Ni²⁺, 100 % efficiency) | M/(nFρ) with M = 58.69 g/mol, n = 2, F = 96 485 C/mol, ρ = 8.908 g/cm³ |
| BOM totals (SI Table S5) | GEN $16,487.00; RETRO $20,702.39 without the MFC; CONS $546.00; complete build $37,735.39 ($38,285.39–$38,735.39 with the MFC); retrofit only $21,248.39; GEN + turbo station 79.7 % | `paper/SI.tex` rows from commit `67c995d^`; GEN from East Coast Induction quote 210203AP, 3 Feb 2021 (`docs/quotes/EastCoastInduction-CEIA.docx` on `main`); `review-round-1/cost_comparison/cost_summary.py` |
| New-pyrometer price | USD 5,500 (ISR 6 Advanced, 800–2500 °C) | LumaSense quote 00161403, 28 Apr 2023 (`docs/quotes/` on `main`) |
| Commercial comparison (SI Table S6) | Low: $7,000–$8,900 (CY-SP-25VIM), $42,360 (Across International VIM2000, 1 kg configured). Medium: $63,455 and $104,496 (VIM2000, 3 and 10 kg configured). High: $370,538 to $977,629, or $1,144,829 with installation (four Consarc awards, one Marcon, one Ajax Tocco) | Vendor and marketplace pages (Across International via the Wayback copy of 2026-06-01); USAspending API; UK Contracts Finder API; Federal Reserve H.10 GBP rates; details in `review-round-1/cost_comparison/README.md` |

---

## Found while answering, but not raised by the reviewers

Per the scope above, none of these is changed in the manuscript. They are
listed so the authors can decide.

1. **Generator behind the nickel results.** Resolved as an author
   correction (see "Author corrections" above). The Conclusions'
   "On a modern solid-state generator, the nickel campaign produced …",
   which was deleted earlier in this revision, now reads "The nickel
   campaign, run on the earlier vacuum-tube generator, produced …".
2. **Command units.** Resolved as an author correction (see above).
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
6. **40 h soak temperature. Resolved 2026-12-30** (S. Baird, PR 21). One
   definition, every soak reading with no temperature band, now gives
   1330.7 ± 8.3 °C in Sec. IV, the Fig. S7 caption and legend, and Table S4.
   [`soak_statistics/`](soak_statistics/README.md) recomputes it from the
   raw `IFrun080` log: every reading from the first to the last reading at
   or above 1310 °C, n = 14 410 over 40.0 h. The 14 412 quoted earlier came
   from a ±30 °C band, which also kept the first two cool-down readings
   (1307 and 1297 °C); the mean and SD are the same to the quoted precision.
   - Same readings: command 1.107 ± 0.049 mA and drift −0.07 % per hour
     (were 1.104 ± 0.050 mA and −0.08 % per hour), in the Fig. S7 caption.
     The "less than 0.2 % per hour" in Sec. IV and the Conclusions still
     holds. The Table S4 alt text now says "within 6 degrees Celsius".
   - The superseded values came from bands: 1326.3 °C (Table S4, ±10 °C)
     and 1328.7 ± 7.1 °C (±15 °C). The reading dithered between 1302 and
     1350 °C, and the bands dropped 37 % and 15 % of the soak's readings,
     almost all on the hot side.
   - Correction: the remark that logging changed to 100 s intervals at
     about 27.8 h was wrong. The raw log has 10 s intervals throughout the
     soak. The processed CSV stores values to four significant figures, so
     its elapsed time steps in 100 s above 100 000 s.
   - Under the same definition, the 20 h soak and the representative run
     are unchanged. Other values would change (not changed in the text):
     the repeatability cohort's pooled within-run SD rises from 3.1 to
     4.3 °C (mean 1201.2 → 1201.1 °C; run-to-run SD and range unchanged);
     the operating curve becomes T = 927 + 640 I (R² = 0.992); and Table S4
     entries move by −1.7 to +3.8 °C (`IFrun038` −1.7, `IFrun032` +3.8,
     `IFrun054` −1.0, `IFrun016` +0.5, `IFrun039` −0.4, others ±0.2 or
     less). The per-run table is in the README.
7. **SI title.** The SI title says "vacuum-integrated"; the manuscript
   title says "vacuum and gas integrated". Unchanged.
8. **Gauge location. Resolved for the nickel anneals 2026-12-30** (see
   A6). Sec. II now says the gauge sat on the cross above the quartz tube in
   the nickel anneals. For the later layout it keeps only "below the hot
   zone, on the pump side"; the exact position is a `\todo`.
9. **Cool-down atmosphere.** Sec. III says "Afterwards the sample cools
   under vacuum", but in the nickel anneals under flow, both pumps were off
   (A7), and the logs show the 20 SCCM argon flow continuing after the power
   command ended, down to the pyrometer's 800 °C floor. Unchanged; the
   authors may want to say "under vacuum or flowing argon".
10. **Exported EBSD maps.** The vendor-exported IPF maps of Fig. 4 show far
    fewer unindexed (black) points than the raw files (R1.1). Only the
    caption was changed; the maps themselves are unchanged.
11. **"— provisional:" in the submitted PDF. Fixed 2026-12-31** (an error).
    The submitted Author Contributions printed "— provisional:" before the
    CRediT list, because the marker sat outside the `\todo`. It is now
    inside the `\todo`, so it prints only in the draft build.
12. **Table S4, Ni4N5_069. Fixed 2026-12-31** (an error). The row said
    "log not in parsed set", but the run's log is `IFrun066`
    (`Ni4N5_068,069_1300C_12h`, Box `data_log`, now in the raw-data
    deposit). The row now reads 1300 °C nominal, 1299.3 °C logged
    (n = 8641, both definitions), 12 h, flow
    ([`soak_statistics/ifrun066_soak.py`](soak_statistics/ifrun066_soak.py)).
13. **Leads in the Box run notes. Settled 2026-12-31.** `IFrun061` says "I
    may have melted the samples" (peak reading 1207.8 °C, run ended early)
    and no later note settles it; the `IFrun082` notes (on `main`) say the
    setpoint was lowered to 1300 °C "to try to prevent too much surface
    melting from occurring", which may refer to `IFrun081` or to
    `IFrun080`. Both are now in Table S7 as uncertain, outside the count of
    eight. The Formlabs print files (`pyrometer_holder.form`,
    `pyrometer_holder_v2.form`) hold no readable resin name (A10 row).
14. **Errors listed in the fifth request's report. Fixed 2026-12-31**
    (S. Baird, sixth request).
    - Table S1 window term at 2500 °C: the ceramic path has only the
      quartz disc, so the term is −1.6 °C (0.05 %), not −4.5 °C (quartz
      plus sapphire). SI Sec. SII.A and Sec. IV now say so; Sec. IV's
      "0.13 %, a shift of less than 5 °C" reads "at most 0.13 %, a shift
      of less than 2 °C" (the nickel path reaches −1.8 °C at the 1458.6 °C
      overshoot of `IFrun032`). The combined ±16 and ±38 °C exclude this
      term and do not change. Script:
      [`window_term/window_term.py`](window_term/window_term.py), which
      reproduces the old values exactly.
    - Top of the column: the submitted Sec. III said the quartz tube's
      upper end "mates to the pyrometer housing". Both photographs show a
      KF40 fitting between them: a tee carrying the vent valve in the
      layout of Fig. 1(b), and a nipple and a cross carrying the gauge in
      the nickel anneals (20 May 2020). Sec. III now says the upper end
      "leads through a KF40 tee (in the nickel anneals, a cross carrying
      the gauge) to the pyrometer housing". Declared as an author
      correction.
    - Response time: the manual's technical data give "<2 ms (with
      dynamical adaption at low signal levels); adjustable to min; 0.01 s;
      0.05 s; 0.25 s; 1 s; 3 s; 10 s". Sec. II now reads "from below 2 ms
      to 10 s", as SI Sec. SII.A already did. The submitted version gave no
      response time.
    - Viewed surface: Sec. IV now names the exception, "(apart from the
      lidless 1300 °C operating-curve run)".
    - Table S7: it ran 36 pt past the bottom margin of its landscape page.
      It now spans the full text width, its column definitions sit in
      footnote-size notes under the table, the year (2020 for every run)
      left the date column, and four cells were shortened. Same font size.
    - SI opening: it still listed "Figs. S1–S11"; it now lists Figs.
      S1–S13 and the sections added at the end.
    - To keep the main text at 10 pages, "The flow values are as the
      controller indicated." (Sec. II; the next sentence says the same) and
      "50 °C above the floor" (Sec. II) were cut, and Sec. III's sentence on
      the printed housing was merged into one.
