#!/usr/bin/env python3
r"""Build the alt-text Word document for the RSI revision (round 1).

The decision letter asks for "a Microsoft Word document with alt text for the
figures and tables, uploaded with the revision". The AIP author instructions
(paper/template/rsi/aip-author-instructions-2026-07-02.txt, "Providing Alt
Text") ask for a separate document that calls out and numbers each element
("Figure 1: ...", "Table 1: ..."). For supplementary material, the alt text
also sits under each figure and table caption in the SI file.

Sources
  Main text  MAIN_TEXT_ALT_TEXT below, keyed by the \label of each figure in
             real_person_paper.tex. At run time the labels in the .tex file
             must match the keys, in order, or the script stops.
  SI         the \alttext{...} under each caption in SI.tex, read at run time
             so that SI edits are picked up. Figures and tables are numbered
             S1, S2, ... in order of appearance (separate counters). The
             script stops if an SI figure or table has no alt text.

Output
  paper/review-round-1/alt_text.docx: title, manuscript title, a short note,
  then "Main text" (Figure 1 ...) and "Supplementary material" (SI figures
  first, then SI tables, each in numerical order). The same text is printed
  to stdout, with word counts (flagged outside 20-60 words; AIP asks for
  about 25-50) and advisory style checks. After saving, the script re-reads
  the .docx and checks that every entry is present.

Usage (from the repository root; needs python-docx):
  python3 paper/review-round-1/alt_text/make_alt_text_docx.py
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from docx import Document
from docx.shared import RGBColor

HERE = Path(__file__).resolve().parent
PAPER_DIR = HERE.parents[1]
REPO_DIR = PAPER_DIR.parent

DOC_TITLE = "Alt text for figures and tables"
WORD_RANGE = (20, 60)  # flagged outside this range; AIP asks for about 25-50

# Main-text alt text, keyed by the \label of each figure (or table) in
# real_person_paper.tex, in manuscript order (dicts keep insertion order; the
# script checks the order against the .tex file). Style follows AIP: one or
# two plain sentences that name the kind of graphic and summarize its point,
# units spelled out, no file names, no opinions. Every furnace temperature is
# "pyrometer-indicated" (authors' requirement).
MAIN_TEXT_ALT_TEXT: dict[str, str] = {
    "fig:overview": (
        "Schematic of the annealing system and a labeled photograph of the "
        "assembled furnace during a run. A generator-driven, liquid-cooled "
        "induction coil surrounds a vertical quartz-tube vacuum chamber, with "
        "the pyrometer sighting down its axis from above and the turbopumping "
        "station, vacuum gauge, relief valve, and argon vent valve attached."
    ),
    "fig:crucible": (
        "Photographs of the two-piece graphite crucible, disassembled and at "
        "three stages of loading. The specimen sits between two alumina discs "
        "in the crucible body, the graphite lid fits on top, and a sapphire "
        "window covers the lid's central bore, through which the pyrometer "
        "views the upper alumina disc."
    ),
    "fig:kikuchi": (
        "Raw electron backscatter diffraction pattern, also called a Kikuchi "
        "pattern, from furnace-annealed nickel that received no grinding, "
        "polishing, or etching, saved at the low resolution used for "
        "orientation mapping. The intersecting diffraction bands and zone axes "
        "are resolved and index to the nickel crystal lattice."
    ),
    "fig:ebsd": (
        "Two electron backscatter diffraction orientation maps of "
        "furnace-annealed nickel that received no surface preparation, with "
        "color indicating crystal orientation. A square area of one specimen "
        "and a circular unmasked area of a second specimen each resolve "
        "hundreds of indexed grains."
    ),
    "fig:grooving": (
        "Three scanning electron micrographs, at increasing magnification, of "
        "the edge and top surface of a nickel sheet after a 12-hour anneal at "
        "a pyrometer-indicated 1200 degrees Celsius, without polishing or "
        "etching. Thermal grooves outline the grains, and several grain "
        "boundaries run through the full sheet thickness."
    ),
    "fig:microstructure": (
        "Optical micrograph of a nickel specimen after a 20-hour anneal at a "
        "pyrometer-indicated 1300 degrees Celsius under flowing argon. Without "
        "any etching, bright thermal grooves outline the complete network of "
        "equiaxed grains across the field of view."
    ),
    # Fig. 7's caption and grain sizes are being revised, so this entry
    # deliberately states no grain sizes. Revisit it if panels are added.
    "fig:graingrowth": (
        "Optical micrograph of yttria-stabilized zirconia after the 45-minute "
        "anneal at a pyrometer-indicated 2500 degrees Celsius. Equiaxed grains "
        "are outlined by bright boundaries, and the operator's red measurement "
        "lines and a scale bar are overlaid."
    ),
    "fig:ysz-stack": (
        "Cross-sectional schematic of the sample assembly for ceramic anneals "
        "in the quartz-tube chamber. Inside the coil, a yttria-stabilized "
        "zirconia specimen sits between two tantalum susceptor blocks, which "
        "rest on a boron nitride diffusion barrier that separates them from "
        "the alumina support tube below."
    ),
}


class AltTextError(Exception):
    """A problem that stops the build (reported without a traceback)."""


WARNINGS: list[str] = []


@dataclass
class Element:
    """One figure or table environment in a .tex file."""

    kind: str  # "Figure" or "Table"
    env: str  # LaTeX environment name
    label: str | None
    line: int  # line of \begin{...}
    start: int  # offset of \begin{...}
    end: int  # offset just past \end{...}
    number: str = ""  # "1", "I", "S3", ...
    alt_latex: str = ""
    text: str = ""  # plain-text alt text

    @property
    def name(self) -> str:
        return f"{self.kind} {self.number}"


# --------------------------------------------------------------------------
# Reading LaTeX structure
# --------------------------------------------------------------------------

# Marks a line that ended in a % comment. TeX joins such a line to the next
# one without a space; the marker keeps line numbers intact meanwhile.
JOIN = "\x00"

BEGIN_RE = re.compile(r"\\begin\s*\{(figure\*?|table\*?|longtable\*?)\}")
LABEL_RE = re.compile(r"\\label\s*\{([^{}]*)\}")
CAPTION_RE = re.compile(r"\\caption(?![A-Za-z])")
ALT_RE = re.compile(r"\\alttext(?![A-Za-z])")
# Text allowed between \end{longtable} and its \alttext: white space, the
# closing brace of a font-size group, and stripped comments.
AFTER_ENV_ALT_RE = re.compile(r"[\s\x00}]*\\alttext(?![A-Za-z])")


def read_tex(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise AltTextError(f"cannot read {path}: {exc}") from exc


def strip_comments(tex: str) -> str:
    """Remove % comments (but not \\%), keeping the number of lines."""
    lines = tex.split("\n")
    for k, line in enumerate(lines):
        i = 0
        while i < len(line):
            if line[i] == "\\":
                i += 2
                continue
            if line[i] == "%":
                lines[k] = line[:i] + JOIN
                break
            i += 1
    return "\n".join(lines)


def line_of(tex: str, pos: int) -> int:
    return tex.count("\n", 0, pos) + 1


def document_start(tex: str, path: Path) -> int:
    m = re.search(r"\\begin\s*\{document\}", tex)
    if not m:
        raise AltTextError(f"{path.name}: no \\begin{{document}}")
    return m.end()


def read_group(s: str, i: int, where: str) -> tuple[str, int]:
    """Return the brace-balanced group starting at s[i] (after white space)
    and the offset just past its closing brace."""
    n = len(s)
    while i < n and s[i] in " \t\n" + JOIN:
        i += 1
    if i >= n or s[i] != "{":
        raise AltTextError(f"{where}: expected '{{' after a macro")
    depth = 0
    j = i
    while j < n:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1 : j], j + 1
        j += 1
    raise AltTextError(f"{where}: unbalanced braces")


def find_elements(tex: str, start: int, path: Path) -> list[Element]:
    """Figure/table/longtable environments after `start`, in order."""
    elements: list[Element] = []
    pos = start
    while True:
        m = BEGIN_RE.search(tex, pos)
        if not m:
            return elements
        env = m.group(1)
        line = line_of(tex, m.start())
        pair = re.compile(r"\\(begin|end)\s*\{" + re.escape(env) + r"\}")
        depth, end_start, end = 0, -1, -1
        for mm in pair.finditer(tex, m.start()):
            depth += 1 if mm.group(1) == "begin" else -1
            if depth == 0:
                end_start, end = mm.start(), mm.end()
                break
        if end < 0:
            raise AltTextError(f"{path.name} line {line}: \\begin{{{env}}} is never closed")
        body = tex[m.end() : end_start]
        labels = LABEL_RE.findall(body)
        kind = "Figure" if env.startswith("figure") else "Table"
        if not CAPTION_RE.search(body):
            raise AltTextError(
                f"{path.name} line {line}: {kind.lower()} environment without "
                "\\caption, so the numbering here would not match the PDF"
            )
        elements.append(
            Element(kind, env, labels[0] if labels else None, line, m.start(), end)
        )
        pos = end


def roman(n: int) -> str:
    out = ""
    for value, numeral in (
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
        (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
        (5, "V"), (4, "IV"), (1, "I"),
    ):
        while n >= value:
            out += numeral
            n -= value
    return out


def si_reference_numbers(tex: str, start: int, elements: list[Element]) -> dict[str, str]:
    """Map SI labels to what \\ref prints: S-numbers for figures and tables,
    S<Roman>[.<letter>] for sections (SI.tex redefines \\thesection and
    \\thesubsection that way)."""
    refs = {e.label: e.number for e in elements if e.label}
    spans = [(e.start, e.end) for e in elements]
    token = re.compile(
        r"\\(section|subsection)(\*?)\s*(?:\[[^\]]*\])?\s*\{|\\label\s*\{([^{}]*)\}"
    )
    sec = sub = 0
    current: str | None = None
    for m in token.finditer(tex, start):
        if any(a <= m.start() < b for a, b in spans):
            continue
        kind, star, label = m.group(1), m.group(2), m.group(3)
        if kind == "section" and not star:
            sec, sub = sec + 1, 0
            current = f"S{roman(sec)}"
        elif kind == "subsection" and not star:
            sub += 1
            current = f"S{roman(sec)}.{chr(ord('A') + sub - 1)}"
        elif label is not None and current is not None:
            refs.setdefault(label, current)
    return refs


# --------------------------------------------------------------------------
# LaTeX -> plain Unicode text
# --------------------------------------------------------------------------

CONTROL_SYMBOLS = {  # backslash + one non-letter
    ",": " ", ";": " ", ":": " ", " ": " ", "\n": " ", "\t": " ",
    "!": "", "/": "", "-": "", "@": "",
    "%": "%", "$": "$", "&": "&", "#": "#", "_": "_", "{": "{", "}": "}",
}
WORD_MACROS = {  # control words without arguments
    "dC": " °C",  # SI.tex: \newcommand{\dC}{\,$^{\circ}$C}
    "um": " µm",  # SI.tex: \newcommand{\um}{\,\textmu m}
    "celsius": "°C", "degree": "°", "textdegree": "°", "textmu": "µ",
    "textpm": "±", "texttimes": "×", "textendash": "–", "textemdash": "—",
    "textasciitilde": "~", "ldots": "…", "dots": "…",
    "pm": "±", "mp": "∓", "times": "×", "cdot": "·", "circ": "°",
    "leq": "≤", "le": "≤", "geq": "≥", "ge": "≥", "neq": "≠", "approx": "≈",
    "sim": "~", "propto": "∝", "infty": "∞", "prime": "′",
    "rightarrow": "→", "to": "→", "leftarrow": "←", "leftrightarrow": "↔",
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "Delta": "Δ",
    "epsilon": "ε", "varepsilon": "ε", "theta": "θ", "lambda": "λ",
    "mu": "μ", "nu": "ν", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ",
    "phi": "φ", "omega": "ω", "Omega": "Ω",
    "quad": " ", "qquad": " ", "left": "", "right": "",
}
# In math mode these get spaces around them, as TeX typesets them
# (a binary operator only when it follows an operand: "931 ± 24" but "±1").
MATH_BINARY = {"pm", "mp", "times", "cdot"}
MATH_RELATION = {"leq", "le", "geq", "ge", "neq", "approx", "sim", "propto",
                 "rightarrow", "to", "leftarrow", "leftrightarrow"}
KEEP_ARG = {  # \cmd{x} -> x
    "textit", "emph", "textbf", "texttt", "textrm", "textsf", "textsc",
    "textup", "textmd", "textnormal", "mbox", "text", "mathrm", "mathit",
    "mathbf", "mathsf", "mathtt", "operatorname", "ensuremath",
}
DROP_ARG = {"cite", "citep", "citet", "label", "todo", "index"}
LINK_TEXT = {"href", "runlog", "repoblob", "repotree"}  # \cmd{target}{text} -> text
VERBATIM_ARG = {"url", "nolinkurl"}
REF_MACROS = {"ref", "autoref", "cref", "Cref"}

_SUP = dict(zip("0123456789+-−=()ni°", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿⁱ°"))
_SUB = dict(zip("0123456789+-−=()", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎"))


def _script(text: str, table: dict[str, str], marker: str) -> str:
    text = text.strip()
    if text and all(ch in table for ch in text):
        return "".join(table[ch] for ch in text)
    return marker + (text if len(text) == 1 else f"({text})")


def _math_token(s: str, i: int, refs: dict[str, str], where: str) -> tuple[str, int]:
    """The argument of ^ or _ in math mode, converted."""
    while i < len(s) and s[i] in " \t\n":
        i += 1
    if i >= len(s):
        raise AltTextError(f"{where}: ^ or _ without an argument")
    if s[i] == "{":
        arg, j = read_group(s, i, where)
        return _convert(arg, refs, where, math=True), j
    if s[i] == "\\":
        m = re.compile(r"\\([A-Za-z]+|.)").match(s, i)
        return _convert(m.group(0), refs, where, math=True), m.end()
    return s[i], i + 1


def _convert(s: str, refs: dict[str, str], where: str, math: bool) -> str:
    out: list[str] = []
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c == "\\":
            if i + 1 >= n:
                raise AltTextError(f"{where}: stray backslash")
            nxt = s[i + 1]
            if not nxt.isalpha():  # control symbol
                i += 2
                if nxt == "\\":  # line break \\ or \\[2pt]
                    out.append(" ")
                    if i < n and s[i] == "[":
                        i = s.index("]", i) + 1
                elif nxt in CONTROL_SYMBOLS:
                    out.append(CONTROL_SYMBOLS[nxt])
                else:
                    raise AltTextError(f"{where}: unsupported LaTeX control symbol \\{nxt}")
                continue
            m = re.compile(r"[A-Za-z]+").match(s, i + 1)
            name, i = m.group(0), m.end()
            while i < n and s[i] in " \t\n":  # TeX skips spaces after a control word
                i += 1
            if name in WORD_MACROS:
                symbol = WORD_MACROS[name]
                left = "".join(out).rstrip()
                if math and (name in MATH_RELATION or (
                        name in MATH_BINARY and left and (left[-1].isalnum() or left[-1] in ")]"))):
                    symbol = f" {symbol} "
                out.append(symbol)
                if s.startswith("{}", i):
                    i += 2
            elif name in KEEP_ARG:
                arg, i = read_group(s, i, where)
                out.append(_convert(arg, refs, where, math))
            elif name in ("textsuperscript", "textsubscript"):
                arg, i = read_group(s, i, where)
                arg = _convert(arg, refs, where, math)
                out.append(_script(arg, _SUP, "^") if name == "textsuperscript"
                           else _script(arg, _SUB, "_"))
            elif name in DROP_ARG:
                _, i = read_group(s, i, where)
            elif name in LINK_TEXT:
                _, i = read_group(s, i, where)
                arg, i = read_group(s, i, where)
                out.append(_convert(arg, refs, where, math))
            elif name in VERBATIM_ARG:
                arg, i = read_group(s, i, where)
                out.append(arg.replace("\\%", "%"))
            elif name in REF_MACROS:
                arg, i = read_group(s, i, where)
                if arg in refs:
                    out.append(refs[arg])
                else:
                    WARNINGS.append(
                        f"{where}: \\{name}{{{arg}}} is not an SI figure, table, "
                        "or section label; dropped"
                    )
            else:
                raise AltTextError(
                    f"{where}: unsupported LaTeX macro \\{name}; add a rule for "
                    "it in the LaTeX-to-text tables of this script"
                )
            continue
        if c == "{":
            arg, i = read_group(s, i, where)
            out.append(_convert(arg, refs, where, math))
            continue
        if c == "}":
            raise AltTextError(f"{where}: unbalanced '}}'")
        if c == "$" and not math:
            j = i + 1
            while j < n and s[j] != "$":
                j += 2 if s[j] == "\\" else 1
            if j >= n:
                raise AltTextError(f"{where}: unbalanced $")
            out.append(_convert(s[i + 1 : j], refs, where, math=True))
            i = j + 1
            continue
        if c == "~":
            out.append(" ")
            i += 1
            continue
        if math and c in "^_":
            arg, i = _math_token(s, i + 1, refs, where)
            out.append(_script(arg, _SUP, "^") if c == "^" else _script(arg, _SUB, "_"))
            continue
        if not math:
            for seq, rep in (("---", "—"), ("--", "–"), ("``", "“"), ("''", "”"), ("`", "‘")):
                if s.startswith(seq, i):
                    out.append(rep)
                    i += len(seq)
                    break
            else:
                if c in "^_&#$":
                    raise AltTextError(f"{where}: unexpected '{c}' in text")
                out.append(c)
                i += 1
            continue
        out.append(c)
        i += 1
    return "".join(out)


def latex_to_text(src: str, refs: dict[str, str], where: str) -> str:
    src = re.sub(JOIN + r"\n[ \t]*", "", src).replace(JOIN, "")
    text = _convert(src, refs, where, math=False)
    text = re.sub(r"\s+", " ", text).strip()
    return re.sub(r" +([,.;:])", r"\1", text)


# --------------------------------------------------------------------------
# Main text and SI
# --------------------------------------------------------------------------

def load_main(path: Path) -> tuple[str, list[Element]]:
    tex = strip_comments(read_tex(path))
    start = document_start(tex, path)
    m = re.compile(r"\\title\s*(?:\[[^\]]*\])?(?=\s*\{)").search(tex)
    if not m:
        raise AltTextError(f"{path.name}: no \\title{{...}}")
    title_src, _ = read_group(tex, m.end(), f"{path.name} \\title")
    title = latex_to_text(title_src, {}, f"{path.name} \\title")

    elements = find_elements(tex, start, path)
    n_fig = n_tab = 0
    for e in elements:
        if e.kind == "Figure":
            n_fig += 1
            e.number = str(n_fig)
        else:  # REVTeX numbers RSI tables I, II, ...
            n_tab += 1
            e.number = roman(n_tab)
        if not e.label:
            raise AltTextError(
                f"{path.name} line {e.line}: {e.name} has no \\label, so it "
                "cannot be matched to MAIN_TEXT_ALT_TEXT"
            )

    found = [e.label for e in elements]
    expected = list(MAIN_TEXT_ALT_TEXT)
    if found != expected:
        rows = [f"  {'No.':<4} {'in ' + path.name:<34} in MAIN_TEXT_ALT_TEXT"]
        for k in range(max(len(found), len(expected))):
            a = found[k] if k < len(found) else "(none)"
            b = expected[k] if k < len(expected) else "(none)"
            rows.append(f"  {k + 1:<4} {a:<34} {b}" + ("" if a == b else "   <-- differs"))
        raise AltTextError(
            "the figure/table labels in the main text do not match "
            "MAIN_TEXT_ALT_TEXT (a figure or table was added, removed, "
            "relabeled, or reordered):\n" + "\n".join(rows) + "\nUpdate "
            "MAIN_TEXT_ALT_TEXT in this script to follow the manuscript."
        )
    for e in elements:
        e.text = re.sub(r"\s+", " ", MAIN_TEXT_ALT_TEXT[e.label]).strip()
        if not e.text:
            raise AltTextError(f"MAIN_TEXT_ALT_TEXT[{e.label!r}] is empty")
    return title, elements


def load_si(path: Path) -> list[Element]:
    tex = strip_comments(read_tex(path))
    start = document_start(tex, path)
    elements = find_elements(tex, start, path)
    n_fig = n_tab = 0
    for e in elements:
        if e.kind == "Figure":
            n_fig += 1
            e.number = f"S{n_fig}"
        else:  # table and longtable share LaTeX's table counter
            n_tab += 1
            e.number = f"S{n_tab}"
    refs = si_reference_numbers(tex, start, elements)

    alts = list(ALT_RE.finditer(tex, start))
    used: set[int] = set()
    for e in elements:
        tag = f"{path.name} line {e.line}: {e.name} ({e.label or 'no label'})"
        inside = [a for a in alts if e.start <= a.start() < e.end]
        if len(inside) > 1:
            raise AltTextError(f"{tag} has {len(inside)} \\alttext macros; expected one")
        if inside:
            alt = inside[0]
            caption = CAPTION_RE.search(tex, e.start, e.end)
            if alt.start() < caption.start():
                WARNINGS.append(f"{tag}: \\alttext sits above the caption, not under it")
        else:
            follow = AFTER_ENV_ALT_RE.match(tex, e.end)
            alt = None
            if follow:
                alt = next(a for a in alts if a.end() == follow.end())
                if not e.env.startswith("longtable"):  # a float: would print elsewhere
                    raise AltTextError(
                        f"{tag}: its \\alttext follows \\end{{{e.env}}}, so it "
                        "will not print under the caption; move it inside"
                    )
            if alt is None:
                raise AltTextError(f"{tag} has no \\alttext{{...}} under its caption")
        used.add(alt.start())
        where = f"{path.name} line {line_of(tex, alt.start())} ({e.name} alt text)"
        e.alt_latex, _ = read_group(tex, alt.end(), where)
        e.text = latex_to_text(e.alt_latex, refs, where)
        if not e.text:
            raise AltTextError(f"{where} is empty")

    orphans = [line_of(tex, a.start()) for a in alts if a.start() not in used]
    if orphans:
        raise AltTextError(
            f"{path.name}: \\alttext at line(s) {', '.join(map(str, orphans))} "
            "does not belong to any figure or table"
        )
    return elements


# --------------------------------------------------------------------------
# Checks, output, and the Word document
# --------------------------------------------------------------------------

def word_count(text: str) -> int:
    return sum(1 for token in text.split() if re.search(r"\w", token))


def style_flags(text: str) -> list[str]:
    """Advisory checks against the AIP alt-text guidance."""
    flags = []
    if re.match(r"(?i)(an? )?(image|figure|picture|photo|graphic) of\b", text):
        flags.append('starts with "image of" or "figure of"')
    if re.match(r"(?i)table of\b", text):
        flags.append('starts with "Table of" (AIP: only for a specific type of table)')
    if re.search(r"(?i)https?://|www\.|\.(png|jpe?g|pdf|tex|xlsx|lvm|fig|docx|pptx|step)\b", text):
        flags.append("contains a URL or file name")
    if re.search(r"[°µμ±×%≤≥]", text):
        flags.append("contains unit or math symbols (AIP style spells them out)")
    if re.search(r"(?i)\bdegrees? Celsius\b", text) and "pyrometer" not in text.lower():
        flags.append('gives a temperature without "pyrometer-indicated"')
    if not text.endswith("."):
        flags.append("does not end with a period")
    return flags


Paragraph = tuple[str, str, str]  # (style, bold lead-in or "", body)


def full_text(paragraph: Paragraph) -> str:
    _, lead, body = paragraph
    return f"{lead} {body}" if lead else body


def build_paragraphs(title: str, main: list[Element], si: list[Element]) -> list[Paragraph]:
    """Every paragraph of the document, in order."""
    n_fig = sum(e.kind == "Figure" for e in main)
    n_tab = sum(e.kind == "Table" for e in main)
    tables = "no tables" if n_tab == 0 else f"{n_tab} table" + ("s" if n_tab > 1 else "")
    note = (
        f"The main text has {n_fig} figures and {tables}. The alt text for the "
        "supplementary material is also printed under each figure and table "
        "caption in SI.pdf. Supplementary entries are listed figures first, "
        "then tables."
    )
    paragraphs: list[Paragraph] = [
        ("Title", "", DOC_TITLE),
        ("Normal", "Manuscript:", title),
        ("Normal", "", note),
        ("Heading 1", "", "Main text"),
    ]
    paragraphs += [("Normal", f"{e.name}:", e.text) for e in main]
    paragraphs.append(("Heading 1", "", "Supplementary material"))
    paragraphs += [("Normal", f"{e.name}:", e.text) for e in si]
    return paragraphs


def write_docx(path: Path, title: str, paragraphs: list[Paragraph]) -> None:
    doc = Document()
    for style in ("Title", "Heading 1"):
        doc.styles[style].font.color.rgb = RGBColor(0, 0, 0)
    props = doc.core_properties
    props.title = DOC_TITLE
    props.subject = title
    props.author = ""
    props.last_modified_by = ""
    props.comments = ""
    props.language = "en-US"
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, microsecond=0)
    props.created = props.modified = now
    props.revision = 1

    for style, lead, body in paragraphs:
        if style == "Title":
            doc.add_heading(body, level=0)
        elif style == "Heading 1":
            doc.add_heading(body, level=1)
        else:
            p = doc.add_paragraph()
            if lead:  # "Manuscript:" or the element name, e.g. "Figure S3:"
                p.add_run(lead).bold = True
                p.add_run(f" {body}")
            else:
                p.add_run(body)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(path))


def verify_docx(path: Path, paragraphs: list[Paragraph]) -> None:
    """Re-read the saved file and check every paragraph, style, and bold label."""
    doc = Document(str(path))
    got = [(p.style.name, p.text) for p in doc.paragraphs]
    want = [(para[0], full_text(para)) for para in paragraphs]
    if got != want:
        missing = [t for _, t in want if t not in {g for _, g in got}]
        raise AltTextError(
            f"{path} does not contain the expected paragraphs"
            + (f"; missing: {missing[0][:60]}..." if missing else "")
        )
    for p, (_, lead, _) in zip(doc.paragraphs, paragraphs):
        if lead and not (p.runs and p.runs[0].text == lead and p.runs[0].bold):
            raise AltTextError(f"{path}: {lead!r} is not a bold lead-in")


def rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_DIR))
    except ValueError:
        return str(path)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--main-tex", type=Path, default=PAPER_DIR / "real_person_paper.tex")
    ap.add_argument("--si-tex", type=Path, default=PAPER_DIR / "SI.tex")
    ap.add_argument("--out", type=Path, default=PAPER_DIR / "review-round-1" / "alt_text.docx")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        title, main_elements = load_main(args.main_tex)
        si_elements = load_si(args.si_tex)
        si_ordered = [e for e in si_elements if e.kind == "Figure"] + [
            e for e in si_elements if e.kind == "Table"
        ]
        paragraphs = build_paragraphs(title, main_elements, si_ordered)
        write_docx(args.out, title, paragraphs)
        verify_docx(args.out, paragraphs)
    except AltTextError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    # Plain-text copy of the document.
    for para in paragraphs:
        text = full_text(para)
        if para[0].startswith("Heading"):
            print()
        print(text)
        if para[0] == "Title":
            print("=" * len(text))

    entries = main_elements + si_ordered
    lo, hi = WORD_RANGE
    print(f"\nWord counts (AIP asks for about 25-50 words; flagged outside {lo}-{hi})")
    outside = 0
    for e in entries:
        n = word_count(e.text)
        flag = "" if lo <= n <= hi else f"   <-- outside {lo}-{hi}"
        outside += bool(flag)
        print(f"  {e.name:<11} {n:>3}  {e.label or ''}{flag}")

    print("\nStyle checks (advisory)")
    any_flag = False
    for e in entries:
        for flag in style_flags(e.text):
            any_flag = True
            print(f"  {e.name}: {flag}")
    if not any_flag:
        print("  none")
    for warning in WARNINGS:
        print(f"WARNING: {warning}", file=sys.stderr)

    print(
        f"\nWrote {rel(args.out)}: {len(main_elements)} main-text and "
        f"{len(si_ordered)} supplementary entries "
        f"({sum(e.kind == 'Figure' for e in si_ordered)} figures, "
        f"{sum(e.kind == 'Table' for e in si_ordered)} tables); "
        f"{outside} outside {lo}-{hi} words. Re-read and verified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
