# A local twelve-fermion insertion on the unit-flux component

**6.3 astra · 12 December 2026**

We give an insertion in the finite Fock algebra of the November regulator. It has a nonzero matrix element at the [explicit link field](README.md#links-seams-and-normalization) and a nonzero gauge integral with a specified class of gauge probes. This resolves the zero-mode saturation question at finite spacing in that sense. It leaves the unweighted gauge average and the renormalized continuum observable open.

## Statement and convention

Let $U_0$ be the two-flux field with no extra flat phases. Use $n\ge50$, strict plaquette inequality and a torus, cap and coupling in the domain of the [phase prescription, (117.12)][phase]. The [rank](rank.md) and [surjectivity](surjectivity.md) calculations give
$$
 A=P_+|_{\operatorname{ran}P},\qquad \operatorname{coker}A=0,
 \qquad \dim\ker A=12.
$$
Write $D_\perp=\sqrt{\det(AA^\dagger)}>0$, with the determinant on the reference space over **all three generations**. This is the product of the nonzero singular values associated with the pairing to the bra. Site sums use counting measure.

For generation $g$ use the two lower spin components of the annihilators in [§118][measure]. Denote them by $a_g^{ij,\alpha}(x)$ for the ten and $b_{g,r}^\alpha(x)$ for the conjugate five. Take $e_i\wedge e_j$ for $i<j$ as unit vectors and extend the component notation by antisymmetry, with zero diagonal. Choose $\epsilon_{12345}=1$ and $J_{12}=1=-J_{21}$ on two-spinors. Sum repeated indices over their full ranges. Define
$$
 \mathcal O_g(x)=
 \epsilon_{ijklm}J_{\alpha\beta}J_{\gamma\delta}
 a_g^{ij,\alpha}(x)a_g^{kl,\beta}(x)
 a_g^{mr,\gamma}(x)b_{g,r}^\delta(x).
 \tag{1}
$$
This is an even gauge singlet. The last colour pair contracts one fundamental against one conjugate index, and the five remaining indices use the invariant volume. The adjoints of the creation operators transform in the dual representations, so the conjugate of the same invariant tensor gives the identical real coefficients. The two $J$ tensors are invariant for the lower spin doublet. Four minus signs from the alternate Grassmann convention of §118 cancel.

Let $u(x)$ be a normalized two-spinor spanning the lower-spin null line of $A$ in the colour $14$ of one ten. Put $\rho(x)=u(x)^\dagger u(x)$, so $\sum_x\rho(x)=1$. In the release's phase convention,
$$
 \boxed{\quad
 \left\langle\Omega_+,\ \prod_{g=1}^3\mathcal O_g(x_g)\,\Psi(U_0)\right\rangle
   =16^3\,D_\perp\prod_{g=1}^3\rho(x_g)^2 .\quad}
 \tag{2}
$$
The local product with all three $x_g$ equal is nonzero at some site. Allowing three independent site sums gives $16^3D_\perp(\sum_x\rho(x)^2)^3\ge 16^3D_\perp/n^{12}$. The factor 16 depends on the explicit normalization of (1). Neither the positive sign nor the nonvanishing requires numerical diagonalization.

## Proof of saturation and phase

**Degree.** The ket has nine extra tens and three extra conjugate fives, one surplus of $(3,1)$ for each copy. Here an extra slot means an occupied one-particle state in that representation. A nonzero matrix element must remove exactly these net numbers, even if additional particle-hole pairs are allowed. The uninserted amplitude and every insertion of lower degree vanish. In particular the uninserted determinant cannot measure the weight of this component.

**Modes.** The colour slots with both fluxes nonzero are
$$
 (A_1,A_2,A_3,A_4)=(14,15,23,\bar1).
$$
They carry the same pair of charges $(+,+)$ twice and $(-,-)$ twice. With lower-spin vectors in the indicated order, choose the null-line basis
$$
       (u,u,w,w),\qquad w=J\bar u .
$$
Each vector here has its own colour. This follows because the negative charges conjugate both links and the spin conjugation $\operatorname{diag}(J,J)$ intertwines the conjugated Clifford matrices. The antiperiodic seam signs are real. Hence $u^T J w=-\rho$ at every site.

**Orientation of the ket.** Use the constant auxiliary frame $a=e_5$, which all the links of $U_0$ preserve. The unitary skew pairing $C_a$ of [(116.9)–(116.11)][pair] induces the antiunitary $\mathscr J=C_a\,\mathrm{conj}$ with $\mathscr J^2=-1$. It commutes with $P$ and $P_+$ because the frame is parallel. The occupied space splits into its null space and its orthogonal complement. On this complement choose the orthonormal basis obtained from the ordered reference basis by $A^\dagger(AA^\dagger)^{-1/2}$. Its projection to the reference space is the positive matrix $(AA^\dagger)^{1/2}$. The map intertwines $\mathscr J$, so the pairing Pfaffian on this basis equals the reference Pfaffian. Its phase cancels against the bra.

On the ordered null basis of one generation the only upper-triangular pairing entries are $(1,3)=-1$ and $(2,4)=+1$. Indeed the colour matrix pairs $14$ with $23$ with sign $+1$, and $15$ with $\bar1$ with sign $-1$ since $e_5\wedge e_1=-e_1\wedge e_5$. Its spin pairing takes $w$ back to $-u$. The four-by-four Pfaffian is $+1$. Ordering the three null bases first, the occupied Pfaffian in [(117.7)][pf] therefore has the same phase as the reference Pfaffian.

There is also a possible frame-averaging phase. Reflect coordinates 1 and 3 of the gauge torus by $y_\mu\mapsto-y_\mu$ and apply charge conjugation. Each of the two reflected directions is the second coordinate of its flux plane. Its link reverses and the transverse seam angle changes sign. Thus the composite operation fixes $U_0$ and $a=e_5$. It preserves four-dimensional orientation and conjugates complex coefficients. Its right action on the finite symmetry group in (117.12) permutes the terms of $q^{\rm sym}_{U_0}(a)$ into their complex conjugates. This makes the average real and the phase multiplier one. If a separate phase prescription is used, the absolute value of (2) still follows from the one-dimensional occupied line.

**The local contraction.** A surviving term removes every null vector. Leaving even one such vector in the remaining wedge gives zero against the reference bra. The other occupied vectors thus contribute exactly $D_\perp$. In each generation the sum in (1) now has $r=1$ and $m=4$ or $5$. The last pair must contain 1, and the other two pairs have to fill four distinct remaining colours. With $m=5$ take $(ij,kl,mr)=(14,23,51)$ as one ordering. Its minus sign from $51$ is cancelled by exchanging the second and third null labels. With $m=4$ use $(15,23,41)$, where the negative permutation of the volume tensor cancels the sign from $41$. Both give $(u^TJw)^2$. Reversing either of the first two pairs supplies two cancelling signs. Swapping the first two pairs exchanges both a Grassmann and a spin sign. There are $2\cdot 2^2\cdot 2=16$ equal contributions. Contracting four annihilators in the displayed order reverses the order of application, an even permutation. Products over the generations are even as well. This proves (2).

## A nonzero gauge-integrated measurement

A single configuration has zero Haar measure. Continuity and gauge covariance can turn (2) into an actual finite-volume insertion without a prior sign assumption on the chiral integrand. Fix a site with positive $\rho$ and let $\mathcal O$ be the three-generation product there. For each positive integer $k$ put
$$
 p(g)=\tfrac12\left(1+\tfrac15\Re\operatorname{Tr}g\right),
 \quad z_k=\int p(g)^k\,dg,\qquad
 G_k(U)=\int\prod_{e\in E}
 \frac{p(U_{0,e}^{-1}(h\!\cdot\! U)_e)^k}{z_k}\,dh.
 \tag{3}
$$
Here $E$ contains each positive link once. Use normalized group Haar measure for the first integral and product site Haar measure for $h$. This gauge-invariant polynomial uses no fermion determinant or unknown chiral phase. It is nonnegative, bounded at any fixed $k$ on a finite lattice, and normalized to have integral one on the full product of link groups. It is a whole-torus probe.

For the bare unnormalized functional in [(118.1)][measure], invariance allows dropping the $h$ average under the link integral. The remaining factors are independent link approximate identities about $U_0$. Indeed $0\le p\le1$ with equality to one only at the identity. Outside any neighbourhood of the identity its maximum is strictly less than the minimum on some smaller ball of positive measure. This bounds the normalized tail by a geometrically decreasing sequence. A finite union bound works for the fixed set of links. The strict cap makes the mask identically one near $U_0$. The rest of the integrand is continuous there and bounded everywhere it is used. Therefore
$$
 \lim_{k\to\infty} Z(G_k\mathcal O)
 =e^{-\beta S_g(U_0)}
 \langle\Omega_+,\mathcal O\Psi(U_0)\rangle>0.
 \tag{4}
$$
In particular at least one finite $k$ gives a nonzero real part. On histories with the nonzero denominator proved in §123, its normalized expectation is also nonzero. One can expand the polynomial in a finite sum of gauge-invariant link contractions and deduce that at least one of those contractions works. The argument does not bound its extent as the lattice grows.

**Distinguish the limits.** Equation (4) takes $k$ large at *fixed* cutoff and volume. The product in (3) can cost an increasing degree and normalization. No lower bound uniform in either cutoff or volume follows. At this stage no nonvanishing is proved for $Z(\mathcal O)$ alone, for a connected amplitude in the selected continuum vacuum, or for a finite physical coupling of a twelve-fermion operator.

## Related constructions

Fermion-number violating insertions in nontrivial overlap backgrounds are established. See [Narayanan and Neuberger, pp. 42–43](https://arxiv.org/pdf/hep-th/9411108#page=43). [Kikukawa, §5.2](https://doi.org/10.1093/ptep/ptz115) discusses restriction from Spin(10) and the saturation of auxiliary fields. The calculation here uses the charged 15 slots directly and the November symmetrized phase. The result specific to the displayed flux is the coefficient and sign of the physical lower-spin singlet in (2), and the finite gauge test (3).

[Small-torus calculation](finite/README.md) · [Overall results](README.md)

[phase]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=938
[pair]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=932
[pf]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=937
[measure]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=942
