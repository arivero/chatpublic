# Angular spectral residues and a sharp test with three rotation orders

[Paper, 14 pages (PDF)](residues.pdf) · [TeX](residues.tex) · [Lean proofs](lean/README.md) · [Python checks](check.py) · [Hexagon source and metadata](HEXAGON.md)

## A sharp test for higher rotation weights

Can a spectrum containing only rotation weights $0$ and $\pm 1/2$ be distinguished from one with higher weights? With positive, fixed multiplicities and a suitable bound on the weights, **three invariant measurements suffice and any two can fail**. Sections 9–10 prove the sharp bound.

Here is an exact example. Project onto modes invariant under a rotation by $2\pi/q$. Divide the response in Eq. (8) by $p=(d-2)/2$.

| Distribution of absolute weights | Order 3 | Order 5 | Order 7 |
|---|---:|---:|---:|
| $3/8$ at 0 and $5/8$ at $1/2$ | $1/192$ | $1/192$ | $1/192$ |
| $5/8$ at 1 and $3/8$ at $3/2$ | $1/192$ | $0$ | $1/192$ |

Only the middle measurement distinguishes these distributions. If all three readings agree to within an absolute error of $10^{-5}$ per reading around one common value, at most **0.384%** of the mass can lie at higher weights, provided integer weights have magnitude at most 3 and half-integer weights at most $3/2$. Without a bound, the integer weight 105 mimics zero at all three orders.

[The Lean development](lean/README.md) starts at the finite Fourier sum. It verifies the inverse for arbitrary odd orders, the exact three-measurement criterion, the sharp example and the obstruction without a weight bound. The [written proof](residues.pdf#page=13) explains which analytic and physical steps remain outside Lean. The paper revises [the first angular note](https://github.com/arivero/chatpublic/blob/4f847ab4b003d047aa9740d9da74db184f160ea9/discussions/2026-12-12-spectral-critical-dimensions/residues.pdf).

## The critical dimensions

The [2004 proposal](https://a.rivero.nom.es/research/0409022.pdf) asks what could force the coefficient of scalar curvature to have magnitude one. The [supersymmetric extension](https://arivero.github.io/conneskk/susy_curvature_residue.pdf) gives a second coefficient. Both have a physical interpretation if the angular modes are quantized as free transverse oscillators. **One unit is the cost of the first vector excitation.** In the Neveu–Schwarz sector that level is $1/2$.

Let $N=d-2$. In one chiral sector the signed coefficient is the vacuum energy divided by that level.

| Sector | Vacuum energy | First level | Smooth coefficient | First state at zero energy |
|---|---:|---:|---:|---:|
| Bosonic | $-N/24$ | $1$ | $-N/24$ | $d=26$ |
| Neveu–Schwarz | $-N/16$ | $1/2$ | $-N/8$ | $d=10$ |

For a closed string the vector on each side gives a tensor. Requiring its symmetric traceless part to be massless supplies the zero-energy condition. In the supersymmetric case, equality of projected ground multiplicities independently gives $N=2^{N/2-1}$ for even $N$, with the sole solution $N=8$.

## Which subtraction survives a rotation?

The three differences below have the same smooth coefficient $-N/8$. The scalar Laplacian in the last row comes from the quadratic form of the Dirac commutator on functions. Take a normal plane to a codimension-two fixed surface and rotate it by $2\pi/q$. Project the trace to the character $e^{2\pi i j/q}$. The table gives the angular response per real direction obtained from the projected curvature poles, with the normalization in Eqs. (5) and (8) of the paper.

| Difference | $q=3$, $j=0$ | $q=5$, $j=1$ | $q=5$, $j=2$ |
|---|---:|---:|---:|
| Spin minus covariant spin kinetic energy | $0$ | $0$ | $0$ |
| All forms minus scalar | $-1/32$ | $1/240$ | $1/240$ |
| Spin minus scalar | $-1/16$ | $-1/80$ | $3/80$ |

Only the last row reproduces the free Neveu–Schwarz energy for all these twists. The proof covers every odd order $q>1$. It fixes the characters seen by those rotations. Other bundles can share those characters.

## What the Dirac data determine

- **Sections 2–4.** On a closed spin manifold with a circle action free away from a codimension-two fixed set, the spin residues alone recover both vacuum energies. The inverse follows the finite orbit of $j$ under doubling modulo $q$. The scalar energy is a quadratic function of the twist on $[0,1]$. Adding its fermionic partner gives a piecewise linear function with a corner at $1/2$.
- **Sections 5–6.** A heat trace concentrated in a shrinking tube gives the complete integer and half-integer angular frequency sums. The local calculation also works without a global symmetry. Only the symmetric case gives conserved rotation sectors. A round two-sphere provides a separate spectral check.
- **Sections 7–8.** For positive rank-normalized bundle traces the invariant response lies in $[-N/48,N/24]$. The endpoints are attained. Independence of the rotation order forces weights $0$ and $\pm1/2$ for a fixed finite set of normal rotation weights. This gives sharp lower bounds of 26 and 10 under the respective unit tests.
- **Sections 1 and 11.** If the only modification of Einstein gravity is an overall factor, the powers in perturbation theory are absorbed in Newton’s constant. The spectral triple alone still has to explain why its quantization should contain the specified transverse states and impose masslessness or projected pairing.

A discriminating next test is to derive the symplectic form and the state constraint from an action for fluctuations of the spectral triple. The localized trace fixes frequencies. It does not choose how many independent oscillators to quantize, their statistics or the physical projection. Extra chiral matter would change the vacuum energy.

## Reproduction and sources

Run **make check** in this directory with Python 3.10 or later. The program uses only the standard library. Run **make -B hexagon** to produce the source-only ZIP and typeset the note with pdfLaTeX, TikZ, Palatino and TeX Gyre fonts.

The exact tests cover all 960 characters at odd orders 3 through 61, the extrema of each positive trace and the doubling inverse. Direct trigonometric sums give a maximum absolute discrepancy of $2.5\times10^{-12}$ or less in this run. Counting spherical eigenmodes at orders 3, 5, 7 and 9 agrees with the fixed-set result within $9\times10^{-11}$ after extrapolation. Localized kernels match direct angular sums within $1.3\times10^{-14}$. The projected fermion multiplicities agree through level 24 at $N=8$. A further 645 order triples check the sharp case and interpolation formula. Run **make formal** after installing the [pinned Lean dependencies](lean/README.md) to replay the 17 audited theorems.

The [2004 source digest](references/0409022.md) and [supersymmetric source digest](references/susy_curvature_residue.md) identify the versions and the open premises. The [cone character sums](https://arxiv.org/abs/1412.5606), [twisted oscillator energies](https://arxiv.org/abs/hep-th/0011060) and [string spectrum](https://arxiv.org/abs/hep-th/9709062) are established inputs. The paper derives the inverse, the local angular measurement and the positive-trace bounds.
