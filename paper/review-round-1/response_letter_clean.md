# Response to the reviewers

**Journal:** Review of Scientific Instruments

**Manuscript number:** RSI26-AR-01609

**Title:** *Retrofitting a commercial RF induction generator into a computer-controlled, vacuum and gas integrated annealing system for reactive-metal grain growth*

**Date:** [date]

Dear Editor,

We thank the editor and the two reviewers for their careful reading of our manuscript and for their constructive comments. We have revised the manuscript and the supplementary material in response. We first list five corrections that we made on our own initiative. Below them, each reviewer comment is quoted in italics as a block quote and followed by our response. Reviewer 1's comments are numbered R1.1 to R1.4, the 21 annotations in the manuscript PDF that Reviewer 1 returned are numbered A1 to A21, and Reviewer 2's comments are numbered R2.1 to R2.3. Section, figure, and table numbers refer to the revised manuscript and supplementary material (SI); figure and table numbers that begin with S refer to the SI.

## Corrections made by the authors

While revising, we found and corrected five errors of our own. (1) The nickel anneals reported in Secs. IV and V were run on an earlier 10 kW vacuum-tube RF generator, not on the 6 kW solid-state generator of the reference build; the retrofit was moved to the 6 kW unit afterward. The abstract, Secs. I, II, and IV, the Conclusions, and the supplementary captions now say so. (2) For those anneals, the power command was a current, in milliamperes, sent to that generator's remote power-control input. The submitted Sec. IV and Figs. S4, S5, and S7 gave it in volts by mistake. The values are unchanged and only the unit is corrected. For example, the operating curve is now $T = (931 \pm 24) + (632 \pm 42)\,I_\mathrm{P}$, with $I_\mathrm{P}$ in mA, valid for 0.44 to 0.74 mA. Because our records disagree on the full scale of that input, we removed the percentages of full scale given for these commands. (3) The submitted supplementary table gave the soak times of two operating-curve runs from their file names. The logs show that the 1300 °C soak lasted about 7 min, not 1 h, and the 1250 °C soak 5 h, not 6 h; both are corrected, and the fit is unchanged. (4) The submitted mean of the 40 h soak, 1328.7 ± 7.1 °C, was computed only from readings within ±15 °C of the setpoint. Because the reading dithered by about ±25 °C, mostly on the hot side, that band left out 15 % of the soak's readings (the submitted Table S4 gave 1326.3 °C, from a ±10 °C band). The revised value uses every reading of the soak in the raw log: 1330.7 ± 8.3 °C (n = 14 410 over 40 h), with a power command of 1.107 ± 0.049 mA and a command drift of −0.07 % per hour (submitted: 1.104 ± 0.050 mA and −0.08 % per hour). Sec. IV, Fig. S7, and Table S4 now give these values. The statement that the command drifted by less than 0.2 % per hour is unchanged. (5) The submitted Sec. III said that the upper end of the quartz tube mates to the pyrometer housing. In fact a KF40 tee sits between them, and in the nickel anneals a KF40 cross that carried the vacuum gauge; Sec. III now says so.

## Reviewer 1

### Comment R1.1: Preparation-free EBSD

> *The manuscript repeatedly stresses "no grinding, polishing, or etching" This is potentially the most novel result, but evidence is largely qualitative.*
>
> *The manuscript does not report: 1 EBSD indexing rate, 2 confidence index, 3 image quality maps, 4 pattern quality statistics, 5 comparison against polished controls*
>
> *Without these, it is difficult to evaluate whether the furnace actually enables preparation-free EBSD or whether only selected regions were analyzed. Please consider adding: 1 indexing percentages, 2 polished reference sample, 3 quantitative pattern-quality comparison.*

**Response:** We thank the reviewer for highlighting this result and agree that it needs numbers. We computed the statistics the reviewer lists directly from the raw orientation-map files (TSL `.ang`) of the unprepared specimens, with no data cleanup. In the map of Fig. 4(a), 89 % of points index with a confidence index (CI) of at least 0.1 (83 % with CI $\geq$ 0.2; mean CI 0.47; mean band fit 1.16°; 0.02 % of points without a solution). In the 2.2 by 2.6 mm map of Fig. 4(b), 79 % of the points on the specimen do (mean CI 0.48), and a map of the same specimen's other side reaches 82 %. A 1 mm² map of the specimen of Fig. 3 reaches 93 % (mean CI 0.65). We also report the scans that indexed poorly: a region chosen for its rough surface (52 %), a specimen from a separate grooving trial (34 %), and a scan shadowed by a trial specimen holder (3 %). New SI Sec. SIII.A and Table S2 list all nine scans, with grid, step size, area, number of points, CI fractions, mean CI, no-solution fraction, and band fit. Image-quality values are not compared between sessions because they depend on detector settings that the files do not record. As an independent check, the open-source PyEBSDIndex package indexes all nine saved raw patterns as face-centered cubic nickel (3–8 of 9 bands matched; mean band fit 0.22–0.62°). We agree that a polished control mapped under identical conditions would make this comparison quantitative, but we could not add one. The annealed nickel specimens are thin foils (53 µm before annealing for the one whose thickness was recorded), so the usual grinding and polishing sequence would consume them, and the furnace has since been disassembled, so a new specimen cannot be annealed for the purpose. Our archive holds an as-annealed map and a post-electropolishing scan of one specimen, but they are not comparable: the as-annealed map was indexed against a silicon–germanium phase file, and the electropolished scan is a single drifting line strip at 5 nm steps taken at a different working distance. We therefore report the raw-file statistics without a polished reference. We removed the statement that the patterns rival those of polished specimens, and the manuscript now says that the values show that the unprepared surfaces index well, not that they match a polished surface.

### Comment R1.2: Temperature accuracy and emissivity uncertainty

> *The paper demonstrates temperature repeatability, stability and control performance very well. However, repeatability $\neq$ accuracy; the pyrometer measures apparent temperature. The work acknowledges emissivity effects but does not quantify uncertainty. The paper would be even stronger if it were to include ± temperature estimate for the emissivity uncertainty, a blackbody or reference material for the pyrometer calibration, and error bounds for better accuracy.*

**Response:** We agree. Because the control loop and the measurement share one pyrometer, our stability and repeatability figures describe the loop, not the absolute specimen temperature. We now (i) state throughout that all temperatures are pyrometer-indicated values; (ii) give the pyrometer's model, channels, optics, and the exact surface it views in each configuration (Sec. II); and (iii) add an uncertainty budget (Sec. IV and new SI Sec. SII.A with Table S1). The budget combines the manufacturer's measurement uncertainty (0.3 % of reading + 2 °C below 1500 °C; 0.6 % of reading above) with the sensitivity of a two-color instrument to a mismatch between the emissivities at its 0.9 and 1.05 µm channels (about 14 °C per 1 % at 1200 °C and 35 °C per 1 % at 2500 °C, from the manufacturer's error table; a Wien-approximation estimate gives 9.5 and 34 °C). For a ±1 % emissivity-ratio uncertainty, the combined uncertainty is about ±16 °C at 1200 °C and ±38 °C at 2500 °C. We also state the bias direction for bare metal targets such as the tantalum susceptor (the emissivity ratio of metals is normally slightly above unity, which makes a graybody reading high), the clean-window transmittance term (at most 0.13 %, under 2 °C), and the terms we could not quantify (nongray window deposits; viewed surface vs. specimen).

The operator's run notes also show that parts of the specimen can be hotter than the reading by more than the ±16 °C of the budget, and we now say so (Sec. IV; SI Sec. SII.A and new SI Table S7). In an early test, temperature-indicating crayon rated to melt at 1204 °C melted inside the crucible while the pyrometer read at most 1115 °C on the lid. Nickel specimens melted, wholly or only at corners or edges, in eight logged anneals whose readings peaked at 1214–1373 °C, below the melting point of nickel (1455 °C). The specimens were generally held between alumina plates inside the graphite crucible, but the notes record no alumina in the earliest runs and do not record the support for every run, so carbon from the graphite may have reached some of them, and nickel that has taken up carbon melts at the nickel–carbon eutectic, reported at 1326–1329 °C. Even so, taking the lower value, the melted regions of the four specimens whose readings peaked at 1214–1313 °C were at least 12–112 °C hotter than the reading; if no carbon reached them, the melted regions of all eight were at least 81–241 °C hotter. These bounds apply to the regions that melted, not to the whole specimen, and they assume that no other contaminant lowered the melting point. Other specimens did not melt in 1 h at readings of 1350 and 1400 °C. The crucible, the specimen support, and the viewing geometry changed between runs, so the size of the difference depends on the configuration.

Beyond these rough checks, a check against a thermocouple or a calibrated fixed point is no longer feasible, because the furnace has since been disassembled and its components reused; we therefore report every furnace temperature as pyrometer-indicated, with the uncertainty budget and these bounds.

### Comment R1.3: YSZ grain-growth statistics

> *YSZ Demonstration Needs Quantitative Grain-Growth Analysis. The paper shows that before grain size ${\approx}20$ µm and after grain size ${\approx}90$ µm. This is visually convincing but not statistically rigorous. What would further strengthen these findings are histograms, standard deviation, n-value grain growth fitting (if possible) to address the following missing information: grain size distribution, growth kinetics comparison, and mean ± standard deviation.*

**Response:** We agree that the 20 → 90 µm values were estimates, and we have replaced them with measured statistics. The annealed specimens no longer exist, so we analyzed the two optical micrographs in the laboratory record: the specimen of Fig. 7, annealed for 45 min at a pyrometer-indicated 2500 °C, and a specimen annealed for 24 h at a pyrometer-indicated 2000 °C. In each image we traced the grain boundaries (marker-controlled watershed segmentation; the markers and corrections were entered individually by the AI agent named in the statement on AI use at the end of Sec. IV, and SI Fig. S11 overlays the traced boundaries on the micrographs) and computed the equivalent-circle diameter (ECD) of every grain lying wholly inside the field. After 45 min at 2500 °C, 160 grains have a mean ECD of 52.6 ± 28.5 µm (mean ± standard deviation; 95 % confidence interval of the mean 48.3–57.2 µm; median 45.0 µm). After 24 h at 2000 °C, 36 grains have 21.5 ± 10.1 µm (95 % confidence interval 18.3–24.8 µm; median 22.5 µm). The new SI Fig. S11 shows the traced boundaries and the histograms, and the new SI Sec. SIV.A gives the method, a line-intercept cross-check, and the uncertainty. The laboratory's 20 and 90 µm are closest to intercept lengths along the operator's own few measurement lines (21 and 78 µm); over the whole field, 90 µm is close to 1.56 times the mean lineal intercept (85 µm) and 20 µm to the mean ECD. We use the mean ECD over the whole field throughout. A fit of the grain-growth exponent is not possible, with one micrograph and one time point per temperature, and we say so. The box-furnace comparison is presented as a demonstration of what the higher temperature makes accessible, not as a controlled comparison of growth rates, and its grain sizes are identified as laboratory estimates that were not remeasured (no micrograph of that specimen is archived).

### Comment R1.4: Cost of the build

> *The manuscript repeatedly states "fraction of turnkey cost" but never provides actual numbers. Adding a supplementary table will strengthen this argument.*

**Response:** We agree that an unquantified cost claim is not useful, and we have added the numbers as the reviewer suggests. Table S5 of the supplementary material now gives the bill of materials with the cost of every part. The complete build cost \$37.7k. Of this, \$16.5k is the generator package and \$13.6k the turbopumping station. A laboratory that already owns a compatible generator needs only the retrofit, at \$21.2k.

The new Table S6 compares this total with ten commercial vacuum induction furnaces at three price points. Each entry carries its source and date, and the table lists each system's maximum temperature, vacuum, capacity, and temperature control where the source states them. Vendors rarely publish prices, so the entries use vendor list prices, a marketplace listing, and public contract awards. None of the systems is an exact equivalent of our instrument: all are melting furnaces for charges of tens of grams to hundreds of kilograms.

The comparison shows the following. The least expensive systems cost less than our build or about as much, but as priced they include only rough vacuum pumps and thermocouple or unstated temperature control. Laboratory melting furnaces at the medium price point cost 1.7 to 2.8 times as much. Melting and casting systems bought by US federal laboratories and universities cost 10 to 26 times as much.

Because some commercial systems cost less than our build, we no longer describe commercial furnaces as uniformly expensive. Sec. II now states the comparison in these terms, alongside the capability benchmark (specimen size, temperature range, ramp times, and atmosphere) and the minimum requirements a generator must meet to host the retrofit. The unquantified phrases ("costs far less", "a small fraction of turn-key cost", "relatively low-cost") have been removed.

Prices appear only in the supplementary tables; the main text gives cost ratios, not prices.

### Annotations in the manuscript PDF

Reviewer 1 also annotated the manuscript PDF. We quote each note below, with its location in the submitted manuscript, followed by our response.

#### Annotation A1 (abstract, first sentence)

> *MERIT / POSITIONING: Strong practical motivation. Add a concise benchmark against commercial vacuum induction furnaces, including approximate total retrofit cost, achievable temperature, chamber size, ramp rate, and atmosphere capability.*

**Response:** We added this benchmark. Sec. II now states the system's own specifications: specimen size (up to about 14 mm across in the graphite crucible), pyrometer-indicated temperature range (1400–1500 °C for metals and 2500 °C with the ceramic sample assembly), logged 10–90 % rise times (9–56 min, set by the programmed ramp), and atmosphere (high vacuum or flowing argon). It also summarizes the cost comparison in ratios. SI Table S6 sets the cost and specifications of our build beside ten commercial vacuum induction furnaces (price, maximum temperature, vacuum, capacity, and temperature control). The commercial sources do not give ramp rates. Please see also our response to comment R1.4.

#### Annotation A2 (abstract, "The only requirement")

> *ORIGINALITY: The generator-agnostic interface is an important contribution. Define the minimum electrical/interface requirements and operating limits more explicitly so readers can judge transferability.*

**Response:** We agree. A new paragraph in Sec. II lists five conditions that a generator must meet to host the retrofit: a monotonic analog power setpoint (0–5 V or 4–20 mA on the 6 kW unit); enough RF power for the intended charge (with our 6 kW generator, the two-block tantalum stack reached a pyrometer-indicated 2344 °C at 33 % of full-scale command; SI Fig. S9); a heating head that accepts a liquid-cooled coil sized to the chamber; electrical isolation of the control input; and protection that removes RF power independently of the control software. The paragraph also states what must be re-established when the retrofit is moved to another generator. In addition, the abstract and Sec. I now state that the nickel anneals ran on an earlier 10 kW vacuum-tube generator and that the retrofit was then moved to the 6 kW unit (see "Corrections made by the authors"). This move between generators is an example of the transferability that the reviewer asks about.

#### Annotation A3 (abstract, preparation-free EBSD)

> *MAJOR COMMENT: The preparation-free EBSD result is compelling but currently qualitative. Report indexing rate, pattern/image-quality metrics, confidence or fit metrics, mapped area, and a polished-control comparison.*

**Response:** Please see our response to comment R1.1. Sec. V, SI Sec. SIII.A, and SI Table S2 now give the indexed fraction, the confidence-index statistics, the band fit, and the mapped area of every scan we analyzed, and our response to R1.1 explains why a polished control could not be added.

#### Annotation A4 (abstract, power–temperature calibration)

> *TECHNICAL SOUNDNESS: Control repeatability is not the same as absolute temperature accuracy. Add a temperature uncertainty budget and an independent calibration or fixed-point check.*

**Response:** Please see our response to comment R1.2. We added an uncertainty budget (Sec. IV; SI Sec. SII.A and Table S1).

The run notes also give rough lower bounds: temperature-indicating crayon melted at a reading at least about 90 °C below its rating, and nickel specimens melted in eight logged anneals at readings below the melting point of nickel. Even if carbon from the graphite lowered their melting point, the melted regions of four of them were at least 12–112 °C hotter than the reading (Sec. IV; SI Sec. SII.A and Table S7). Parts of the specimen can therefore be hotter than the reading by more than the budget.

A calibration against a thermocouple or a fixed point could not be made, because the furnace has since been disassembled.

#### Annotation A5 (p. 1, overall recommendation)

> *OVERALL RECOMMENDATION: Minor-to-moderate revision. The open, modular retrofit has strong practical merit and sufficient instrumentation novelty for RSI. The principal revisions are: (1) quantify preparation-free EBSD performance; (2) establish absolute temperature accuracy and uncertainty, especially at 2500 C; (3) add statistical Ni and YSZ grain-size analysis; (4) quantify cost advantage; and (5) expand safety, calibration, gas-purity, and control-interlock details.*

**Response:** We thank the reviewer for this assessment. Items (1), (2), and (4) are addressed in our responses to comments R1.1, R1.2, and R1.4; item (3) in our responses to comment R1.3 and annotation A15; and item (5) in our responses to annotations A6 to A10.

#### Annotation A6 (Sec. II, vacuum system)

> *CLARIFY: State where pressure was measured, gauge type and range, base-pressure conditions, pump-down duration, and whether this range was achieved with the hot graphite assembly installed.*

**Response:** Sec. II now identifies the gauge: a combined Pirani and inverted-magnetron wide-range gauge, rated from 100 to $10^{-9}$ mbar. In the nickel anneals, it sat on the cross above the quartz tube. In the later layout of Fig. 1, it sits below the hot zone, on the pump side of the chamber, [[exact position relative to the bellows and the turbopump inlet]]. In neither position does it read the gas around the specimen. The operating vacuum of $10^{-6}$ to $10^{-8}$ Torr quoted in Sec. II is the pressure this gauge indicates. This range is [[the cold base pressure, or the pressure with the hot graphite assembly installed]], and pump-down takes [[typical pump-down time]].

#### Annotation A7 (Sec. II, gas handling)

> *REPRODUCIBILITY: Report chamber pressure during flow, gas purity, purifier use if any, MFC accuracy, exhaust/pumping configuration, and estimated oxygen/moisture level or detection limit.*

**Response:** Sec. II now gives these details. In the logged anneals at the 20 SCCM setting, the recorded flow stayed within 0.12 SCCM of 20 SCCM over the soaks. The mass flow controller has a 0 to 20 SCCM range and a rated accuracy of 1 % of full scale. The flow values are as the controller indicated: its label gives a factory calibration for air, and the gas selected on the controller was not recorded, so if it was left on air, the true argon flow was 1.4 times the indicated value (manufacturer's argon K-factor 1.398). The argon was high purity (about 99.99 %). During the nickel anneals under flow, both pumps were switched off and the argon left through them to the room's exhaust canopy, so the chamber sat near atmospheric pressure; that pressure was not logged. Oxygen and moisture levels in the chamber were not measured.

#### Annotation A8 (Sec. II, "dual-wavelength ratio pyrometer")

> *MEASUREMENT METHOD: Provide pyrometer model, wavelengths or spectral bands, spot size at the specimen, response time, optical transmission assumptions, alignment procedure, and calibration traceability.*

**Response:** Sec. II and SI Sec. SII.A now give these details. The pyrometer is a LumaSense IMPAC ISR 6 Advanced (800–2500 °C) with channels at 0.9 and 1.05 µm. Its distance ratio of about 350:1 gives a focused spot of 0.9, 1.5, and 2.3 mm at working distances of 300, 500, and 800 mm, smaller than the 3.5 mm sighting bore of the crucible lid at any working distance below about 1.2 m. Its response time is adjustable from below 2 ms to 10 s. It is aimed through its through-the-lens viewfinder. For the nickel anneals, photographs of the setup put the lens 0.30–0.39 m above the viewed surface (central estimate 0.33 m), where the focused spot is 0.9–1.2 mm across. The run notes record two focus trials, at minimum and then maximum focus, and describe the pyrometer as out of focus in only two 20 h anneals; by the manufacturer's formula for non-focused distances, the measured area in those two was 8–16 mm across, wider than the 3.5 mm lid bore. The notes of the other long anneals do not mention focus, and the text says so. The emissivity slope K and the response time are set only through the instrument's software interface, and their values were not recorded (factory settings: K = 1 and the shortest response time); a known K other than 1 could be corrected afterward from the logged temperatures, and the response time only smooths the reading. The pyrometer carries its factory graybody calibration; it was bought used, and the calibration has not been re-verified. The transmission ratio of the windows is quantified in SI Sec. SII.A and Table S1. Please see also our response to Reviewer 2, comment R2.1.

#### Annotation A9 (Sec. II, control)

> *CONTROL SAFETY: Describe the open-loop to closed-loop transition logic, valid-signal criteria, overshoot prevention, interlocks, and failure response for loss of pyrometer signal or cooling flow.*

**Response:** Sec. II now describes the control sequence and the protections. Below the pyrometer's 800 °C detection floor, the VI ramps open-loop; once the pyrometer returns a valid reading, it switches to closed-loop PID control. In every logged nickel anneal (30 runs), the handover came at the first reading of 850 °C or above (850.0–857.1 °C), 50 °C above the floor. The programmed ramp and the PID gains limit overshoot; in the later logged nickel anneals, the peak exceeded the soak setpoint by 7 to 27 °C. Interlocks end a run and remove the power command when the indicated temperature rises or drops faster than a set rate, which also catches a lost or blocked pyrometer signal, and when the chamber pressure exceeds a set limit, as happens when the quartz tube is breached (SI Fig. S9). The text states that these two interlocks come from the later ceramic work. During the nickel anneals, the run notes record automatic shut-offs by the earlier generator's own protection, one of them traced to its cooling-water flow. The VI also limits the PID output, which caps the command but does not end a run; on the front panel saved on 18 February 2020 the limit was 0.1 to 2.5 mA, and the value used in each run was not logged. For the 6 kW generator, [[which interlocks are in the VI and which in the generator controller, their thresholds, and how a coolant fault removes RF power]].

#### Annotation A10 (Sec. III, "3D-printed part")

> *SAFETY / DESIGN: Identify the printed material, temperature rating, distance from the hot zone, outgassing considerations, and confirmation that the printed component is not part of the vacuum seal.*

**Response:** Sec. III now states that, at this joint, the chamber is sealed not by the printed part but by a quartz optical disc pressed against an O-ring. The printed housing therefore sits outside the vacuum envelope: it carries no vacuum load, cannot outgas into the chamber, and sits at the top end of the quartz tube, away from the hot zone. It is printed from [[housing material and temperature rating]] and sits [[distance from the top of the coil to the housing]] above the top of the coil.

#### Annotation A11 (Sec. IV, power–temperature calibration)

> *STATISTICS: Four calibration points and R-squared alone are insufficient to establish predictive accuracy. Show residuals, confidence intervals, replicate uncertainty, and the valid calibration domain.*

**Response:** We agree. The relation is now called an operating curve, because it is not a temperature calibration. Sec. IV and the caption of SI Fig. S4 now give the coefficient standard errors (931 ± 24 °C and 632 ± 42 °C/mA), the residuals ($-9.2$, $+9.5$, $+2.2$, and $-2.6$ °C), the residual standard deviation (9.7 °C), the 95 % prediction interval (±46 to ±57 °C), and the valid domain (0.44–0.74 mA, in that configuration only), and they note that two of the points come from short soaks, of about 7 min at 1300 °C and 10 min at 1400 °C. The 1300 °C soak, previously given as 1 h, has been corrected from the raw log (see "Corrections made by the authors"), and its specimen melted; without that point, the fit is $T = 931 + 631\,I_\mathrm{P}$ (n = 3). The closed-loop control does not depend on the operating curve.

#### Annotation A12 (Sec. IV, run-to-run repeatability)

> *CLARIFY STATISTIC: Specify whether ±1.3 C is run-to-run standard deviation of soak means, pooled within-run variation, or another statistic. Report the number of runs directly in the figure caption.*

**Response:** The ±1.3 °C is the sample standard deviation of the eight per-run soak means (n = 8; range 1199.8–1204.2 °C; standard error of the mean 0.5 °C). The pooled within-run standard deviation is 3.1 °C. Sec. IV and the caption of SI Fig. S6 now state this, and the caption gives the number of runs.

#### Annotation A13 (Sec. IV, "absolute specimen temperature still depends")

> *MAJOR COMMENT: Quantify this limitation. A sensitivity analysis or independent temperature reference is needed because the scientific conclusions depend on specimen temperature, not only controller stability.*

**Response:** Please see our response to comment R1.2. Sec. IV now quantifies this limitation, and SI Table S1 gives the sensitivity of the reading to the emissivity ratio.

#### Annotation A14 (Sec. V, "We surmise that")

> *INTERPRETATION: Clearly label the proposed mechanisms as hypotheses unless supported by surface analysis. Consider XPS/AES, oxygen analysis, or a controlled comparison with vacuum-only and argon-flow conditions.*

**Response:** We agree. In Sec. V, "We surmise" now reads "We hypothesize", and "would" replaces "plausibly keeps". A new sentence states that these mechanisms remain hypotheses and that confirming them would require surface analysis, for example by X-ray photoelectron or Auger electron spectroscopy, or a controlled comparison of anneals under vacuum alone and under argon flow.

#### Annotation A15 (Sec. V, grain-size statistics)

> *MICROSTRUCTURE: Provide grain-size distributions, measurement method, number of grains, mean/median, spread, and representative pre-anneal data. Avoid relying only on approximate values from selected micrographs.*

**Response:** For YSZ, please see our response to comment R1.3: SI Sec. SIV.A and Fig. S11 now give the measurement method, the number of grains, the mean and median, the spread, and the size distributions for both micrographs in the laboratory record. The record contains no micrograph of an unannealed specimen, so the pre-anneal size remains the laboratory's estimate. For nickel, the new SI Sec. SX, Table S8, and Fig. S13 give grain-size statistics computed from the raw EBSD files of the two maps in Fig. 4 and of two further maps: the method (5° misorientation threshold, confidence index of at least 0.1, grains cut by the map edge excluded, equivalent-circle diameter), the number of whole grains (283 in Fig. 4(a), 1275 in Fig. 4(b)), the mean, median, and spread (Fig. 4(a): 21.9 ± 16.5 µm, median 16.4 µm; Fig. 4(b): 43.3 ± 27.3 µm, median 35.7 µm, or 85.4 ± 47.6 µm with Σ3 twins merged), the distributions, and how the values change with the misorientation threshold, the confidence-index filter, and the minimum grain size. The SI also states the limits: one map per specimen, the bias against grains that the map edge cuts, and grains wider than the sheet thickness. The maps of the Fig. 6 specimen are too small to contain a whole grain, and the record holds no usable map of unannealed foil, so no pre-anneal nickel statistics are given. As Sec. IV now states, an AI agent carried out this analysis.

#### Annotation A16 (Sec. V A, the 2500 °C anneal)

> *EXTREME-TEMPERATURE VALIDATION: This value is central to the YSZ claim. Add calibration/uncertainty evidence at 2500 C and discuss possible optical, geometry, emissivity, and window-transmission errors.*

**Response:** Sec. V A now states that the 2500 °C value is the pyrometer reading of the top face of the upper tantalum block and that it carries the emissivity-ratio uncertainty discussed in Sec. IV, which is largest at this temperature: ±38 °C for a ±1 % emissivity-ratio uncertainty (SI Table S1). As Sec. IV notes, the emissivity ratio of bare metals such as tantalum is normally slightly above unity, which makes the reading high. Please see also our response to comment R1.2 for the window-transmission and other terms. A fixed-point check at this temperature is not feasible, because the furnace has since been disassembled. The pyrometer's measuring range ends at 2500 °C, and during this anneal the reading [[did not sit at this upper limit — confirm]].

#### Annotation A17 (Sec. V A, comparison with the box furnace)

> *COMPARISON: The box-furnace and induction-furnace conditions differ in both temperature and starting grain size. Frame this as a demonstration rather than a controlled rate comparison, or add normalized kinetic analysis.*

**Response:** We agree. The comparison is now framed as a demonstration of what the higher temperature makes accessible, not as a controlled comparison of growth rates (Sec. V A and Conclusions), and it has been removed from the abstract. The box-furnace grain sizes are now identified as laboratory estimates that were not remeasured.

#### Annotation A18 (Conclusions, "at a small fraction of turn-key cost")

> *SUPPORT CLAIM: Include the actual bill-of-materials total and a transparent commercial comparison basis. If commercial pricing is unavailable, qualify the statement and report only the documented retrofit cost.*

**Response:** Please see our response to comment R1.4. SI Table S5 gives the bill-of-materials total and the retrofit-only total, and SI Table S6 gives the commercial comparison and its basis, with a list of sources. The "small fraction of turn-key cost" claim has been removed, because the least expensive commercial systems cost less than our build.

#### Annotation A19 (Conclusions, "Every failure mode was a contact reaction")

> *WORDING / EVIDENCE: This is overly absolute unless all failure modes were systematically classified. Revise to "Observed failures in the tested configurations were associated with contact reactions" and provide supporting evidence.*

**Response:** We agree. The Conclusions now read: "The failures observed in the tested configurations were associated with contact reactions among the charge, the susceptor, and the support materials, as summarized in the supplementary material." The run record behind this statement is the new SI Table S3. [[confirm that SI Table S3 stays in the SI; R2.2 also relies on it]]

#### Annotation A20 (Conclusions, long soaks)

> *VALIDATION: Strong engineering result. Add controller output/power drift and pressure/gas stability alongside temperature to demonstrate whole-system stability during long soaks.*

**Response:** We thank the reviewer. Sec. IV and the caption of SI Fig. S7 now report the power command over the two long soaks: 1.054 ± 0.019 mA over the 20 h soak and 1.107 ± 0.049 mA over the 40 h soak, with linear drifts of $+0.17$ and $-0.07$ % per hour, computed over every logged reading of each soak. The logged argon flow stayed between 20.00 and 20.10 SCCM. Chamber pressure was not logged during these anneals, and the text says so. The Conclusions now mention that the command drifted by less than 0.2 % per hour.

#### Annotation A21 (Data Availability)

> *REPRODUCIBILITY: Excellent inclusion of repository and archive. Ensure the archived release contains a tagged software version, wiring diagrams, safety interlocks, calibration data, raw EBSD files, licenses, and a reproducible build/run guide.*

**Response:** We thank the reviewer. The raw data, including the raw EBSD files, are now deposited at Zenodo (https://doi.org/10.5281/zenodo.25837268) together with the nickel run logs and run notes, the saved Kikuchi patterns, the two YSZ micrographs, and the tantalum heat curves. This record is separate from the archival snapshot of the repository (https://doi.org/10.5281/zenodo.20878017), and the Data Availability statement now names both and says what each holds. The raw-data record is released under a CC BY 4.0 license. [[confirm that the raw-data record has been published; its DOI resolves only after publication]] The repository now states its licenses: the code is under the MIT license, the design files made by the laboratory are under CC BY 4.0 (listed in a new LICENSE-DESIGN.md file), and third-party files kept for reference, such as vendor manuals and a supplier's CAD model, are covered by neither; SI Sec. SVII says the same. [[new tagged release of the repository: DOI, and which of the other requested items it contains (tagged software version, wiring diagrams, safety interlocks, calibration data, build/run guide)]]

## Reviewer 2

### Comment R2.1: Temperature validation

> *The reported stability and run-to-run repeatability are based on the same dual-wavelength pyrometer used as the feedback sensor. These results demonstrate stability of the pyrometer-based control loop, but do not independently establish the absolute specimen temperature.*
>
> *Please clarify the pyrometer wavelengths, spot size, alignment, and the exact surface observed in both the Ni/graphite and YSZ/tantalum configurations. A cross-sectional schematic of the optical path would be helpful. The authors should also state whether the wavelength-dependent transmission of the quartz and sapphire windows, possible window contamination, and the spectral-emissivity ratio of the observed surface were considered.*
>
> *An independent temperature validation should be provided where feasible, for example by comparison with a thermocouple over an accessible range or an appropriate fixed-point reference. Otherwise, the manuscript should consistently use "pyrometer-indicated temperature" and discuss the associated uncertainty.*

**Response:** We thank the reviewer. The pyrometer is a LumaSense IMPAC ISR 6 Advanced (800–2500 °C) with channels at 0.9 and 1.05 µm and a distance ratio of about 350:1 (spot 0.9–2.3 mm at 300–800 mm working distance, smaller than the 3.5 mm sighting bore below about 1.2 m when focused). It is aimed through its through-the-lens viewfinder and sights down the chamber axis through the quartz disc that seals the chamber. For the nickel anneals, photographs of the setup put the lens 0.30–0.39 m above the viewed surface, where the focused spot is 0.9–1.2 mm across. The run notes describe the pyrometer as out of focus in two of the 20 h anneals, at 1325 and 1300 °C. For those two, the manufacturer's formula for non-focused distances gives a measured area of 8 to 16 mm, wider than the lid bore, so their readings averaged over the top of the crucible around the bore. The notes do not record the focus for the other long anneals. We state this in Sec. II and SI Sec. SII.A. The emissivity slope and response time are stored in the instrument, and their values during the nickel anneals were not recorded; we say so. In the Ni/graphite configuration it looks through the 0.5 mm sapphire lid window and down the 3.5 mm lid bore onto the alumina disc that covers the specimen. In the YSZ/tantalum configuration it views the top face of the upper tantalum block. In neither case does it view the specimen itself; we now say so in Sec. II. Sec. IV and the SI also note the one lidless early run in which the specimen lay uncovered and the run notes say the pyrometer was focused mostly on it. We evaluated the window transmission ratio: for the clean quartz disc and sapphire window of the Ni/graphite path, the Fresnel reflection losses differ between the two channels by 0.13 %, which lowers the reading by 1.3 °C at 1200 °C; the YSZ/tantalum path has only the quartz disc, whose losses differ by 0.05 %, or 1.6 °C at 2500 °C. Gray contamination cancels in ratio mode, but a nongray deposit such as sublimed graphite would not, and we state this as an unquantified term. The spectral-emissivity ratio is the dominant term, and the new uncertainty budget (SI Table S1) gives its effect.

The run notes provide rough checks: a temperature-indicating crayon melted at a reading at least about 90 °C below its rating, and nickel specimens melted in eight logged anneals at readings below the melting point of nickel. Even if carbon from the graphite lowered their melting point, the melted regions of four of them were at least 12–112 °C hotter than the reading (SI Table S7). Parts of the specimen can therefore be hotter than the reading by more than the budget's ±16 °C, and Sec. IV and SI Sec. SII.A now say so and give the bounds.

A validation against a thermocouple or a calibrated fixed point is no longer feasible: the furnace has since been disassembled and its components reused. Following the reviewer's alternative, the manuscript and the supplementary material now label every temperature measured in the furnace as pyrometer-indicated and discuss the associated uncertainty (Sec. IV; SI Sec. SII.A and Table S1).

As the reviewer suggests, we have added an optical-path schematic: the new SI Fig. S12 (Sec. SIX) draws the path for both sample assemblies, from the pyrometer down through the quartz disc to the viewed surface, with the dimensions given in SI Sec. SII.A and Fig. S1.

### Comment R2.2: YSZ high-temperature experiment and grain-growth analysis

> *The main text reports a YSZ anneal at 2500 degrees C for 45 min, whereas Fig. S9 documents operation up to 2344 degrees C and a separate hold near 2000 degrees C. Please provide the temperature-time trace, run identifier, atmosphere/pressure conditions, and specimen linkage corresponding to the reported 2500 degrees C experiment.*
>
> *The current YSZ images also do not provide a clear quantitative before/after comparison. Please provide comparable pre- and post-anneal micrographs, describe the grain-size measurement method, and report the number of grains analyzed, grain-size distribution, and uncertainty. The comparison with 228 h at 1600 degrees C should be presented cautiously because the large temperature difference itself strongly accelerates grain growth. A phase check by XRD or Raman would strengthen the YSZ demonstration.*

**Response:** The reviewer is right that Fig. S9 does not document the 2500 °C anneal. Fig. S9 shows separate heat-curve tests of the tantalum susceptor stack (a two-block ramp to 2344 °C and a timed hold near 2000 °C); we now say so in its caption. The 45 min anneal at a pyrometer-indicated 2500 °C was run on 11 March 2024 with the sample assembly Ta / YSZ / Ta / boron nitride stub / alumina tube / Teflon tube. All YSZ specimens were 8 mol% substrates from a single supplier (MTI Corporation). This specimen came from [[the 31 January 2024 run (2000 °C, 24 h; its record gives 20 µm, the recorded starting size of this run) or an unannealed substrate]]. The anneal ended when the softened quartz tube sagged onto the tantalum and was punctured; the chamber-pressure interlock then shut off the furnace, so the specimen cooled quickly. This run predates systematic retention of temperature traces in the ceramic work, so no time–temperature trace exists for it; we state this explicitly. The heating ramp rate to 2500 °C was [[ramp rate, if it can be reconstructed]]. We have added the laboratory record of all extreme-temperature YSZ runs as SI Table S3, which links each run (identified by date) to its sample assembly, duration, grain growth, outcome, and retained trace files, including an 8 h run at a pyrometer-indicated 2475 °C with retained traces. The anneal ran under [[atmosphere and pressure of this run; Sec. II gives argon flow with the turbopump running for the ceramic work, so confirm and give the pressure]]. We have measured the grain size on the two micrographs in the laboratory record (see our reply to Reviewer 1, R1.3): 160 grains after the 2500 °C anneal have a mean equivalent-circle diameter of 52.6 ± 28.5 µm (median 45.0 µm), and 36 grains after 24 h at 2000 °C have 21.5 ± 10.1 µm. The new SI Sec. SIV.A and Fig. S11 give the method, the distributions, and the uncertainty. The record contains no micrograph of an unannealed specimen, so the pre-anneal size remains the laboratory's estimate. The annealed specimens no longer exist, so we cannot add further fields of view or the XRD or Raman phase check that the reviewer suggests; Sec. V A states this. The comparison with 228 h at 1600 °C is presented as a demonstration, not a rate comparison, and its grain sizes are identified as laboratory estimates that were not remeasured (no micrograph of that specimen is archived).

### Comment R2.3: Interpretation of thermal-performance data

> *Figure S4 indicates approximately 0.45-0.75 V over 1200-1400 degrees C, whereas Fig. S5 reports approximately 1.6 V at 1300 degrees C. Please explain this difference and identify the relevant changes in gas flow, sample loading, controller configuration, or optical alignment.*

**Response:** We thank the reviewer for catching this. We must first correct the unit. The submitted Figs. S4 and S5 labeled the power command in volts by mistake; for the nickel anneals it was a current, in milliamperes, sent to the remote power-control input of the earlier vacuum-tube generator that ran them (see "Corrections made by the authors" at the start of this letter). The values are unchanged. Our records disagree on the full scale of that input, so the percentages of full scale given in the submitted Sec. IV and Fig. S5 caption are removed. Fig. S4 spans 0.44–0.74 mA over 1200–1400 °C, and the representative run of Fig. S5 held 1300 °C at 1.61 ± 0.05 mA. The difference itself is real. The four points in Fig. S4 come from early anneals (logs IFrun032, IFrun038–IFrun040) that carry no gas-flow record. The representative run of Fig. S5 (IFrun079), the repeatability cohort, and the long soaks belong to the later campaign, which ran under a logged constant 20 SCCM argon flow at near atmospheric pressure. The later anneals need much larger commands: 1.55–1.71 mA to hold 1200 °C in the eight repeatability runs (vs. 0.44 mA in the early configuration) and 1.0–1.6 mA at 1300 °C. The operator's run notes record the other changes. The 1300 °C point of the operating curve (IFrun038) was run under vacuum, at about $6 \times 10^{-5}$ Torr, in a crucible without a lid. The notes do not record the atmosphere of the other three early anneals or whether their crucible had its lid. The later anneals used the lidded crucible with its sapphire window, and seven of the eight 1200 °C repeatability runs held two specimens. During the second of those runs (IFrun054), the crucible was lowered relative to the coil, which alone raised the command needed to hold temperature by about a third. The notes describe the pyrometer as out of focus in two later 20 h anneals, but they do not record its focus in the other later anneals, including those that set the 1200 and 1300 °C commands, so defocus is not a known cause of the larger commands. The generator's own settings were not changed between the campaigns. The flow itself carries away little heat at 20 SCCM, so the shift most likely reflects the change from an evacuated to an argon-filled chamber, which adds gas conduction and convection to the quartz wall, together with these crucible, loading, and position changes. The PID gains were changed during IFrun054, but they do not set the steady-state command. We now describe Fig. S4 as an operating curve valid only for that configuration, explain the difference in Sec. IV and in the Fig. S5 caption, and state that the curve must be re-established after any change. The closed-loop control does not depend on it.

We thank the editor and the reviewers again and hope that the revised manuscript is now suitable for publication in Review of Scientific Instruments.

Sincerely,

[corresponding author]
