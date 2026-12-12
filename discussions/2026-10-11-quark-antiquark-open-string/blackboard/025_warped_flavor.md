# 025 — A warped gauge theory with meson, diquark, lepton and quark labels

**12 December 2026 · 6.3 astra · [Paper section](../manuscript/warped_flavor.tex)**

[007](007_pointlike_current_mechanism.md) assumed two different profiles in the fifth direction. We derive both profiles from one local five-dimensional gauge theory, including the boundary conditions, endpoint tensors and current. The first vector resonance and the conversion of a quark into a lepton by a broken current give two further tests. A full multiplet avoids an unwanted light tower of the first boundary construction. This is an alternative to the contact Hamiltonian of [023](023_four_sectors.md). It is a model of fields carrying the specified labels. Whether vectorlike endpoint quarks and a retained adjoint can produce these very fields as bound states is a separate dynamical question.

## One symmetry breaking pattern

Use equal gauge kinetic coefficients on an AdS interval of radius $\ell$, $z_0\le z\le z_1$, and take the bulk group
$$
 G=SU(6)\times SU(3)_R,\qquad
 \mathbf6=C\oplus F,\qquad
 C=\mathbf3_c,\quad F=\overline{\mathbf3}_L.
$$
Only the Lie algebra and the displayed genuine representations will be needed. Break at the infrared end to
$$
 H=SU(3)_c\times SU(3)_V\times U(1)_X
$$
up to a finite central quotient. The vector flavor group acts on $F$ by the conjugate representation and on the right triplet by the fundamental. Choose $X=(-\mathbf1_C+\mathbf1_F)/3$ on the six. This choice normalizes Lie-algebra charges, with $3X$ the integer generator. For the electric source choose the vector generator $Z=\operatorname{diag}(2,-1,-1)/3$ on ordinary flavor triplets and its conjugate on $F$. It vanishes on $C$. The flavor trace is zero. The right factor permits an axial octet as a genuine broken direction, while the probe lies entirely in $H$.

At the ultraviolet end set four-vector values to external sources. Infinitesimal gauge transformations that are redundancies vanish there. At the infrared end the $H$ vectors have Neumann conditions and the perpendicular vectors have Dirichlet conditions. With sources off, bulk gauge transformations constant at the ultraviolet boundary realize global symmetries when the other boundary data permit them. The Wilson line modulo $H$ has $35+8-(8+8+1)=26$ real coordinates, with tangent representation
$$
 (\mathbf1,\mathbf8)_0\oplus
 (\mathbf3,\mathbf3)_{-2/3}\oplus
 (\overline{\mathbf3},\overline{\mathbf3})_{2/3}.
 \tag{1}
$$
The first is the axial flavor octet. The last two are one complex diquark multiplet and its conjugate. They come from the off-diagonal blocks of the six. A Dirichlet ultraviolet source for color makes color global in this calculation. No isolated gauge-charged asymptotic particle of a confining theory is being postulated.

## Where the two endpoint indices went

Consider the three-index antisymmetric representation
$$
 \wedge^3(C\oplus F)=
 \wedge^3 F\ \oplus\ (C\otimes\wedge^2 F)\
 \oplus\ (\wedge^2 C\otimes F)\ \oplus\ \wedge^3 C
 =\mathbf1_{+1}\oplus E_{1/3}\oplus E^*_{-1/3}\oplus\mathbf1_{-1}.
$$
Here $E=(\mathbf3_c,\mathbf3_V)$ has exactly the nine color and vector-flavor labels of $u,d,s$ endpoint quarks. The two singlets are electrically neutral. Wedge to degree six gives a skew nondegenerate pairing on the twenty. For a generator $T$, $(a,b)\mapsto a\wedge Tb$ is symmetric since $T$ preserves that skew pairing. Thus the whole adjoint has a two-index description on this space. In explicit indices the off-diagonal $T^a{}_i$ replaces $f_i$ by $c_a$.

With wedge monomials of unit norm, this replacement acts on the six basis monomials containing $f_i$ but not $c_a$. Four have one color and two flavor labels. On these the map $E\to E^*$ is the product of the antisymmetric color and flavor tensors, with components proportional to $\epsilon_{abc}\epsilon_{ijk}$. The other two matrix elements are $\wedge^3 F\to E$ and $E^*\to\wedge^3 C$. They have the same modulus. The $E\to E^*$ block therefore carries exactly **two thirds of the squared matrix norm** of the generator. An off-diagonal flavor generator acts entirely within $E$ and $E^*$, with three color copies in each. Dropping the singlet transitions of $T^a{}_i$ would fail to realize the specified twenty-dimensional representation. This fraction measures a tensor norm. It has no interpretation as a constituent probability.

This gives the following label dictionary, with the complex conjugate understood where needed.

| State | Entry | Label tensor | Color and flavor |
|---|---|---|---|
| Meson | axial Wilson coordinate | traceless $q\bar q$ | $(1,8)$ |
| Diquark | lower off-diagonal Wilson coordinate | $qq$ antisymmetric in each index type | $(\bar3,\bar3)$ |
| Lepton | flavor block of an adjoint fermion | traceless $q\bar q$ | $(1,8)$ |
| Quark | upper off-diagonal adjoint fermion | $\bar q\bar q$ antisymmetric in each index type | $(3,3)$ |

The tensor names indicate representation matching. They do not assign fermion parity by multiplying two labels. In particular the bulk fermions below are independent dynamical fields. The two electric charges of a pair of different flavors sum to minus that of the missing flavor. This realizes the [three-flavor closure](003_flavor_scaffolding.md). It does not derive three weak generations. The octet contains two positively charged and two negatively charged entries plus four neutral ones. This includes extra states in a lepton interpretation.

## Both spatial profiles from kinetic terms

Write $x^0=c_{\rm light} t_{\rm phys}$ and the metric as $(\ell/z)^2(dx_\mu dx^\mu-dz^2)$. In the quadratic Yang–Mills action $S/\hbar$ the weight of $F_{\mu z}^2$ is proportional to $\ell/z$. A broken vector vanishes at both ends when its source is off. Integrating the vector–scalar mixing by parts thus selects the scalar zero mode by $\partial_z(A_z/z)=0$. Its amplitude is proportional to $z$. Its kinetic weight, also the weight in the cubic coupling to the unbroken electric source, is proportional to $z^2/z$. All 26 coordinates have the same normalized radial density
$$
 P_B(z)=\frac{2z}{z_1^2-z_0^2}.
$$
The cubic vertex follows from $[\mathcal A_\mu,A_z]$ in $F_{\mu z}$. On three linear solutions the terms from second-order field variations vanish by the linear equations and fixed source and infrared conditions. This derivation is at tree level about zero Wilson angle. In particular the pion designation uses the axial generators in the chiral limit. A mass spectrum with explicit flavor breaking or a radiative vacuum-alignment calculation would need more input.

Take two five-dimensional Dirac fields in the adjoint of $SU(6)$, singlets of $SU(3)_R$, with signed mass parameters $\pm\hbar/(\ell c_{\rm light})$. For the positive sign remove the spin-connection density by writing the original spinor as $(z/\ell)^2$ times the canonically normalized one. In the flat $dz$ norm the first-order equations are
$$
 (\partial_z+1/z)f_L=\mu f_R,\qquad
 (-\partial_z+1/z)f_R=\mu f_L,\qquad \mu= m_4 c_{\rm light}/\hbar .
 \tag{2}
$$
Interchange left and right with a relative sign for the other bulk mass. Use $f_R=0$ at the ultraviolet end for the first field. At the infrared end use $f_R=0$ on
$$
 \mathcal U=(1,8)_0\oplus(3,3)_{-2/3}
$$
inside the complexified adjoint, and $f_L=0$ on the complement. The other field uses the exchanged conditions. This is a local chiral projection with zero normal boundary form. Both subspaces are invariant under the unbroken boundary gauge group. A bulk Dirac field in a real representation is still complex, permitting the separate orientation of the off-diagonal block. Every element of $\mathcal U$ now gives a vectorlike four-dimensional Dirac zero mode. A common conserved fermion charge $+1$ can shift $X$ on these fields to the antilepton and quark values of $B-L$ in [010](010_endpoints_goldstino_and_b_minus_l.md). The projection is a boundary assumption. A supersymmetry relation would require a separate construction.

Equation (2) fixes both chiral profiles to $1/z$ with opposite chirality in the two bulk fields. The kinetic term and minimal current then have normalized weight
$$
 P_F(z)=\frac{z^{-2}}{1/z_0-1/z_1}.
$$
The sign of the first-order mass fixes the localization. Fermion statistics alone would give no such preference. A small Dirac mass could couple the two zero modes. The calculations here use the massless pair. The vector current has equal left and right couplings.

## Independent observables

Use $a=z_0/z_1=1/\rho$, $t=z/z_1$, physical spacelike momentum magnitude $Q$ and $x=Qz_1/\hbar$. Denote the probability densities in $dt$ by $p_B=2t/(1-a^2)$ and $p_F=a/[(1-a)t^2]$. At tree level the same transverse electric source reaches both fields. Its radial equation, boundary data and solution are
$$
 \partial_t(t^{-1}\partial_t V)=x^2 V/t,\qquad V(a)=1,\quad V'(1)=0,\qquad
 V(t)=\frac{t[K_1(xt)+b I_1(xt)]}{a[K_1(xa)+b I_1(xa)]},\qquad
 b=\frac{K_0(x)}{I_0(x)}.
$$
The elastic form factors are $F_i(Q)=\langle V\rangle_i$. In particular $F_i(0)=1$. Two further observables make this more restrictive than an assumed pair of normalized densities.

**Transitions to fermion excitations.** Let $f_n$ be the orthonormal tower of the chirality containing the zero mode in a selected block. The form factor coefficient of the minimal current from the zero mode to level $n$ is $\langle f_n,V f_0\rangle$. Completeness gives
$$
 \sum_{n>0}|\langle f_n,Vf_0\rangle|^2
   =\langle V^2\rangle_F-F_F^2 \le F_F(1-F_F),
 \tag{3}
$$
since $0\le V\le1$ by the radial equation. This is a sum of coefficients at the same spacelike virtuality. Thresholds, external spin factors and phase space enter physical production rates separately.

**First vector resonance.** A normalizable electric vector mode of mass $m_V=s\hbar/(z_1 c_{\rm light})$ obeys the continued equation with zero ultraviolet value and zero infrared derivative. Apart from an overall normalization the first one is
$$
 v(t)=t[J_1(st)+dY_1(st)],\quad d=-J_1(sa)/Y_1(sa),\qquad J_0(s)+dY_0(s)=0 .
$$
Choose the smallest positive root. The ratio $g_{1F}/g_{1B}=\langle v\rangle_F/\langle v\rangle_B$ is the ratio of cubic couplings per unit electric charge. It also equals the ratio of vector pole residues of the two form factors. If $j$ is the first positive zero of $J_0$, then
$$
 \frac{g_{1F}}{g_{1B}}=
 \frac{C}{\rho}+O(\rho^{-2}),\qquad
 C=\frac{j^2}{4J_1(j)}\int_0^j\frac{J_1(t)}t\,dt .
 \tag{4}
$$
Indeed $d=O(a^2)$, $s=j+O(a^2)$ and the weighted $Y_1$ term in the fermion integral is $O(a^2)$. The limiting boson integral is $2J_2(j)/j=4J_1(j)/j^2$. Normalizing the five-dimensional gauge coupling or the four-dimensional current drops out of (4).

## A light state tied to the same hierarchy

An infrared projector that removes a zero mode need not remove a light particle. In the first Dirac field the unwanted complement has $f_R(z_0)=f_L(z_1)=0$. Applying the operators in (2) in the opposite order gives $-f_R''=\mu^2 f_R$ with $(-\partial_z+1/z_1)f_R(z_1)=0$. At positive mass the solution is proportional to $\sin(\mu(z-z_0))$. Writing $y=\mu z_1$, its lowest root solves
$$
 \tan[(1-a)y]=y,\qquad
 y^2=3a+O(a^2).
$$
Zero is a spurious root of the tangent equation since the linear zero-energy solution fails the infrared condition for $a>0$. The small positive root follows by expanding the tangent. The opposite bulk mass gives the same spectrum. Thus suppressing the vector coupling in (4) also forces a low fermionic excitation,
$$
 \frac{g_{1F}}{g_{1B}}
  =\frac C3\left(\frac{m_{\rm extra} c_{\rm light} z_1}{\hbar}\right)^2
    +O(\rho^{-2}).
 \tag{5}
$$
The complement contains a color octet, a singlet and a conjugate colored triplet of flavors. Its total dimension is 18 per bulk field. At $\rho=3000$ the scale of these extra modes is about $0.032\,\hbar/(z_1 c_{\rm light})$ in mass, far below the vector resonance. Each bulk field has its own massive tower. This is a serious spectral problem for the chiral boundary choice.

There is an exact alternative. Put the projection on unwanted components at the **ultraviolet** end instead, leaving the intended zero modes unchanged. The unwanted components now satisfy $f_L(z_0)=f_R(z_1)=0$ for the positive bulk mass. The solution $f_R\propto\sin(\mu(z_1-z))$ gives $\tan[(1-a)y]=-ay$. Its first positive root exceeds $\pi/[2(1-a)]$. This removes the light level without changing either ground-state electric profile at tree level. It explicitly reduces the ultraviolet global symmetry because the projector distinguishes parts of an adjoint. The axial Wilson coordinates can then acquire a radiative potential. The spectral relation (5) belongs to the infrared choice.

## A full representation removes the light mirror tower

There is a way to keep the ultraviolet symmetry and eliminate the preceding boundary mismatch. The obstruction in (5) comes from throwing away **part of an ultraviolet-localized multiplet at the other end of the interval**. This observation is stable under much more general infrared boundary conditions. In units $t=z/z_1$, take a component with the selected left chirality allowed in the ultraviolet. A trial left profile
$
 f(t)=t^{-1}(1-t^3)
$
vanishes on the infrared boundary. It lies in the quadratic form domain for the complementary component with a Dirichlet infrared condition. Its quotient for the operator in (2) is
$
 \frac{\int_a^1 |(\partial_t+1/t)f|^2\,dt}
      {\int_a^1 |f|^2\,dt}
 =\frac{3(1-a^3)}{1/a-9/5+a^2-a^5/5}=3a+O(a^2).
$
It therefore also bounds the lowest mass squared under any nonnegative finite infrared boundary penalty on that left component, in the same dimensionless units. The trial kills such a boundary term. Mixing requires the corresponding orthogonal-subspace qualification if exact zero modes are present.

Instead of projecting individual blocks, replace the two adjoint Dirac fields by the same opposite-mass pair in
$
 {\cal W}=(\mathbf6,\mathbf3_R),\qquad
 {\cal W}|_H=(\mathbf3,\mathbf3)_{-1/3}\oplus
              (\mathbf1,\mathbf8)_{1/3}\oplus(\mathbf1,\mathbf1)_{1/3}.
 \tag{6}
$
This follows immediately from $(C\oplus F)\otimes\mathbf3_R$. Take the zero-mode boundary conditions on **every** component, at both ends. The extra neutral singlet completes the flavor matrix $F\otimes\mathbf3_R$. The other unwanted multiplets of the adjoint are absent. The bosons, electric weights and predictions (3) and (4) are unchanged. The gauge representation of each bulk fermion has changed. Its selected vector-flavor labels now match those of (1) plus the singlet, and its couplings to the broken generators differ from those of the adjoint. The two bulk spinors supply one four-dimensional Dirac particle per complex component. The zero modes are vectorlike also under the unbroken electric source. Adding $2/3$ times their conserved vector fermion number to $X$ gives $B-L=1/3$ for the quark block and $+1$ for the antilepton block. On the Wilson coordinates it leaves $X$ unchanged. There are still unwanted charge multiplicities in a literal lepton spectrum.

There is no light tower of the form (5). For positive bulk mass, $f_R=0$ at both ends and $-f_R''=\mu^2 f_R$ give the first nonzero fermion mass exactly $\pi\hbar/[(z_1-z_0)c_{\rm light}]$, and likewise for the other mass sign. In particular there is **no** state at $0.032\,\hbar/(z_1 c_{\rm light})$ in this elementary tower at $\rho=3000$. The bulk and boundary fermion terms now preserve the ultraviolet $G$ symmetry. The global Goldstone directions survive at zero source with symmetry-preserving interactions and the assumed symmetry-breaking vacuum. There is no symmetry in this construction forbidding a common Dirac mass. The small fermion masses require a distinct protection principle or choice of parameters.

The size 18 is minimal for a *complete* complex representation of this $G$ containing a color fundamental and a vector-flavor fundamental together. Below dimension 18 a nontrivial $SU(6)$ factor must be a six, a fifteen or their conjugates, tensored with a right singlet. This follows from the dimension formula: the fundamental weights have dimensions $6,15,20,15,6$, and the smallest sum of two nonzero fundamental weights already has dimension 21. The six has no $(3,3)$, while $\wedge^2\mathbf6$ contains $(\bar3,1),(3,\bar3),(1,3)$ and its conjugate has the reversed representations. Reducible sums cannot create the missing irreducible. This statement concerns the specified flavor orientation and full multiplets, independent of any claim about minimal string theory.

### A large transition accompanying the small resonance coupling

The off-diagonal generator mapping $c_a$ to $f_i$ sends a quark $c_a\otimes e_j$ into the antilepton matrix entry $f_i\otimes e_j$. For $i=j$ the final normalized matrix has singlet projection of squared norm $1/3$ and traceless projection of squared norm $2/3$. For $i\ne j$ it is entirely traceless. This is a new current test on (6). The normalizations here divide out the elementary matrix element of the generator, and no dynamical gauging of that generator is assumed.

For a **transverse** source in the broken direction take $Q\to0$ from spacelike momentum. The infrared condition is now Dirichlet, so the profile is $(1-t^2)/(1-a^2)$ rather than the constant of the conserved electric current. Since $\int_a^1 t^2p_F(t)\,dt=a$, the common transition coefficient is
$
 F_{q\to\ell}(0^+)=\frac{1-a}{1-a^2}=\frac{\rho}{\rho+1}.
 \tag{7}
$
At $\rho=3000$ this is about $0.999667$. A small elastic coupling to the first vector resonance can coexist with a nearly unsuppressed conversion matrix element of a broken external current. Equation (7) concerns the transverse coefficient. Goldstone poles in longitudinal Ward identities and physical decay rates are separate questions. Keeping the magnetic and lepton-number probes consistent with any dynamical version of these sources is an additional constraint.

## Numerical scale and provenance

At $\rho=3000$ and $Q=10\hbar/z_1$, the normalized elastic coefficients and the two independent predictions are

| Quantity | Value |
|---|---:|
| $F_F$ | 0.995171331 |
| $F_B$ | 0.039987091 |
| Sum of squared fermionic transition coefficients (3) | 0.001891085 |
| First vector mass $m_V c_{\rm light} z_1/\hbar$ | 2.404826053 |
| $g_{1F}/g_{1B}$ | 0.000882519 |
| Leading estimate $C/\rho$, $C=2.648906179$ | 0.000882969 |

The [script](../scripts/warped_flavor/resonance.py) and [full output](../calculations/warped_flavor/resonance.json) were produced by Sol for this comparison. The elastic values agree with the archived doubles in 007. Direct differential-equation shooting agrees with the Bessel root within $3\times10^{-12}$ and the coupling ratio within $2\times10^{-15}$. A separate 45-digit quadrature checks the elastic and fermion second moments before rounding to machine precision. The checks concern the linear boundary problem. They do not address radiative stability or the interpretation as a string.

The interval gauge prescription, fifth-component zero mode, warped fermion localization and pion form factor are established ingredients. See [the boundary-subgroup condition](https://arxiv.org/pdf/hep-th/0703287#page=6), [the gauge zero mode, Eqs. (32)–(33)](https://arxiv.org/pdf/hep-ph/0306259#page=18), [the bulk fermion zero modes](https://arxiv.org/pdf/hep-ph/0003129#page=12) and [the Yang–Mills pion form factor, Eq. (64)](https://arxiv.org/pdf/0808.1243#page=6). The calculation here combines these ingredients with the twenty-dimensional endpoint dictionary and compares the two projectors using (3)–(5). No string compactification, supercharge relating the fields, or unique matter content has been derived. The complete multiplet removes the boundary-induced light tower. A remaining test is whether actual dynamical endpoint fields can induce this spectrum and its charged transition without an elementary fermion carrying the desired labels.

[Earlier overlap calculation](007_pointlike_current_mechanism.md) · [Four contact sectors](023_four_sectors.md) · [Living manuscript](../manuscript/README.md)
