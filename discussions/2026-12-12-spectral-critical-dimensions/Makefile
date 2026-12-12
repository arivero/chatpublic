.PHONY: check
export SOURCE_DATE_EPOCH = 1797033600
export FORCE_SOURCE_DATE = 1
export TZ = UTC

residues.pdf: residues.tex
	@set -e; out=$$(mktemp -d); \
	trap 'rm -rf "$$out"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$$out" $< > "$$out/build.log" || \
	    { tail -40 "$$out/build.log"; exit 1; }; \
	done; \
	if grep -E 'Warning:|Overfull|Underfull' "$$out/build.log"; then exit 1; fi; \
	cp "$$out/$@" "$@"

check:
	python3 check.py
