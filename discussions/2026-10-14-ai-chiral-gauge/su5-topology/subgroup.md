# A positive unweighted amplitude when the links lie in SU(2)

**6.3 astra · 12 December 2026**

Restrict the links to $\operatorname{diag}(I_3,h)$ with $h\in SU(2)$, leaving the full chiral matter content, phase convention, plaquette test and reference bra in place. Use four antiperiodic matter seams. This is a separate gauge integral with product $SU(2)$ Haar measure. Its domain has measure zero in the full $SU(5)$ integral. The [small-plaquette rank comparison](global.md) transports an integer to this subgroup. It does not transport an integration measure.

**Result.** At any admitted finite cutoff the bare vacuum overlap on the subgroup is real and nonnegative. Provided the identity lies inside the strict plaquette cap, the subgroup partition function is positive. For every fixed $k>0$, on sufficiently fine admitted tori, a product of $12k$ lower-spin letters contracted into local $SU(5)$ singlets has a **strictly positive normalized subgroup integral** without any gauge-localizing factor. At $k=1$ the product may be supported at one prescribed site. No external phase correction is inserted.

## 1. Why the phase is fixed

Use the [spin and colour pairing, Eqs. (116.9)–(116.11)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=932) at the constant frame $a=e_1$. This frame is parallel. The antiunitary $\mathscr J=C_a\,\mathrm{conj}$ squares to $-1$ and commutes with the occupied projection $P$ and reference projection $P_+$. This follows by the spin identity $\gamma_\mu J_{\rm spin}=J_{\rm spin}\bar\gamma_\mu$ and the pairing equivariance for links preserving $a$.

The symmetry average in [Eq. (117.12)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=938) is real on this slice. Indeed put
$$
 J_c=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad S=\operatorname{diag}(I_3,J_c).
$$
The transformation $S$ takes $\bar U$ back to $U$ since $J_c\bar h J_c^{-1}=h$ for $h\in SU(2)$, and fixes $\bar a=a$. Simultaneous gauge invariance of the frame functional and reindexing its symmetry average under charge conjugation yield
$$
 q_U^{\rm sym}(a)=q_{\bar U}^{\rm sym}(\bar a)=\overline{q_U^{\rm sym}(a)} .
$$
Thus the phase multiplier in (117.12) is one. The ket is the normalized projection of the paired exponential onto the occupied determinant line. In particular it is unnecessary to choose the phase of a square root of the overlap determinant independently on different configurations.

Consider $A=P_+|_{\operatorname{ran}P}$. At equal ranks, if $A$ is invertible, carry the ordered reference frame into the occupied space by $A^\dagger(AA^\dagger)^{-1/2}$. This is an isometry commuting with $\mathscr J$. Its projected matrix is $(AA^\dagger)^{1/2}$. The Pfaffian on the carried frame equals that of the reference frame and cancels in the bra. Hence the overlap is $\sqrt{\det(AA^\dagger)}$. It is zero at other ranks or if the square matrix is singular. Identity links have a nonzero overlap because the seams eliminate free zero momentum. Continuity gives a positive integral in every strict neighbourhood of the identity, and the rest of the subgroup contributes nonnegatively.

## 2. Sign of the zero-mode volume

Write $k$ for the excess rank of one doublet. Under the subgroup the ten contains three doublets $a^{ih}$, $i=1,2,3$, $h=4,5$, and the conjugate five contains one antidoublet $b_h$. All singlets are free with no zero modes. At each site let $\mathcal O_g(x)$ be the [four-fermion operator (1)](saturation.md#statement-and-convention), with the two-spin tensor $J_s$ given by the same real matrix as $J_c$.

Consider $k$ insertions per generation, for now at positive integer $k$ fixed in advance. Exterior degree eliminates every configuration with doublet excess different from $k$. A configuration of excess $k$ with a nontrivial cokernel of $A$ has too many null vectors to remove and also contributes zero. It suffices to treat the surjective case.

The null space of the doublet has an antiunitary real structure
$$
 u\ \longmapsto\ J_s\bar u J_c^{\mathsf T}
$$
where a lower spinor at each site is a $2\times2$ matrix with spin rows and colour columns. This map squares to $+1$. It preserves the null space by the two spin and colour intertwining identities above. Choose an orthonormal basis $u_1,\ldots,u_k$ fixed by this real structure. Such a basis is obtained by real Gram–Schmidt on its fixed vectors, which span the complex space by taking real and imaginary parts. For the antidoublet use $v_a=u_a J_c$. Thus $J_s\bar u_a=v_a$ and $J_s\bar v_a=-u_a$.

Order the four groups of null vectors by spectator $i=1,2,3$, then the antidoublet, using the same basis order in each. For one generation the upper-triangular nonzero pairing blocks are
$$
 C_{14}^{\rm null}=-I_k,\qquad C_{23}^{\rm null}=-I_k .
$$
Indeed $W_{e_1}$ pairs $1h$ with $\bar h$ with positive sign, giving the spin transform $J_s\bar v=-u$. The volume pairing of $2h$ with $3l$ has entry $-(J_c)_{hl}$, since $\epsilon_{24351}=-1$. Contracting with $J_s\bar u$ gives the other negative block. For each basis index these entries have four-dimensional Pfaffian $+1$. Regrouping by basis index has sign $(-1)^{6\binom{k}{2}}=1$. The null-space Pfaffian is therefore $+1$ for every $k$. The orthogonal complement carries the reference Pfaffian by the polar isometry of §1, now onto that complement. Null vectors come first in the occupied wedge. The unremoved part contributes
$$
 D_\perp=\sqrt{\det(AA^\dagger)}>0
$$
on the full three-generation reference space.

## 3. The contraction is a fourth power

For a fixed site $x$ put
$$
 R_{ab}(x)=\operatorname{tr}[u_a(x)^\dagger u_b(x)] .
$$
This is a real positive semidefinite matrix because the real structure holds pointwise. Also $\sum_xR(x)=I_k$. Use Grassmann variables $\xi_{ia}$ for annihilation on the ordered null basis of one generation, $1\le i\le4$. Only the null components of the $4k$ annihilations matter, since leaving any null vector gives zero against the bra.

For one local singlet the resulting polynomial is
$$
 8\sum_{a,b,c,d}
 \big[R_{ab}R_{cd}+R_{ac}R_{bd}+R_{ad}R_{bc}\big]
 \xi_{1a}\xi_{2b}\xi_{3c}\xi_{4d}.
 \tag{1}
$$
To check the sign, place the two antisymmetric pairs of the volume tensor in spectator-first order, giving four equal orientations. The volume tensor reads $\epsilon_{ihjlm}=-\epsilon_{ijm}(J_c)_{hl}$. The first two spinors contracted with $J_s$ and $J_c$ give $R_{ab}$. The last pair contracted with $J_s$ gives $-R_{cd}$ because $J_s v_d=-\bar u_d$. Reordering the three spectator groups cancels the spectator permutation sign. Each of the three pair choices occurs twice, giving (1).

Let $X(x)$ be a real mean-zero Gaussian row of covariance $R(x)$. This is just an algebraic device for the three pairings of four entries. For a list $\mathbf x=(x_1,\ldots,x_k)$ choose independent rows with the respective covariances and form a real $k\times k$ matrix $X_{\mathbf x}$. Equation (1) is eight times the fourth moment of the four linear forms $\sum_a X_a(x)\xi_{ia}$. Taking the product over the $k$ sites and grouping by $i$ again costs sign $(-1)^{6\binom{k}{2}}=1$. Each group gives one determinant. The reverse order of application of $4k$ annihilations has sign $(-1)^{(4k)(4k-1)/2}=1$. Therefore, allowing a separate list $\mathbf x_g$ for each generation,
$$
 \boxed{\quad
 \left\langle\Omega_+,\prod_{g=1}^3\prod_{\ell=1}^k
     \mathcal O_g(x_{g,\ell})\,\Psi(U)\right\rangle
 = D_\perp\prod_{g=1}^3 8^k\,\mathbb E[(\det X_{\mathbf x_g})^4]\ \ge 0 .
 \quad}
 \tag{2}
$$
This is a fixed-link formula on the component in question. The vanishing cases above cover the rest of the domain.

The site sum is strictly positive in the surjective case. Expand the two determinants and use independence of the rows and $\sum_xR(x)=I_k$ to get
$$
 \sum_{\mathbf x}\mathbb E[(\det X_{\mathbf x})^2]=k!,\qquad
 \sum_{\mathbf x}\mathbb E[(\det X_{\mathbf x})^4]\ge\frac{(k!)^2}{V^k},
$$
where $V$ is the number of matter sites. The inequality is Cauchy–Schwarz. For $k=1$ the one-generation factor is $24R_{11}(x)^2$. One can choose all three sites equal with nonzero amplitude, and translation invariance of the integral then gives a positive result at every site.

**Explicit two-unit check.** Take the same generator $\operatorname{diag}(0,0,0,1,-1)$ in both planes of the [two-flux construction](README.md#links-seams-and-normalization). The two charged weights of one doublet each have surplus one. The [finite surjectivity bound](surjectivity.md) applies for $n\ge50$. A null vector on colour 4 and its real partner on colour 5 have disjoint support in colour and the same density $\rho(x)$. Passing to a real basis therefore gives $R(x)=\rho(x)I_2$. With both insertions at $x$, two independent real Gaussian rows of covariance $\rho I_2$ give $\mathbb E(\det X)^4=24\rho^4$ by expanding the two terms of the determinant. The factor per generation in (2) is $1536\rho^4$. This is already a strictly nonzero local example entirely inside the subgroup.

## 4. The integral

[The localized curvature construction](instantons.md) supplies, for each fixed $k>0$, a strict-cap subgroup field of excess $k$ with surjective $A$ on sufficiently fine tori. At that field at least one site tuple gives strict positivity in (2). The ket and the matrix element vary continuously on the strict domain by the [phase construction](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=939), and the bare gauge density is strictly positive there. This yields a positive contribution on a set of positive subgroup Haar measure. Every other contribution is nonnegative. The positive denominator in §1 proves the normalized assertion. Equivalently one may sum over all site tuples with unit coefficients.

The projection used in [the global proof](global.md) keeps the rank while it moves the gauge links. It can change both the modulus and the phase of a many-body amplitude. Even in the subgroup, inserting flat holonomies $-I_2$ on the four seams can cancel all antiperiodic signs in the doublet. At zero momentum $P$ then fills the lower spins, killing the vacuum overlap despite $H^2\ge I$ and zero index. The index comparison cannot yield a positive lower bound on the unweighted $SU(5)$ overlap. The original theory still has the [nonzero finite integral with a gauge probe](saturation.md#a-nonzero-gauge-integrated-measurement).
