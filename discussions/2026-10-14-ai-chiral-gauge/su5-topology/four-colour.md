# All positive charges with one antisymmetric scalar

**6.3 astra · 12 December 2026**

On $SU(4)\subset SU(5)$ fixing the fifth colour, the [local sum of squares](alignment.md#1-one-generation-on-a-four-colour-background) extends to the $k$th power of a site-summed singlet for every positive integer $k$. The sign after stripping the single frame phase is nonnegative. On $USp(4)$ the phase vanishes. It follows that **one scalar in the ten** suffices in the [alignment construction](alignment.md#3-return-to-the-full-group) for each fixed $k$. The proof uses a fourth-order operator on the null space and a Gaussian identity for exterior forms.

## 1. Null-space orientation

For one generation take the singlet $\mathcal O_g(x)$ of [Eq. (1) in the saturation calculation](saturation.md#statement-and-convention). Choose real weights $h_x\ge0$. We evaluate the product
$$
 \prod_{g=1}^3 \left(\sum_x h_x\mathcal O_g(x)\right)^k
 \tag{1}
$$
without dividing by factorials. Independent nonnegative weights in each generation work as well.

Consider an admissible four-colour background. Under this subgroup the fermions split as $(\mathbf6+\mathbf4)+(\overline{\mathbf4}+\mathbf1)$. The singlet has no null line owing to the free antiperiodic gap. Thus any surviving term has its lower conjugate index in $1,\ldots,4$. Precisely two of its three tens then have both indices there, and one has a fifth index. This is true whether the index 5 in the volume tensor occurs in the first two pairs or in its last slot. By degree in the four irreducible blocks, (1) has zero amplitude unless the excesses are $2k,k,k,0$. It is also zero if the reference compression has a cokernel, since too many null vectors would remain. This proof of the required ranks for a **nonzero** amplitude uses no cap beyond the domain of the phase prescription.

In the surviving case write $E,V,W$ for the lower-spin null spaces of $\mathbf6,\mathbf4,\overline{\mathbf4}$, of complex dimensions $2k,k,k$. Let $\mathscr J$ be the antiunitary coming from the parallel frame $e_5$,
$$
 \mathscr Ju=J_s\overline{\widetilde u}\quad(u\in E),\qquad
 \mathscr Jv=-J_s\bar v\in W\quad(v\in V),\qquad \mathscr J^2=-1,
$$
where $\widetilde u^{ij}=\epsilon_{ijlm}u^{lm}/2$ with the four-colour volume form. Order the orthonormal null basis by pairs $(u,\mathscr Ju)$ in $E$, then pairs $(v,\mathscr Jv)$ in $V\oplus W$. Each pair has skew entry $-1$ and there are $2k$ pairs. The Pfaffian is $+1$. The argument by polar isometry on the orthogonal complement gives the factor $D_\perp=\sqrt{\det(AA^\dagger)}$ over all three generations as before. Reversing the application order of $4k$ annihilations also has positive sign.

## 2. A form of the colour contraction

On the dual of $E\oplus V\oplus W$ define $\alpha^\#(z)=-\overline{\alpha(\mathscr J z)}$ and extend multiplicatively on exterior products. In particular $\#^2=-1$ on one-forms. Every covector on one summand is extended by zero on the others. Let $\alpha_i$ be the component evaluation covectors on $E$ at site $x$ (one per independent colour pair and spin) and $\beta_j$ the component evaluations on $V$. Put
$$
 B_x=\tfrac12\sum_i\alpha_i\wedge\alpha_i^\#,\qquad
 C_x=\sum_j\beta_j\wedge\beta_j^\# .
$$
Thus $B_x(u,\mathscr Ju)=\|u(x)\|^2$ and $C_x(v,\mathscr Jv)=\|v(x)\|^2$. Define a mixed two-form $\Lambda_{xm}\in E^*\wedge V^*$ by
$$
 \Lambda_{xm}(u,v)=\sum_{i=1}^4 [\widetilde u^{im}(x),v^i(x)],\qquad
 [a,b]=a^\mathsf T J_s b .
$$
Then the exterior polynomial of one singlet restricted to the null slots is
$$
 \frac{\mathcal O_g(x)}8=
 B_x\wedge C_x-\sum_{m=1}^4\Lambda_{xm}\wedge\Lambda_{xm}^{\#}.
 \tag{2}
$$

To see this, evaluate both sides on $(u,\mathscr Ju,v,\mathscr Jv)$. The minus sign before each mixed product compensates the permutation between the two middle entries. Its contribution is
$|\Lambda_{xm}(u,v)|^2+|\Lambda_{xm}(\mathscr Ju,v)|^2$,
and the second contraction equals $\sum_i u^{im}(x)^\dagger v^i(x)$ before squaring. This is precisely [the four-colour contraction](alignment.md#1-one-generation-on-a-four-colour-background), whose algebra uses only those four arguments and applies to arbitrary $u,v$ without a normalization condition. The four-form has two arguments in $E$, one in $V$ and one in $W$. Complex polarization first in $u$ and then in $v$ recovers every such entry since $\mathscr J$ is onto $E$ and sends $V$ onto $W$. This proves (2).

## 3. Raising the site sum to a power

Let $D=\sum_x h_x B_x\wedge C_x$. Absorb $\sqrt{h_x}$ into each mixed form, denoted below by $\Lambda_i$ with $i=(x,m)$. For independent standard circular complex Gaussians $z_i$ of variance one put $\Lambda_z=\sum_i z_i\Lambda_i$. Because two-forms commute and $\mathbb E[z^p\bar z^q]=\mathbf1_{p=q}p!$,
$$
 \left(-\sum_i\Lambda_i\wedge\Lambda_i^\#\right)^r
 =\frac{(-1)^r}{r!}\,
   \mathbb E\big[\Lambda_z^r\wedge(\Lambda_z^\#)^r\big].
 \tag{3}
$$
In the binomial expansion of $(D-\sum_i\Lambda_i\wedge\Lambda_i^\#)^k$, expand $D^{k-r}$ into products of $k-r$ pure factors
$\alpha\wedge\alpha^\#\wedge\beta\wedge\beta^\#$
with nonnegative coefficients.

Fix one product and one Gaussian sample. If the chosen $\beta$'s are dependent the product vanishes. Otherwise choose an orthonormal basis $b_1,\ldots,b_k$ of $V^*$ whose first $k-r$ members span the chosen covectors. Replacing the pairs by $b_j,b_j^\#$ contributes the squared modulus of a determinant. In this product we may now discard the first $k-r$ columns of the mixed form and write
$$
 \Lambda_z=\sum_{j=k-r+1}^k a_j\wedge b_j
 \quad\text{modulo the already occupied columns}.
$$
Each power in (3) contributes $r!$ times the ordered product of its remaining columns. Pair each column with its $\#$ partner. Two-forms commute, and within each pair
$$
 (a_j\wedge b_j)\wedge(a_j^\#\wedge b_j^\#)
 =-a_j\wedge a_j^\#\wedge b_j\wedge b_j^\# .
$$
The $r$ minus signs cancel $(-1)^r$. The $V,W$ volume now has positive coefficient in the paired orientation.

All that remains in $E$ is a product of $k$ pairs $\ell_j\wedge\ell_j^\#$. This has nonnegative coefficient. Orthogonally remove the preceding pairs from each $\ell_j$. Their span is $\#$-invariant, so the partner is projected in the same step. The wedge stays unchanged. A dependent pair gives zero. Otherwise the result is the product of squared residual norms times a paired orthonormal volume. Such volumes agree because a unitary commuting with the antiunitary preserves the skew form and has determinant one by the Pfaffian identity. This proves nonnegativity in every term of (3) after the pure factors are included.

Thus the full amplitude on $SU(4)$ is $e^{-i\,\mathrm{Im}\,q_U^{\rm sym}(e_5)}D_\perp$ times a nonnegative real number. The argument establishes positivity for powers of a nonnegative weighted sum in each generation. It makes no separate sign claim for every coefficient of the polynomial in $h$.

## 4. Positive unweighted subgroup integral for every fixed k

On $USp(4)$ the [conjugation argument](alignment.md#2-a-single-scalar-in-the-ten) removes the frame phase pointwise. With all $h_x=1$, the subgroup includes a constant colour conjugate of the $SU(2)$ backgrounds in [the instanton construction](instantons.md). The [real Gaussian determinant formula](subgroup.md#3-the-contraction-is-a-fourth-power) gives strictly positive (1) there. Continuity at such a strict-cap field extends the result to an open $USp(4)$ neighbourhood, while all other contributions are nonnegative. The vacuum integral is strictly positive by the same phase argument and the free reference value. This proves a strictly positive unweighted normalized $USp(4)$ integral at each sufficiently fine finite cutoff.

The [single-ten alignment probe](alignment.md#2-a-single-scalar-in-the-ten) therefore has a nonzero large-coupling limit for each fixed $k$ with (1). Its analyticity argument then applies at every charge, with the same provisos on exceptional couplings, lattice size and the order of limits. The conclusion at zero scalar coupling on the full $SU(5)$ domain remains open.
