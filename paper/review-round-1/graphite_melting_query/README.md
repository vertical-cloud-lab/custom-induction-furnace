# Edison literature query: did graphite affect the melting of the nickel foils?

Requested by S. Baird on PR 21 (31 Dec 2026), item 1, for the replies to
R1.2, R2.1 and A4.

## Status: not run (insufficient Edison balance)

The query in [`query.txt`](query.txt) was submitted on 31 Dec 2026 at
13:13 UTC, first as the high-effort literature job
(`job-futurehouse-paperqa3-high`) and then as the standard literature job
(`job-futurehouse-paperqa3`). The platform refused both with HTTP 402:

```
{"detail":{"error":"Insufficient ACU Balance","message":"Insufficient balance:
required 1.00 ACUs, available 0.80 ACUs", ...}}
```

No task was created, so there is no task id, trajectory or report. Once the
account has at least 1 ACU:

```
python -I submit_query.py     # writes edison_task_id.txt
python -I fetch_results.py    # run until the status is success; writes the report
```

(Use a Python 3.12 environment with `edison-client` installed; the client
does not import on Python 3.14.)

## Interim answer

In place of the Edison report, the same questions were checked against
primary sources by hand in this session. That check, with the source of
every value, is in
[`../melting_evidence/README.md`](../melting_evidence/README.md). It is not
an Edison result.
