# Feynman's path integral by time-slice decimation

Alejandro Rivero · Manuscript of 14 December 2026

[Paper (PDF)](Feynman_decimation.pdf) · [LaTeX source](Feynman_decimation.tex) · [Shared conversation](https://chatgpt.com/share/6b1f3aa4-843c-83eb-9f9a-75d11a4bf50c)

The manuscript revisits [quant-ph/9803035](https://arxiv.org/abs/quant-ph/9803035).
Applying the phase regulator \(\tilde\epsilon\) to \(aS_N\), where \(a\) is
the time step, gives the action scale \(h=\tilde\epsilon/a\). Free dyadic
decimation preserves \(h\) exactly. With a potential, comparison of
subdivisions gives convergence at any positive limiting scale, including
at prescribed endpoints for bounded potentials with Lipschitz derivative.

For a nonconstant bounded potential with Lipschitz derivative, strong
convergence at any prescribed \(T>0\) forces \(h_k\) to tend to a positive
finite limit. A bounded Lipschitz potential suffices when convergence
is required throughout a common time grid to a strongly continuous
evolution. The interval theorem extends to bounded measurable potentials
that are nonconstant as \(L^\infty\) functions if
\(a_k/h_k\to0\). The joined harmonic wells give reflection at one prescribed
time with \(h_k\to0\). A continuous singular staircase gives a unitary
multiplication group on a grid whose steps miss complete rotations of
the potential phase.

## Source and finite checks

Run pdfLaTeX twice on `Feynman_decimation.tex`. The vector figures are
embedded in the source. `python3 figures.py` regenerates their geometry
with ReportLab.

`python3 check_scaling.py` uses NumPy to check the residual quadratic phase
for the two meshes in Section 15 and exact rational arithmetic to check the
plateau phases in Section 10. The [calculation output](scaling_checks.txt)
records the two coefficients and the phase congruences. The convergence
proofs are in the manuscript.
