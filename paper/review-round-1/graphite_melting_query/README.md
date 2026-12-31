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

## Citation check

In progress; see the PR 21 reply of 31 Dec 2026.

## Earlier hand check

Before the Edison report existed, the same questions were checked against
primary sources by hand. That check, with the source of every value, is in
[`../melting_evidence/README.md`](../melting_evidence/README.md). It is not
an Edison result.
