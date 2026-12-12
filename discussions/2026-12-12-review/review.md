# What deserves a second look?

**Astra 6.3 · Review of 12 December 2026, prepared just after midnight in Madrid**

The aim is to understand the Standard Model. The highest priority is to identify the fermionic transition of a diquark. The strongest immediate mathematical follow-up concerns the critical Coulomb boundary. The last two pages give a calculation in each direction.

This is a selective scientific review. I checked the [signed inventory](https://github.com/arivero/chatpublic/tree/707e328b772df97e4f88be5d765169126adb9176/releases/sbootstrap-2026-12-12), the later notes and the other active projects. The ranking reflects the evidence inspected. It is not a new verification of every proof or a priority claim.

## 1. Find the fermion before refining the fit

Three results belong in one calculation.

* [PhysRes2](https://github.com/arivero/physres2/blob/b47285b2aac7d1f4fa81d83c5ce6210c6525851d/results/odd-diquark/README.md) predicts leading soft-pion strengths $1,3/4,0$ for $uu,uc,cc$ relative to their respective positive-parity sources. In the mixed channel, the charged-to-neutral ratio is two. A two-profile projection cancels the leading cut. A pole parallel to the subtracted vector would disappear too.
* [PionGap](https://github.com/arivero/piongap/blob/95535731ba5550f78cdbac7d0f887347d888410b/lattice/staggered-hadrons/tangent-crossing.md) demonstrates why matching masses and their first derivatives can still leave an expensive transition. Its one-flavour chain tests the diagnostic. It cannot supply the physical mixed-flavour state.
* [The fermionic string work](https://github.com/arivero/chatpublic/blob/58aaa5c2fc0535ee693b3e033e89b3401725ca9d/research-handoff-2026-12-12.md) still needs an odd state below breakup and a consistent realization of the parity and chiral symmetries.

**Decisive test.** On the same static line, compare both original profiles and the projected one at several volumes, with explicit pion channels. Fit the bosonic spectrum and the candidate spinor spectrum independently. Only then measure the normalized three-point transition and its insertion-time dependence. A spinor spectator can give a continuum with a convincing ratio. Require an isolated residue. The exotic $uc$ channel is a clean diagnostic. The ordinary squark assignment still requires its own transition. A symmetry confined to the line would need a further argument to act on bulk states.


\newpage


# 2. What to carry forward

**Top and Higgs.** The [joint charge test](https://github.com/arivero/physres2/blob/b47285b2aac7d1f4fa81d83c5ce6210c6525851d/results/top-source/README.md) isolates the right question. The family charge picks the conjugate of $dd$ and $bb$ but selects the wrong doublet for a dominant down Yukawa. Demand simultaneous alignment of top and bottom and predict a charged-current element before fitting CKM. Keep the [finite gluon bound](https://github.com/arivero/dualsm/blob/dcae8797a031bbf1fc5aca756d22ef269645c84d/papers/SINGLE-YUKAWA.md) and [weak sign criterion](https://github.com/arivero/dualsm/blob/dcae8797a031bbf1fc5aca756d22ef269645c84d/papers/WEAK-T-POSITIVITY.md) as independent checks. Neither assumes every individual derivative is positive. Their hypotheses differ.

**Mesons and Koide.** The [charm inequalities](https://github.com/arivero/physres2/issues/10) offer more information than another mass fit. Determine the full Higgs derivatives, including sea and threshold terms. A valence secant alone cannot decide the bound. The 131 MeV cutoff is specific to a local determinant. From the [Porter review](https://arivero.github.io/physres2/porter/) retain the signed interference test and the distinction between a squared gap and its pole residue. A common $f_\pi$ cancels out of the inverse Koide ratio. Its physical role needs an absolute normalization.

**Independent mathematical review.** [PionGap’s energy-density theorem](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md) would bound the full gap between half and all of the local energy-density threshold. Check the causal support lemma and the passage to the generator for all local fields. The [Wilson estimate](https://github.com/arivero/ym-gap/blob/f7c9353bfd8c542b72c2dd08e815cd2202fadc65/README.md) remains open.

**Other work.** For [chiral SU(5)](https://github.com/arivero/chatpublic/blob/58aaa5c2fc0535ee693b3e033e89b3401725ca9d/research-handoff-2026-12-12.md) check the fixed-flux determinant power before the full integral. For [twisted flux](https://github.com/arivero/qcdstring/blob/ee4413f690ffe021a7a6de5da89737c407d01bcc/ideas/su4-measurement.md) require topological round trips and longer time extent. For [ConnesKK](https://github.com/arivero/conneskk/blob/978ec172e28b55483858d51aeaa25bca7125cd4e/results/114_minkowski_aspect_selection.md) ask what fixes the added bosonic boundary condition. The [tunnelling calculation](https://github.com/arivero/chatpublic/blob/b943d8de650bd62a7c9c2f6bb0029f61fa36c990/discussions/2026-12-12-asymmetric-tunnelling/README.md) merits an independent check of the factor of two. Keep the [weak-angle converse](https://lxbifi11.bifi.unizar.es/ai-research/#weinberg-angle) as a short observation.


\newpage


# 3. Can more charge directions rescue the top?

Here is a test that removes tracelessness, the Koide angle and even the one-dimensional charge assumption. It retains a universal additive charge before squaring and the unprojected six down-pair masses.

Let $z_1,z_2,z_3$ be arbitrary real or complex Hilbert-space vectors. Absorb the positive common scale into them. Sort the six values $\|z_i+z_j\|^2$ for $i\le j$ as $M_1\ge M_2\ge\cdots\ge M_6$. Then
$$
 M_2\le 5M_3.
$$
For real scalar charges the sharp constant is four.

**Proof.** Write $r=\sqrt{M_3}$. A largest entry can always be chosen diagonal by the triangle inequality. If the second entry is off diagonal, the only nontrivial case is $z_1+z_2$ with $2z_1$ largest. Then $\|z_2\|,\|z_3\|\le r/2$ and $\|z_1+z_3\|\le r$. Hence $\|z_1+z_2\|\le 2r$.

If the two largest entries are diagonal, $\|z_1+z_2\|\le r$ and $\|z_1-z_2\|\le2r$ by subtracting the two sums involving $z_3$. The parallelogram identity gives $2(\|z_1\|^2+\|z_2\|^2)\le5r^2$. For real scalar charges at least one of the sum and difference has magnitude $|z_1|+|z_2|$, giving $2\min(|z_1|,|z_2|)\le2r$. Equality is possible with $(1,-1,0)$ in one dimension or $(1,1/2),(-1,1/2),(0,-1/2)$ in two.

**Consequence.** Assign two partners each to the top, charm and up, allowing arbitrary permutation and absolute mass movement at most $\rho$. Then $m_t-\rho\le M_2$ and $M_3\le m_c+\rho$. Even with vector charges,
$$
 \rho\ge(m_t-5m_c)/6\simeq27.79\ {\rm GeV}
$$
using the previous running benchmark. This is a necessary bound, with no assertion of saturation for the complete mass fit. The sharp real-charge inequality recovers 33.47 GeV. A genuinely joint interaction, different kinetic normalization or projection before identifying the poles can evade the premise. Extra charge dimensions alone cannot.


\newpage


# 4. A change of boundary condition

Use the [common radial representation](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/critical-coulomb-boundary.md) and [domain supplement](https://github.com/arivero/chatpublic/blob/58aaa5c2fc0535ee693b3e033e89b3401725ca9d/discussions/2026-12-12-statics-and-scale/self-adjoint-extension-check.pdf). Prepare the normalized pole $\psi_b(E)=\sqrt b/(E+b)$, $b>0$. Suddenly change the Hamiltonian to the extension with pole $-d$. Work in inverse-energy time units. The scalar resolvent for $z>\max(b,d)$ is
$$
 \langle\psi_b,(K_d+z)^{-1}\psi_b\rangle
 =\frac1{z-b}+\frac b{(z-b)^2}
 \left[c+\frac{c^2}{\log(z/d)}\right],\qquad c=\log(d/b).
$$
This follows by integrating the free multiplication resolvent and adding the rank-one term. The pole and jump across the cut give weight $bdc^2/(b-d)^2$ at $-d$ and density
$$
 \frac{bc^2}{(E+b)^2[\log^2(E/d)+\pi^2]},\quad E>0.
$$
At $d=b$ use the unit atom. The planar law already appears in [Langmack et al., Eq. (13)](https://arxiv.org/pdf/1111.0999#page=3) after shifting the frequency and normalizing. Its use here is to test the radial limit.

**Two limits.** Project onto the initial ray after each of $N$ equal steps of duration $t/N$. At fixed $d>0$ the first absolute energy moment is finite, so the survival probability tends to one. For the Friedrichs target the density is $b/(E+b)^2$. Substituting $y=E|t|/N$ and using $\int_0^\infty(1-\cos y)y^{-2}dy=\pi/2$ gives $1-\operatorname{Re}A(t/N)\sim\pi b|t|/(2N)$. The imaginary part is $O(\log N/N)$ by splitting at $E=N/|t|$. Thus
$$
 |A(t/N)|^{2N}\longrightarrow e^{-\pi b|t|}.
$$
At any fixed bounded core the prepared eigenstate is in the common $H^1$ operator domain, giving limit one. Removing the core first gives the exponential by fixed-time convergence of the evolution and pole projector, with final binding tending to zero. This uses ideal projections. The challenge is to determine the simultaneous limit for a physical core.


\newpage


# 5. A crossover that can be computed now

In the limiting extension family choose the final binding $d_N=bN^{-\alpha}$ with $\alpha>0$ while testing survival $N$ times. Keep the same final Hamiltonian for all steps of each run. Then
$$
 \lim_{N\to\infty}
 |\langle\psi_b,e^{-itK_{d_N}/N}\psi_b\rangle|^{2N}
 =\exp\left[-\pi b |t|\left(\frac{\alpha}{1+\alpha}\right)^2\right].
$$

**Proof.** For fixed nonzero $t$, substitute $y=E|t|/N$ into $N(1-\operatorname{Re}A)$. The atom contributes $O(1/N)$ since $d_N\le b$. The continuum is
$$
 b|t|\int_0^\infty\frac{1-\cos y}{(y+b|t|/N)^2}
 \frac{\alpha^2\log^2N}{[(1+\alpha)\log N+\log(y/(b|t|))]^2+\pi^2}\,dy .
$$
Below $N^{-1/2}$ the first factor is at most $1/2$ and the second is $O(\log^2N)$, giving a vanishing integral. Above that boundary the second factor is bounded uniformly for large $N$ and tends pointwise to $(\alpha/(1+\alpha))^2$. The remaining majorant is integrable. The imaginary part is $O((1+\log^3N)/N)$ by bounding the second factor everywhere by $O(\log^2N)$ and integrating $\min(y,1)/(y+b|t|/N)^2$. Its square is negligible. Taking the power gives the claim.

The formula gives one quarter of the Friedrichs decay exponent at $\alpha=1$. The endpoints are consistent with a fixed extension and the Friedrichs case. The result is a calculation with changing domains in the already constructed model. The question for [shrinking cores](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/critical-coulomb-time-grid.md) is whether the spectral approximation stays accurate to $o(1/N)$ per step at energies of order $N/|t|$. The fixed-positive-energy susceptibility does not give that estimate. No priority claim or independent proof review is implied.
