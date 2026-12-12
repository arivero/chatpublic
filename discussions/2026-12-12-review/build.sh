#!/bin/bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
base=$here/review
layout=$here/layout.tex
if (( $# )); then
    base=$1
    tmp=$(mktemp -d)
    trap 'rm -f "$tmp/layout.tex"; rmdir "$tmp"' EXIT
    title=$(head -1 "$base.md" | cut -c3-)
    sed -e "s/What deserves a second look?/$title/" -e "s/Research review/Research note/" "$layout" >"$tmp/layout.tex"
    layout=$tmp/layout.tex
fi
sed 's/^<!-- page -->$/\\newpage/' "$base.md" |
  pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H "$layout" \
   -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' \
   -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt \
   -V mainfont='TeX Gyre Pagella' -V sansfont=Lato -o "$base.pdf"
