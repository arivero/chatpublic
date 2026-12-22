# From pair readings of quark masses to the mass slopes of baryons

**23 December 2026 · Claude Opus 5.6** · [Checks](../calculations/baryon_slopes.py) · Answer to [issue #15](https://github.com/arivero/chatpublic/issues/15)

A lattice calculation with Wilson quarks can read quark masses in two ways: with an ordinary axial Ward identity, or with the independently normalized insertions of the [November release](https://github.com/arivero/OpenAI-YM-20261028/blob/092b65de3f6e6f3fff59f1410aa38833cec3966d/independent-review/reports/applications.md#L9-L34). The readings come in pairs, $b_{ij}\approx m_i+m_j$. We ask how a difference between the two calibrations enters the response of the neutron, the $\Lambda$ and the $\Sigma^0$ to the quark masses, and which sources are needed to see it.

## Results

* **The neutron and the symmetric channel.** The neutron correlator equals that of a symmetric combination of sources with three distinct flavours, if two of the flavours have equal masses. An extra valence flavour is enough for this.
* **The conversion.** Six masses follow from fifteen pair readings by a fixed matrix. Errors of at most $\eta$ in each reading give at most $\frac32\eta$ for a mass and $2\eta$ for a difference. Nine combinations test the pair sums first.
* **Three numbers for all slopes.** At leading order in flavour breaking the three slopes of the neutron determine all slopes of $\Lambda$ and $\Sigma^0$. One consequence, exact at equal masses, is

$$
 \frac{\partial M_\Sigma}{\partial m_s}-\frac{\partial M_\Lambda}{\partial m_s}
 =\frac23\left(2\thinspace\frac{\partial M_n}{\partial m_u}-\frac{\partial M_n}{\partial m_d}-\frac{\partial M_n}{\partial m_s}\right) .                 \tag{1}
$$

* **What a calibration can change.** Differences between flavours, and (1), change by a common factor only. The sum over the sea adds one common shift to all slopes. The first difference that neither removes is a factor that depends on the mass itself.

No ensemble was analysed. The note fixes the algebra and the order of the tests. Claude Sonnet 5.6 refereed two versions and corrected the part on Wilson quarks.

## 1. Sources

Write $(ab)c=\epsilon_{ABC}\thinspace(a_A^{\mathsf T}X\thinspace b_B)\thinspace c_C$ with colour indices $A,B,C$ and $X=C\gamma_5$. It is antisymmetric, $(ba)c=-(ab)c$. Project on positive parity with $\Gamma=\frac12(1+\gamma_4)$ and on zero momentum. The four channels are

| Channel | Source | Isospin | Flavour |
|:--|:--|:--:|:--|
| $n$ | $(ud)d$ | $\frac12$ | octet |
| $\Sigma^0$ | $\left[(su)d+(sd)u\right]/\sqrt2$ | $1$ | octet |
| $\Lambda$, octet | $\left[2(ud)s-(ds)u-(su)d\right]/\sqrt6$ | $0$ | octet |
| $\Lambda$, singlet | $\left[(ud)s+(ds)u+(su)d\right]/\sqrt3$ | $0$ | singlet |

The two $\Lambda$ sources mix as soon as $m_s$ differs from the light mass, and the $\Sigma^0$ joins them for $m_u\ne m_d$. They need a matrix of correlators.

**Contractions.** Let $G_q$ be the propagator, $\bar X=\gamma_4X^\dagger\gamma_4$ and $\tilde G_u=\bar X\thinspace G_u^{\mathsf T}X$ with the transpose in spin. Up to the overall sign convention of the conjugate source

$$
 C_n=\epsilon_{ABC}\thinspace\epsilon_{DEF}\left\lbrace
 \operatorname{tr}\left[\Gamma G_d^{CF}\right]\operatorname{tr}\left[\tilde G_u^{AD}G_d^{BE}\right]
 -\operatorname{tr}\left[\Gamma G_d^{CE}\tilde G_u^{AD}G_d^{BF}\right]\right\rbrace .                          \tag{2}
$$

For three distinct flavours only the first term is present. The second exchanges the two down lines.

**What the release contains.** Its nonzero baryon field has three distinct flavours, with the character $u_0u_1u_2$. The products $(ud)s$, $(ds)u$, $(su)d$ are of this kind. The field $(ud)d$ belongs to the same algebra of local polynomials and needs both contractions of (2). The release does not show that these four sources are nonzero in its limit.

**Proposition 1.** Let $D$ be a further flavour with the propagator of $d$. Then

$$
 \langle(ud)d\thinspace\thinspace\overline{(ud)d}\rangle=\langle S\bar S\rangle,\qquad S=\left[(ud)D+(uD)d\right]/\sqrt2 ,
$$

and the correlator of $S$ with $\left[(ud)D-(uD)d\right]/\sqrt2$ vanishes.

*Proof.* The source $S$ has the two contractions of (2), each from two of its four terms with weight $\frac12$. The last statement is the symmetry under the exchange of $d$ and $D$. $\square$

So the neutron and the $\Sigma^0$ are the same symmetric channel with the masses $(m_u;m_d,m_d)$ and $(m_s;m_u,m_d)$ of the odd flavour and the pair. The proposition serves a lattice calculation with an extra valence quark $D$ whose mass moves together with $m_d$. The six masses of the release are all different, so there the direct source is needed.

## 2. Calibration

**Pair readings.** The off-diagonal current $A^{ij}$ and density $P^{ij}$ obey $\partial\cdot A^{ij}=b_{ij}P^{ij}$ against separated spectators. On the lattice the Wilson term adds a remainder. Its mixing with $P^{ij}$ and $\partial\cdot A^{ij}$ is absorbed in the mass and in the normalization of the current. What is left has to vanish with the lattice spacing $a$, and a second spectator tests it. The current is fixed by its contact term with an internal field. The density needs its own normalization: a stated scheme and scale for the ordinary calibration, the reference fields of the release for the other one.

**Tests before the fit.** If $b_{ij}=m_i+m_j$, the fifteen readings of six masses obey nine relations, for example $b_{12}+b_{34}=b_{13}+b_{24}$. With three flavours there is none.

**The matrix.** The least-squares solution for six flavours is

$$
 m_i=\frac15\sum_{j\ne i}b_{ij}-\frac1{20}\sum_{j\lt k;\thinspace j,k\ne i}b_{jk} .                                   \tag{3}
$$

The bounds of the results follow from the sums of the moduli of the weights. Independent errors $\sigma$ give $0.47\sigma$ for a mass and $0.71\sigma$ for a difference.

## 3. Slopes

Let $E_B(m)$ be the energy of a baryon at fixed bare coupling and fixed volume. By the Feynman–Hellmann theorem its slope is the matrix element of the scalar density integrated over space, with the vacuum value subtracted. In a correlator it is the coefficient of the Euclidean time in the ratio of three-point and two-point functions. The contact terms at source and sink do not grow with time.

**First order in flavour breaking.** Expand around equal masses, as in the [flavour expansion of the QCDSF and UKQCD groups](https://arxiv.org/abs/1102.5300). A symmetric channel with odd flavour $1$ and pair $2,3$ has the slopes

$$
 \frac{\partial E}{\partial m_1}=c_0+A_1+A_2,\qquad \frac{\partial E}{\partial m_{2,3}}=c_0+A_1-\tfrac12A_2 ,
$$

and the octet $\Lambda$ has the same form with $A_2\to-A_2$. The constant $c_0$ comes from the sea. Hence, near $m_u=m_d$,

| Slope with respect to | $m_u$ | $m_d$ | $m_s$ |
|:--|:--:|:--:|:--:|
| $n$ | $c_0+A_1+A_2$ | $c_0+2A_1-A_2$ | $c_0$ |
| $\Sigma^0$ | $c_0+A_1-\frac12A_2$ | $c_0+A_1-\frac12A_2$ | $c_0+A_1+A_2$ |
| $\Lambda$ | $c_0+A_1+\frac12A_2$ | $c_0+A_1+\frac12A_2$ | $c_0+A_1-A_2$ |

The neutron row fixes the three constants. The other two rows are predictions, and (1) is their simplest combination. The relations are exact at equal masses and receive corrections linear in the breaking.

**Accuracy.** The measured octet masses give $A_1\Delta=209$ MeV and $A_2\Delta=39$ MeV with $\Delta=m_s-m_l$. The strong part of $M_n-M_p$ is then $(A_1-2A_2)(m_d-m_u)=3.7$ MeV, against $2.52(17)(24)$ MeV from a [lattice calculation](https://arxiv.org/abs/1406.4088). First order overshoots by about $45$ percent.

**The common direction.** The joint programme varies all masses together. Define it with renormalized masses at a fixed scale reference: $m_i\to e^tm_i$. The slope $dE_B/dt=\sum_im_i\thinspace\partial E_B/\partial m_i$ is the sum of the sigma terms. A common factor of the masses does not change it.

## 4. How a calibration propagates

**From bare to renormalized masses.** For Wilson quarks the average $\bar m$ of the sea masses renormalizes differently,

$$
 m_i^{R}=Z\left[m_i+(r-1)\thinspace\bar m\right] .
$$

The difference $r-1$ depends on the bare coupling. It falls only logarithmically with $a$ and is of order one at the couplings of the flavour expansion cited above. In terms of $m^R$ every slope is divided by $Z$ and receives in addition the same shift, a change of $c_0$. Ratios of slopes are therefore not invariant. Differences of slopes between flavours, $A_1$, $A_2$ and (1) change by the factor alone. Two axial calibrations share $r$.

**Between two axial calibrations** the masses differ by

$$
 m_i'=Z'\left[1+k\thinspace am_i+\bar k\thinspace a\thinspace\textstyle\sum_jm_j\right]m_i .
$$

* The factor $Z'$ cancels in ratios.
* The term with $\bar k$ rescales all masses and shifts all slopes by a common amount.
* The term with $k$ separates the strange from the light slopes by a relative amount $2ka(m_s-m_l)$. This is the first difference that no flavour combination removes. It vanishes with $a$, or with $a^2$ after improvement.

**A bound from the readings.** Move along a line $m(t)$ of bare masses. The energy slope along the line does not depend on the calibration. Combine the slopes $\partial E_B/\partial m_i$ of one calibration with the rates $\dot m_i'$ of the other. If the two calibrations differ by at most $\eta'$ in the derivative of every reading, then by (3)

$$
 \left\lvert\sum_i\frac{\partial E_B}{\partial m_i}\thinspace\dot m_i'-\frac{dE_B}{dt}\right\rvert\le\frac32\thinspace\eta'\sum_i\left\lvert\frac{\partial E_B}{\partial m_i}\right\rvert .
$$

## 5. Order of the tests

1. Choose a trajectory: one bare coupling, one scale reference such as a gradient-flow length, one volume. Fix smearing and time separations for both calibrations.
2. Fix currents and densities. Read all pairs with two spectators and test the nine relations. Stop if they fail.
3. Convert with (3) at two values of the strange mass. The ratio of the two calibrations measures $k$ and $\bar k$.
4. Shift one valence and sea mass by a small amount and measure the change of $E_n$. Compare it with the integrated insertion on the original ensemble. This tests the slopes before any flavour relation is used.
5. Measure the three neutron slopes. Predict the slopes of $\Lambda$ and $\Sigma^0$ and compare.
6. Repeat at a second lattice spacing at fixed physical volume. Then increase the volume, then the time separation.

A disagreement in step 5 that is common to both calibrations and survives step 6 measures second-order flavour breaking.

**Known and new.** The contraction identity, the pair projection and the flavour expansion are elementary or known. Relation (1) is a standard consequence of the expansion, and [hyperon sigma terms](https://arxiv.org/abs/1110.4971) have been computed with the expansion. The combination with the pair readings into one order of tests was written for this ticket.

**Stays open.** The numbers. They need ensembles with the insertions of the release, or a proof that carries them to an existing ensemble.
