"""Fetch the Edison graphite-melting literature task once (no polling loop).

Run from this directory with the Edison venv:  python -I fetch_results.py
Prints the task status. When the task is done, writes:
  edison_report.md          -- the answer/report
  edison_report_formatted.md -- the query, the answer and the numbered reference list
  edison_task_response.json -- full task response (with history) for provenance
  artifacts/                -- files attached to the trajectory, if any
  artifacts/manifest.json   -- metadata of every attached file, including skipped ones

The PaperQA document index (a ``.pkl`` of about 400 MB) is skipped: it is not
downloaded, opened or committed. Any other file above SKIP_BYTES is skipped too.
"""
import json
import os
import pathlib

from edison_client import EdisonClient

HERE = pathlib.Path(__file__).resolve().parent
SKIP_BYTES = 50 * 1024 * 1024  # never download anything this large


def _skip_reason(ds):
    """Return why an attached file is skipped, or None to fetch it."""
    name = str(ds.get("name") or "")
    file_path = str(ds.get("file_path") or "")
    size = (ds.get("metadata") or {}).get("size")
    if name.endswith(".pkl") or file_path.endswith(".pkl"):
        return "pickle (PaperQA document index); not downloaded or opened"
    if isinstance(size, int) and size > SKIP_BYTES:
        return f"{size} bytes, above the {SKIP_BYTES}-byte limit"
    return None


def main():
    task_id = (HERE / "edison_task_id.txt").read_text().strip()
    client = EdisonClient(api_key=os.environ["EDISON_PLATFORM_API_KEY"])
    task = client.get_task(task_id, history=True)
    status = str(getattr(task, "status", "unknown"))
    print("status:", status)
    if status.lower() not in {"success", "completed", "done", "failure", "failed", "fail"}:
        return
    dump = task.model_dump(mode="json")
    (HERE / "edison_task_response.json").write_text(
        json.dumps(dump, indent=1, default=str), encoding="utf-8"
    )
    answer = dump.get("answer") or dump.get("formatted_answer")
    if answer:
        (HERE / "edison_report.md").write_text(str(answer), encoding="utf-8")
        print("wrote edison_report.md")
    formatted = dump.get("formatted_answer")
    if formatted:
        (HERE / "edison_report_formatted.md").write_text(str(formatted), encoding="utf-8")
        print("wrote edison_report_formatted.md")
    artifacts = HERE / "artifacts"
    artifacts.mkdir(exist_ok=True)
    try:
        files = client.list_files(task_id)
    except Exception as e:  # noqa: BLE001
        print("list_files failed:", e)
        return
    manifest = []
    for entry in files.get("data", []):
        ds = entry.get("data_storage", {})
        ds_id, name = ds.get("id"), ds.get("name", "unnamed")
        meta = {k: v for k, v in ds.items() if k not in ("content", "embedding")}
        reason = _skip_reason(ds)
        manifest.append({"data_storage": meta, "skipped": reason})
        if reason:
            print(f"skipped {name} ({ds_id}): {reason}")
            continue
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
                        if not out.suffix:  # table/text artifacts come without one
                            out = out.with_name(out.name + ".md")
                        out.write_text(str(content), encoding="utf-8")
                    print("saved", out)
        except Exception as e:  # noqa: BLE001
            print(f"could not fetch {name} ({ds_id}): {e}")
    (artifacts / "manifest.json").write_text(
        json.dumps(manifest, indent=1, default=str), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
