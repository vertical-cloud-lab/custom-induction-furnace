# Journal requirements for the revised submission (RSI26-AR-01609)

Checked 31 Dec 2026 against the RSI and AIP Publishing author instructions
(mirrored in [`../template/rsi/`](../template/rsi/)) and AIP's AI policy.
Nothing here has been sent, submitted or deposited.

| Requirement | State | Who |
|---|---|---|
| Abstract at most 250 words | 247 words (counted on the PDF text); "the specimen can be hotter than the reading" kept | S. Baird to approve |
| AI use disclosed (tool, version, maker, purpose, reason; in the Methods) | Drafted in the Author Declarations behind a `\todo`; inventory in [`ai_disclosure/`](ai_disclosure/README.md) | S. Baird decides; a person should check the YSZ traces |
| No prices in the text | Main text gives no prices, only ratios ("1.7 to 2.8 times", "10 to 26 times") and "less than or about as much"; SI Tables S5 and S6 list prices | ask the editor (below) |
| Data availability | Statement says the data are in the repository and Zenodo; several datasets are only on Box (below) | deposit before resubmission |
| LaTeX source without internal notes | [`submission_tex/`](submission_tex/): comments, `\todo` notes and uncited `.bib` entries removed; builds to the same PDF (identical text and 60-dpi pixels on all 10 pages, same 12 images, all fonts embedded) | rerun after the last text edit |
| Alt text, about 25-50 words | 26 entries, 21-59 words; Table S7 entry added (50 words). Longest: Table S1 (59), Table S3 (57), Table S2 (51); shortest Fig. S2 (21). Left as is because AIP says "about"; can be trimmed | none needed |
| Highlight image, 8.0139 x 6.2739 in at 300 dpi or more, no third-party material | options in [`highlight_image/`](highlight_image/) | S. Baird picks one |
| Clean response letter | [`response_letter_clean.md`](response_letter_clean.md) | all authors |

## Question for the editor about prices

RSI's instructions say prices cannot be quoted anywhere in the text, and
the revised main text gives only cost ratios, but Reviewer 1 asked us to
compare the cost of the build with commercial furnaces, so the
supplementary material lists our parts prices (Table S5) and the public
prices of ten commercial furnaces (Table S6). May the supplementary
material keep these two tables with prices, or should we replace the
prices there with ratios or remove the tables?

(Two sentences if sent as is; the first could be shortened to "The revised
main text gives only cost ratios, as RSI requires, but at Reviewer 1's
request the supplementary material lists our parts prices (Table S5) and
the public prices of ten commercial furnaces (Table S6).")

## What must be deposited before the data statement is true

The Data Availability section says the data are in the GitHub repository,
with a snapshot at Zenodo (10.5281/zenodo.20878017). These datasets behind
the paper are only in the laboratory's Box shares:

1. **Raw EBSD scans** behind Table S2 and Fig. 4: the nine `.ang` files
   listed with Box IDs, sizes and SHA-256 in
   [`ebsd_quality/ebsd_metrics.json`](ebsd_quality/ebsd_metrics.json)
   (`200423_Ni4N5_069/…`, `200423_Ni4N5_069_s2/…`, `200205_Ni4N5_028_s1/…`,
   `200303_Ni4N5_034_specialHolder1stTry/…`,
   `200305_Ni4N5_033,053_sharpie_grooving/…`, `200507_Ni4N5_081/…`,
   `200511_Ni4N5_081_postEP/…`) and the Fig. 4(b) scan
   `200423_Ni4N5_069/Scan3` ([`ebsd_quality/fig4b_source/`](ebsd_quality/fig4b_source/)),
   with their `.osc` originals where they exist (about 89 MB of `.ang`).
2. **Nickel run notes and logs** used for the melting bounds and Table S7
   (the rows marked † there): the Box `data_log` folder (68 notes, 38
   logs; runs IFrun001-085), which includes notes and logs that `main`
   lacks (for example the notes of IFrun014, IFrun023-IFrun031, IFrun044,
   IFrun067, IFrun071 and IFrun072). The notes and log of IFrun069 (cited
   for the command full scale) are with S. Baird. The fetch manifests in
   [`melting_evidence/`](melting_evidence/) list every file and its Box ID.
3. **YSZ heating-profile logs** named in Table S3 (for example
   `2000forWeek.fig`, `fullTime.xlsx`, `Ta on top.xlsx`, `2500for8hr.xlsx`,
   `23May2024.lvm`, `weekLongHeat.fig`); the caption says they are
   "retained in the laboratory archive".
4. **Saved raw Kikuchi patterns** (more than 100 000 across four Box
   archives; nine are committed, see
   [`../kikuchi_indexing/README.md`](../kikuchi_indexing/README.md)). At
   least the scans behind Fig. S8 should be deposited.
5. **A tagged software release** (Reviewer 1, A21) and a new Zenodo version
   made from it, so that the DOI in the paper resolves to the revised
   files.

**License.** The repository has an MIT license (`LICENSE` at the root,
"Copyright (c) 2026 Vertical Cloud Lab @ BYU"). It reads as a software
license; the authors should decide whether it also covers the design files
and the data, or whether those get a separate license (for example CC BY
4.0) in the Zenodo record. The SI no longer names a license.
