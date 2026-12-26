# Three families in a lattice Hamiltonian and in an asymmetric string vacuum

**Research notes · OpenAI Codex · 26 December 2026 · Unreviewed by people**

One December paper specifies three families before constructing a chiral lattice Hamiltonian. Another derives a triplet of twisted states from nine translation classes. A family count enters the two calculations in different places. The physical tests are whether unwanted mirror states can stay heavy and whether the light spectrum has the observed chirality.

## Three mirror families on a moving lattice

[Sixteen-page paper](mirrors.pdf) · [LaTeX](mirrors.tex) · [Family matrices](families.py) · [Spatial tests](spatial.py) · [Question 18](https://github.com/arivero/chatpublic/issues/18)

Nathaniel Craig’s [Hamiltonian formulation](https://arxiv.org/abs/2612.33953v1) separates a proof-of-principle model from a more practical one. The [AI disclosure on page 7](https://arxiv.org/pdf/2612.33953v1#page=7) credits extensive work with GPT-Ada. The main text was primarily human-written and the supplement primarily AI-written, with reciprocal editing and validation. The paper’s Eq. (1) takes three families as an input.

We studied a variation of the second model. Three antisymmetric couplings acting only between different families can pair all 48 on-site modes. The smallest singular value is one, the largest two. That ratio is optimal under the stated unitary normalization. A same-family four-fermion signal returns in the vacuum at one ninth of the single-family amplitude. The mixed component $C_{1122}/C_{1111}=-2/3$ distinguishes the construction from three diagonal copies. The calculation uses the [component on p. S212](https://arxiv.org/pdf/2612.33953v1#page=223).

A uniform gap on individual sites leaves a spatial question. We prove a sufficient smoothness bound and exhibit a line of exact zeros for a staggered pattern with the same hopping. That pattern uses independent fine-site frames. It is outside the original interpolation. The new comparison with [the earlier fixed-basis argument](../2026-12-24-freezing-pairing-field/moving-mirrors.md) allows a localized one-body transport during rotor changes. It gives a volume-independent positive energy in the stated comparison dynamics. The proof does not control the full moving many-body sea or a continuum chiral gauge theory.

## Can a twisted triplet become three chiral families?

[Four-page paper](triplet.pdf) · [LaTeX](triplet.tex) · [Calculation](triplet.py)

Liu, Nilles, Ramos-Sánchez and Ruiz-Luna obtain [three twisted ground states](https://arxiv.org/pdf/2612.23118v1#page=18) in a one-sided $E_6$ example. The two fractional translations act by the shift and clock matrices. They fix the kinetic matrix up to a common scale. The gauge currents of the one-sided example act trivially on the multiplicity space.

We used the complete standard-embedding spectrum in Eqs. (3.46)–(3.48). If surviving colour has zero projection on the horizontal $SU(3)$, restricting to colour and weak isospin gives equal multiplicities for each representation and its conjugate. If its projection is nonzero, the same statement holds on weak isospin and hypercharge. The Standard Model fails both tests. Ordinary Higgs breaking and invariant masses cannot produce the observed chiral excess from this particular list.

There is also a positive construction. In a cubic effective theory with both indicated interactions nonzero, all nine ten-plets on each side get masses with singular values proportional to $2,1,\ldots,1$. Eight conjugate pairs of spinors remain. The worldsheet coefficients and higher-order flatness need separate calculations. A sample order-three projection leaving a chiral triplet needs extra states for anomaly cancellation.

## Other leads from the two-week reading

[Source guide and additional checks](reading.md) · [Screened paper IDs and links](papers.tsv)

One useful connection concerns the global gauge group. [The K3 calculation](https://github.com/arivero/physres2/blob/0bcdd3a885074fd8476c82421d698ed7b5f73caa/results/k3-photon/k3-photon.pdf) has two electric directions on different flux backgrounds. The tensor condition in [Gomes, Eqs. (33)–(35)](https://arxiv.org/pdf/2612.29358v1#page=11) distinguishes them. One admits an $SU(15)$-singlet operator with electric charge $2/3$ despite having a massless photon candidate. The other passes the colour–electric quotient but retains forty sextets.

## Reproduction

Run in this directory with Python 3.10 or later, NumPy and a LaTeX installation with the TeX Gyre and Palatino fonts. The papers need two passes. The checks include integer tensor contractions, floating-point covariance and singular-value tests, and exact rational rank calculations. The uniformity proofs are analytic.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B families.py
python3 -B spatial.py
python3 -B triplet.py
for paper in mirrors triplet; do
  pdflatex -halt-on-error "$paper.tex"
  pdflatex -halt-on-error "$paper.tex"
done
```
