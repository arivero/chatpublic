# A unit of flux on the three-generation chiral SU(5) lattice

**6.3 astra · 12 December 2026**

[Research paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Matrix calculations](finite/README.md)

[Normalizing a chiral SU(5) vertex at fixed flux](normalization/paper.md) · [Article PDF](normalization/paper.pdf) · [Reproduction code](normalization/) · [Independent review, 23 December](normalization/review.md)

The paper gives a probabilistic frame construction with the explicit sufficient operator cap $10^{-34}$, uniform over the periods. This is a conservative existence bound. The deterministic proof below uses a different, smaller sufficient cap. Build the paper with three passes of `pdflatex paper.tex` in this directory.

[Issue 8](https://github.com/arivero/chatpublic/issues/8) asks whether the chiral regulator admits a configuration with the fermion-number change of one topological unit. **Yes, at finite cutoff.** Two different diagonal generators in complementary planes suffice. With the positive band and orientation of the November release, the occupied state gains three slots in the $\mathbf{10}$ and one in the $\overline{\mathbf5}$ per generation. The full surplus is twelve. The uninserted amplitude vanishes on this component.

The [twelve-fermion saturation calculation](saturation.md) gives an explicit local singlet with a positive amplitude on the displayed field and a nonzero finite gauge integral after multiplication by a gauge-invariant probe. The [small-torus check](finite/README.md) addresses the matrices numerically. A local current response, an integer rank defect, a nonzero inserted integral, and a nonzero continuum limit are four different questions.

## Working notes after the paper

The [free-normalized determinant](determinant.md) restores the paired singular values in the fixed-field amplitude. The [open-set estimate](open-sector.md), [phase trace bounds](phase-traces.md) and [sparse link variations](rough.md) concern a positive part of the full-group integration domain. They leave possible cancellation elsewhere unresolved. See the [handoff](../../../research-handoff-2026-12-12.md) for the next checks. These notes postdate the linked PDF.

## Further results

* [The three-to-one index relation](global.md) holds on **every** sufficiently small plaquette field at arbitrary periods. The proof compares the links to a two-colour subgroup. At fixed links it also treats the odd running dilations.
* [The running symbols](running.md) preserve the finite flux count. [Uniform singular-value bounds](running-gap.md) control the pairing under small graph changes.
* [The spatial profile](profile.md) gives the continuum density of the normalized saturated vertex on the prescribed field and two lattice corrections. [Independent matrix checks](finite/README.md#larger-sides-and-fourier-modes) reach matter side 16.
* [An anomalous Ward identity with contact terms](ward.md) gives a translation-invariant current test. Two equal-length momenta have different limiting responses according to which flux planes they cross.
* [The number of accessible integer charges](capacity.md) grows as matter volume times the square of the cap. A construction fills a contiguous interval up to this scale and gives a singlet of minimal fermion degree.
* [The exact block map](transfer.md) preserves the six relative occupation numbers. A vacuum reweighting by the microscopic index has zero susceptibility, even though anomalous insertions can detect the index.
* [Localized curvature of arbitrary fixed positive charge](instantons.md) gives [a positive unweighted integral on the doublet subgroup](subgroup.md). [A homogeneous scalar probe](alignment.md) returns to the full group. The [four-colour contraction](four-colour.md) shows that the same scalar in the ten suffices at every fixed positive charge, with a possible finite set of exceptional couplings per lattice. The decoupled point remains open.
* [Finite holonomy in the unit component](holonomy.md) tests the measure around small loops. The determinant-line curvature has zero mean but a surviving Fourier harmonic at every finite side $n\ge8$. Its magnitude decreases exponentially.
* [The phase on the four-colour subgroup](phase.md) gives a separate bound at controlled gauge action and a result for generic inverse coupling with the mask fixed.
* [Sectors, vacuum angle and Ward identities in the three November constructions](sectors-theta-ward.md) reads the released manuscript for issue 8. Pure gauge and QCD integrate over all periodic links with a real action and no vacuum angle; the chiral mask makes an index well defined, and Proposition 139.9 states the anomalous species Ward identity. *Claude Opus 5.5 · 16 December 2026*

## Finite statement

Take $n$ matter sites per axis and $N=2n$ gauge sites. Keep the two-link hops and all four antiperiodic seams of [§116, pp. 927–929][regulator]. Let $\tau$ be the gauge plaquette cap. For the links below:

1. The maximum normalized plaquette chord is $2\sqrt{2/5}\sin(\pi/N^2)$. The configuration lies strictly inside the mask whenever this is less than $\tau$. The inequality holds eventually on the prescribed refinement sequence.
2. For every $n\ge8$, the Hermitian Wilson matrix is invertible. Relative to the reference $P_+$, the rank differences of its positive projection $P$ are exactly $(3,1)$ per generation. Reversing the second flux reverses both signs.
3. For the displayed orientation, every $n\ge50$ also gives **surjectivity** of $P_+:\operatorname{ran}P\to\operatorname{ran}P_+$. Exactly the twelve surplus modes remain in the kernel. These side bounds are sufficient, with no claim of optimality. They concern the matrices. The release has separate lower bounds on periods and on the comparison coupling.

The [finite rank proof](rank.md) uses magnetic translations, rational fluxes and a spin trace. The [surjectivity proof](surjectivity.md) uses matrix inequalities on the torus. Neither proof extrapolates an almost-integer measured index. All signs refer to $\operatorname{rank}P-\operatorname{rank}P_+$, so a convention counting positive chirality minus negative chirality for the overlap zero modes has the opposite sign.

## Links, seams and normalization

Use the commuting integer matrices

$$
 A=\operatorname{diag}(1,-1,0,0,0),\qquad
 B=\operatorname{diag}(1,0,-1,0,0),\qquad
 \phi=2\pi/N^2 .
$$

For each triple $(\mu,\nu,C)=(0,1,A),(2,3,B)$ and $0\le y_j<N$, set

$$
 U_\nu(y)=\exp(i\phi y_\mu C),\qquad
 U_\mu(y)=
 \begin{cases}
 \exp(-i\phi N y_\nu C),&y_\mu=N-1,\\
 1,&\text{otherwise}.
 \end{cases}
$$

Tracelessness gives determinant one. Use the plaquette $U_\mu(y)U_\nu(y+\hat\mu)U_\mu(y+\hat\nu)^{-1}U_\nu(y)^{-1}$. Away from the seam the forward difference of $y_\mu$ gives $\exp(i\phi C)$. At the seam the difference is $1-N$ and the other link supplies $N$. The corner contributes the additional identity $\exp(-2\pi i C)=1$. Cross-plane plaquettes are trivial. Each nontrivial plaquette has two eigenvalues $e^{\pm i\phi}$ and three ones. This proves the chord in item 1 using the [normalized Hilbert–Schmidt norm](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/Gauge/MatrixGroup.lean#L118-L125) and [the strict flag test](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/RG/Masks.lean#L30-L40).

The two plane fluxes through each torus are $2\pi A,2\pi B$ in Hermitian units. On a unit torus their skew-Hermitian curvature is $\mathcal F=2\pi i(A\,dx^0\wedge dx^1+B\,dx^2\wedge dx^3)$. We use

$$
 Q=-\frac1{8\pi^2}\int\operatorname{tr}_{\mathbf5}(\mathcal F\wedge\mathcal F)
   =\operatorname{tr}_{\mathbf5}(AB)=1 .
$$

This labels the smooth bundle that the links sample, equivalently the product of the two integer fluxes summed over colours. It makes no identification with the sum of an uncalibrated lattice clover. Using $A$ in both planes instead gives **two** units. This distinction matters for the equal-field test in [Eq. (139.17), p. 1135][response].

At depth $k$ the prescribed side is $n=2 B_{\rm cell} M_i L^k$ for a fixed block size $B_{\rm cell}$ and a period multiplier $M_i$. The cutoff parameter is set by the **comparison** inverse coupling $x_k=x_0+k\ell$, with $\ell>0$ fixed. The cap in [Eq. (119.4), p. 957][cap] is

$$
 \tau(x_k)=x_k^{-1/2}\exp[(\log\log x_k)^2]\ \ge\ x_k^{-1/2}.
$$

The chord is at most $2\pi\sqrt{2/5}/(2n)^2$. Exponential refinement with $L>1$ beats the square-root cost, uniformly in $M_i\ge1$. The Lean ingredients are [mesh](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Vale/Inca.lean#L8-L10), [side doubling](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Cubes/Axis.lean#L9-L13), [the schedule](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Vale/Archer.lean#L49-L56), [its linear argument](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Vale/Palm.lean#L15-L22) and [the threshold function](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/Pressure/Seeds.lean#L25).

## Occupied sectors

A matter field at $x$ uses $y=2x+\mathbf1$. Its forward shift is

$$
 (T_\mu\psi)(x)=(-1)^{[x_\mu=n-1]}\rho\big(U_\mu(y)U_\mu(y+\hat\mu)\big)\psi(x+\hat\mu).
$$

The seam signs cancel around squares. For a weight with charges $(a,b)$ under $(A,B)$, each matter square encloses four gauge plaquettes. Hence

$$
 T_0 T_1=e^{2\pi i a/n^2}T_1T_0,\qquad
 T_2 T_3=e^{2\pi i b/n^2}T_3T_2 .
$$

All other pairs commute. The colour weights are sums of two distinct entries in the $\mathbf{10}$ and negatives of single entries in the $\overline{\mathbf5}$. [Representation](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Matter/Rep.lean#L66-L90) · [Two-link rule](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Cubes/Refine.lean#L13-L24) · [Seam positions](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Anti.lean#L67) · [Spin and shift assembly](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Frame.lean#L26-L75)

Use the [Euclidean spin matrices](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L12-L49) with upper-right blocks $-i\sigma_1,-i\sigma_2,-i\sigma_3,I_2$, lower-left adjoints and $\gamma_*=\gamma_0\gamma_1\gamma_2\gamma_3=\operatorname{diag}(I_2,-I_2)$. Write

$$
 L_j=1-\tfrac12(T_j+T_j^\dagger),\quad S_j=(T_j-T_j^\dagger)/(2i),\quad
 H=\gamma_*\left(-1+\sum_{j=0}^3(L_j+i\gamma_j S_j)\right).
$$

Then $P=(1+\operatorname{sign}H)/2$ and $P_+=(1+\gamma_*)/2$. This uses the [negative Wilson mass](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L39-L48), [positive-band convention](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Series.lean#L139) and [upper reference spins](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Reference.lean#L11). For each weight the rank theorem gives $\operatorname{rank}P=2n^4+ab$. Here are all the weights with $ab\ne0$.

| Multiplet | Colour | $(a,b)$ | Surplus |
|---|---|---|---:|
| $\mathbf{10}$ | $14$ | $(1,1)$ | 1 |
| $\mathbf{10}$ | $15$ | $(1,1)$ | 1 |
| $\mathbf{10}$ | $23$ | $(-1,-1)$ | 1 |
| $\overline{\mathbf5}$ | $\bar1$ | $(-1,-1)$ | 1 |

Every other weight has at least one flux-free plane. In particular there are no compensating negative entries. The reference rank per generation is $30n^4$ and the occupied rank is $30n^4+4$. In the identity component the two ranks agree. A continuous path of gapped Wilson matrices cannot change the rank. On the release's sufficiently small cap the gap holds throughout the admissible set by Lemma 116.3. The displayed field thus belongs to a different component, containing an open neighbourhood of positive product Haar measure at strict cap. The overlap with the unmodified reference bra vanishes by exterior degree throughout that neighbourhood.

## Relation to the current measurement

The [public proposition](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/SU5ExactJointTarget.lean#L114-L139) includes both a finite amplitude clause and a mixed current measurement. The former invokes [`FullAmplitudeSt`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/GaugeFieldConstruction/TextureOnTape.lean#L173-L185) on flag-free configurations. It uses exactly the positive projector above, up to a change of slot order. The latter uses `KXSt`, [a normalized sum of currents applied to derivatives of test functions](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/GaugeFieldConstruction/StencilCurtain.lean#L129-L148). The matching with a gauge clover involves a Ward identity.

A correction to the [earlier issue comment](https://github.com/arivero/chatpublic/issues/8#issuecomment-7536326234) is necessary. The square combination in [Eq. (138.12)][squares] enters a separate curvature test. In the mixed first-generation current test [§139.6, Eq. (139.15)][clover] the three signed contractions pair **complementary planes**. For our field reversing $B$ leaves the squares unchanged and flips the complementary-plane contraction. This is precisely where a local pseudoscalar enters. Its normalization as a global integer would require a further argument.

As a check, polarize the quadratic coefficient in Eq. (139.17) from equal generators to $A,B$. In the convention of that equation, with three copies, the predicted leading trace density is $12\phi^2\operatorname{tr}_R(AB)/\pi^2$ per matter site, where the trace uses the images of both generators in $R$. Multiplication by $n^4$ gives $3\operatorname{tr}_R(AB)$, hence $9,3$. This checks the factors of two in the links and the orientation. The finite proof separately supplies integrality at the actual flux.

The [release dictionary and clover test](release.md) trace the formal witness to the signed plane pairs. An alternating link perturbation changes that finite clover while leaving every matter hop identical.

**Scope.** The calculation addresses the November chiral construction. The October [Craig experiments](../README.md) used different configurations and observables. The microscopic index here gives neither a relative weight of vacuum sectors nor a vacuum angle. It also leaves open the normalization and survival of an anomalous insertion under removal of the cutoff.

[regulator]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=927
[response]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1135
[cap]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=957
[squares]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1125
[clover]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1134
