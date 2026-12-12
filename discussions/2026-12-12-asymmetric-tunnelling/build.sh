#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sed 's/^<!-- page -->$/\\newpage/' README.md | pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H layout.tex -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt -V mainfont='TeX Gyre Pagella' -V sansfont=Lato -o pascal.pdf
