#!/bin/bash
set -eu
cd "$(dirname "$0")"
pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H layout.tex -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt -V mainfont='TeX Gyre Pagella' -V sansfont=Lato -o review.pdf review.md
