# Journal requirements for the revised submission (RSI26-AR-01609)

Checked 31 Dec 2026 against the RSI and AIP Publishing author instructions
(mirrored in [`../template/rsi/`](../template/rsi/)) and AIP's AI policy;
updated the same day after S. Baird's decisions on prices and the data
deposit, and again after his decisions on the AI statement, the YSZ
tracings, the highlight image and the data license (fourth request), and
once more after his decisions on the nickel grain sizes, the optical-path
schematic, the licenses and the Edison maker (fifth request), and after the
sixth request (Fig. S12 checked by S. Baird; Table S8 keeps both counts;
the errors listed in the fifth report fixed).
Nothing here has been sent, submitted or published by the agent.

| Requirement | State | Who |
|---|---|---|
| Abstract at most 250 words | 247 words (counted on the PDF text); "the specimen can be hotter than the reading" kept | S. Baird to approve |
| AI use disclosed (tool, version, maker, purpose, reason; in the Methods) | **Done.** Approved by S. Baird on 2026-12-31 and moved to the end of Sec. IV, which serves as the Methods (run-in heading "Use of AI tools"); no `\todo`. It names Claude Opus 5.5 (`claude-opus-5-5`, Anthropic; Claude Code 2.1.337 and 2.1.345) and the literature search on Edison Scientific's platform behind the melting text (maker named as Edison Scientific, S. Baird, fifth request; the job name `job-futurehouse-paperqa3` and the build-owner field "FutureHouse" are in the inventory; the task response records no version), and says the melting discussion cites only sources the agent checked against the publications. **YSZ tracings: no separate human check** (S. Baird, 2026-12-31); the paper, SI and letter say that the agent placed the markers and corrections and that Fig. S11 shows the traced boundaries. Since the fifth request it also lists the nickel grain sizes (Table S8) and the optical-path drawing (Fig. S12), and its last sentence reads "No AI tool generated or altered any recorded image; Figs. S11 and S13 draw grain boundaries from the recorded data." Inventory in [`ai_disclosure/`](ai_disclosure/README.md) | decided (S. Baird) |
| No prices in the text | Main text gives no prices, only ratios ("1.7 to 2.8 times", "10 to 26 times") and "less than or about as much"; SI Tables S5 and S6 list prices. **Decided 2026-12-31 by S. Baird: the price tables stay in the SI.** This is the authors' decision, not the editor's approval; the editor has not been asked, and the clean letter (R1.4) tells the editor that prices appear only in the SI tables | decided (S. Baird) |
| Data availability | Statement now names two Zenodo records: the repository snapshot (10.5281/zenodo.20878017) and the raw-data deposit (10.5281/zenodo.25837268, an **unpublished draft**: the DOI resolves only after it is published), with the raw-data license, **CC BY 4.0 (confirmed by S. Baird, 2026-12-31)**. The YSZ heating logs of Table S3 are in neither (below) | S. Baird publishes the record before submission; C. Nyborg on the YSZ logs |
| LaTeX source without internal notes | [`submission_tex/`](submission_tex/): comments, `\todo` notes and uncited `.bib` entries removed; rebuilt after the sixth request of 2026-12-31: same PDF as the manuscript build (identical text and 60-dpi pixels on all 10 pages, same 12 images, all fonts embedded) | rerun after the last text edit |
| Alt text, about 25-50 words | 29 entries (8 main text, 21 SI), 21-59 words; regenerated after the sixth request of 2026-12-31 with no change in content. Longest: Table S1 (59), Table S3 (57), Table S2 (51); shortest Fig. S2 (21). Left as is because AIP says "about"; can be trimmed | none needed |
| Highlight image, 8.0139 x 6.2739 in at 300 dpi or more, no third-party material | **Chosen: [`highlight_image/option_2.png`](highlight_image/option_2.png)**, the SEM image of as-annealed `Ni4N5_053` (S. Baird, 2026-12-31). `option_1.png` stays in the folder, not used | decided (S. Baird); upload with the revision |
| Clean response letter | [`response_letter_clean.md`](response_letter_clean.md) | all authors |

## Prices

RSI's policy says prices may not be "quoted anywhere in the text". The main
text gives none. On 31 Dec 2026, S. Baird decided that the price tables
(SI Tables S5 and S6) stay in the supplementary material, which Reviewer 1
asked for ("Adding a supplementary table will strengthen this argument").
The draft question to the editor was withdrawn; the editor has not been
asked and has not approved the tables. The clean letter's R1.4 reply says
that prices appear only in the supplementary tables and the main text
gives cost ratios.

## Data deposit

**Status 31 Dec 2026.** S. Baird prepared a Zenodo draft for the raw data,
with reserved DOI
[10.5281/zenodo.25837268](https://doi.org/10.5281/zenodo.25837268). It is
**not published**, so the DOI does not resolve yet. It is separate from
the repository snapshot (10.5281/zenodo.20878017), which stays. Data
license: **CC BY 4.0, confirmed by S. Baird on 31 Dec 2026** (fourth
request), for the raw-data record only; Data Availability and the clean
letter (A21) state it. Data Availability, the SI
opening paragraph, the notes of Tables S4 and S7, the Fig. S8 caption and
the clean letter (A21) now name it, and a `\todo` in Data Availability
asks for it to be published before submission.

The list below was drawn up before the deposit; the state of each item is
added.

1. **Raw EBSD scans** behind Table S2 and Fig. 4: the nine `.ang` files
   listed with Box IDs, sizes and SHA-256 in
   [`ebsd_quality/ebsd_metrics.json`](ebsd_quality/ebsd_metrics.json)
   (`200423_Ni4N5_069/…`, `200423_Ni4N5_069_s2/…`, `200205_Ni4N5_028_s1/…`,
   `200303_Ni4N5_034_specialHolder1stTry/…`,
   `200305_Ni4N5_033,053_sharpie_grooving/…`, `200507_Ni4N5_081/…`,
   `200511_Ni4N5_081_postEP/…`) and the Fig. 4(b) scan
   `200423_Ni4N5_069/Scan3` ([`ebsd_quality/fig4b_source/`](ebsd_quality/fig4b_source/)),
   with their `.osc` originals where they exist (about 89 MB of `.ang`).
   **In the raw-data deposit.**
2. **Nickel run notes and logs** used for the melting bounds and Table S7
   (the rows marked † there): the Box `data_log` folder (68 notes, 38
   logs; runs IFrun001-085), which includes notes and logs that `main`
   lacks (for example the notes of IFrun014, IFrun023-IFrun031, IFrun044,
   IFrun067, IFrun071 and IFrun072). The notes and log of IFrun069 (cited
   for the command full scale) are with S. Baird. The fetch manifests in
   [`melting_evidence/`](melting_evidence/) list every file and its Box ID.
   **In the raw-data deposit** (the full `data_log` folder, IFrun001–085,
   including IFrun069).
3. **YSZ heating-profile logs** named in Table S3 (for example
   `2000forWeek.fig`, `fullTime.xlsx`, `Ta on top.xlsx`, `2500for8hr.xlsx`,
   `23May2024.lvm`, `weekLongHeat.fig`); the caption says they are
   "retained in the laboratory archive". **Not in the deposit**, and not
   found in the Box folders searched. Data Availability says they are in
   neither deposit; `\todo` for C. Nyborg there and a comment at the
   Table S3 caption.
4. **Saved raw Kikuchi patterns** (four Box archives; nine patterns are
   committed, see
   [`../kikuchi_indexing/README.md`](../kikuchi_indexing/README.md)).
   **In the raw-data deposit.** One archive, `191031_Ni_003b1a.zip`, is
   truncated on Box: the intact archives hold 72,017 patterns and 37,812
   were recovered from the truncated one (about 110,000 in all). The
   Fig. S8 caption, which said "more than 100,000 such patterns are
   preserved", now gives these numbers. One text note was left out of
   `191231-200212.zip` in the deposit, so the deposited archives are not
   all complete; the caption no longer calls the other three "intact".
5. **The two YSZ micrographs and the tantalum heat curves.** **In the
   raw-data deposit.**
6. **A tagged software release** (Reviewer 1, A21) and a new Zenodo version
   made from it, so that the DOI in the paper resolves to the revised
   files. **Still open.**

**Licenses (decided).** The raw-data record (10.5281/zenodo.25837268) is
CC BY 4.0 (confirmed by S. Baird, 31 Dec 2026). **Code stays MIT**
(`LICENSE`), and **the design files the lab made are CC BY 4.0** (S. Baird,
31 Dec 2026, fifth request). The new [`../../LICENSE-DESIGN.md`](../../LICENSE-DESIGN.md)
lists the covered files (work-coil drawing, system and YSZ-assembly
schematics, dimensioned crucible and furnace images, a wiring note, one run
sketch) and the third-party files that neither license covers: the
supplier's KF40 STEP model (the only CAD file in the repository; header
`P101631.step`, SolidWorks 2015), the supplier's handwritten PLC wiring
diagram and the rest of `docs/temp-control-modification/`, vendor
pinout screenshots, manuals, datasheets, brochures and quotes, vendor
correspondence in `docs/CYSI/`, two decks with vendor images, the journal
template and the reviewer's PDF. The Microsoft Office stock icons in the
schematic decks are excluded too. The README (on this branch) names what
each license covers, and SI Sec. SVII now states the licenses and labels
the STEP model and the wiring diagram as the supplier's. Main's README is
longer than this branch's, so the License section must be carried over
when the branches merge. The main text's Data Availability still names the
raw-data license only (no room on page 10).
