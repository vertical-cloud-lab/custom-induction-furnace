# AI-use disclosure: inventory

Status: **approved by S. Baird on 31 Dec 2026** (PR 21, fourth request:
"Approve, name Edison"; "No human check"). The paragraph, with the run-in
heading "Use of AI tools", now sits at the end of Sec. IV, which serves as
the Methods, and has no `\todo`. It names the Edison Scientific literature
search behind the melting text. Nothing here has been sent to the journal.

## What AIP requires (checked 31 Dec 2026 against AIP Publishing's AI policy)

- Writing assistance "is permitted and does not require disclosure".
- "AI use should be disclosed when it has the potential to affect the
  findings or conclusions", with examples including "Analysis of content,
  data, or images" and "Extracting or synthesizing information".
- "Such uses of AI should be described in detail in the Methods section",
  giving the "exact tool (name, version, manufacturer)", "what the tool was
  used for, and the reason".
- "Generative AI should not be used to create, alter, or manipulate
  original research data results." AI tools cannot be authors; the authors
  remain responsible for everything in the paper.

This manuscript has no Methods section. The paragraph first sat in the
Author Declarations; on S. Baird's decision it moved to the end of Sec. IV
(Performance validation), the closest thing to a Methods section, where it
follows the melting discussion that the Edison search informed.

## Model and version evidence (run records, not guesses)

Every round-1 run log available to us starts with a "system init" message
that reports `"model": "claude-opus-5-5"`. Claude Code reported version
2.1.337 in the first run and 2.1.345 in all later ones, including this run.

| Run (GitHub Actions) | Date (UTC) | Claude Code | Analysis work in the run |
|---|---|---|---|
| 48817198468 | 2026-12-11 | 2.1.337 | uncertainty budget (Table S1); operating-curve fit statistics (Fig. S4); repeatability (Fig. S6); EBSD indexing statistics (Table S2) |
| 49001543477 | 2026-12-12 | 2.1.345 | bill-of-materials totals (Table S5); commercial-furnace price compilation (Table S6) |
| 49862188575, 49868067858, 49875958762 | 2026-12-16 | 2.1.345 | table formatting; answers to author questions; annotation fixes |
| 52588256417 | 2026-12-29 | 2.1.345 | YSZ grain segmentation and statistics (Sec. V A, Fig. S11); alt-text file |
| 52642971715 | 2026-12-30 | 2.1.345 | pyrometer working distance from photographs (Sec. II); source scan of Fig. 4(b) |
| 52812934073 | 2026-12-30 | 2.1.345 | 20 h and 40 h soak statistics (Sec. IV, Fig. S7) |
| 52870795590 | 2026-12-31 | 2.1.345 | melting evidence; IFrun038 soak time (Table S4); operating-curve refit; 2019 raw-foil EBSD scans |
| 52970485311 | 2026-12-31 | 2.1.345 | melting observations from the full Box run log (Sec. IV, Table S7); this inventory |
| 52989931061 | 2026-12-31 | 2.1.345 (from its log, checked 31 Dec 2026) | fetched the Edison graphite-melting report and checked its key citations; melting bounds recomputed with 1326 °C; uncertain melting runs (Table S7); Table S4 `IFrun066` soak statistics |
| 53027292420 | 2026-12-31 | 2.1.345 | no new analysis: moved and completed the disclosure; rechecked the two eutectic sources (Greenidge et al. 2021 in full text, p. 671: "Ni92C8 and 1326 °C"; Yamada et al. 2001 abstract: "nickel-carbon (1329 °C)") |

The submitted version (June to August 2026) was prepared with GitHub
Copilot's coding agent (`copilot-swe-agent[bot]`, e.g. the first figure
scripts in June 2026) and Claude (`claude[bot]`; two commits carry a
"Claude Fable 5" trailer, July and August 2026). Those run logs now return
HTTP 410 (expired), so the model and version behind each submitted-version
analysis can't be confirmed from a run record. As S. Baird asked, the
paragraph gives only the tool names for that work (GitHub Copilot coding
agent, GitHub; Claude, Anthropic) and no model versions. A commit trailer
is not a run record, so "Claude Fable 5" is not used.

## Numbers and figures that came from agent-run analysis

| Manuscript item | Values | Script / data | Produced by |
|---|---|---|---|
| Table S2 and Sec. V indexing statistics | 79 to 93 % indexed at CI ≥ 0.1; 52, 34, 3 % low cases | `../ebsd_quality/` | run 48817198468; Fig. 4(b) source scan, 52642971715 |
| Sec. SIII open-source re-indexing of saved patterns | PyEBSDIndex results | `../../kikuchi_indexing/` | claude[bot], commit 5b94e9b (22 Jul 2026); run log expired, model not recorded |
| Sec. IV and Fig. S5 representative soak | 1302.1 ± 3.0 °C, 1.61 ± 0.05 mA | `../soak_statistics/soak_stats.py` | first computed in 48817198468 (commit d76278f); script committed and rechecked in 52812934073 (commit df8592e) |
| Abstract, Sec. IV and Fig. S6 repeatability | SD 1.3 °C over eight 12 h runs; 4.4 °C span | `../soak_statistics/soak_stats.py` | as above |
| Sec. IV and Fig. S7 long soaks | 1326.5 ± 1.5 °C (20 h), 1330.7 ± 8.3 °C (40 h); command drift | `../soak_statistics/` | 52812934073 |
| Fig. S4 operating curve | linear fit, standard errors, prediction interval | `../../build_power_figures.py` | 48817198468; refit 52870795590 |
| Table S1 and abstract uncertainty | ±1 % emissivity-ratio budget | ISR 6 manual values and run logs; no standalone script (SI.tex comments) | 48817198468 (commit d76278f) |
| Table S4 soak temperatures and durations | per-specimen soak means | `../soak_statistics/soak_stats.py` | 48817198468 and 52812934073; IFrun038 52870795590 |
| Sec. II pyrometer working distance | distance from photographs | `../pyrometer_distance/` | 52642971715 |
| Sec. V A and Fig. S11 YSZ grain sizes | 21.5 µm (n = 36), 52.6 µm (n = 160), spreads | `../ysz_grain_size/` | 52588256417 |
| Sec. IV, SI Sec. SII A and Table S7 melting | peaks 1214.0 to 1373.1 °C; bounds 12 to 112 °C (1326 °C eutectic; 15 to 115 °C before 2026-12-31's third request) and 81 to 241 °C; ≤ 45 °C | `../melting_evidence/` | 52870795590, 52970485311, 52989931061 |
| Table S4, Ni4N5_069 row | 1299.3 °C, 12 h (`IFrun066`) | `../soak_statistics/ifrun066_soak.py` | 52989931061 |
| Literature synthesis behind the melting bounds (which eutectic applies, alumina, other contaminants) | Ni–C eutectic 1326–1329 °C; caveats in SI Sec. SII.A | Edison Scientific literature search, job `job-futurehouse-paperqa3` (build owner FutureHouse; the task response records no version), task `798aea16-9751-44e4-a288-c011b218fd0a`, 2026-12-31, submitted by S. Baird outside the repository; report and citation check in `../graphite_melting_query/` | Edison Scientific (report); its key citations checked against the papers by the agent in run 52989931061; the two eutectic sources rechecked in run 53027292420 |
| Tables S5, S6 and Sec. II cost ratios | totals; 1.7 to 2.8 and 10 to 26 times | `../cost_comparison/` | 49001543477 |
| Main-text figure scripts (`paper/build_*.py`) | layout of Figs. 2 to 6 and S4 to S7 | `paper/` | Copilot coding agent and Claude, June to August 2026; later edits in round 1 |

Not analysis, so no disclosure needed by AIP's rule: wording edits, alt
text, the response letter, and LaTeX formatting. Literature searches by
Edison Scientific (tasks e646f435-cd6f-4489-b67d-5ca6b5a0c19b and
0404a0f9-f8d6-46f8-bea3-a81e8dcbe4f5) found some references, each checked
against Crossref. They are not named in the paragraph: S. Baird's decision
of 31 Dec 2026 covered the graphite-melting search. The graphite-melting search was
first refused by Edison (insufficient balance), then run by S. Baird
outside the repository on the same account (task
`798aea16-9751-44e4-a288-c011b218fd0a`, 31 Dec 2026). Its report
synthesized the literature on which melting point each observation bounds,
and it shaped the melting text (the 1326–1329 °C range, the caveats that
the bounds hold only for the melted region and assume no other
contaminant, and that alumina plates do not rule out carbon), so it is
listed in the table above. Only claims checked against the cited papers
were used (see `../graphite_melting_query/README.md`). **The paragraph now
names it** (S. Baird's decision of 31 Dec 2026), with the job name, the
build owner, the purpose and the reason, and states that the melting
discussion cites only sources the agent checked against the original
publications. That holds for all three sources it cites: Greenidge et al.
(2021), full text; Yamada et al. (2001), abstract (the full text is closed
access; the abstract gives the 1329 °C value cited); and the NIST-JANAF
nickel table.

## The "by hand" error, and the decision on a human check

The SI said the YSZ boundary cuts and markers were made "by hand". They were
entered by the agent (run 52588256417) as pixel coordinates after it viewed
overlays: on the 2000 °C, 24 h micrograph (p. 13 of the record), 75 seeds,
six cuts, four merges, and four excluded regions; on the 2500 °C, 45 min
micrograph (p. 14), five cuts and one excluded area, with automatic seeds.
No person has checked them. The SI and the YSZ README now say so.

**Decision (S. Baird, 31 Dec 2026, fourth request): no separate human
check.** The earlier recommendation, that a person look at the overlays and
retrace the 36 grains of the 2000 °C image, is closed. The paper, the SI
and the letter say plainly that the agent placed the markers and the
boundary corrections and that Fig. S11 shows the traced boundaries on the
micrographs, and nothing in them says or implies that a person checked
them. If anyone does check them later, that wording must change.
