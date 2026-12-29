#!/usr/bin/env bash
# Extract the two YSZ micrographs from the laboratory summary at full
# resolution (pdfimages from poppler-utils; no resampling).
#
#   PDF page 13: 2000 C / 24 h, 31 Jan 2024, 2048 x 1536 px, 50 um scale bar
#   PDF page 14: 2500 C / 45 min, 11 Mar 2024, 1920 x 1440 px, 100 um scale bar
#
# The page numbers are PDF page numbers (the summary's own footer numbers
# are one lower). Writes work/p13.png and work/p14.png next to this folder
# and prints their SHA-256. work/ is not committed; rerun this script to
# recreate it.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$here/.." && pwd)"
repo="$(cd "$root/../../.." && pwd)"
pdf="$repo/Grain Growth Summary.pdf"
mkdir -p "$root/work"
tmp="$(mktemp -d)"
pdfimages -png -f 13 -l 13 "$pdf" "$tmp/p13"
pdfimages -png -f 14 -l 14 "$pdf" "$tmp/p14"
mv "$tmp/p13-000.png" "$root/work/p13.png"
mv "$tmp/p14-000.png" "$root/work/p14.png"
rm -rf "$tmp"
sha256sum "$pdf" "$root/work/p13.png" "$root/work/p14.png"
