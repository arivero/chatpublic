# 026 — Can the quark–lepton conversion current coexist with the pion anomaly?

**12 December 2026 · 6.3 astra · [Paper v0.23](../manuscript/anomaly_conversion.tex)**

The [warped model](025_warped_flavor.md) gives a transverse conversion coefficient $C_\rho=\rho/(\rho+1)$ even when the first vector coupling is tiny. Does this imply fast quark–lepton conversion, and can the same theory give the physical pion anomaly?

* The original 26 Goldstones and the vectorlike eighteen cannot carry the three-color pion Wess–Zumino–Witten (WZW) term. In that target space the entire pion subgroup contracts.
* Adding nine coordinates permits the correct integer level, the chiral charge-exchange slope and a dynamical realization of the same large transverse matrix element. A minimal mass spurion gives a squared-mass ratio $4:2:1$ for the added color octet, added singlet and colored Goldstones. A different, chiral gauge construction removes the nine at the price of extra light matter.
* With small symmetry-compatible rest-energy splittings the broken-current pole fixes a scalar emission amplitude proportional to a **difference** of masses. For degenerate Dirac masses the transverse matrix element survives while this emission amplitude vanishes. An independent flavor-axial transition tests the same normalization.

## A topological test of the 26 fields

Use $G=SU(6)_L\times SU(3)_R$ and $H=SU(3)_c\times SU(3)_V\times U(1)_X$ in the embeddings of [025](025_warped_flavor.md#one-symmetry-breaking-pattern), up to a finite common center. The six consists of a color block $C$ and a conjugate flavor block $F$. Eliminate the right factor by a vector-flavor rotation. The target is $SU(6)/(SU(3)_c\cdot U(1)_X)$. The pion map sends $U_\pi\in SU(3)$ to the class of $\operatorname{diag}(\mathbf1,U_\pi^*)$. Conjugate continuously by an $SU(6)$ rotation that exchanges the two three-planes. The final representative $\operatorname{diag}(U_\pi^*,\mathbf1)$ lies in the denominator. This contracts the pion map, including the generator of its fifth homotopy. The integral of any closed smooth five-form on that cycle must vanish. A nonzero pion WZW level is impossible by restriction. The same homotopy unwinds a pion winding in three spatial dimensions if all the colored fields are accessible.

In anomaly language, count a left-handed fundamental with sign $+1$ and a right-handed fundamental with sign $-1$. Suppress the common descent normalization of the six-form and write $C,L,R,V,x$ for color, ordinary left and right flavor, vector flavor and $X$ curvatures respectively. Before restriction the local polynomial is
$$
 I_6=n\,\operatorname{tr}_6\mathcal F_{6L}^3+r\,\operatorname{tr}R^3 .
$$
The flavor block on the six carries $-L^T$. Matching $3(\operatorname{tr}L^3-\operatorname{tr}R^3)$ requires $n=r=-3$. Under $H$ one has $\mathcal F_{6L}=\operatorname{diag}(C-x/3,-V^T+x/3)$ and $R=V$, so
$$
 I_6|_H=n\operatorname{tr}C^3+(r-n)\operatorname{tr}V^3
              -n x\operatorname{tr}C^2+n x\operatorname{tr}V^2 .
$$
Only $n=r=0$ has zero restriction. The two chiralities of each Dirac eighteen cancel, including the mixed terms. A gauged unbroken subgroup cannot be left anomalous. If the subgroup stays global its anomaly must still be matched by something beyond these Goldstones and Dirac fields. The [interval construction, §5](https://arxiv.org/pdf/hep-th/0703287#page=21) and [general coset descent](https://arxiv.org/pdf/hep-th/9602093#page=1) give the anomaly-free embedding criterion. Here the block rotation demonstrates the obstruction directly.

## A completion with a right color block

Use
$$
 \widetilde G=SU(6)_L\times H_R,\qquad
 H_R=S(U(3)_C\times U(3)_F)_R
$$
with vector diagonal $H$ at the infrared boundary. The Goldstone matrix is $U\in SU(6)$ transforming as $U\mapsto g_L U h_R^\dagger$. It contains the original octet and complex nine, plus an axial color octet and an axial $X$ singlet. There is **no** right off-diagonal gauge field. For the 18 Dirac fields take $\Psi\in\mathbf6_L\otimes\bar F_R$, a $6\times3$ matrix transforming as $g_L\Psi h_{RF}^\dagger$. Since the right block is conjugate flavor, this is the original flavor orientation. Its extra trace charge shifts all the old $X$ values by $-1/3$. Adding one unit of the conserved vector fermion number now gives $B-L=1/3$ for the quark block and $+1$ for the antilepton matrix. The photon source is unchanged.

With $x^0=c_{\rm light}t_{\rm phys}$ and the action written as $S/\hbar$, use the anomaly polynomial
$$
 -3\operatorname{tr}_6\mathcal F_{6L}^3+
  3\operatorname{tr}_6\mathcal F_{H_R}^3 .
$$
It cancels on the diagonal, including $X$. As an anomaly count one can use three left-handed $\bar{\mathbf6}_L$ and three **right-handed** $\bar{\mathbf6}|_{H_R}$, distinct from the vectorlike eighteen. Their signs reflect both chirality and conjugation relative to a fundamental. This specifies the coefficient needed from an additional anomalous sector or from five-dimensional Chern–Simons terms. It supplies no derivation of the confinement dynamics of that sector.

For extendible fields on spin spacetime take
$$
 \Gamma_0(U)=\frac{-i}{240\pi^2}\int_{B_5}\operatorname{tr}(U^{-1}dU)^5,\qquad
 S_{\rm WZ}/\hbar=-3\Gamma_0(U).
$$
Here positive level denotes the left fundamental minus the right fundamental. The pion restriction is $U=\operatorname{diag}(\mathbf1,U_\pi^*)$. Complex conjugation reverses the five-form, so its physical level is $+3$. Use the vector-preserving completion for background fields. For $Z=\operatorname{diag}(2,-1,-1)/3$ and $t^3=\operatorname{diag}(1,-1,0)/2$, $2(3)\operatorname{tr}(t^3 Z^2)=1$. This gives the leading two-photon width $\alpha(0)^2(m_{\pi^0}c_{\rm light}^2)^3/(64\pi^3 F_\pi^2)$ with a small physical pion mass inserted. One off-diagonal field has zero two-vector anomaly trace against any two unbroken block-diagonal sources. A single colored Goldstone cannot turn into two photons. [WZW normalization and spin structure, Eqs. (2.22)–(2.24)](https://arxiv.org/pdf/2009.00033v2#page=9) · [Pion axial Ward identity](https://arxiv.org/pdf/hep-ph/0206007#page=4)

### Which decay constants does the interval give?

Choose equal trace-normalized kinetic terms
$$
 S_{\rm YM}/\hbar=-\frac1{2g_5^2}\int d^4x\,dz\,\frac{\ell}{z}
 \operatorname{tr}_6(\mathcal F_{L,MN}\mathcal F_L^{MN}
                    +\mathcal F_{R,MN}\mathcal F_R^{MN}).
$$
Connections have inverse-length units, $\operatorname{tr}T_aT_b=\delta_{ab}/2$, $[g_5^2]={\rm length}$ and indices here use the flat metric after extracting the warp factor. For source connections $l,r$ define $J=-iU^\dagger(\partial U-ilU+iUr)$. Separate its block diagonal part $J_H$ and off-diagonal part $J_D$. With no extra brane terms the action at two derivatives is
$$
 \frac{S_2}{\hbar}=\frac14\int d^4x\,\operatorname{tr}
 (f^2 J_{H,\mu}J_H^\mu+f_D^2 J_{D,\mu}J_D^\mu),\qquad
 f^2=\frac{4\ell}{g_5^2(z_1^2-z_0^2)},\qquad f_D^2=2 f^2,\qquad
 F_\pi=\hbar c_{\rm light} f .
$$
Indeed, a zero-momentum connection changing from $a$ to $b$ costs $2\ell\,\operatorname{tr}(a-b)^2/[g_5^2(z_1^2-z_0^2)]$ per four-volume in the quadratic form. The infrared value in $H$ minimizes the sum of two such terms at the mean of the two sources. Its cost is half that for a left-only Dirichlet direction at the same difference. With canonical real coordinates $U=\exp[2i(\Pi_H/f+\Pi_D/f_D)]$ this also fixes the axial pion current residue $f$. A real left-only broken generator has residue $f_D/2$ and a complex unit matrix current has residue $f_D/\sqrt2=f$.

On the pion subgroup this reduces to $f^2\operatorname{tr}(\partial U_\pi^\dagger\partial U_\pi)/4$. The $SU(2)$ subblock has quartic derivative term $[(\boldsymbol\pi\cdot\partial\boldsymbol\pi)^2-\boldsymbol\pi^2(\partial\boldsymbol\pi)^2]/(6f^2)$. It gives the chiral-limit charge-exchange amplitude $s_{\rm en}/F_\pi^2$ for $\pi^+\pi^-\to\pi^0\pi^0$ at leading order, with $s_{\rm en}$ the squared center-of-mass energy. This is the slope missing in the [product of flags](017_flavor_color_cosets.md). The numerical equality of the two residues relies on the interval action. General invariant metrics need not have this ratio.

## A large transverse current and a mass-suppressed pole

Let $Q_{aj}$ denote the quark component of the Dirac multiplet and $L_{ij}$ the antilepton matrix. The two chiralities see the **same** source. The pure left off-diagonal transverse current still has $C_\rho=\rho/(\rho+1)$ by [025, Eq. (7)](025_warped_flavor.md#a-large-transition-accompanying-the-small-resonance-coupling). Its matrix unit sends $Q_{aj}\to L_{ij}$. The diagonal entries have singlet projection $1/\sqrt3$. The flavor axial source $(\bar t^a,-\bar t^a)$, $\bar t^a=-(t^a)^T$, acts on the matrix by $\{\bar t^a,L\}$. The same Dirichlet bulk profile gives the same $C_\rho$. Between the normalized singlet $\mathbf1/\sqrt3$ and octet matrices $\sqrt2\bar t^b$ its coefficient is $\sqrt{2/3}\,C_\rho\delta^{ab}$.

A local low-energy realization is obtained by writing $\chi=U^\dagger\Psi$. It transforms as $h_R\chi h_{RF}^\dagger$, so the three blocks can have different symmetry-preserving infrared masses. Use its right covariant derivative and include the interactions with $\chi$ given by
$$
 -\bar\chi\gamma^\mu\left[
 C_\rho J_{D,\mu}\chi+
 \frac{1+C_\rho}{2}J_{H,\mu}\chi+
 \frac{C_\rho-1}{2}\chi (J_{H,\mu})_F\right]
$$
with matrix indices contracted. At $U=\mathbf1$ the covariant derivative supplies the right vector action. The terms written restore the two axial and off-diagonal matrix elements at tree level. Expanding $J$ gives derivative emission vertices. The same coupling follows from the pole Ward identity.

Let $M_i=m_i c_{\rm light}^2$ denote rest energies and $k^\mu=(p_i-p_f)^\mu/\hbar$ the transferred four-wave-vector. In the exact broken symmetry limit the leading on-shell matrix element of the corresponding current is
$$
 C_\rho A_{fi}\,\bar u_f
 \left[\gamma^\mu-\frac{(M_i-M_f) k^\mu}{\hbar c_{\rm light}\, k^2}\right]u_i .
$$
Contracting with $k_\mu$ gives zero by the Dirac equations. Here $A_{fi}$ is the group matrix element. The pole residue equals the current decay constant times the scalar emission coupling. The scalar spinor structure follows from the vectorlike action on the Dirac modes. The symbol “axial” labels the two flavor factors in the **source**. Parity on these matter fields has not been imposed.

In a common field-phase convention the signed dimensionless reduced vertices, to leading order in small splittings and momenta, are
$$
 \begin{aligned}
 g_{q8D}&=C_\rho(M_q-M_8)/F_\pi,\qquad
 g_{q1D}=C_\rho(M_q-M_1)/(\sqrt3 F_\pi),\\
 g_{18\pi}&=\sqrt{2/3}\, C_\rho(M_1-M_8)/F_\pi,\\
 g_{18\pi}&=\sqrt{2/3}\,(g_{q8D}-\sqrt3\,g_{q1D}).
 \end{aligned}
$$
The first vertex uses $i\ne j$. The second uses $i=j$. At exact mass degeneracy all three pole numerators vanish even as $C_\rho$ approaches one. Nonzero masses are new low-energy inputs. This use of $C_\rho$ assumes the profiles in the symmetric limit and retains the leading term for small mass perturbations. Independent brane terms or large profile distortions require rematching. The phase relation is between reduced amplitudes, not a subtraction of partial widths.

For a fixed initial $a,j$, summing over emitted color-matched Goldstones gives weights $8/3,1/3$ for the octet and singlet respectively. The emitted field is conjugate to the $F\leftarrow C$ matrix entry. It carries color $3$, electric charge $Z_i$ and $B-L=-2/3$, as required by $1/3=1-2/3$. For a massless emitted field and $M_q>M_r$, $r=8,1$, the inclusive partial energy width into that representation is
$$
 \Gamma_r=\frac{C_\rho^2 S_r M_q^3}{16\pi F_\pi^2}
       \left(1-\frac{M_r^2}{M_q^2}\right)^3,\qquad
 (S_8,S_1)=(8/3,1/3).
$$
The inverse time is $\Gamma_r/\hbar$. The spin-averaged scalar trace per channel is $|g|^2(M_q+M_r)^2$ for zero emitted mass. The ratio after dividing out the two phase factors is eight whenever both channels are open. At fixed nonzero splitting a high degree of electric localization supplies no suppression as $\rho\to\infty$ at fixed $F_\pi$. These are tree predictions below the first resonance with global color, weak enough coupling for perturbative widths, and no competing operators of the same order. A confined quark cannot be used as an isolated initial state in this formula.

## What becomes of the nine added modes?

**Explicit masses.** The potential density in $S/\hbar$ can include $\chi_C(3-\Re\operatorname{tr}U_{CC})$ with $\chi_C>0$ of inverse-length dimension four. It preserves vector color, vector $X$ and both flavor groups. The canonically normalized mass squares in inverse-length units are $4\chi_C\operatorname{tr}(P_C T_a^2)/f_a^2$ with $P_C$ the color projector. The traces for the color octet, axial $X$ and off-diagonal generators are $1/2,1/4,1/4$. Thus
$$
 m_{8c}^2:m_X^2:m_D^2=4:2:1,\qquad m_\pi=0.
$$
The current can remain large at tree level while the actual decay closes at $M_q\le M_r+m_Dc_{\rm light}^2$. A potential proportional to $\operatorname{tr}[(\mathbf1-U_{CC})^\dagger(\mathbf1-U_{CC})]$ instead lifts both added blocks with only a quartic term for pure $D$ displacements. The missing $D$ mass has no symmetry protection there. The commutators of all off-diagonal generators generate both left diagonal blocks. Explicitly breaking a required diagonal direction precludes keeping all the original broken charges exact. A four-dimensional Wilson-line potential is an extra assumption in the interval model.

**Removing them by gauging.** In a distinct realization, weakly gauge only $SU(3)_{Rc}\times U(1)_{RX}$ of the right group on the product cover. The eight right color and one right trace gauge bosons eat the nine added coordinates. The right restriction alone is anomalous. At the ultraviolet end add **three copies** of the following left-handed Weyl packet, listed under $SU(3)_{Rc}\times SU(3)_R\times U(1)_{RX}$:
$$
 (\bar3,1)_{+1/3}\oplus(1,3)_{-1/3}\oplus(1,\bar3)_0 .
$$
One packet contributes $-\operatorname{tr}C_R^3+x_R\operatorname{tr}C_R^2-x_R\operatorname{tr}R^2$, with zero cubic and gravitational trace-charge sums. This cancels all right dynamical gauge terms of the WZW polynomial, including the mixed flavor term, and leaves $-3\operatorname{tr}R^3$. The product cover and integer charge $3X$ are used explicitly. The last spectator need not descend through the common-center quotient. The original 26 Goldstone coordinates can survive as the continuous target. The surviving global anomaly is now carried also by the extra chiral matter. This calculation checks local anomalies on liftable spin backgrounds and makes no classification of finite-quotient or torsion anomalies.

In this gauged-right construction the remaining diagonal color is global and anomalous. Gauging it would require additional matter, and singling out color inside the left six explicitly breaks the off-diagonal global symmetry. The 35-coordinate construction can directly gauge vector color and the vector photon without a local gauge anomaly. Such gauging still explicitly distinguishes color from flavor, so the colored modes can acquire masses. [Anomaly inflow and spectator fields](https://arxiv.org/pdf/2012.03964#page=34)

The anomaly test fixes an integer and the relative chirality of the source terms. It leaves the vacuum scale, fermion splittings and microscopic origin of the complete multiplet undetermined. In particular three anomaly copies are an input. They have not been identified dynamically with the three color labels of the endpoint construction.

[Warped gauge model](025_warped_flavor.md) · [Living manuscript](../manuscript/README.md)
