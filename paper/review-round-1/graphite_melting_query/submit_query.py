"""Submit the Edison literature task on graphite, alumina and nickel melting.

Requested by S. Baird on PR 21 (31 Dec 2026), item 1: did contact with
graphite affect the melting of the nickel foils (R1.2, R2.1, A4)?

No file upload is needed, so this uses a literature job (per CLAUDE.md,
ANALYSIS is only needed when uploading files). Standard literature job (the high-effort job returned HTTP 402 on 31 Dec 2026).

Run from this directory with the Edison venv:  python -I submit_query.py
Reads query.txt; writes the task id to edison_task_id.txt.
"""
import os
import pathlib

from edison_client import EdisonClient, JobNames
from edison_client.models import TaskRequest

HERE = pathlib.Path(__file__).resolve().parent


def main():
    query = (HERE / "query.txt").read_text()
    client = EdisonClient(api_key=os.environ["EDISON_PLATFORM_API_KEY"])
    task_id = client.create_task(TaskRequest(name=JobNames.LITERATURE, query=query))
    task_id = task_id if isinstance(task_id, str) else str(task_id)
    (HERE / "edison_task_id.txt").write_text(task_id + "\n")
    print("submitted:", task_id)


if __name__ == "__main__":
    main()
