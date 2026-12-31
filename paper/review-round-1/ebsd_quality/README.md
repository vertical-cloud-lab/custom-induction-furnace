# EBSD indexing statistics of unprepared nickel specimens (round-1 review)

Reviewer 1 (remark 1, annotation A3) asked for indexing rate, confidence
index, image quality, and pattern-quality statistics behind the
preparation-free EBSD claim. This folder holds the analysis that supplies
them.

- [`EBSD_SUMMARY.md`](EBSD_SUMMARY.md): per-file results, caveats (CI
  quantization in steps of 1/35, CI = 0 for points with no solution,
  specimen-region definition for the masked Ni4N5_069 map, why the
  Ni4N5_081 as-annealed/electropolished pair is not a usable polished
  control), and an inventory of uncatalogued Box folders.
- [`ebsd_metrics.json`](ebsd_metrics.json): all numbers, unrounded, with
  Box file IDs, sizes, and SHA-256 hashes of the analysed `.ang` files.
- [`scripts/ang_stats.py`](scripts/ang_stats.py): the statistics (numpy
  only). [`scripts/box_fetch.py`](scripts/box_fetch.py) fetches the raw
  files from the lab's public Box share (it imports
  `scripts/download_box_docs.py` from `main`), and
  [`scripts/make_summary_tables.py`](scripts/make_summary_tables.py) builds
  the summary tables.
- [`data/fetch_manifest.json`](data/fetch_manifest.json): what was fetched.
- [`fig4b_source/`](fig4b_source/): which scan is main-text Fig. 4(b)
  (`200423_Ni4N5_069/Scan3`, side 1, not `069_s2/Scan1`), and the
  outline-based specimen region now used for both sides of Ni4N5_069.
- [`raw_foil_2019/`](raw_foil_2019/): five 2019 scans of foil with no
  logged anneal (`Ni200_002`, `Ni4N5_001`, `Ni4N5_001a`), recomputed the
  same way, with a grain-size screen
  ([`scripts/grain_size_ang.py`](scripts/grain_size_ang.py)) and the
  reasons they are not used. The protocol for a same-session raw/annealed
  comparison is
  [`../ebsd_before_after_protocol.md`](../ebsd_before_after_protocol.md).

The raw `.ang` files themselves (about 89 MB in total) are not committed. The
rounded values used in the manuscript and in SI Table S2 come from
`ebsd_metrics.json`, except the three Ni4N5_069 rows for Fig. 4(b) and
side 2, which come from `fig4b_source/fig4b_source.json`.
