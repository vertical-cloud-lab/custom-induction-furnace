# Edison literature query: did graphite affect the melting of the nickel foils?

Requested by S. Baird on PR 21 (31 Dec 2026), item 1, for the replies to
R1.2, R2.1 and A4.

## Status: run and fetched

The query in [`query.txt`](query.txt) was first submitted from this
repository on 31 Dec 2026 at 13:13 UTC, as the high-effort literature job
(`job-futurehouse-paperqa3-high`) and then as the standard one
(`job-futurehouse-paperqa3`). Both were refused with HTTP 402 ("Insufficient
balance: required 1.00 ACUs, available 0.80 ACUs"), so no task was created then.

S. Baird then submitted the same query (identical text) outside this
repository, on the account this repository's `EDISON_PLATFORM_API_KEY` now
belongs to:

| | |
|---|---|
| Task id | `798aea16-9751-44e4-a288-c011b218fd0a` ([`edison_task_id.txt`](edison_task_id.txt)) |
| Job | `job-futurehouse-paperqa3` (literature search) |
| Created | 2026-12-31 13:59 UTC |
| Status | `success`; fetched 2026-12-31 15:27 UTC with [`fetch_results.py`](fetch_results.py) |

Files:

- [`edison_report.md`](edison_report.md): the answer.
- [`edison_report_formatted.md`](edison_report_formatted.md): the query, the
  answer and Edison's numbered reference list.
- [`edison_task_response.json`](edison_task_response.json): the full task
  response, for provenance.
- [`artifacts/Conditional Bounds for Nickel Runs.md`](artifacts/Conditional%20Bounds%20for%20Nickel%20Runs.md):
  the table artifact attached to the trajectory.
- [`artifacts/manifest.json`](artifacts/manifest.json): metadata of both
  attached files. The second one, the PaperQA document index
  (`pqa:docs:798aea16-…`, a `.pkl` of 405,936,226 bytes), was **not**
  downloaded, opened or committed; `fetch_results.py` skips any `.pkl` and
  anything above 50 MB.

To refetch: `python -I fetch_results.py` from this directory, in a Python 3.12
environment with `edison-client` installed (the client does not import on
Python 3.14). The script writes every text file as UTF-8.

## What the report says (short)

- Nickel that takes up carbon first melts at the Ni–C eutectic, about
  1326–1329 °C; carbon crosses a 50–100 µm foil in seconds to minutes once
  it touches graphite. Graphite alone cannot cause melting below the
  eutectic.
- Alumina plates block direct contact but do not prove a carbon-free
  specimen: dust or CO can get around the edges. The report found no
  Ni–Al₂O₃ eutectic below 1455 °C.
- The bounds apply only to the part of the foil that melted, and they
  assume that no other contaminant (for example silicon from the quartz
  tube) lowered the melting point.
- "Evaporated carbon" (`IFrun026` notes) should stay the operator's
  description, not a mechanism.

## Citation check (31 Dec 2026, run 52989931061)

Edison's citations were checked against the papers before anything went
into the manuscript. Only the first row is newly cited in the paper.

| Edison source | Claim used by Edison | Verdict | Use in the paper |
|---|---|---|---|
| Greenidge, Price & Erlebacher, Carbon 184, 669–679 (2021), doi:10.1016/j.carbon.2021.08.037 | Ni–C eutectic 1326 °C; liquid Ni92C8 (at.%); solubility about 2 at.% (0.41 wt%) | **Confirmed** in the full text (NSF Public Access Repository copy, https://par.nsf.gov/servlets/purl/10294168), Sec. 3.1, p. 671: "a simple eutectic with a eutectic composition and temperature of Ni92C8 and 1326 °C, respectively, and a maximum solubility of carbon in the nickel phase of ~2 at. % at the eutectic temperature". The sentence cites no source. "0.41 wt%" is Edison's own conversion (2 at.% is about 0.42 wt%) | **Cited** (main text and SI) for 1326 °C, the lower end of the 1326–1329 °C range; the bounds use it |
| Edler, Proc. Estonian Acad. Sci. Eng. 13, 310–319 (2007), doi:10.3176/eng.2007.4.05 | Ni–C fixed point 1329 °C; figure labels 1328 °C; more graphite does not lower it further | **Confirmed** in the full text (p. 313: "Ni-C (1329 °C)"; p. 314: "additional graphite of the crucible does not cause a further decrease of the freezing temperature"; Fig. 2 labels 1328 °C). Edison gives the journal as "Estonian Journal of Engineering"; in 2007 it was *Proceedings of the Estonian Academy of Sciences. Engineering* | Not cited; Yamada et al. (2001), already cited, gives 1329 °C |
| Tucker et al., Meas. Sci. Technol. 29, 105002 (2018), doi:10.1088/1361-6501/aad8a8 | Ni–C 1329 °C | **Confirmed** (abstract and conclusions, full text) | Not cited (as above) |
| Beall, Kuanyshbekov & Tulegenova, Phys. Sci. Technol. 5, 37–42 (2018), doi:10.26577/phst-2018-2-156 | carbon crossed 40–80 µm Ni foils at 900 °C in 182–736 s | **Partly**: the times (Table 1) are for "obtaining a certain graphene layer", not graphite. Edison's reference list wrongly calls it an arXiv paper | Not used; carbon diffusion stays cited to Lander, Kern & Beach (1952) |
| Rutkov & Gall, InTech (2011), doi:10.5772/14999 | D0 ≈ 0.1 cm²/s, Q ≈ 1.5 eV; about 2 at.% at 1365 K | **Confirmed** (book pp. 222 and 224) | Not used |
| Zhang et al., Nat. Nanotechnol. 17, 1258 (2022) | D = 6.9 × 10⁻¹⁰ m²/s at 1300 °C | Not checked (no open copy) | Not used |
| Monceau et al., Surf. Coat. Technol. 204, 771 (2009) | carburization through alumina powder in graphite tooling | Could not access | Not used. The SI's statement that alumina plates do not rule out carbon rests on the run notes (graphite dust on the `IFrun015` specimen), not on this paper |
| Abrahamson, Carbon 12, 111 (1974) | hot graphite sheds crystallite fragments | Not checked | Not used |
| Halmann et al., Miner. Process. Extr. Metall. Rev. 35, 126 (2014) | Al(g) onset about 1302 °C at 0.1 mbar | **Not confirmed**: only the abstract was reachable, and it does not contain this | Not used |
| Abdullah & Gan, J. Power Sources 155, 311 (2006) | Ni200 melting range and specification maxima; about 964 °C Ni–Si eutectic | **Dropped**: a paper on a mini fuel cell and cellular-phone interference; very likely a spurious citation | Not used. The Ni200 range stays cited to Special Metals SMC-061; the SI names silicon only as an example of a possible contaminant, with no temperature |
| 小柏悠太郎, thesis on carbon contamination in pulsed-current sintering of alumina; Levi (2002); Clarke (2012); Reichmann (2011); Li et al. (2011); Ksiazek et al. (2014); Krakowski & Olander (2010); Rostrup-Nielsen (1972); Zhang, Cole & Young (2005); Stever (2011) | CO transport, Ni–alumina interfaces, Ni–Al diagram, carbothermal reduction, SiO, carbon vapour pressure, metal dusting | Not checked | Not used |

The no-Ni–Al₂O₃-eutectic point needs no new citation: the SI already cites
Kim & Kim, Metrologia 57, 035011 (2020) for nickel melting at
1454.1 ± 0.9 °C in alumina crucibles. A value of 1326.5 °C from phase-diagram
compilations (Massalski, via BIPM CCT/01-27; also read off a phase diagram
in US patent 6,398,405) is consistent with Greenidge's 1326 °C; the 1329 °C
value is the metal–carbon fixed point of thermometry (Yamada et al. 2001;
NIST TN 2278, 1602.17 K). That the two values reflect those two kinds of
source is an inference.

## Earlier direct check

Before the Edison report existed, the same questions were checked against
primary sources directly, by the AI agent of that run (not by a person;
"by hand" here was corrected on 31 Dec 2026). That check, with the source
of every value, is in
[`../melting_evidence/README.md`](../melting_evidence/README.md). It is not
an Edison result.
