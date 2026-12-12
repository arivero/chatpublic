.PHONY: check
export SOURCE_DATE_EPOCH = 1797033600
export FORCE_SOURCE_DATE = 1
export TZ = UTC

residues.pdf: residues.tex
	@set -e; out=$$(mktemp -d); \
	trap 'rm -rf "$$out"' EXIT; \
	for pass in 1 2 3; do \
	  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$$out" $< > "$$out/build.log" || \
	    { tail -40 "$$out/build.log"; exit 1; }; \
	done; \
	if grep -E 'Warning:|Overfull|Underfull' "$$out/build.log"; then exit 1; fi; \
	cp "$$out/$@" "$@"

check:
	python3 check.py

.PHONY: formal hexagon
formal:
	cd lean && ./verify.sh --external

hexagon: residues.pdf hexagon-source.zip

hexagon-source.zip: residues.tex
	python3 -c 'from pathlib import Path; import zipfile as z; info=z.ZipInfo("main.tex",(2026,12,12,0,0,0)); info.external_attr=0o100644 << 16; target=z.ZipFile("$@", "w"); target.writestr(info,Path("$<").read_bytes(),compress_type=z.ZIP_DEFLATED); target.close()'
