#!/usr/bin/env python3
"""Targeted, anonymous fetch of individual files from a public Box shared folder.

Adapted from the repository's ``download_box_docs.py`` (a copy lives next to
this file and is imported for its session/parse/download helpers).  Unlike
that script, this helper does NOT crawl the whole share: it walks only the
folders on the path to each requested file and downloads only those files.

Differences from ``download_box_docs.py``:
  * Folder listings are paginated by Box (20 items per page, ``"pageCount"`` in
    the embedded JSON).  ``download_box_docs.py`` reads only page 1, so folders
    with more than 20 children are truncated there (and in CATALOG.csv built
    from it).  This helper follows ``?page=N`` for N = 1..pageCount.
  * Every download is checked against the Box-listed byte size and its SHA-256
    is recorded in a JSON manifest for provenance.

Usage:
    python3 -E -P box_fetch.py --shared-link URL --out /tmp/ebsd/data \
        [--max-bytes N] [--list-only] PATH [PATH ...]

PATH is relative to the share root, e.g. ``200507_Ni4N5_081/scan1.ang``.
Files are written to ``<out>/<PATH>`` (one subdirectory per Box folder).
Downloaded files are treated as untrusted data: they are only written, never
executed or imported.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
import time
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("download_box_docs", _HERE / "download_box_docs.py")
dbd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dbd)  # trusted: copied from origin/main of the repo


def list_folder(session, token: str, folder_id: str, exclude_ids: set[str]) -> list[dict]:
    """Return all direct children of a shared folder, following pagination.

    ``exclude_ids`` holds the ids of the folder itself and its ancestors, which
    Box also embeds in the page (breadcrumb) and which ``_parse_items`` would
    otherwise report as children.
    """
    items: list[dict] = []
    seen: set[str] = set()
    page, page_count = 1, 1
    while page <= page_count:
        url = f"https://byu.box.com/s/{token}/folder/{folder_id}?page={page}"
        r = session.get(url, timeout=60)
        r.raise_for_status()
        m = re.search(r'"pageCount"\s*:\s*(\d+)', r.text)
        page_count = int(m.group(1)) if m else 1
        for it in dbd._parse_items(r.text):
            key = f"{it['type']}:{it['id']}"
            if it["id"] in exclude_ids or key in seen:
                continue
            seen.add(key)
            it["page"] = page
            items.append(it)
        page += 1
    return items


def sha256sum(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="file paths relative to the share root")
    ap.add_argument("--shared-link", required=True)
    ap.add_argument("--out", required=True, help="output root directory")
    ap.add_argument("--max-bytes", type=int, default=100 * 1024 * 1024,
                    help="skip files whose Box-listed size exceeds this (0 = no limit)")
    ap.add_argument("--list-only", action="store_true",
                    help="only list the folders on the requested paths; download nothing")
    ap.add_argument("--manifest", default=None, help="JSON manifest path (default <out>/fetch_manifest.json)")
    args = ap.parse_args()

    out_root = Path(args.out).resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    manifest_path = Path(args.manifest) if args.manifest else out_root / "fetch_manifest.json"

    session = dbd._new_session()  # generic browser User-Agent, no identifiers
    token = dbd._extract_token(args.shared_link)
    root_id = dbd._discover_root_folder_id(session, token)
    print(f"share token {token}; root folder id {root_id}")

    listings: dict[str, list[dict]] = {}  # folder rel path -> children

    def children(folder_id: str, rel: str, ancestors: set[str]) -> list[dict]:
        if rel not in listings:
            listings[rel] = list_folder(session, token, folder_id, ancestors | {folder_id, root_id})
            n_pages = max([it["page"] for it in listings[rel]] or [1])
            print(f"listed '{rel or '/'}' (folder {folder_id}): {len(listings[rel])} items over {n_pages} page(s)")
        return listings[rel]

    results = []
    for rel_path in args.paths:
        parts = [p for p in rel_path.split("/") if p]
        rec = {"box_path": rel_path, "status": None}
        folder_id, rel, ancestors = root_id, "", set()
        ok = True
        for depth, name in enumerate(parts):
            kids = children(folder_id, rel, ancestors)
            last = depth == len(parts) - 1
            want = "file" if last else "folder"
            match = [k for k in kids if k["name"] == name and k["type"] == want]
            if not match:
                rec["status"] = f"not found: {want} '{name}' in '{rel or '/'}'"
                ok = False
                break
            if last:
                rec.update(file_id=match[0]["id"], folder_id=folder_id, listed_size=match[0]["size"],
                           listing_page=match[0]["page"])
            else:
                ancestors = ancestors | {folder_id}
                folder_id = match[0]["id"]
                rel = f"{rel}/{name}" if rel else name
        if not ok:
            print(f"  FAIL {rel_path}: {rec['status']}")
            results.append(rec)
            continue
        if args.list_only:
            rec["status"] = "listed only"
            results.append(rec)
            continue

        dest = (out_root / rel_path).resolve()
        try:
            dest.relative_to(out_root)  # path-traversal guard (names come from remote)
        except ValueError:
            rec["status"] = "unsafe path rejected"
            results.append(rec)
            continue
        size = rec.get("listed_size") or 0
        if args.max_bytes and size > args.max_bytes:
            rec["status"] = f"skipped: {size} bytes > --max-bytes {args.max_bytes}"
            print(f"  SKIP {rel_path}: {rec['status']}")
            results.append(rec)
            continue
        if dest.exists() and size and dest.stat().st_size == size:
            print(f"  have {rel_path} (already downloaded, size matches)")
            got = True
        else:
            t0 = time.time()
            got = dbd.download_file(session, rec["file_id"], dest, token)
            rec["download_seconds"] = round(time.time() - t0, 2)
        if got and dest.exists():
            rec["local_path"] = str(dest)
            rec["downloaded_size"] = dest.stat().st_size
            rec["sha256"] = sha256sum(dest)
            rec["size_matches_listing"] = (rec["downloaded_size"] == size) if size else None
            rec["status"] = "ok" if rec["size_matches_listing"] is not False else "size mismatch"
        else:
            rec["status"] = "download failed"
        print(f"  {rec['status']}: {rel_path}")
        results.append(rec)

    manifest = {
        "shared_link": args.shared_link,
        "root_folder_id": root_id,
        "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "files": results,
        "folder_listings": {k or "/": [{kk: it[kk] for kk in ("type", "id", "name", "size", "page")} for it in v]
                            for k, v in listings.items()},
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    if manifest_path.exists():  # merge with earlier runs
        old = json.loads(manifest_path.read_text())
        by_path = {f["box_path"]: f for f in old.get("files", [])}
        by_path.update({f["box_path"]: f for f in results})
        manifest["files"] = list(by_path.values())
        old_listings = old.get("folder_listings", {})
        old_listings.update(manifest["folder_listings"])
        manifest["folder_listings"] = old_listings
    manifest_path.write_text(json.dumps(manifest, indent=2))
    print(f"manifest: {manifest_path}")
    return 0 if all(r["status"] in ("ok", "listed only") for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
