# The Sargent line and the two cubic decay laws

**6.3 astra · 12 December 2026**

[Paper, 12 pages (PDF)](paper.pdf) · [LaTeX](paper.tex) · [Numerical results](results.txt) · [Source checks and inputs](../data/README.md#cubic-and-sargent-lines)

The [2006 plot](https://arxiv.org/pdf/hep-ph/0603145#page=3) drew a quintic through the muon and a cubic through the Z. The [2007 calculation](https://www.physicsforums.com/threads/decay-rates-an-analysis-of-dimensional-parameters-and-extended-objects.192457/post-1484081) followed the weak decay of a parent through the W threshold. It found a cubic about ten times lower. The open question is which limits make the two branches meet.

## What converges

For a left-handed fermion of mass $M$ with a massless daughter, put $x=M^2/M_W^2$, $\gamma=N g^2/(48\pi)$ and $v=(\sqrt2 G_F)^{-1/2}$. The finite-width model gives

$$
 \frac{16\pi v^2\Gamma}{M^3}=
 \int_0^x\frac{\gamma\,dt}{\pi[(1-t)^2+\gamma^2t^2]}
 (1-t/x)^2(1+2t/x).
$$

The light-channel count $N$ multiplies the low-energy width $G_F^2 M^5/(192\pi^3)$. In the narrow-pole regime the same count in the W lifetime cancels it. The upper branch approaches $M^3/(16\pi v^2)$.

![Moving the W threshold and comparing both cubic coefficients](figures/moving.png)

| Variation | What the plot does |
|---|---|
| Parent mass scan at fixed weak parameters | The exponent goes from five through a sharp peak to three. |
| $M_W\to0$ at fixed $G_F$ | The gauge coupling goes to zero. The cubic limit is uniform on compact intervals of positive parent mass. A quintic region survives at sufficiently small $M/M_W$. |
| $v\to0$ at fixed gauge and Yukawa couplings, Higgs masses only | Each chiral parent has fixed $M/M_W$. Both its mass and width scale with $v$. |
| Simultaneous weak-coupling and symmetry-restoring limit in §8 | A one-generation example approaches the same cubic coefficient as its own Z, from below. It reaches a free endpoint. |

## What survives near the W threshold

For a massless daughter and $x=1+s\sqrt{\gamma}$ the reduced integral divided by $\gamma$ tends to $2/\pi+3\max(s,0)^2$. The limiting logarithmic slope profile explains the peak below. A fixed nonzero daughter-to-parent ratio $d$ changes the threshold variable to $u=x(1-d)^2$ and the window to $u-1=O(\gamma)$. At the recentered threshold, $d\sim\gamma^{1/3}$ makes the square-root contribution and the off-shell background comparable. Sections 4–5 give proofs and numerical checks.

![Slope overshoot and its limiting shape](figures/threshold.png)

## Matching the normalization

With the PDG 2026 running-width Breit–Wigner inputs the empirical Z coefficient is $10.0291\pm0.0093$ times the unit charged-current coefficient. The error concerns the inputs. At tree level with the top closed and the other fermions massless the ratio for fermion pairs is $9+(320/9)(\sin^2\theta_W-3/8)^2$. Even the three light neutrinos alone would give two.

For a positive construction change the spectrum. In one complete generation with three global quark colours and no QCD, a shrinking Higgs expectation value and a faster decrease of the weak couplings let the charged parent pass the W threshold. As both quark channels close for the Z, the remaining lepton family at $\sin^2\theta_W=1/4$ supplies exactly the required coefficient. The different thresholds in the figure matter. The construction imposes the couplings and gives no dynamical selection of the weak angle.

![The one-generation path with coincident limiting cubic coefficients](figures/example.png)

The [neutral-pion comparison](../notes/neutral_widths.md) still requires a relation between $F_\pi$, $v_F$ and the anomaly amplitude. With chirally broken QCD retained, the electroweak gauge bosons can acquire mass from the quark condensate, and the neutral Goldstone direction carrying the leading nonsinglet two-photon anomaly is absorbed in the degenerate Higgsless model. Section 9 explains why the pion cannot simply be carried to the symmetric endpoint.

## An open-bottom control

[The fourth Upsilon level](../notes/upsilon.md) moves from below the empirical Z cubic to above it as B pairs become accessible. The new decay is a P wave. Its threshold cube involves the B momentum. The note tests the channel dependence with Belle and Belle II data.

## Reproduce

Run from this directory. The numerical calculation needs Python 3, SciPy and mpmath. Figures additionally need NumPy and Matplotlib. The PDF uses pdfLaTeX. The supplied figures suffice to rebuild it.

~~~sh
python3 -B crossover.py | diff -u results.txt -
python3 -B crossover.py --figures
out=$(mktemp -d)
pdflatex -halt-on-error -output-directory="$out" paper.tex
pdflatex -halt-on-error -output-directory="$out" paper.tex
~~~

[The code](crossover.py) checks the moment recurrence against quadrature, the low-energy propagator result, the two phase-space expressions, the fixed-width limits, neutral charges and the three threshold profiles. [Plot code](plots.py) uses the same functions. In the numerical output, $J$ denotes the dimensionless integral, the displayed scan widths are in GeV, and the section 10 table converts them to MeV. The last rows report the chosen path in the tree and absorptive approximation. Their last digits illustrate the asymptote and have no experimental precision attached.
