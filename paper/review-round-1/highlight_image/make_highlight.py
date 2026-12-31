#!/usr/bin/env python3
"""Make the AIP "highlight image" options for the RSI revision upload.

AIP asks for 8.0139 x 6.2739 in at 300 dpi or more, i.e. at least 2404 x 1882
pixels, with no third-party material. This script writes option_1.png and
option_2.png (exactly 2404 x 1882 px, 300 dpi) next to itself from the
authors' original images. The only operations are a 90-degree rotation,
cropping and, for option 1, downsampling. There is no retouching, inpainting
or colour/contrast change, and nothing is upsampled.

Both sources are on the main branch (not on the revision branch):

  option 1  docs/data_log/IFrun041-060/IFrun043_extra/IFrun043_Ni4N5_028_endOfTest.jpg
  option 2  docs/student-work/W2020_Sprint6.pptx, zip member ppt/media/image10.tif
            (the same deck paper/build_grooving_figure.py reads for Fig. 5)

The SHA-256 of each source is checked before processing. See README.md.

Usage (needs Pillow)::

    python -I make_highlight.py --source-root /path/to/checkout/of/main
"""
from __future__ import annotations

import argparse
import hashlib
import io
import struct
import zipfile
from pathlib import Path

from PIL import Image, PngImagePlugin

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]

SIZE = (2404, 1882)  # 8.0139 x 6.2739 in at 300 dpi
# PNG stores resolution as integer pixels per metre: 300 dpi = 11811.02 px/m.
# 11811 px/m reads back as 299.9994 dpi (some tools truncate that to 299), so
# 11812 px/m (300.02 dpi) is written. It displays as 300 dpi and satisfies
# "300 dpi or more".
PX_PER_M = 11812
DPI = PX_PER_M * 0.0254

# Option 1: photograph of the glowing crucible during nickel run IFrun043.
PHOTO = "docs/data_log/IFrun041-060/IFrun043_extra/IFrun043_Ni4N5_028_endOfTest.jpg"
PHOTO_SHA256 = "b79c6dee789d9fb48ddbbc57428ce639ff3ed32d46252b4f48af8efaa181f088"
# Box in the upright 3024 x 4032 frame (after applying EXIF orientation 6).
PHOTO_CROP = (0, 1550, 3024, 3917)  # 3024 x 2367 -> x0.795

# Option 2: SEM image of the as-annealed Ni4N5_053 sheet edge (650x).
DECK = "docs/student-work/W2020_Sprint6.pptx"
DECK_MEMBER = "ppt/media/image10.tif"
SEM_SHA256 = "dd475d7f9337fa0e3e319f861770a1ce2a9de063c4d3cd74c92947ef1ec5e7bb"
SEM_IMAGE_ROWS = 2048  # 3072 x 2048 image; the FEI databar is rows 2048-2187
SEM_CROP = (334, 0, 2738, 1882)  # 2404 x 1882 at 1:1, no resampling


def check_sha256(data: bytes, expected: str, label: str) -> None:
    got = hashlib.sha256(data).hexdigest()
    if got != expected:
        raise SystemExit(f"{label}: SHA-256 {got} does not match {expected}")


def make_option_1(root: Path) -> tuple[Image.Image, bytes | None]:
    data = (root / PHOTO).read_bytes()
    check_sha256(data, PHOTO_SHA256, PHOTO)
    im = Image.open(io.BytesIO(data))
    im.load()
    assert im.size == (4032, 3024) and im.mode == "RGB", (im.size, im.mode)
    icc = im.info.get("icc_profile")  # sRGB IEC61966-2.1, carried over as is
    orientation = im.getexif().get(0x0112)
    assert orientation == 6, orientation
    # EXIF orientation 6 = rotate 90 degrees clockwise to display upright.
    im = im.transpose(Image.Transpose.ROTATE_270)
    assert im.size == (3024, 4032), im.size
    im = im.crop(PHOTO_CROP)
    im = im.resize(SIZE, Image.Resampling.LANCZOS)  # downsample only
    return im, icc


def make_option_2(root: Path) -> Image.Image:
    with zipfile.ZipFile(root / DECK) as zf:
        data = zf.read(DECK_MEMBER)
    check_sha256(data, SEM_SHA256, f"{DECK}:{DECK_MEMBER}")
    im = Image.open(io.BytesIO(data))
    im.load()
    assert im.size == (3072, 2188) and im.mode == "L", (im.size, im.mode)
    assert SEM_CROP[3] <= SEM_IMAGE_ROWS  # databar (logo, scale bar) excluded
    return im.crop(SEM_CROP)  # 1:1, no resampling


def save_png(im: Image.Image, path: Path, source: str, processing: str,
             icc: bytes | None = None) -> None:
    assert im.size == SIZE, im.size
    info = PngImagePlugin.PngInfo()
    info.add_text("Source", source)
    info.add_text("Processing", processing)
    im.save(path, format="PNG", dpi=(DPI, DPI), icc_profile=icc,
            pnginfo=info, optimize=True)


def png_chunks(path: Path) -> list[tuple[bytes, bytes]]:
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    chunks, pos = [], 8
    while pos < len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        chunks.append((ctype, data[pos + 8:pos + 8 + length]))
        pos += 12 + length
    return chunks


def verify(path: Path) -> str:
    with Image.open(path) as im:
        size, mode = im.size, im.mode
    assert size == SIZE, size
    chunks = png_chunks(path)
    phys = [body for ctype, body in chunks if ctype == b"pHYs"]
    assert len(phys) == 1
    px, py, unit = struct.unpack(">IIB", phys[0])
    assert (px, py, unit) == (PX_PER_M, PX_PER_M, 1), (px, py, unit)
    assert not any(ctype == b"eXIf" for ctype, _ in chunks)  # no camera EXIF
    names = ",".join(sorted({c.decode() for c, _ in chunks}))
    return (f"{path.name}: {size[0]} x {size[1]} {mode}, "
            f"{px * 0.0254:.2f} dpi, {path.stat().st_size / 1e6:.1f} MB, "
            f"chunks {names}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--source-root", type=Path, default=REPO_ROOT,
                    help="checkout of the main branch (default: this repo)")
    ap.add_argument("--out-dir", type=Path, default=HERE)
    args = ap.parse_args()
    root = args.source_root.resolve()
    for rel in (PHOTO, DECK):
        if not (root / rel).is_file():
            raise SystemExit(f"missing {root / rel}; pass --source-root "
                             "pointing at a checkout of the main branch")
    args.out_dir.mkdir(parents=True, exist_ok=True)

    im1, icc = make_option_1(root)
    out1 = args.out_dir / "option_1.png"
    save_png(im1, out1, PHOTO,
             "EXIF orientation 6 applied (rotate 90 deg clockwise); crop "
             f"{PHOTO_CROP} of the upright 3024x4032 frame; Lanczos downsample "
             "x0.795 to 2404x1882; source sRGB ICC profile kept; no other "
             "changes", icc)

    im2 = make_option_2(root)
    out2 = args.out_dir / "option_2.png"
    save_png(im2, out2, f"{DECK} member {DECK_MEMBER} (FEI Apreo TIFF)",
             f"crop {SEM_CROP} at 1:1 (no resampling), above the databar; "
             "8-bit grayscale as recorded; no other changes")

    for out in (out1, out2):
        print(verify(out))


if __name__ == "__main__":
    main()
