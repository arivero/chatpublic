#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p checks
{ cat report.md; printf '\n\\newpage\n\n'; cat reading-list.md; } | pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H layout.tex -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt -V mainfont='TeX Gyre Pagella' -V sansfont='Lato' -V monofont='DejaVu Sans Mono' --verbose -o archive-review.pdf >checks/build.log 2>&1 || { tail -20 checks/build.log;exit 1; }
pdftotext -layout archive-review.pdf checks/render.txt
python3 - <<'PY'
for i,p in enumerate(open("checks/render.txt").read().rstrip().split("\f")):
 print(i+1,len(p), ' '.join(p.split()[4:12]), ' '.join(p.split()[-12:-7]))
PY
grep -E 'Overfull|Missing character|^!' checks/build.log|sort -u|head -10 || true
