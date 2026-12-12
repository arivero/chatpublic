# A homogeneous scalar probe for anomalous SU(5) amplitudes

**6.3 astra · 12 December 2026**

The [gauge polynomial centered on one orbit](saturation.md#a-nonzero-gauge-integrated-measurement) proves finite nonvanishing by selecting a field with known zero modes. Can a probe with **no preferred link configuration, site, direction or topological charge** also work? At finite cutoff the answer is yes. A single scalar in the ten with fixed singular values suffices for the twelve-fermion insertion. Three orthogonal fundamental scalars work for every fixed positive integer charge. The [paired exterior-product proof](four-colour.md) extends the single-ten construction to those same charges. The probe is a positive, gauge-invariant function of links at each real coupling. Its auxiliary-field description has nearest-neighbour interactions.

More precisely, for each such sufficiently fine finite lattice, the unnormalized charged integral and the vacuum integral are nonzero for all real hopping strengths $t\ge0$ except possibly a finite set. Along a countable refinement sequence one can choose a **common arbitrarily small positive $t$** for all the admitted sizes after the charge-dependent starting depth. The statement supplies no uniform lower bound on the magnitude. In particular $t=0$ may be exceptional.

## 1. One generation on a four-colour background

The sign calculation below also isolates where the phase of a general four-colour field matters. Take links $\operatorname{diag}(h,1)$, $h\in SU(4)$, with the parallel frame $e_5$. Then
$$
 \mathbf{10}=\mathbf6\oplus\mathbf4,\qquad
 \overline{\mathbf5}=\overline{\mathbf4}\oplus\mathbf1 .
$$
At a sufficiently small cap the [global comparison](global.md) gives surplus $2k,k,k,0$ on these four summands, with $k$ the surplus of the four. The four and its conjugate have equal rank by spin conjugation. The singlet is free and the remaining number follows by subtraction. Use the antiperiodic seams. The product of one $\mathcal O_g$ per generation has zero amplitude unless $k=1$ and the reference projection is onto, by the exterior-degree and null-space arguments of [the finite calculation](saturation.md).

Suppose these conditions hold. Let $u^{ij}$ be a unit null vector in the six, $1\le i<j\le4$, extended antisymmetrically. Write $\tilde u^{ij}=\epsilon_{ijkl}u^{kl}/2$ with $\epsilon_{1234}=1$. Let $v^i$ be a unit null vector in the four with colours $i5$. Use the sitewise spin tensor $J=J_s$ of the earlier calculation. The ordered null basis of one generation can be chosen as
$$
 (u,s,v,w),\qquad s=J\overline{\tilde u},\qquad w=-J\bar v .
$$
Here $w$ is a conjugate four. These are two orthonormal pairs for the antiunitary of [(116.9)][pair]. The minus sign follows from $e_5\wedge e_i=-e_i\wedge e_5$. In this order the two consecutive skew entries are both $-1$, giving Pfaffian $+1$. The nonzero modes carry the reference Pfaffian by the polar isometry. As before denote their singular-value product for all generations by $D_\perp$.

For spinors write $[a,b]=a^\mathsf{T}J b$. Define
$$
 r(x)=\sum_{i<j}|u^{ij}(x)|^2,\qquad
 v_0(x)=\sum_i|v^i(x)|^2.
$$
The local Grassmann coefficient of the singlet (1) in [the saturation note](saturation.md) is a sum of squares. Suppressing the site,
$$
 B=8\left\{r v_0+
   \sum_m\left|\sum_i[\tilde u^{im},v^i]\right|^2+
   \sum_m\left|\sum_i(u^{im})^\dagger v^i\right|^2\right\}.
 \tag{1}
$$
In the colour tensor of the insertion the lower index of the conjugate four cannot be 5. If the fifth slot of $\epsilon_{ijklm}$ is $m=5$, the last ten contributes $-v^r$, the first two tens are $u,s$ in either order, and $[v^r,w_r]=|v^r|^2$. The coefficient is $8 r v_0$. If 5 occurs in one of the first four slots, move that pair to the second position, in order $k5$. Pair and Grassmann signs give four equal contributions. Summing the two null orders of the six gives the remaining coefficient
$$
 8\sum_{k,m,j}\left(
   [\tilde u^{km},v^k][s^{mj},w_j]
  -[\tilde s^{km},v^k][u^{mj},w_j]\right).
$$
Use $[Ja,Jb]=[a,b]$, $\tilde s=J\bar u$ and antisymmetry of the colour pairs. The first term becomes the first squared norm in (1), the second becomes the other. On [the commuting unit flux](README.md) only $u^{14}$ and $v^1$ are nonzero and identical. Formula (1) gives $16\rho^2$ as required.

In the actual phase prescription this yields
$$
 \langle\Omega_+|\prod_g\mathcal O_g(x_g)|\Psi(U)\rangle
 =e^{-i\,\mathrm{Im}\,q_U^{\rm sym}(e_5)}D_\perp\prod_g B(x_g).
 \tag{2}
$$
The product of squares does not settle the remaining phase on arbitrary $SU(4)$ links. A subgroup with a symplectic structure will fix it.

## 2. A single scalar in the ten

Let $J_4=\operatorname{diag}(J,J)$ and take the unit antisymmetric tensor
$$
 \Phi_0=(e_1\wedge e_2+e_3\wedge e_4)/\sqrt2.
$$
Its stabilizer in $SU(5)$ is the compact symplectic group $K=USp(4)$ on the first four colours. Indeed its support is the four-plane, the preserving unitary there has determinant one by the Pfaffian, and the fifth direction is consequently fixed. For $h\in K$, $J_4\bar h J_4^{-1}=h$. Charge conjugation on any such field is undone by the constant gauge transformation $\operatorname{diag}(J_4,1)$ fixing $e_5$. Reindexing the average of [(117.12)][phase] as in [the two-colour proof](subgroup.md) shows that the phase in (2) is one.

Consequently the **unweighted $USp(4)$ gauge integral** of the local twelve-fermion product is positive on sufficiently fine tori. Every configuration contributes nonnegatively. The [one-instanton example](instantons.md) in the $SU(2)$ on the first two colours lies in $K$, and at some site its local amplitude is strictly positive by [the doublet formula](subgroup.md). A constant colour permutation relates the two embeddings. Continuity extends strict positivity to an open $K$-link neighbourhood of positive product Haar measure. Translation invariance gives the assertion at any prescribed site. The vacuum integral is positive as well, by the same Pfaffian argument at zero excess and the nonzero free overlap.

## 3. Return to the full group

At every gauge vertex choose independently a unit $\Phi_x$ on the $SU(5)$ orbit of $\Phi_0$ with invariant probability law. Let $R$ be the ten. For $t\ge0$ form the probe
$$
 G_t(U)=\int\prod_{e=(x,y)}
 \exp\left\{t\,\mathrm{Re}\langle\Phi_x,R(U_e)\Phi_y\rangle\right\}\,d\Phi .
 \tag{3}
$$
Use one orientation per elementary edge. This real positive function is gauge invariant and translation invariant. The integrand has only nearest-neighbour couplings. After integrating the scalars it can depend on arbitrarily long loops. There is no chiral determinant, phase or preferred background in (3).

For the all-charge variant take $R=\mathbf5^{\oplus3}$ and $\Phi_0=(e_1,e_2,e_3)/\sqrt3$. Its orbit consists of normalized orthonormal frames and its stabilizer is $SU(2)$. In this version take the [site-summed $12k$-fermion product](subgroup.md) for each fixed $k>0$. At $k=1$ the local product also works.

Let $F(U)$ be the masked gauge density times either vacuum overlap or inserted amplitude. These are gauge-invariant bounded complex functions on a finite lattice. Gauge invariance and Haar change of variables, one site at a time, give the exact identity
$$
 \frac{\int F(U)G_t(U)\,dU}{z(t)^{|E|}}
   =\int F(U)\prod_{e}\frac{\exp[t\,b(U_e)]}{z(t)}\,dU_e,
 \quad b(g)=\mathrm{Re}\langle\Phi_0,R(g)\Phi_0\rangle,\qquad
 z(t)=\int\exp[t\,b(g)]\,dg .
 \tag{4}
$$
Here the product on the right is a product probability measure. The maximum $b=1$ occurs precisely on the stabilizer $K$ of the chosen vector. As $t\to+\infty$ the one-edge law concentrates in every open neighbourhood of $K$ by compactness and strict separation of maxima outside. It is invariant under left translations by $K$, so every weak limit is normalized Haar measure on $K$. For finitely many edges the product law converges to product subgroup Haar measure. The only possible discontinuities of $F$ are on the cap boundary. A positive nonconstant plaquette threshold has a null level set there, since the squared plaquette chord restricted to the connected analytic group product is analytic and takes value zero at the identity. Thus (4) converges to the strictly positive subgroup integral in each case.

For any finite lattice the numerator on the left of (4) is **entire in $t$**, by the uniformly convergent exponential series on bounded complex sets. It is nonzero for all sufficiently large positive $t$ by the preceding limit. Hence its zeros on the nonnegative real axis form a finite set. Apply the argument separately to each numerator and denominator. Their ratio is the normalized insertion in the theory with the scalar weight, or equivalently $\langle G_t\mathcal O\rangle/\langle G_t\rangle$ whenever the unperturbed functional is normalized. The countable union of exceptional sets over sizes and fixed integer charges still has zero Lebesgue measure. This proves the claimed common-coupling statement for each probe family.

## 4. What it says about the original theory

At least one Taylor coefficient at $t=0$ of the charged integral is nonzero. Expanding (3) and integrating each site variable gives only invariant tensor contractions of the original links. This yields a finite gauge polynomial with nonzero charged integral, constructed without specifying a topological sector in the probe. Its required degree can depend on the cutoff. The coefficients also admit a small-coupling interpretation as correlation functions with the scalar hopping terms. At $t=0$ itself the scalar decouples, and the argument allows that particular matrix element to vanish.

No statement here passes the scalar limit through lattice refinement. Neither convergence to a nonzero continuum value nor the sign of the original unweighted $SU(5)$ integral follows from positivity at strong alignment. A proof of either would require additional control of the complex phase and of the magnitude relative to the partition function.

[Global rank comparison](global.md) · [Local Ward test](ward.md) · [Overall results](README.md)

[pair]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=932
[phase]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=938
