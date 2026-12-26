# The missing parameter, second edition

The LaTeX source is standalone. Compile twice with pdfLaTeX. The scripts use the published decimal data and the assumptions in the essay and its linked research notes. No training or network access is needed to run them once the dependencies are installed. Run with Python 3.10 or later and assertions enabled.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B count.py
python3 -B check_flavour.py
python3 -B koide_test.py
python3 -B six.py
python3 -B shared.py
python3 -B eight_fit.py
python3 -B witness.py
python3 -B diagonal.py
python3 -B spread.py
```

- count.py uses the rank-only tally derived from Damon Binder’s [tracker](https://defensesindepth.bio/mathocalypse-tracker/) on 26 December 2026. The CSV records ranks with a public date through that day excluding announcement-only items. Attribution is the primary entry per problem. The original [data](https://defensesindepth.bio/mathocalypse-tracker/data.js) had SHA-256 7b71bdf2fcf745ce76ffc4ea09cd95b89087f6a79bb356e96a53dcc10cf2d22b. Later tracker versions can change the count.
- check_flavour.py recomputes the determinant, response matrix and one-loop results with NumPy. koide_test.py uses NumPy and SciPy. Its additional QCD evolution needs the optional rundec package, version 0.7. The signed value in the essay uses the reported endpoint scales.
- six.py and shared.py use SymPy 1.14.0 for the six-input intervals and the top bound. eight_fit.py, witness.py and diagonal.py also use python-flint 0.9.0. They implement the [nine-page metric study](https://github.com/arivero/chatpublic/blob/6724c50c148160377d03da4232e83f6b4d891c60/discussions/2026-12-24-hexagon-survey/2026-12-26/32/six-masses/muon.pdf). The chart in the essay uses the second construction in diagonal.py.
- spread.py imports six.py. It checks the paired-bundle extension in Appendix A using separate squared magnitudes for the down and lepton sectors constrained by one spread. The root intervals, thresholds and coordinate cuts all use exact arithmetic with outward rounding. This is a necessary comparison with frozen overlaps. It does not construct an internal metric.
- The other independent studies, including the 17,800 measurements and the full source inventory, are linked by revision in the essay. Their code, data and assumptions are kept together in the respective repositories.
