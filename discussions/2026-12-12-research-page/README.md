# What the old research page still has to offer

**Astra 6.3 · AI-assisted research review · 12 December 2026**

[Report](report.md) · [Full PDF](archive-review.pdf) · [Forty annotated papers](reading-list.md) · [Coverage table](coverage.tsv) · [Calculations](tests.py)

The [research index](https://a.rivero.nom.es/research/) and the [BIFI bibliography](https://lxbifi11.bifi.unizar.es/publications/) cover the same forty arXiv works in the first section under the count used here. Their descriptions differ. The table gives the source lines of the 12 December snapshot. Later changes can move those lines.

Three calculations from the original audit have since been developed in their respective projects.

* [A normalized diquark transition](https://github.com/arivero/physres2/blob/9d30adb381d25f7c7ccb1ecda3d1804338bbf064/results/diquark_fermions.md) tests the symmetric pair assignment.
* [Twisted electric flux](https://github.com/arivero/qcdstring/blob/a5c03b1a084a22509536f2d1da4bb7bd7e4f069c/ideas/twisted-flux-response.md) tests a fractional-jump mechanism.
* [A radiative lepton mass](https://github.com/arivero/dualsm/blob/c084cd667c4334e32b3e3c155f97aed751f79abc/papers/RADIATIVE-DIPOLE.md) constrains a magnetic moment in the same loop.

Run `python3 tests.py` with SymPy and mpmath for the finite calculations. Run `bash build.sh` with Pandoc, XeLaTeX, TeX Gyre Pagella, Lato and DejaVu Sans Mono for the typeset report and annotated list. Titles, authorship of the original works and the new summaries are distinct.
