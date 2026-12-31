# Review of Scientific Instruments — first-round reviews

Reviews of the submitted manuscript *Retrofitting a commercial RF induction
generator into a computer-controlled, vacuum and gas integrated annealing
system for reactive-metal grain growth* (submitted version dated
13 August 2026; the text the reviewers saw is
`paper/real_person_paper.tex` as of commit `a0ac9ef`), relayed by
R. Guymon in issue 1 on 2026-12-11.

- [`1_reviewer_attachment_1_1790956723_convrt.pdf`](1_reviewer_attachment_1_1790956723_convrt.pdf)
  is the annotated manuscript PDF returned with the reviews (8 pages, 32
  annotation objects = 21 distinct comments; the reviewer's identity is
  redacted in the PDF metadata). The annotations are transcribed verbatim
  in the table at the end of this file.
- [`response_to_reviewers.md`](response_to_reviewers.md) is the
  point-by-point response and change log for this revision.

The reviewer remarks below are copied verbatim from the decision email as
relayed in the issue (the `{plus minus}` tokens are the email's own
rendering of "±").

---

## Reviewer #1 (Remarks)

The manuscript repeatedly stresses "no grinding, polishing, or etching" This is potentially the most novel result, but evidence is largely qualitative.

The manuscript does not report: 1 EBSD indexing rate, 2 confidence index, 3 image quality maps, 4 pattern quality statistics, 5 comparison against polished controls

Without these, it is difficult to evaluate whether the furnace actually enables preparation-free EBSD or whether only selected regions were analyzed. Please consider adding: 1 indexing percentages, 2 polished reference sample, 3 quantitative pattern-quality comparison.

The paper demonstrates temperature repeatability, stability and control performance very well. However, repeatability ≠ accuracy; the pyrometer measures apparent temperature. The work acknowledges emissivity effects but does not quantify uncertainty. The paper would be even stronger if it were to include {plus minus} temperature estimate for the emissivity uncertainty, a blackbody or reference material for the pyrometer calibration, and error bounds for better accuracy.

YSZ Demonstration Needs Quantitative Grain-Growth Analysis. The paper shows that before grain size ≈20 µm and after grain size ≈90 µm. This is visually convincing but not statistically rigorous. What would further strengthen these findings are histograms, standard deviation, n-value grain growth fitting (if possible) to address the following missing information: grain size distribution, growth kinetics comparison, and mean {plus minus} standard deviation.

The manuscript repeatedly states "fraction of turnkey cost" but never provides actual numbers. Adding a supplementary table will strengthen this argument.

Overall, this manuscript describes an open-source retrofit of a commercial RF induction generator into a vacuum-capable, pyrometer-feedback annealing furnace, with demonstrations on nickel grain growth and high-temperature YSZ grain coarsening. The work combines engineering design, instrumentation, process control, and materials characterization. Major strengths of this paper are: 1 Strong Practical Impact, 2 Modular/Transferable design, 3 Interesting EBSD result, 4 Demonstration of 2500C ceramic processing.

---

## Reviewer #2 Evaluations

| Criterion | Response |
|---|---|
| Recommendation | Reconsider after revision |
| Technically sound | Y |
| New ideas | Y |
| Just a variation of known device or technique | N |
| Appropriate journal | Y |
| Significant scientific advancement | N |
| Editor's Pick or Featured Article | N |
| Proper context with related work | Y |
| Clear explanation | Y |
| Adequate references | Y |
| Suitable title | Y |
| Adequate abstract | Y |
| Significant numerical quantities | N |
| Clear figures with captions | Y |
| Excessive text or figures | N |
| English satisfactory | Y |

## Reviewer #2 (Remarks)

This manuscript presents a potentially useful retrofit of a commercial RF induction generator into a computer-controlled vacuum/inert-gas annealing system. The integration of induction heating, optical temperature feedback, gas handling, interchangeable susceptors, and open hardware/software documentation is suitable for Review of Scientific Instruments. The long-duration Ni anneals and the ability to obtain EBSD patterns directly from as-annealed surfaces are particularly useful demonstrations.

However, several central quantitative claims require clarification or additional validation before publication. I therefore recommend reconsideration after revision.

Comments

1. Temperature validation

The reported stability and run-to-run repeatability are based on the same dual-wavelength pyrometer used as the feedback sensor. These results demonstrate stability of the pyrometer-based control loop, but do not independently establish the absolute specimen temperature.

Please clarify the pyrometer wavelengths, spot size, alignment, and the exact surface observed in both the Ni/graphite and YSZ/tantalum configurations. A cross-sectional schematic of the optical path would be helpful. The authors should also state whether the wavelength-dependent transmission of the quartz and sapphire windows, possible window contamination, and the spectral-emissivity ratio of the observed surface were considered.

An independent temperature validation should be provided where feasible, for example by comparison with a thermocouple over an accessible range or an appropriate fixed-point reference. Otherwise, the manuscript should consistently use "pyrometer-indicated temperature" and discuss the associated uncertainty.

2. YSZ high-temperature experiment and grain-growth analysis

The main text reports a YSZ anneal at 2500 degrees C for 45 min, whereas Fig. S9 documents operation up to 2344 degrees C and a separate hold near 2000 degrees C. Please provide the temperature-time trace, run identifier, atmosphere/pressure conditions, and specimen linkage corresponding to the reported 2500 degrees C experiment.

The current YSZ images also do not provide a clear quantitative before/after comparison. Please provide comparable pre- and post-anneal micrographs, describe the grain-size measurement method, and report the number of grains analyzed, grain-size distribution, and uncertainty. The comparison with 228 h at 1600 degrees C should be presented cautiously because the large temperature difference itself strongly accelerates grain growth. A phase check by XRD or Raman would strengthen the YSZ demonstration.

3. Interpretation of thermal-performance data

Figure S4 indicates approximately 0.45-0.75 V over 1200-1400 degrees C, whereas Fig. S5 reports approximately 1.6 V at 1300 degrees C. Please explain this difference and identify the relevant changes in gas flow, sample loading, controller configuration, or optical alignment.

Overall, the system and open documentation have publication potential. Addressing the temperature-validation and YSZ-traceability issues would substantially strengthen the manuscript.

---

## Annotations in the returned PDF (transcribed verbatim)

All annotations carry the subject "RSI manuscript review" (A5: "Overall
assessment"). "Anchor" is the manuscript text the reviewer highlighted;
sticky notes without a highlight sit in the right margin of the given page.
The file name (`1_reviewer_attachment_1_…`) marks the PDF as Reviewer 1's
attachment, and the annotations elaborate Reviewer 1's remarks.

| ID | Page | Anchor | Comment |
|---|---|---|---|
| A1 | p. 1 | “High-temperature vacuum annealing near a metal’s melting point” | MERIT / POSITIONING: Strong practical motivation. Add a concise benchmark against commercial vacuum induction furnaces, including approximate total retrofit cost, achievable temperature, chamber size, ramp rate, and atmosphere capability. |
| A2 | p. 1 | “The only requirement” | ORIGINALITY: The generator-agnostic interface is an important contribution. Define the minimum electrical/interface requirements and operating limits more explicitly so readers can judge transferability. |
| A3 | p. 1 | “Surprisingly, nickel annealed in this system produced high-quality electron” | MAJOR COMMENT: The preparation-free EBSD result is compelling but currently qualitative. Report indexing rate, pattern/image-quality metrics, confidence or fit metrics, mapped area, and a polished-control comparison. |
| A4 | p. 1 | “For a fixed configuration, the power–” | TECHNICAL SOUNDNESS: Control repeatability is not the same as absolute temperature accuracy. Add a temperature uncertainty budget and an independent calibration or fixed-point check. |
| A5 | p. 1 | (sticky note, no highlight) | OVERALL RECOMMENDATION: Minor-to-moderate revision. The open, modular retrofit has strong practical merit and sufficient instrumentation novelty for RSI. The principal revisions are: (1) quantify preparation-free EBSD performance; (2) establish absolute temperature accuracy and uncertainty, especially at 2500 C; (3) add statistical Ni and YSZ grain-size analysis; (4) quantify cost advantage; and (5) expand safety, calibration, gas-purity, and control-interlock details. |
| A6 | p. 2 | (sticky note, no highlight) | CLARIFY: State where pressure was measured, gauge type and range, base-pressure conditions, pump-down duration, and whether this range was achieved with the hot graphite assembly installed. |
| A7 | p. 2 | (sticky note, no highlight) | REPRODUCIBILITY: Report chamber pressure during flow, gas purity, purifier use if any, MFC accuracy, exhaust/pumping configuration, and estimated oxygen/moisture level or detection limit. |
| A8 | p. 2 | “dual-wavelength ra” | MEASUREMENT METHOD: Provide pyrometer model, wavelengths or spectral bands, spot size at the specimen, response time, optical transmission assumptions, alignment procedure, and calibration traceability. |
| A9 | p. 3 | (sticky note, no highlight) | CONTROL SAFETY: Describe the open-loop to closed-loop transition logic, valid-signal criteria, overshoot prevention, interlocks, and failure response for loss of pyrometer signal or cooling flow. |
| A10 | p. 3 | “3D-printed part” | SAFETY / DESIGN: Identify the printed material, temperature rating, distance from the hot zone, outgassing considerations, and confirmation that the printed component is not part of the vacuum seal. |
| A11 | p. 4 | (sticky note, no highlight) | STATISTICS: Four calibration points and R-squared alone are insufficient to establish predictive accuracy. Show residuals, confidence intervals, replicate uncertainty, and the valid calibration domain. |
| A12 | p. 4 | (sticky note, no highlight) | CLARIFY STATISTIC: Specify whether ±1.3 C is run-to-run standard deviation of soak means, pooled within-run variation, or another statistic. Report the number of runs directly in the figure caption. |
| A13 | p. 4 | “absolute specimen temperature still depends” | MAJOR COMMENT: Quantify this limitation. A sensitivity analysis or independent temperature reference is needed because the scientific conclusions depend on specimen temperature, not only controller stability. |
| A14 | p. 4 | “We surmise that” | INTERPRETATION: Clearly label the proposed mechanisms as hypotheses unless supported by surface analysis. Consider XPS/AES, oxygen analysis, or a controlled comparison with vacuum-only and argon-flow conditions. |
| A15 | p. 5 | (sticky note, no highlight) | MICROSTRUCTURE: Provide grain-size distributions, measurement method, number of grains, mean/median, spread, and representative pre-anneal data. Avoid relying only on approximate values from selected micrographs. |
| A16 | p. 5 | (sticky note, no highlight) | EXTREME-TEMPERATURE VALIDATION: This value is central to the YSZ claim. Add calibration/uncertainty evidence at 2500 C and discuss possible optical, geometry, emissivity, and window-transmission errors. |
| A17 | p. 5 | (sticky note, no highlight) | COMPARISON: The box-furnace and induction-furnace conditions differ in both temperature and starting grain size. Frame this as a demonstration rather than a controlled rate comparison, or add normalized kinetic analysis. |
| A18 | p. 6 | “at a” | SUPPORT CLAIM: Include the actual bill-of-materials total and a transparent commercial comparison basis. If commercial pricing is unavailable, qualify the statement and report only the documented retrofit cost. |
| A19 | p. 6 | “Every” | WORDING / EVIDENCE: This is overly absolute unless all failure modes were systematically classified. Revise to "Observed failures in the tested configurations were associated with contact reactions" and provide supporting evidence. |
| A20 | p. 6 | (sticky note, no highlight) | VALIDATION: Strong engineering result. Add controller output/power drift and pressure/gas stability alongside temperature to demonstrate whole-system stability during long soaks. |
| A21 | p. 7 | “DATA AVAILABILITY” | REPRODUCIBILITY: Excellent inclusion of repository and archive. Ensure the archived release contains a tagged software version, wiring diagrams, safety interlocks, calibration data, raw EBSD files, licenses, and a reproducible build/run guide. |
