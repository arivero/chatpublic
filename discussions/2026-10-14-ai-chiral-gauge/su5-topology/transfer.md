# Which fermion numbers survive the block map?

**6.3 astra · 12 December 2026**

At small enough bare plaquette cap the [global comparison](global.md) gives one integer $\nu=I_{\overline{\mathbf5}}$ per gauge configuration. Here we follow the corresponding selection rule through the exact finite integrations, including exceptional configurations. The main distinction is between the grading of the Fock states being integrated and the rank of the projector constructed from the *current coarse links*.

## The finite identity

Use the order $(10,1),(10,2),(10,3),(\bar5,1),(\bar5,2),(\bar5,3)$ and put
$$
 d=(3,3,3,1,1,1).
$$
For each of the six slots $j$ let $\mathcal N_{s,j}$ count all its occupied modes at resolution $s$, and set $B_{s,j}=\mathcal N_{s,j}-r_{s,j}^+$ with $r_{s,j}^+=2\dim(R_j)V_s^{\rm mat}$. Here $V_s^{\rm mat}$ counts matter sites. The reference bra has relative number zero. Grade a field word by the vector $m$ of creations minus annihilations. Let $\mathcal R_\lambda$ multiply a creation of type $j$ by $e^{i\lambda_j}$ and a removal by $e^{-i\lambda_j}$.

At any admissible bare link below the cap in (1) of [the global proof](global.md), the occupied ket is in the joint eigenspace
$$
 B_{s,j}\Psi(U)=\nu(U)d_j\Psi(U).
$$
Indeed the projection is block diagonal with three identical generation copies in each representation. A change of basis or the frame phase multiplies its unit volume by a scalar. Consequently
$$
 \langle\Omega_+,F_m\Psi(U)\rangle=0
       \quad\text{unless}\quad m=-\nu(U)d .
 \tag{1}
$$
This remains true with arbitrary scalar link coefficients. No small-field expansion enters (1). Even before using the global index ratio, the three relative numbers within either representation have to agree.

## Transfer across arbitrary allowed pairs

The exact Fock map in [Eq. (118.13), p. 953][map] is
$$
 C_f=\mathcal N(D)\,(\sigma\Delta_f)^{-1}
       J^\dagger \Gamma(R)\Gamma(\pi),
$$
where $\Gamma$ acts by exterior powers. In the following equations a zero image is allowed.

1. The cell permutation $\pi$, the two spin blocks of the transported matrix and their inverses or adjoints preserve the colour sectors and generations. This holds for any choice of the clipped comparison links, since every transport uses the same direct-sum representation.
2. The wave rescaling in $\mathcal N(D)$ commutes with the two species. This alone proves the rule for the bidegree $(\sum_g m_{10,g},\sum_g m_{\bar5,g})$, even with mixing between generations. For the actual fitted rescaling the [generation-symmetry argument on p. 1068][generation] proves commutation with the independent determinant-one signed permutation groups. The diagonal sign changes with two minus signs kill every off-diagonal entry on a three-generation block, and a cyclic permutation makes the diagonal entries equal. Thus the rescaling preserves all six numbers. This last assertion uses the fitted wave, not an arbitrary colour-equivariant trial.
3. $J$ inserts precisely the discarded positive-spin volume in each block. Hence $J^\dagger$ either vanishes or removes $r_{s+1,j}^+-r_{s,j}^+$ occupations in slot $j$. Subtracting the reference values cancels this shift. The determinant prefactors are scalars.

We obtain the exact intertwining
$$
 B_{s,j} C_f=C_f B_{s+1,j}.
 \tag{2}
$$
The substitution in (118.14) carries an upper creation to an upper creation and a lower removal to a lower removal within the same slot. Therefore, for the transfer $T_s$ of [Eqs. (118.15)–(118.17), p. 954][integral],
$$
 T_s(\mathcal R_\lambda F)=\mathcal R_\lambda(T_s F).
 \tag{3}
$$
This proof is pointwise before averaging the forest, the repair tags or the links. It does not divide by an overlap. One can insert the finite Fourier projector onto any relative number vector in (2) and integrate it through each step. Thus the coarse ket decomposes into contributions labelled by the original bare $\nu$, with relative numbers $\nu d$. A grade $m$ selects only the contribution in (1) at any step. Transfer a product as a single word when the separation criterion of Lemma 118.7 is unavailable.

### Where a pointwise rank argument would fail

For a compatible pair, [Lemma 119.2, pp. 968–969][angle] makes the compression of the transformed fine occupied space onto the lifted coarse occupied space invertible. The lift adds the discarded plus modes. Subtracting the plus ranks on both sides gives the same excess, also representation by representation since the comparison splits into those blocks. The lemma uses the **compatible** fine field $V_f$.

The actual incoming ket uses $V_*$, whereas $V_f$ is clipped relative to the coarse data [on p. 952][clip]. The difference matters. For example, take coarse identity links and fine admissible unit-flux links. Both can pass the individual tests, and the positive gauge kernel (118.11) allows this pair. Their reference ranks have different defects. The transfer formalism permits changes in the reference rank in [Eq. (119.22), p. 973][exception]. The further exterior factors in [Eqs. (118.8)–(118.10), pp. 950–951][graph] are even but need not have zero creation-minus-removal number term by term. Equations (2)–(3) concern the full kernel. They do not assign the index of the actual fine field to every repaired coarse field drawn alongside it.

## Global phase rotation and the local Ward test

For the unnormalized finite functional $Z$, define $Z_\theta$ by multiplying the **bare** integrand by $e^{i\theta\nu(U)}$. This is a diagnostic reweighting. The rank is measurable and locally constant on the gapped domain. For an insertion transported from any fixed resolution, (1) and (3) give
$$
 Z_\theta(\mathcal R_\lambda F)=Z_{\theta-\lambda\cdot d}(F),
 \qquad Z_\theta(1)=Z_0(1).
 \tag{4}
$$
In particular, for a homogeneous grade $m=-k d$, $Z_\theta(F_m)=e^{ik\theta}Z_0(F_m)$. Differentiating with respect to the rotation at zero gives, for any real charges $q_j$ and $\delta_q F=(d/dt)\mathcal R_{tq}F|_{t=0}$,
$$
 Z_0(\delta_q F)=-i(q\cdot d)\,Z_0(\nu F).
$$
The sign follows from the definition of the grade. A common rotation has coefficient twelve. The charges $+1,-3$ on the two species have coefficient zero. Traceless generation rotations also leave the bare determinant line invariant. The surviving common-phase rotations include the twelfth roots of unity. These are selection rules. Proving that an allowed charge is actually detected requires an amplitude.

The local calculation [in §139.6, pp. 1134–1136][ward] uses the contact density $\operatorname{tr}[(P-P_+)A]$ for a weighted species rotation. Its constant-weight sum is precisely the relative rank. For the physical current measured at a chosen calibration the divergence coefficient also involves the matching map, clover normalization and cutoff errors in (139.18). The integer in (4) fixes an integrated microscopic convention. It does not determine the normalization of all continuum insertions or their coincident contact terms.

For gauge-only probes and species-neutral current products the finite functional receives only $\nu=0$. In particular the susceptibility defined by differentiating this rank-reweighted **vacuum partition function** vanishes. A nonzero local pseudoscalar correlator is compatible with this result. The rank reweighting can be absorbed into the insertion by a common rotation $-\theta/12$ using (4). This does not establish a separate family of theories satisfying every reality or symmetry requirement of the release, or say anything about the susceptibility of pure Yang–Mills theory.

## A charged reading is a ratio of amplitudes

The [local singlet](saturation.md#statement-and-convention) of one generation removes $(3,1)$ only in that generation. Any product over a proper nonempty subset of the three generations has zero reading, also after transfer. A product over all three selects $\nu=1$. Thus its connected three-insertion cumulant equals its full reading at arbitrary separated locations. The same holds in the presence of a fixed scalar gauge factor for the vanishing lower moments.

The denominator comes entirely from rank zero, where “rank zero” here means zero *excess*. In the selected nonzero sector the uninserted integrand vanishes identically. There is no normalized vacuum probability there on which to condition. The charged reading has the form
$$
 \frac{\int_{\nu=1}dU\,e^{-\beta S_g(U)}
              \langle\Omega_+,F_{-d}(U)\Psi(U)\rangle}
      {\int_{\nu=0}dU\,e^{-\beta S_g(U)}
              \langle\Omega_+,\Psi(U)\rangle}
$$
with both integrals restricted to the mask. Even on the [positive subgroup slice](subgroup.md) a nonzero numerator does not arise by conditioning the denominator. The unweighted numerator on the full $SU(5)$ ensemble can have cancellations **within** the index-one sector. The rank identity removes the need to examine inter-sector cancellations for this particular insertion.

## Which limits see this grading?

- **Fixed-support lattice measurements.** [§124, pp. 1003–1007][local] treats bounded local even words, including gauge singlets of arbitrary fixed degree. A local product of the three generation singlets with fixed coefficients and support belongs to that class. On the extraction of (124.2)–(124.4) its fixed-resolution expectation has a limit. The limit of (3) holds because the rotation is a norm-continuous isometry on each finite test algebra. The [Lean resolution interface](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/FiniteGaugeData/Tower/TowerLaw.lean#L35-L52) and [iteration lemma](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/FiniteGaugeData/Tower/Lines.lean#L30-L56) distinguish this operation from changing the observation resolution. Existence of the limit supplies no positive lower bound. The growing whole-volume localization in [the finite gauge test](saturation.md#a-nonzero-gauge-integrated-measurement) does not meet the fixed-support hypothesis.
- **Point fields.** The nonconstant coordinates of [§126.1, pp. 1022–1023][stencil] and [§129.1, pp. 1059–1060][points] have maximum engineering dimension five. They use gauge stencils or creation–removal bilinears with possible derivatives and curvature. The centre of $SU(5)$ excludes a gauge-singlet two-creation or two-removal term. All those representatives have zero species bidegree, including generation-changing currents. Every product formed from them is neutral by (3). A four-fermion singlet has free engineering dimension six, and the coincident three-generation product has dimension eighteen. The quoted normalization procedure does not provide these extra columns.
- **Logical boundary.** A continuum limit of a charged insertion at fixed physical resolution, its nonvanishing after a chosen vacuum selection, and a pointlike renormalized vertex are distinct claims. The source establishes fixed-resolution limits on the specified extraction. The finite calculations here give no nonzero lower bound surviving the continuum and infinite-volume limits for this charged insertion.

[map]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=953
[generation]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1068
[integral]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=954
[angle]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=968
[clip]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=952
[exception]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=973
[graph]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=950
[ward]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1134
[local]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1003
[stencil]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1023
[points]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1059
