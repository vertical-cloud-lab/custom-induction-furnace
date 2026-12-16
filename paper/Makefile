# Build the Review of Scientific Instruments manuscript.
#
# The manuscript (real_person_paper.tex) uses REVTeX 4.2 with the AIP
# substyles (`aip,rsi` document-class options) — the class behind the official
# AIP Publishing template that RSI recommends. The template files and the
# RSI/AIP author guidelines are mirrored in ./template/rsi/.
#
# This branch carries only the submitted manuscript and SI. The wider
# drafting workspace (paper.tex, the HardwareX archive, and the remaining
# build_*.py figure scripts with their source data) lives on PR #3's branch
# (copilot/vertical-cloud-labattempt-download-docs); see README.md.
#
# Requirements: a LaTeX engine with pdflatex and the revtex4-2 class
# (TeX Live: texlive-publishers; MiKTeX auto-installs).
#
# Usage:
#   make real    # build real_person_paper.pdf
#   make si      # build SI.pdf (the AIP-required separate supplementary-material PDF)
#   make figures # regenerate the figures whose inputs are committed on this branch
#   make draft   # build real_person_paper-draft.pdf with the red \todo{} notes shown
#   make diff    # build review-round-1/real_person_paper-diff.pdf, a latexdiff
#                # tracked-changes PDF against the submitted version (SUBMITTED)
#   make clean   # remove the compiled PDFs and LaTeX aux files

PDFLATEX ?= pdflatex

.PHONY: all real si clean figures draft diff
all: real si

# Regenerate the figures whose inputs are committed on this branch.
# Not included: build_grooving_figure.py (needs docs/student-work/ from PR #3's
# branch) and the two schematic scripts make_ysz_stack_schematic.py /
# add_chamber_stand_schematic.py (need LibreOffice; run them directly).
figures:
	python3 build_power_figures_volts.py
	python3 build_crucible_combined_figure.py
	python3 build_crucible_dimensions_figure.py
	python3 build_ebsd_figure.py
	python3 build_microstructure_figure.py

real: real_person_paper.pdf
real_person_paper.pdf: real_person_paper.tex references.bib
	$(PDFLATEX) -interaction=nonstopmode real_person_paper.tex
	-bibtex real_person_paper
	$(PDFLATEX) -interaction=nonstopmode real_person_paper.tex
	$(PDFLATEX) -interaction=nonstopmode real_person_paper.tex

# Supplementary material: AIP requires SI as a single separate PDF named
# SI.pdf at initial submission (see template/rsi/aip-author-instructions).
si: SI.pdf
SI.pdf: SI.tex
	$(PDFLATEX) -interaction=nonstopmode SI.tex
	$(PDFLATEX) -interaction=nonstopmode SI.tex

# Review-round helpers. \todo{} notes render only when \DRAFTNOTES is defined.
draft: real_person_paper.tex references.bib
	$(PDFLATEX) -interaction=nonstopmode -jobname=real_person_paper-draft "\def\DRAFTNOTES{1}\input{real_person_paper.tex}"
	-bibtex real_person_paper-draft
	$(PDFLATEX) -interaction=nonstopmode -jobname=real_person_paper-draft "\def\DRAFTNOTES{1}\input{real_person_paper.tex}"
	$(PDFLATEX) -interaction=nonstopmode -jobname=real_person_paper-draft "\def\DRAFTNOTES{1}\input{real_person_paper.tex}"

# Commit holding the manuscript as submitted to RSI (head of PR #12's branch).
SUBMITTED ?= a0ac9ef
diff: real_person_paper.tex references.bib
	git show $(SUBMITTED):paper/real_person_paper.tex > real_person_paper-submitted.tex
	latexdiff --type=CFONT real_person_paper-submitted.tex real_person_paper.tex > real_person_paper-diff.tex
	$(PDFLATEX) -interaction=nonstopmode real_person_paper-diff.tex
	-bibtex real_person_paper-diff
	$(PDFLATEX) -interaction=nonstopmode real_person_paper-diff.tex
	$(PDFLATEX) -interaction=nonstopmode real_person_paper-diff.tex
	cp real_person_paper-diff.pdf review-round-1/real_person_paper-diff.pdf

clean:
	rm -f real_person_paper-draft.* real_person_paper-diff.* real_person_paper-submitted.tex
	rm -f SI.pdf SI.aux SI.log SI.out SI.toc
	rm -f real_person_paper.pdf real_person_paper.aux real_person_paper.log real_person_paper.out real_person_paper.bbl real_person_paper.blg real_person_paperNotes.bib
