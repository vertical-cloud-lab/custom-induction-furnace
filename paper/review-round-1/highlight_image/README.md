# Highlight image for the RSI revision (AIP upload form)

**Decision (31 Dec 2026, S. Baird, PR 21, fourth request): upload
[`option_2.png`](option_2.png)**, the SEM image of as-annealed specimen
`Ni4N5_053`. [`option_1.png`](option_1.png) (the crucible at temperature)
stays in this folder for the record but is **not used**. Nothing has been
uploaded by the agent; the file goes in with the revision.

AIP asks for 8.0139 × 6.2739 in at 300 dpi or more, i.e. at least
2404 × 1882 px (about 1.277:1), with no third-party material. Both options are
the authors' own images (a lab photograph of this furnace and an SEM
micrograph of a specimen annealed in it), saved as PNG at exactly
2404 × 1882 px with 300 dpi in the metadata. The only processing is a 90°
rotation, a crop and, for option 1 only, downsampling. There is no generative
AI, inpainting, retouching or colour, brightness or contrast change, and
nothing is upsampled. Both sources are on **main only** (they are not on this
branch).

| | `option_1.png` (not used) | `option_2.png` (**chosen**) |
|---|---|---|
| Shows | Crucible glowing inside the chamber during a 1200 °C nickel anneal | SEM of an as-annealed nickel sheet edge: through-thickness grains, grooved boundaries |
| Source (branch) | `docs/data_log/IFrun041-060/IFrun043_extra/IFrun043_Ni4N5_028_endOfTest.jpg` (main) | `docs/student-work/W2020_Sprint6.pptx` (main), zip member `ppt/media/image10.tif` (slide 8) |
| Source pixels | 4032 × 3024 as stored, EXIF Orientation 6 (3024 × 4032 upright) | 3072 × 2188: a 3072 × 2048 image plus a 140-row FEI databar |
| Rotation | 90° clockwise (applies the camera's EXIF orientation) | none |
| Crop box (left, top, right, bottom) | (0, 1550, 3024, 3917) in the upright frame, i.e. (1550, 0, 3917, 3024) in the stored frame: 3024 × 2367 px | (334, 0, 2738, 1882): 2404 × 1882 px, all above the databar |
| Scale factor | 0.795, **downsampled** (Lanczos): 2404/3024 = 0.79497 across, 1882/2367 = 0.79510 down (0.016 % aspect difference, under 0.3 px over the frame) | 1.000, **no resampling**: pixels identical to the source |
| Colour | 8-bit RGB with the source's sRGB IEC61966-2.1 ICC profile, unadjusted | 8-bit grayscale as recorded, unadjusted |

## Option 1: the crucible at temperature (not used)

**What it shows.** The furnace's graphite crucible (sample assembly) glowing
orange inside the vacuum chamber during the soak of nickel anneal IFrun043
(specimen Ni4N5_028, pyrometer-indicated 1200 °C). It is a lab photograph from
the run log, taken on a Google Pixel 4 at 11:15 on 2020-01-29 (EXIF). The run
notes (`data_log/IFrun041-060/IFrun043_Ni4N5_028_1200C_15h.txt` in the Box
archive, listed in `../melting_evidence/box_fetch_manifest_notes.json`) record
about 15 h at 1200 °C and the run ending at 12:51 that day. The photo is
therefore from late in the soak.

**Why chosen.** It is the only photograph of this furnace at temperature that
is large enough to need no upsampling. The glow reads at thumbnail size, and
nothing in the frame carries a logo, label, nameplate or callout. It is shown
upright, as the camera recorded it.

**Concerns.**
- It is a low-light phone photo, so it looks soft at 100 % zoom. Downsampling makes this less visible.
- Without a caption, viewers may not see what is glowing.
- It dates from the 2019–2020 nickel campaign, which ran on the earlier 10 kW vacuum-tube generator (not in frame). It does not show the 6 kW reference build of Fig. 1(b).

## Option 2: as-annealed nickel (SEM) (chosen)

**What it shows.** A secondary-electron image (FEI Apreo, ETD, 20 kV, 650×,
recorded 2020-03-05 04:38 per the TIFF's FEI metadata) of the edge and top
surface of Ni (4N5) specimen Ni4N5_053. The specimen had the
pyrometer-indicated 1200 °C / 12 h anneal IFrun059 and was then cleaned only
ultrasonically in ethanol, per the slide notes. Grains span the full sheet
thickness, and thermal grooves outline the boundaries on the top surface. The
view is oblique. The pixel size is 103.8 nm, so the crop is 249.5 µm across.
The image comes from the same specimen, session and slide as the panels of
main-text Fig. 5 (`paper/build_grooving_figure.py` reads
`image8/7/9.tif` from this deck). This 650× frame is not itself in the paper.

**Why chosen.** The SEM micrographs of furnace-annealed nickel are the only
specimen images in the repository large enough to crop without upsampling
(3072 × 2048 image area), and this crop needs no resampling at all. Of those
micrographs, this frame shows the paper's grooving result most legibly at small
size.

**Concerns.**
- The image is grayscale.
- The microscope burned a small centre cross (white 1 px lines, about 29 px across) into the image. It sits at (1202, 1024) in `option_2.png`. Every crop that avoids upsampling contains the frame centre, and removing the cross would be retouching, so it stays.
- There is no scale bar, because the FEI databar (logo, scale bar, settings) is cropped off.
- If a frame that appears in the paper is preferred, the Fig. 5(c) source (12,000×) is a drop-in alternative. It is `ppt/media/image9.tif` in the same deck, byte-identical to `docs/SEM/200305_Ni4N5_033,053_sharpie_grooving/Ni4N5_053_grooves/tilt70_middle_TJ_002.tif` on main. To swap it in, set `DECK_MEMBER` to it and `SEM_SHA256 = "0dad24131519be73cdd556aaf7622d9117e966832b3c77a41e8bbda6cfcbe8c5"`. The format and crop are the same, and it also has the centre cross.

## Not delivered

- **EBSD IPF maps (main-text Fig. 4).**
  - Fig. 4(a) uses `docs/SEM/200303_Ni4N5_034_specialHolder1stTry/reg1_IPF.bmp` (1022 × 1024).
  - Fig. 4(b) uses `docs/SEM/200423_Ni4N5_069/IPF.png` (598 × 720). Both are on both branches.
  - The largest IPF export found is `docs/SEM/200423_Ni4N5_069_s2/IPF.bmp` (1093 × 1024, main).
  - Reaching 1882 px in height needs at least 1.84× upsampling even with side padding, and 2.2–2.35× for a full-bleed crop.
  - `paper/figures/fig_ebsd.png` is 1300 × 700, and the repository's PDFs and slide decks hold no larger export.
- **Assembled furnace photo (Fig. 1(b)).**
  - The unannotated versions are portrait: `docs/furnace-photos/furnace-assembled.png` (1200 × 1600, main) and the JPEG embedded in `docs/furnace-photos/assembled-furnace-callouts.pdf` (1392 × 1851, main).
  - A landscape crop needs at least 1.73× upsampling. Fitting the whole photo leaves about 40 % of the width as padding.
  - `paper/figures/fig_furnace_photo*` and `docs/assembled-furnace-with-callouts-v2.jpg` carry the callout labels.
- **Excluded by the source rules.**
  - `docs/lepel furnace pictures/` (main): the Lepel logo and nameplate, the "LEPEL" mark on the oscillator tube, and a Fisher Scientific ruler.
  - `docs/CYSI/GP-15A/` (main): a different 15 kVA unit, its nameplate and a branded tape measure.
  - Photos of the SEM chamber and the profilometer stage.
  - The deck's bench photos, which show branded potentiostats.
- The 2048 × 1536 optical micrographs would need 1.17× upsampling.

## DPI metadata

PNG stores resolution as whole pixels per metre, and 300 dpi is
11 811.02 px/m. The value 11 811 reads back as 299.9994 dpi, which some tools
show as 299. The files therefore store 11 812 px/m (300.02 dpi). This displays
as 300 dpi and meets "300 dpi or more". At 300 dpi, AIP's
8.0139 × 6.2739 in is 2404.17 × 1882.17 px, so 2404 × 1882 is the
whole-pixel size.

## Reproduce

```
/tmp/ana_venv/bin/python -I paper/review-round-1/highlight_image/make_highlight.py --source-root /tmp/main
```

`--source-root` is any checkout of main. It defaults to this repository's
root, which works only where the sources exist. `make_highlight.py`
(Pillow 13.0.0) checks each source's SHA-256 before processing. After writing
both PNGs, it checks:
- the pixel size;
- the `pHYs` chunk;
- that no camera EXIF was carried over.

The output is byte-for-byte reproducible. Each PNG also carries `Source` and
`Processing` text chunks that record the steps above.
