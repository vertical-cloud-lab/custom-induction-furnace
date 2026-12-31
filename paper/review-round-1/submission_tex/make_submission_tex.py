#!/usr/bin/env python3
"""Build a comment-free LaTeX source package of the manuscript for submission.

Journal requirement (AIP/RSI revised-manuscript upload): the LaTeX source
goes to the journal, so it must not carry internal comments or draft notes.
This script never edits paper/real_person_paper.tex; it writes a cleaned copy.

What is removed:
  * every comment (full comment lines are dropped; a trailing comment keeps
    only its '%' so that line-end spacing, and thus the PDF, is unchanged);
  * every \\todo{...} call, the \\ifdraftnotes ... \\fi status box, and the
    \\todo / \\ifdraftnotes definitions (the real build prints none of them);
  * comment lines and uncited entries from references.bib (only the entries
    the manuscript cites are kept, in their original form).

The package (paper/review-round-1/submission_tex/package/) holds the cleaned
.tex, the cleaned .bib, the .bbl produced from it, and the figures the
manuscript includes. compare_pdfs() then builds the package and checks it
against paper/real_person_paper.pdf page by page (text and rendered pixels).

Usage (repository root, after `make -C paper real`):
    python3 paper/review-round-1/submission_tex/make_submission_tex.py
Requires pdflatex/bibtex (revtex4-2) and poppler-utils (pdftotext, pdftoppm,
pdfimages, pdffonts); the pixel comparison uses Pillow if available.
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAPER = ROOT / "paper"
OUT = pathlib.Path(__file__).resolve().parent / "package"
MAIN = "real_person_paper"


def comment_start(line):
    """Index of the first unescaped '%' in line, or -1."""
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\":
            i += 2  # skip the escaped character (handles \\% and \%)
            continue
        if c == "%":
            return i
        i += 1
    return -1


def matching_brace(s, i):
    """Index of the brace closing the one at s[i] == '{'."""
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise ValueError("unbalanced braces after position %d" % i)


def remove_todos(text):
    out = text
    removed = []
    while True:
        k = out.find("\\todo{")
        if k < 0:
            break
        end = matching_brace(out, k + len("\\todo"))
        removed.append(out[k + 6:end])
        line_start = out.rfind("\n", 0, k) + 1
        line_end = out.find("\n", end)
        line_end = len(out) if line_end < 0 else line_end
        before = out[line_start:k]
        after = out[end + 1:line_end]
        if before.strip() == "" and after.strip() == "":
            # Whole-line note. In the real build the newline after its closing
            # brace gives a space; a '%' ending the previous line (put there to
            # keep the draft note tight) must go, so that space survives.
            prev_end = line_start - 1
            prev_start = out.rfind("\n", 0, prev_end) + 1
            prev = out[prev_start:prev_end]
            c = comment_start(prev)
            if c > 0 and prev[:c].strip():
                out = out[:prev_start] + prev[:c] + "\n" + out[line_end + 1:]
            else:
                out = out[:line_start] + out[line_end + 1:]
        elif after.strip() == "":
            # Note at the end of a line: drop it with the space before it.
            out = out[:k].rstrip(" ") + out[end + 1:]
        else:
            out = out[:k] + out[end + 1:]
    return out, removed


def strip_comments(text):
    lines = []
    for line in text.split("\n"):
        c = comment_start(line)
        if c < 0:
            lines.append(line)
        elif line[:c].strip() == "":
            continue  # full comment line: drop it
        else:
            lines.append(line[:c + 1])  # keep the bare '%'
    return "\n".join(lines)


def clean_tex(src):
    text = src
    # Draft-only status box shown with \DRAFTNOTES.
    text, n = re.subn(r"\n\\ifdraftnotes\n.*?\n\\fi\n", "\n", text, flags=re.S)
    assert n == 1, n
    text, removed = remove_todos(text)
    for pat in (r"\\newif\\ifdraftnotes\n",
                r"\\ifdefined\\DRAFTNOTES\\draftnotestrue\\fi\n",
                r"\\newcommand\{\\todo\}\[1\]\{[^\n]*\}\n"):
        text, n = re.subn(pat, "", text)
        assert n == 1, pat
    text = strip_comments(text)
    text = re.sub(r"\n{3,}", "\n\n", text)  # blank-line runs = one \par
    assert "\\todo" not in text and "draftnotes" not in text.lower()
    return text, removed


def bib_entries(bib):
    """Map key -> full entry text for every @type{key, ...} entry."""
    entries = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", bib):
        if m.group(1).lower() in ("comment", "preamble", "string"):
            continue
        start = m.start()
        end = matching_brace(bib, bib.index("{", start))
        entries[m.group(2)] = bib[start:end + 1]
    return entries


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def compare_pdfs(a, b, workdir):
    import hashlib
    report = {}
    pages = []
    for pdf in (a, b):
        info = run(["pdfinfo", str(pdf)], workdir).stdout
        pages.append(int(re.search(r"Pages:\s+(\d+)", info).group(1)))
    report["pages"] = pages
    texts = [run(["pdftotext", str(p), "-"], workdir).stdout for p in (a, b)]
    report["text_identical"] = texts[0] == texts[1]
    shots = []
    for tag, pdf in (("a", a), ("b", b)):
        run(["pdftoppm", "-r", "60", "-png", str(pdf), str(workdir / tag)], workdir)
        shots.append(sorted(workdir.glob(tag + "-*.png")))
    report["pixel_identical_pages"] = [
        hashlib.sha256(x.read_bytes()).hexdigest() == hashlib.sha256(y.read_bytes()).hexdigest()
        for x, y in zip(*shots)]
    imgs = [run(["pdfimages", "-list", str(p)], workdir).stdout.splitlines()[2:] for p in (a, b)]
    report["embedded_images"] = [len(i) for i in imgs]
    report["image_pages_b"] = sorted({int(l.split()[0]) for l in imgs[1]})
    fonts = run(["pdffonts", str(b)], workdir).stdout.splitlines()[2:]
    report["fonts_not_embedded_b"] = [l for l in fonts if l.split()[-5] != "yes"]
    return report


def main():
    src = (PAPER / f"{MAIN}.tex").read_text()
    clean, removed = clean_tex(src)
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "figures").mkdir(parents=True)
    (OUT / f"{MAIN}.tex").write_text(clean)
    figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", clean)
    for f in figs:
        shutil.copy2(PAPER / "figures" / f, OUT / "figures" / f)
    aux = (PAPER / f"{MAIN}.aux").read_text()
    keys = []
    for group in re.findall(r"\\citation\{([^}]*)\}", aux):
        for k in group.split(","):
            k = k.strip()
            # REVTeX's own control entries live in the auto-generated
            # real_person_paperNotes.bib, not in references.bib.
            if k and k not in keys and k not in ("REVTEX42Control", "aip41Control"):
                keys.append(k)
    entries = bib_entries((PAPER / "references.bib").read_text())
    missing = [k for k in keys if k not in entries]
    assert not missing, missing
    assert not any("crossref" in entries[k].lower() for k in keys)
    (OUT / "references.bib").write_text("\n\n".join(entries[k] for k in keys) + "\n")
    # Build the package exactly as the Makefile builds the manuscript.
    for step in (["pdflatex", "-interaction=nonstopmode", f"{MAIN}.tex"],
                 ["bibtex", MAIN],
                 ["pdflatex", "-interaction=nonstopmode", f"{MAIN}.tex"],
                 ["pdflatex", "-interaction=nonstopmode", f"{MAIN}.tex"]):
        run(step, OUT)
    log = (OUT / f"{MAIN}.log").read_text(errors="replace")
    # The cmtt font-shape substitutions also appear in the repository build.
    problems = [l for l in re.findall(r"(?m)^(?:! .*|.*undefined.*)$", log)
                if "Font shape" not in l]
    bbl_same = (OUT / f"{MAIN}.bbl").read_text() == (PAPER / f"{MAIN}.bbl").read_text()
    work = OUT.parent / "compare_tmp"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()
    report = compare_pdfs(PAPER / f"{MAIN}.pdf", OUT / f"{MAIN}.pdf", work)
    shutil.rmtree(work)
    shutil.move(str(OUT / f"{MAIN}.pdf"), str(OUT.parent / "check_build.pdf"))
    for ext in ("aux", "log", "out", "blg"):
        p = OUT / f"{MAIN}.{ext}"
        if p.exists():
            p.unlink()
    for p in OUT.glob(f"{MAIN}Notes.bib"):
        p.unlink()
    print("removed \\todo notes:", len(removed))
    print("figures copied:", len(figs))
    print("cited bib entries kept:", len(keys), "of", len(entries))
    print("bbl identical to the repository build:", bbl_same)
    print("log errors/undefined:", problems or "none")
    for k, v in report.items():
        print(f"{k}: {v}")
    ok = (bbl_same and not problems and report["text_identical"]
          and all(report["pixel_identical_pages"])
          and report["pages"][0] == report["pages"][1]
          and not report["fonts_not_embedded_b"])
    print("SAME PDF (text and 60-dpi pixels, every page):", ok)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
