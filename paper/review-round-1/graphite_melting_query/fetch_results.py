"""Fetch the Edison graphite-melting literature task once (no polling loop).

Run from this directory with the Edison venv:  python -I fetch_results.py
Prints the task status. When the task is done, writes:
  edison_report.md          -- the answer/report
  edison_task_response.json -- full task response (with history) for provenance
  artifacts/                -- files attached to the trajectory, if any
"""
import json
import os
import pathlib

from edison_client import EdisonClient

HERE = pathlib.Path(__file__).resolve().parent


def main():
    task_id = (HERE / "edison_task_id.txt").read_text().strip()
    client = EdisonClient(api_key=os.environ["EDISON_PLATFORM_API_KEY"])
    task = client.get_task(task_id, history=True)
    status = str(getattr(task, "status", "unknown"))
    print("status:", status)
    if status.lower() not in {"success", "completed", "done", "failure", "failed", "fail"}:
        return
    dump = task.model_dump(mode="json")
    (HERE / "edison_task_response.json").write_text(json.dumps(dump, indent=1, default=str))
    answer = dump.get("answer") or dump.get("formatted_answer")
    if answer:
        (HERE / "edison_report.md").write_text(str(answer))
        print("wrote edison_report.md")
    artifacts = HERE / "artifacts"
    artifacts.mkdir(exist_ok=True)
    try:
        files = client.list_files(task_id)
    except Exception as e:  # noqa: BLE001
        print("list_files failed:", e)
        return
    for entry in files.get("data", []):
        ds = entry.get("data_storage", {})
        ds_id, name = ds.get("id"), ds.get("name", "unnamed")
        try:
            result = client.fetch_data_from_storage(ds_id)
            paths = result if isinstance(result, list) else [result]
            for r in paths:
                if isinstance(r, pathlib.Path):
                    r.rename(artifacts / r.name)
                    print("saved", artifacts / r.name)
                else:
                    content = getattr(r, "content", None) or getattr(r, "data", None)
                    out = artifacts / pathlib.Path(name).name
                    if isinstance(content, (bytes, bytearray)):
                        out.write_bytes(content)
                    else:
                        out.write_text(str(content))
                    print("saved", out)
        except Exception as e:  # noqa: BLE001
            print(f"could not fetch {name} ({ds_id}): {e}")


if __name__ == "__main__":
    main()
