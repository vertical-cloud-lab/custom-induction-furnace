Question: Context. We built an induction-heated annealing furnace (manuscript under
revision at Review of Scientific Instruments) and annealed nickel foils in it
in 2019-2020. Reviewers asked how far the true specimen temperature can differ
from the pyrometer reading. Several specimens melted, wholly or at corners and
edges, at pyrometer readings well below the melting point of pure nickel. We
need to know which melting point each observation bounds.

Setup (nickel runs only):
- Specimens: 4N5 (99.995 %) nickel foil and Ni200 (commercially pure, >=99.0 %
  Ni) foil, about 50-100 um thick (one is recorded as 53 um), a few mm to about
  1 cm across.
- Container: a machined graphite crucible, heated by induction as a
  susceptor, usually closed with a graphite lid, inside a fused-quartz tube.
  In the earliest runs the foil sat directly on the graphite. From a later run
  on, the foil was usually held between alumina (Al2O3) plates or discs, or
  embedded in alumina powder, inside the graphite crucible; the stack was not
  recorded for every run, and in one run a foil was noted to have touched the
  graphite directly.
- Atmosphere: either high vacuum (about 1e-5 to 1e-3 Torr during heating,
  turbopumped) or argon (about 99.99 %) near atmospheric pressure, flowing at
  about 20 sccm with the pumps off.
- Temperature: a two-colour (ratio) pyrometer viewing the outside of the
  crucible lid, or through a sapphire window in the lid. The reading is
  therefore a lid temperature, not the specimen temperature.
- Soaks: from minutes to 40 h at readings of 1200-1400 C.

Observations (highest logged reading; operator's notes):
- 1214 C: foil "melted inside the graphite crucible"; no alumina recorded.
- 1311 C: two corners melted; no alumina recorded.
- 1363 C: possible melting or sagging over about 5 % of the area; alumina present.
- 1361 C: a corner melted; foil in alumina powder.
- 1369 C: between two alumina plates with some powder near the edges, the foil
  "melted, forming two small pellets in between the alumina plates";
  "evaporated carbon" was seen on the crucible-facing sides of the plates.
- 1373 C: melted; stack not recorded.
- 1311 C: no lid, foil on an alumina plate; melted within minutes; found pushed
  to the edge of the crucible interior, so it may have touched the wall.
- 1350 C (Ni200, 40 h): some surface and edge melting; stack not recorded.
- 1313 C: melted; stack not recorded.
- A separate check: temperature-indicating crayon marks rated 1204 C, placed
  inside the crucible, melted at a lid reading of about 1115 C.

Questions:
1. Direct contact with graphite. (a) What is the stable Ni-C (nickel-graphite)
   eutectic temperature and composition, from authoritative sources such as the
   metal-carbon eutectic fixed-point literature in thermometry and assessed
   phase diagrams? Is there any metastable Ni-C eutectic at a lower
   temperature? (b) What is the solubility of carbon in solid nickel at
   1200-1400 C? (c) How fast does carbon from graphite in contact dissolve and
   diffuse into a 50-100 um nickel foil (diffusion coefficient of carbon in
   nickel with Arrhenius parameters; time to saturate the foil), and how
   quickly does liquid form at contact points once the eutectic temperature is
   exceeded? (d) Can contact with graphite cause melting below the eutectic
   temperature by any mechanism?
2. Without direct contact. Can carbon reach the nickel through or around
   alumina plates or powder by (a) graphite dust or particles, (b) carbon vapour
   from sublimation of graphite (vapour pressure at 1300-1400 C), (c) gas-phase
   transport by CO or CO2 (CO formed from residual oxygen, water or oxides
   reacting with the graphite; carburization of nickel by CO; Boudouard
   equilibrium at these temperatures), or (d) any other route? In high vacuum
   versus flowing argon near 1 atm, is the carbon flux enough to bring a
   50-100 um foil, or its edges, to the eutectic composition within minutes to
   tens of hours? Are there experimental reports of nickel carburized by CO, or
   by graphite across a ceramic spacer? What could the "evaporated carbon"
   deposit on the alumina plates be?
3. Alumina. Does Al2O3 in contact with nickel lower nickel's melting point
   under these conditions? Is there any Ni-Al2O3 eutectic or reaction below
   1455 C? Could carbothermal reduction of alumina by the graphite crucible in
   vacuum at 1300-1400 C supply enough aluminium to the nickel to matter, and
   how far would dissolved aluminium lower the solidus?
4. Briefly: are there other plausible melting-point depressants in this setup,
   for example silicon delivered as SiO vapour from the fused-quartz tube
   reacting with carbon, or the impurities in Ni200 (its solidus)?
5. Synthesis. For each observation above, which melting point (pure Ni, Ni200
   solidus, Ni-C eutectic, or another) most plausibly applies, and what minimum
   true specimen temperature does it imply? Be explicit about what each
   observation does and does not bound, and about the uncertainty in the
   reference temperatures.

Please give specific numerical values with their sources and DOIs, and say
where sources disagree.


# Interpreting melting in the nickel-foil runs

**The graphite crucible changes the reference temperature.** For nickel that has access to graphite-derived carbon, the relevant first-liquid temperature is approximately **1326–1329 °C**, not the approximately **1455 °C** melting point of pure nickel. Alumina plates reduce direct contact but do not, by themselves, establish a carbon-free specimen. Conversely, a report of sagging is not proof that liquid formed. All temperature bounds below refer to the *local region that actually melted*, not necessarily the entire foil; the two-colour pyrometer measured the lid. (greenidge2021carbontransformationsin pages 2-3, tucker2018integratedselfvalidatingthermocouples pages 1-2, monceau2009ptmodifiednialuminides pages 3-4)

## 1. Direct graphite contact: equilibrium and kinetics

**Eutectic and composition.** PTB describes the Ni–C melting fixed point as **1329 °C**, as does an NPL fixed-point study (DOIs **10.3176/eng.2007.4.05** and **10.1088/1361-6501/aad8a8**). PTB’s *plotted* phase diagram labels the horizontal at **1328 °C**; Greenidge *et al.* give **1326 °C** and a liquid eutectic composition of **Ni₉₂C₈ in atomic percent**, equivalent to approximately **1.75 wt% C** (DOI **10.1016/j.carbon.2021.08.037**). These are differing literature values for essentially the same graphite-bearing invariant, not evidence for a second, lower melting reaction. A prudent reference interval for these runs is **about 1326–1329 °C**, rather than an exact, universally agreed 1329.0 °C. PTB explicitly explains that adding more graphite does not lower the eutectic further. (greenidge2021carbontransformationsin pages 2-3, tucker2018integratedselfvalidatingthermocouples pages 1-2, edler2007precisetemperaturemeasurement pages 4-8, edler2007precisetemperaturemeasurement media c76d7642)

The eutectic **liquid composition is not the composition required throughout a foil before its first droplet forms**. Greenidge *et al.* put the maximum carbon content of the coexisting *solid nickel* at approximately **2 at% C**, or **0.41 wt% C**. At a contact exceeding the eutectic temperature, incoming carbon and nickel can form a small amount of liquid while the remaining foil is solid; further carbon supply and redistribution govern how much of it ultimately becomes liquid. Equilibrium Ni₃C is not needed. Sputtered metastable Ni₃C has been observed to decompose to Ni and carbon already at approximately **300 °C**; I found no substantiated *lower-temperature metastable Ni–C melting invariant* applicable to these long, hot anneals (Bayer *et al.*, DOI **10.1021/acs.jpcc.6b01555**). (greenidge2021carbontransformationsin pages 2-3, edler2007precisetemperaturemeasurement pages 4-8)

**Solid solubility is source-dependent.** Baraton *et al.* quote a Lander-derived relation as `ln S = 2.480 − 4880/T`, with **S described as wt% C** and **T in kelvin** (DOI **10.1088/0957-4484/22/8/085601**; original Lander, Kern and Beach, DOI **10.1063/1.1702064**). Taken *literally*, it predicts approximately **0.43, 0.54 and 0.65 wt%** at **1200, 1300 and 1400 °C**, respectively. This should **not** be presented as a validated 1400 °C *solid*-Ni value: graphite-equilibrated solid Ni ceases to be the stable single phase above the eutectic, and the formula’s extrapolation at the eutectic is about **0.57 wt%**, versus Greenidge’s approximately **0.41 wt%**. Moreover, Baraton’s printed concentration-conversion formula has the *opposite exponent sign*, despite its stated solubility falling on cooling. Rutkov and Gall give approximately **2 at% at 1365 K**—**1092 °C, not 1365 °C**—which also disagrees with a literal extrapolation of the quoted wt% relation. Thus the reliable conclusion for **1200 °C to the eutectic** is solubility of order **a few tenths of a wt%**, with the approximately **0.41 wt%** phase-diagram endpoint; there is no graphite-equilibrated solid-only solubility at **1400 °C**. (greenidge2021carbontransformationsin pages 2-3, rutkov2011equilibriumnucleationgrowth pages 13-16, baraton2011synthesisoffewlayered pages 4-6, baraton2011synthesisoffewlayered pages 1-4)

**Diffusion is fast across foil thickness, but is not itself a measured melting time.** Rutkov and Gall quote bulk-C-in-Ni parameters **D₀ ≈ 0.1 cm² s⁻¹** and **Q ≈ 1.5 eV per atom ≈ 145 kJ mol⁻¹**, giving, by extrapolation, **D ≈ 0.8–3.2 × 10⁻¹⁰ m² s⁻¹** over **1200–1400 °C** (DOI **10.5772/14999**). A separate graphite-growth study uses **6.9 × 10⁻¹⁰ m² s⁻¹ at 1300 °C** (DOI **10.1038/s41565-022-01230-0**); these estimates differ by a factor of a few, not orders of magnitude. Using `L²/D`, a **50–100 µm** thickness corresponds to roughly **seconds to a few minutes**, depending on boundary conditions and which D is used. Experimentally, carbon passed through **40–80 µm** nickel foils pressed against graphite in high vacuum at only **900 °C**, producing graphite on the far side in approximately **182–736 s** (DOI **10.26577/phst-2018-2-156**). Surface reaction, oxide removal, contact area and heat supply can lengthen the onset and growth of *visible* liquid; no cited experiment establishes a universal number of seconds to the first Ni–C droplet at a graphite contact. (rutkov2011equilibriumnucleationgrowth pages 13-16, zhang2022continuousepitaxyof pages 4-5, beall2018grapheneproducedby pages 1-3)

**Graphite alone cannot produce equilibrium Ni–C liquid below the stable eutectic.** A lower apparent onset requires another chemical constituent or liquid-forming reaction, a temperature-measurement discrepancy, or evidence misclassified as melting. Supercooling pertains to *freezing a pre-existing liquid*, not to equilibrium melting on heating below the eutectic. (edler2007precisetemperaturemeasurement pages 4-8)

## 2. Carbon with alumina between foil and crucible

A dense, intact alumina plate blocks *solid-state transfer straight through the plate*, but an assembly with open edges, powder or gaps need not block **particles** or **gases** from going *around* it. Hot graphite can shed crystalline fragments: particles should not automatically be interpreted as equilibrium carbon vapour (Abrahamson, DOI **10.1016/0008-6223(74)90019-0**). The reported plate-face deposit therefore establishes that material reached or formed on those surfaces, **not** that enough elemental carbon crossed to the nickel, nor even that the deposit was carbon without Raman spectroscopy or compositional analysis. (abrahamson1974graphitesublimationtemperatures pages 4-6, monceau2009ptmodifiednialuminides pages 3-4)

**Direct graphite sublimation is a weak candidate compared with dust or reactive gas.** A carbon-vapour review reports only **2.4 × 10⁻⁴ Torr at 2400 K** (DOI **10.2172/991028**). Extrapolating that datum with an *assumed*, constant approximately **700 kJ mol⁻¹** sublimation enthalpy gives an order-of-magnitude estimate near **10⁻¹²–10⁻¹¹ Torr at 1300–1400 °C**; it is **not a measured pressure in this temperature range**. Carbon vapour comprises several Cₙ species, so the estimate has substantial uncertainty. For perspective, a one-sided **1 cm² × 50–100 µm** Ni foil has mass about **45–89 mg** and needs approximately **0.18–0.37 mg C** to reach **0.41 wt%** uniformly; elemental-carbon equilibrium vapour is not a convincing means of supplying that amount during these runs, especially behind plates or in flowing argon. First liquid at one speck requires much less carbon. (greenidge2021carbontransformationsin pages 2-3, krakowski2010surveyofthe pages 53-58, krakowski2010surveyofthe pages 58-62)

**CO is a real, but conditional, route.** Oxygen, water, oxide or CO₂ reacting with graphite can generate CO; carbon transfer at nickel depends on local CO and CO₂ partial pressures and surface kinetics. For `2CO ⇌ C(graphite) + CO₂`, carbon activity scales with **pCO²/pCO₂** at a specified temperature and pressure convention. At **1300–1400 °C**, one must not assume that CO spontaneously deposits large quantities of graphite merely because the lower-temperature Boudouard reaction does: CO₂ can instead gasify graphite, and the gas composition, temperature gradients and residence time matter. Pure Ni exposed experimentally to **68% CO–31% H₂–1% H₂O at 680 °C** developed graphite clusters and filaments (Zhang *et al.*, DOI **10.1002/maco.200503876**); this demonstrates possibility, **not** the carbon flux in your dilute, uncharacterized furnace gas. Carbon contamination of alumina in graphite tooling has independently been attributed to CO transport and deposition in open pores; nickel-alloy assemblies with alumina insulating powder also carburized in graphite tooling (Monceau *et al.*, DOI **10.1016/j.surfcoat.2009.09.054**). Neither experiment establishes that an intact alumina-encapsulated *pure nickel* foil carburizes within minutes in your specific furnace. (小柏悠太郎Unknownyearcarboncontaminationand pages 43-50, 小柏悠太郎Unknownyearcarboncontaminationand pages 50-58, monceau2009ptmodifiednialuminides pages 3-4, rostrupnielsen1972equilibriaofdecomposition pages 2-3, zhang2005alloyingwithcopper pages 2-5)

In **turbopumped vacuum**, gas is continuously removed, but the gauge’s **10⁻⁵–10⁻³ Torr total pressure does not specify the CO partial pressure within a nearly closed, hot crucible**. In **~1-atm flowing Ar at 20 sccm**, convection dilutes products outside the crucible, whereas the lid and plate gaps can retain gas locally. Either condition admits particulate contact or some CO transport; **neither establishes enough carbon to saturate the entire foil**. A long soak and exposed edges favor local uptake. Conversely, an intact, clean, closely fitting ceramic enclosure in well-characterized, carbon-poor gas would make substantial carburization less credible. The missing quantities are *local* gas composition, gap geometry, outgassing and post-run foil chemistry; nominal vacuum versus argon cannot supply a defensible numerical uptake rate. (小柏悠太郎Unknownyearcarboncontaminationand pages 43-50, monceau2009ptmodifiednialuminides pages 3-4, zhang2005alloyingwithcopper pages 2-5)

The phrase **“evaporated carbon” should remain an operator description**, not an identified mechanism. Plausible alternatives include graphite dust, a carbonaceous residue transported by CO and deposited where temperature and gas composition permit, or other condensed material. Raman mapping of both plate faces, SEM/EDS, and carbon analysis of the foil and plate-edge powder would discriminate these possibilities. (abrahamson1974graphitesublimationtemperatures pages 4-6, 小柏悠太郎Unknownyearcarboncontaminationand pages 43-50, 小柏悠太郎Unknownyearcarboncontaminationand pages 50-58)

## 3. Alumina and other depressants

**There is no established sub-1455 °C *Ni–Al₂O₃ eutectic* that should replace Ni–C as the reference.** In the reported Ni–Al–O equilibrium description, α-Al₂O₃ coexists with solid Ni-based solution; for oxygen below approximately **500 ppm**, equilibrium Al in Ni is stated to be about **three orders of magnitude below** the dissolved oxygen concentration. Solid-state interface segregation and some sapphire dissolution below Ni’s melting point have been observed, but those observations are **not proof of bulk liquid or a eutectic**. NiAl₂O₄ is an **oxide spinel** associated with sufficient oxygen/NiO activity; older vacuum-contact work reported no Ni–alumina interfacial reaction. (levi2002energyandstructure pages 124-127, levi2002energyandstructure pages 121-124, clarke2012aninvestigationof pages 16-20)

**Vacuum carbothermal reduction must nevertheless not be dismissed as thermodynamically impossible.** Halmann *et al.* calculate an Al(g)-production onset of approximately **1302 °C at 0.1 mbar** and **1430 °C at 1 mbar** for an alumina–carbon reaction mixture. In an induction experiment at **1406 °C and 0.03 mbar average CO**, the residue still included substantial alumina and carbide; nearly complete conversion was obtained around **1550–1600 °C at ~0.2–0.3 mbar CO**, compared with roughly **1800 °C at ~3.5 mbar** (DOI **10.1080/08827508.2012.706762**). Li *et al.* identify possible volatile **Al** and **Al₂O** intermediates and give an equilibrium CO pressure of **0.05 kPa at 1400 °C** for alumina-to-Al₄C₃ conversion (DOI **10.2355/isijinternational.51.870**). These calculations and deliberately mixed-reactant experiments allow *trace* Al transport in favourable vacuum geometry; they do **not** demonstrate enough Al delivery through your separate plates to produce a molten Ni–Al foil. (halmann2014vacuumcarbothermicreduction pages 3-5, li2011lowtemperaturesynthesisof pages 5-6, halmann2014vacuumcarbothermicreduction pages 1-3)

Aluminium would have to enter the **metal** to depress its solidus. The assessed Ni–Al diagram places Ni-rich invariant liquid reactions around **1360–1362 °C** at compositions involving approximately **20–26 at% Al**, not trace Al from ordinary alumina contact (with some historical assessments reporting a different value near **1395 °C**). Hence even a strongly aluminized **binary Ni–Al** region is not a compelling explanation for a *true* **1214 or 1311 °C** melt; assigning a several-degree-per-ppm Al depression would be unsupported. The diagram and its historical disagreement are described in Reichmann’s assessment (DOI **10.25365/thesis.14665**). (levi2002energyandstructure pages 124-127, reichmann2011investigationofthe pages 17-20, reichmann2011investigationofthe pages 14-17)

Other routes deserve screening, not automatic substitution. **SiO(g)** can arise where hot silica encounters carbon through `SiO₂ + C → SiO(g) + CO(g)`; relevant silica/SiC or silica/Si furnace experiments show SiO-related processes near **1300 °C**, but do **not** measure delivery from your fused-quartz tube into nickel (DOI **10.1007/s40553-014-0027-4**). The **Ni–Si** system has substantially lower-temperature liquid-forming compositions—an approximately **964 °C** eutectic is discussed in Ni-on-Si studies—but its existence says nothing about a foil’s actual solidus without evidence of silicon uptake; 964 °C is **not** the melting point of dilute Si-contaminated nickel. A further possibility is other impurities or local multi-component phases. For **Ni200**, the published *grade* melting range is approximately **1435–1446 °C**, versus **~1455 °C** for pure Ni; typical specification maxima include **0.15 wt% C** and **0.35 wt% Si**. **1435 °C is a nominal lower end, not a measured solidus of your particular foil**, and 40 h in the graphite furnace can alter its chemistry. (abdullah2006feasibilitystudyof pages 8-8, ksiazek2014reductionofsio2 pages 2-4, reichmann2011investigationofthe pages 17-20)

## 4. What the individual runs bound

The following classifications assume that observations described unequivocally as “melted” represent actual liquid and use **1326–1329 °C only conditionally on Ni–C being the controlling chemistry**. An unrecognized Si-rich or multicomponent liquid could invalidate a supposedly universal Ni–C lower bound. The cited phase-equilibrium papers establish the reference temperatures; **they did not observe these particular furnace runs**. (greenidge2021carbontransformationsin pages 2-3, edler2007precisetemperaturemeasurement pages 4-8, ksiazek2014reductionofsio2 pages 2-4)

| Lid reading / observation | Contact or diagnostic | Most defensible conditional minimum true local Ni temperature | What is **not** established |
|---|---|---|---|
| **1214 °C — melted** | No alumina recorded; direct graphite contact is the leading interpretation. | If genuine Ni–C contact melting, **≥1326–1329 °C**. The specimen/contact point was therefore at least **112–115 °C hotter** than the lid reading. (greenidge2021carbontransformationsin pages 2-3, tucker2018integratedselfvalidatingthermocouples pages 1-2, edler2007precisetemperaturemeasurement pages 4-8) | Does not establish **≥1455 °C** or pure-Ni melting; it also does not exclude an unidentified lower-melting contaminant alloy such as Ni–Si. |
| **1311 °C — two corners melted** | No alumina recorded; corner contact with graphite is plausible. | If genuine Ni–C melting, **≥1326–1329 °C**, implying a local specimen–lid difference of at least **15–18 °C**. (greenidge2021carbontransformationsin pages 2-3, edler2007precisetemperaturemeasurement pages 4-8) | Does not establish the clean 4N5-Ni melting point of **≈1455 °C** or the whole-foil temperature; only the molten corners are bounded. |
| **1363 °C — possible melting or sagging over ≈5%** | Alumina present; neither carbon contact nor actual liquid was demonstrated. | **No melting-point lower bound** follows from sagging alone. If liquid is independently confirmed: **≥1326–1329 °C** for Ni–C, or **≈1455 °C** for clean 4N5 Ni after excluding depressants. (greenidge2021carbontransformationsin pages 2-3, levi2002energyandstructure pages 124-127) | Does not prove melting, carbon exclusion, or attainment of either the Ni–C eutectic or pure-Ni melting point. |
| **1361 °C — one corner melted** | Foil embedded in alumina powder; graphite particles or carbon-bearing gas could still reach an edge. | If the corner was carburized, **≥1326–1329 °C**. Only demonstrated exclusion of C, Si, Al, and other depressants would make clean 4N5 melting imply **≈1455 °C**. (小柏悠太郎Unknownyearcarboncontaminationand pages 43-50, monceau2009ptmodifiednialuminides pages 3-4, levi2002energyandstructure pages 124-127) | Alumina powder does not prove carbon isolation; the observation establishes neither a pure-Ni bound nor a uniform foil temperature. |
| **1369 °C — two pellets between alumina plates** | Plates separated the broad faces, but powder was only near the edges; a carbonaceous-looking deposit occurred on the crucible-facing plate surfaces. CO, dust, or transport around plates is plausible. | If carbon reached the foil, pellet formation implies **≥1326–1329 °C** locally. A clean-4N5 bound of **≈1455 °C** requires chemical evidence excluding C and other depressants. (小柏悠太郎Unknownyearcarboncontaminationanda pages 67-75, 小柏悠太郎Unknownyearcarboncontaminationand pages 43-50, monceau2009ptmodifiednialuminides pages 3-4) | The deposit proves neither equilibrium graphite vapor nor sufficient carbon delivery to the foil; the stack also does not establish carbon-free pure-Ni melting. |
| **1373 °C — melted** | Stack unrecorded; graphite contact and alumina isolation are both unknown. | **≥1326–1329 °C** if Ni–C liquid formed. If records or analysis prove clean, isolated 4N5 Ni, the applicable bound is **≈1455 °C**. (greenidge2021carbontransformationsin pages 2-3, edler2007precisetemperaturemeasurement pages 4-8) | The log alone cannot distinguish Ni–C melting, pure-Ni melting, or another contaminant-controlled solidus. |
| **1311 °C — no lid; melted within minutes** | Foil began on alumina but was found at the crucible edge and may have touched graphite; no-lid pyrometer geometry differed from the other runs. | If wall contact caused Ni–C melting, **≥1326–1329 °C** locally. Carbon has traversed 40–80 μm Ni foil at only 900 °C, so minutes are ample after contact at these temperatures. (edler2007precisetemperaturemeasurement pages 4-8, beall2018grapheneproducedby pages 3-5) | The **1311 °C** reading is not directly comparable with closed-lid readings and establishes neither clean-Ni melting nor when graphite contact occurred. |
| **1350 °C — Ni200, 40 h; surface and edge melting** | Stack unrecorded; the long exposure increases opportunities for edge contact or gas/particle carburization. | If carburized, **≥1326–1329 °C** locally. If demonstrably clean Ni200, use its nominal **≈1435 °C solidus** from the stated **1435–1446 °C** melting range, subject to actual heat chemistry. (stever2011effectsofaa pages 20-25, zhang2005alloyingwithcopper pages 2-5) | Does not establish **1435 °C**, because carbon exposure was not excluded; a generic Ni200 range also cannot replace a heat-specific solidus. |
| **1313 °C — melted** | Stack unrecorded; carbon contact or transport cannot be reconstructed. | If Ni–C melting occurred, **≥1326–1329 °C** locally, requiring at least **13–16 °C** specimen–lid excess. Clean 4N5 melting would instead imply **≈1455 °C**. (greenidge2021carbontransformationsin pages 2-3, edler2007precisetemperaturemeasurement pages 4-8) | Does not identify the controlling composition, establish pure-Ni melting, or bound portions of the foil that did not melt. |


*Table: Each row separates the temperature implied by a stated compositional hypothesis from what the observation alone proves. Bounds apply to the local molten region, not necessarily the whole foil or pyrometer-viewed crucible surface.*

The **1204 °C crayon melting at a lid reading of ~1115 °C** is separate evidence that an *inside-crucible location* reached its indicator’s activation temperature while the viewed lid read about **89 °C less**. Its rated activation temperature, placement, heating history and contact are not a calibrated nickel-foil temperature measurement; consequently **adding 89 °C to every pyrometer reading is unjustified**. Under the Ni–C interpretation of the **1214 °C** melt, the necessary local specimen-minus-lid excess is instead **at least 112–115 °C**; the **1311 °C** corner melt needs **at least 15–18 °C**. These are *minimum differences for particular events*, not a universal correction curve. If a run is proven to have genuinely clean, carbon- and silicon-free 4N5 Ni liquid, its local minimum is approximately **1455 °C**; for similarly clean Ni200 use its **measured heat-specific solidus**, with **~1435 °C** only a nominal grade guide. (greenidge2021carbontransformationsin pages 2-3, tucker2018integratedselfvalidatingthermocouples pages 1-2, abdullah2006feasibilitystudyof pages 8-8)

**Suggested manuscript distinction:** report the unambiguous graphite-contact melts as *conditional Ni–C eutectic indicators*, the plate/powder melts as *composition-ambiguous indicators*, and the possible sag as *not a melting-point indicator*. Without post-run chemical analysis and an in-situ specimen-location calibration, none of the graphite-crucible observations establishes that its pyrometer reading was below the temperature of a *clean nickel specimen by the difference to 1455 °C*. (edler2007precisetemperaturemeasurement pages 4-8, 小柏悠太郎Unknownyearcarboncontaminationand pages 43-50, monceau2009ptmodifiednialuminides pages 3-4)

References

1. (greenidge2021carbontransformationsin pages 2-3): G. Greenidge, S. Price, and J. Erlebacher. Carbon transformations in rapidly solidified nickel–carbon ribbon. Carbon, 184:669-679, Oct 2021. URL: https://doi.org/10.1016/j.carbon.2021.08.037, doi:10.1016/j.carbon.2021.08.037. This article has 8 citations and is from a domain leading peer-reviewed journal.

2. (tucker2018integratedselfvalidatingthermocouples pages 1-2): Declan Tucker, Aurik Andreu, Claire Elliott, Trevor Ford, Marius Neagu, Graham Machin, and Jonathan Pearce. Integrated self-validating thermocouples with a reference temperature up to 1329 °c. Measurement Science and Technology, 29:105002, Aug 2018. URL: https://doi.org/10.1088/1361-6501/aad8a8, doi:10.1088/1361-6501/aad8a8. This article has 18 citations and is from a domain leading peer-reviewed journal.

3. (monceau2009ptmodifiednialuminides pages 3-4): Daniel Monceau, Djar Oquab, Claude Estournes, Mathieu Boidot, Serge Selezneff, Yannick Thebault, and Yannick Cadoret. Pt-modified ni aluminides, mcraly-base multilayer coatings and tbc systems fabricated by spark plasma sintering for the protection of ni-base superalloys. Surface & Coatings Technology, 204:771-778, Dec 2009. URL: https://doi.org/10.1016/j.surfcoat.2009.09.054, doi:10.1016/j.surfcoat.2009.09.054. This article has 55 citations and is from a domain leading peer-reviewed journal.

4. (edler2007precisetemperaturemeasurement pages 4-8): Frank Edler. Precise temperature measurement above 1000 °c using thermocouples. Estonian Journal of Engineering, Dec 2007. URL: https://doi.org/10.3176/eng.2007.4.05, doi:10.3176/eng.2007.4.05. This article has 13 citations and is from a peer-reviewed journal.

5. (edler2007precisetemperaturemeasurement media c76d7642): Frank Edler. Precise temperature measurement above 1000 °c using thermocouples. Estonian Journal of Engineering, Dec 2007. URL: https://doi.org/10.3176/eng.2007.4.05, doi:10.3176/eng.2007.4.05. This article has 13 citations and is from a peer-reviewed journal.

6. (rutkov2011equilibriumnucleationgrowth pages 13-16): E. V. Rutkov and N. R. Gall. Equilibrium nucleation, growth, and thermal stability of graphene on solids. Physics and Applications of Graphene - Experiments, Apr 2011. URL: https://doi.org/10.5772/14999, doi:10.5772/14999. This article has 12 citations.

7. (baraton2011synthesisoffewlayered pages 4-6): Laurent Baraton, Zhanbing He, Chang Seok Lee, Jean-Luc Maurice, Costel Sorin Cojocaru, Anne-Françoise Gourgues-Lorenzon, Young Hee Lee, and Didier Pribat. Synthesis of few-layered graphene by ion implantation of carbon in nickel thin films. Nanotechnology, 22:085601, Feb 2011. URL: https://doi.org/10.1088/0957-4484/22/8/085601, doi:10.1088/0957-4484/22/8/085601. This article has 118 citations and is from a domain leading peer-reviewed journal.

8. (baraton2011synthesisoffewlayered pages 1-4): Laurent Baraton, Zhanbing He, Chang Seok Lee, Jean-Luc Maurice, Costel Sorin Cojocaru, Anne-Françoise Gourgues-Lorenzon, Young Hee Lee, and Didier Pribat. Synthesis of few-layered graphene by ion implantation of carbon in nickel thin films. Nanotechnology, 22:085601, Feb 2011. URL: https://doi.org/10.1088/0957-4484/22/8/085601, doi:10.1088/0957-4484/22/8/085601. This article has 118 citations and is from a domain leading peer-reviewed journal.

9. (zhang2022continuousepitaxyof pages 4-5): Zhibin Zhang, Mingchao Ding, Ting Cheng, Ruixi Qiao, Mengze Zhao, Mingyan Luo, Enze Wang, Yufei Sun, Shuai Zhang, Xingguang Li, Zhihong Zhang, Hancheng Mao, Fang Liu, Ying Fu, Kehai Liu, Dingxin Zou, Can Liu, Muhong Wu, Chuanlin Fan, Qingshan Zhu, Xinqiang Wang, Peng Gao, Qunyang Li, Kai Liu, Yuanbo Zhang, Xuedong Bai, Dapeng Yu, Feng Ding, Enge Wang, and Kaihui Liu. Continuous epitaxy of single-crystal graphite films by isothermal carbon diffusion through nickel. Nature nanotechnology, 17:1258-1264, Oct 2022. URL: https://doi.org/10.1038/s41565-022-01230-0, doi:10.1038/s41565-022-01230-0. This article has 110 citations and is from a highest quality peer-reviewed journal.

10. (beall2018grapheneproducedby pages 1-3): G.W. Beall, Kuanyshbekov T.K., and Tulegenova М.А. Graphene produced by carbon diffusion through nickel foil. ArXiv, 5:37-42, Jan 2018. URL: https://doi.org/10.26577/phst-2018-2-156, doi:10.26577/phst-2018-2-156. This article has 2 citations.

11. (abrahamson1974graphitesublimationtemperatures pages 4-6): J. Abrahamson. Graphite sublimation temperatures, carbon arcs and crystallite erosion. Carbon, 12:111-141, Apr 1974. URL: https://doi.org/10.1016/0008-6223(74)90019-0, doi:10.1016/0008-6223(74)90019-0. This article has 135 citations and is from a domain leading peer-reviewed journal.

12. (krakowski2010surveyofthe pages 53-58): R.A. Krakowski and D.R. Olander. Survey of the literature on the carbon-hydrogen system. Lawrence Berkeley National Laboratory, Oct 2010. URL: https://doi.org/10.2172/991028, doi:10.2172/991028. This article has 10 citations.

13. (krakowski2010surveyofthe pages 58-62): R.A. Krakowski and D.R. Olander. Survey of the literature on the carbon-hydrogen system. Lawrence Berkeley National Laboratory, Oct 2010. URL: https://doi.org/10.2172/991028, doi:10.2172/991028. This article has 10 citations.

14. (小柏悠太郎Unknownyearcarboncontaminationand pages 43-50): 小柏悠太郎. Carbon contamination and its countermeasure in pulsed electric current sintering of alumina. Unknown journal, Unknown year.

15. (小柏悠太郎Unknownyearcarboncontaminationand pages 50-58): 小柏悠太郎. Carbon contamination and its countermeasure in pulsed electric current sintering of alumina. Unknown journal, Unknown year.

16. (rostrupnielsen1972equilibriaofdecomposition pages 2-3): JR Rostrup-Nielsen. Equilibria of decomposition reactions of carbon monoxide and methane over nickel catalysts. Journal of Catalysis, 27:343-356, Dec 1972. URL: https://doi.org/10.1016/0021-9517(72)90170-4, doi:10.1016/0021-9517(72)90170-4. This article has 282 citations and is from a highest quality peer-reviewed journal.

17. (zhang2005alloyingwithcopper pages 2-5): Jianqiang Zhang, D.M.I. Cole, and D. Young. Alloying with copper to reduce metal dusting of nickel. Materials and Corrosion, 56:756-764, Nov 2005. URL: https://doi.org/10.1002/maco.200503876, doi:10.1002/maco.200503876. This article has 63 citations.

18. (levi2002energyandstructure pages 124-127): G Levi. Energy and structure of nickel-alumina interfaces. Unknown journal, 2002.

19. (levi2002energyandstructure pages 121-124): G Levi. Energy and structure of nickel-alumina interfaces. Unknown journal, 2002.

20. (clarke2012aninvestigationof pages 16-20): John Frank Clarke. An investigation of bond formation between alumina single crystals and nickel alloys. ArXiv, Jan 2012. URL: https://doi.org/10.14288/1.0302313, doi:10.14288/1.0302313. This article has 1 citations.

21. (halmann2014vacuumcarbothermicreduction pages 3-5): Martin Halmann, Aldo Steinfeld, Michael Epstein, and Irina Vishnevetsky. Vacuum carbothermic reduction of alumina. Mineral Processing and Extractive Metallurgy Review, 35:126-135, Mar 2014. URL: https://doi.org/10.1080/08827508.2012.706762, doi:10.1080/08827508.2012.706762. This article has 48 citations and is from a peer-reviewed journal.

22. (li2011lowtemperaturesynthesisof pages 5-6): Jiuqiang Li, Guangqing Zhang, Dongsheng Liu, and Oleg Ostrovski. Low-temperature synthesis of aluminium carbide. Isij International, 51:870-877, Jun 2011. URL: https://doi.org/10.2355/isijinternational.51.870, doi:10.2355/isijinternational.51.870. This article has 34 citations and is from a peer-reviewed journal.

23. (halmann2014vacuumcarbothermicreduction pages 1-3): Martin Halmann, Aldo Steinfeld, Michael Epstein, and Irina Vishnevetsky. Vacuum carbothermic reduction of alumina. Mineral Processing and Extractive Metallurgy Review, 35:126-135, Mar 2014. URL: https://doi.org/10.1080/08827508.2012.706762, doi:10.1080/08827508.2012.706762. This article has 48 citations and is from a peer-reviewed journal.

24. (reichmann2011investigationofthe pages 17-20): Thomas Ludwig Reichmann. Investigation of the al-ge-ni phase diagram with a view to joining application for nickel aluminides. Text, Jan 2011. URL: https://doi.org/10.25365/thesis.14665, doi:10.25365/thesis.14665. This article has 0 citations and is from a peer-reviewed journal.

25. (reichmann2011investigationofthe pages 14-17): Thomas Ludwig Reichmann. Investigation of the al-ge-ni phase diagram with a view to joining application for nickel aluminides. Text, Jan 2011. URL: https://doi.org/10.25365/thesis.14665, doi:10.25365/thesis.14665. This article has 0 citations and is from a peer-reviewed journal.

26. (abdullah2006feasibilitystudyof pages 8-8): M.O. Abdullah and Y.K. Gan. Feasibility study of a mini fuel cell to detect interference from a cellular phone. Journal of Power Sources, 155:311-318, Apr 2006. URL: https://doi.org/10.1016/j.jpowsour.2005.05.013, doi:10.1016/j.jpowsour.2005.05.013. This article has 16 citations and is from a domain leading peer-reviewed journal.

27. (ksiazek2014reductionofsio2 pages 2-4): Michal Ksiazek, Merete Tangstad, Halvor Dalaker, and Eli Ringdalen. Reduction of sio2 to sic using natural gas. Metallurgical and Materials Transactions E, 1:272-279, Aug 2014. URL: https://doi.org/10.1007/s40553-014-0027-4, doi:10.1007/s40553-014-0027-4. This article has 30 citations.

28. (小柏悠太郎Unknownyearcarboncontaminationanda pages 67-75): 小柏悠太郎. Carbon contamination and its countermeasure in pulsed electric current sintering of alumina. Unknown journal, Unknown year.

29. (beall2018grapheneproducedby pages 3-5): G.W. Beall, Kuanyshbekov T.K., and Tulegenova М.А. Graphene produced by carbon diffusion through nickel foil. ArXiv, 5:37-42, Jan 2018. URL: https://doi.org/10.26577/phst-2018-2-156, doi:10.26577/phst-2018-2-156. This article has 2 citations.

30. (stever2011effectsofaa pages 20-25): MS Stever. Effects of a nickel reactor liner and other reaction variables during supercritical water reformation of glycerin. Unknown journal, 2011.