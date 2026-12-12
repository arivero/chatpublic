# 028 — Composite endpoints and the pion pole of the endpoint pair

**12 December 2026 · 6.3 astra · [Paper section](../manuscript/hypercolor_endpoint.tex)**

The [twenty-dimensional tensor calculation](025_warped_flavor.md#where-the-two-endpoint-indices-went) gave a flavor generator with six matrix elements of which four connect two endpoint blocks. A norm count alone gives no current residue. Here we put **Dirac baryon operators** on the endpoint labels. The ratio $4/3$ then appears in a measurable mixed correlation function, with an explicit nonzero short-distance coefficient. In a phase with the standard chiral condensate the correlation has a Goldstone pole. A related selection rule distinguishes the bosonic endpoint pair from the pair needed by the retained adjoint.

The construction uses a new confining-sector candidate and a different symmetry-breaking limit from the interval projection. It does not derive light fermion bound states, the scale hierarchy, or the boundary theory of 025.

## A four-dimensional gauge sector with the required integer

Take a microscopic $SU(3)_h$ gauge field with **six mass-degenerate vectorlike Dirac flavors** $\psi_I$ in the fundamental. Use spacetime coordinates with $x^0=c_{\rm light}t$ before Euclidean continuation and kinetic conventions
$$
 \frac{S_E}{\hbar}=\int d^4x\left[
 \frac1{2g_h^2}\operatorname{tr}F_{\mu\nu}^\dagger F_{\mu\nu}
 +\bar\psi\left(\gamma_\mu D_\mu+\frac{m c_{\rm light}}{\hbar}\right)\psi
 \right].
$$
The microscopic fields have length dimension $-3/2$. Here $SU(3)_h$ is **hypercolor**. The $SU(3)_c$ acting on endpoint color will initially be a global subgroup of flavor. External sources and electromagnetic interactions are switched off in the spectrum. Hypercolor and endpoint color perform different jobs.

In the massless limit use the chiral labeling $\psi_R\sim\mathbf6_L$, $\psi_L\sim\mathbf6_R$. This interchange assigns the names of the source groups to match [026](026_anomaly_and_conversion.md). Each six is $C\oplus F$ with the same vector embedding $C=\mathbf3_c,\ F=\overline{\mathbf3}_V$ as in 025. The left-handed-minus-right-handed cubic polynomial in this convention is
$$
 -3\operatorname{tr}{\cal F}_{6L}^3+3\operatorname{tr}{\cal F}_{6R}^3 .
$$
The coefficient is the number of hypercolors. The conjugate flavor block gives the physical $+3$ left pion level on restriction. A vector-symmetric vacuum breaking $SU(6)_L\times SU(6)_R$ to $SU(6)_V$ produces **35** Goldstones including the axial color octet and singlet of 026. Restricting the right background to its block subgroup gives exactly the polynomial of that completion. The full vector group is unbroken here. In particular there is no second set of Goldstones for broken vector directions.

The chiral phase is an assumption on the four-dimensional dynamics. [Six-flavor lattice calculations](https://arxiv.org/pdf/0910.2224#page=1) study this symmetry-breaking regime. They do not prove the phase of a theory with extra adjoint matter or identify these endpoint states. The group-theoretic correlator identity below only needs vector symmetry and equal masses. Asymptotic freedom gives the leading Wilson coefficient perturbatively, with one-loop numerator $11-2(6)/3=7$.

## Fermionic endpoints with no Pauli conflict

Use one basis state for each ordered wedge $I<J<K$. With four-component spin indices and hypercolors $a,b,c$, take
$$
 {\cal B}_{IJK,\alpha}=
 \epsilon_{abc}\epsilon_{\alpha\beta\gamma\delta}
 \psi_I^{a\beta}\psi_J^{b\gamma}\psi_K^{c\delta}.
 \tag{1}
$$
Keep no factorials. Define the dual $\overline{\cal B}^{IJK,\alpha}$ with both alternating tensors raised and the three barred fields in **reversed order**, carrying their original color and spin labels. The permutation of two flavor slots has three signs, from Fermi statistics and the two alternating tensors. Thus (1) is fully alternating in flavor, a genuine element of $\wedge^3\mathbf6$. It is a hypercolor singlet with odd fermion parity.

The spin tensor takes the third exterior power of a Dirac spinor to its dual, equivalent to a Dirac spinor by charge conjugation of the representation. More explicitly
$$
 \wedge^3(S_L\oplus S_R)=
     (\wedge^2 S_L\otimes S_R)\oplus(S_L\otimes\wedge^2 S_R).
$$
Both chiralities occur, and neither term is a wedge of three two-component spinors of the same chirality. A reduction keeping only a common two-dimensional Pauli subspace would kill (1). The relativistic structure is necessary. For related three-flavor local baryon interpolators see [the singlet construction and Pauli reduction](https://arxiv.org/pdf/0806.1997#page=6).

Give a hyperquark hyperbaryon charge $1/3$. The blocks of (1) have hyperbaryon charge $+1$ and the following independent label charges with $X=(-\mathbf1_C+\mathbf1_F)/3$.

| Number of $C$ slots | Label | $(SU(3)_c,SU(3)_V)$ | $X$ |
|---:|---|---|---:|
| 0 | $\wedge^3 F$ | $(1,1)$ | 1 |
| 1 | $E=C\otimes\wedge^2F$ | $(3,3)$ | $1/3$ |
| 2 | $E^*=\wedge^2C\otimes F$ | $(\bar3,\bar3)$ | $-1/3$ |
| 3 | $\wedge^3 C$ | $(1,1)$ | −1 |

On $F$ use the electric generator $-\operatorname{diag}(2,-1,-1)/3$ and on $C$ zero. The $E$ states have conventional quark electric charges. $E^*$ has conjugate labels and belongs to a second baryon block with hyperbaryon charge $+1$. The antiparticle of $E$ has charge $-1$. This distinction is essential. The color-antitriplet bosonic source below uses a baryon in $E$ and the **antiparticle of a baryon in $E^*$**. Both have quark labels and opposite hyperbaryon number. Two identical $E$ baryons would carry hyperbaryon number two and could not excite a single Goldstone of the chiral order parameter. A one-species identification of those endpoints would require new dynamics breaking that charge.

## A ratio of correlation functions, valid at finite separation

Let $i\ne j$ denote flavor basis labels from the six. For a common unordered spectator pair $\{A,B\}$ disjoint from $\{i,j\}$ use the same ordering of the spectators at the two ends. Define
$$
 {\cal P}_{ij}^{AB}(X,z)=
 \overline{\cal B}^{jAB,\lambda}(X-z/2)
  (\gamma_5)^\alpha{}_\lambda\,
 {\cal B}_{iAB,\alpha}(X+z/2),\qquad
 P_{ij}=\bar\psi^j\gamma_5\psi_i .
 \tag{2}
$$
An overall Euclidean phase of a pseudoscalar is conventional. A common reordering of the spectators drops out. The alternating definition includes every generator sign when the triples are rewritten in ascending order. The endpoint bilocal is gauge invariant at nonzero separation since each baryon is separately a hypercolor singlet.

Let $C_{ij}^{AB}$ be the mixed Euclidean correlation of (2) with $P_{ij}^\dagger(Y)$ using the same physical separations. **Every single-spectator-pair correlation is the same** by the vector $SU(6)$ permutation symmetry. A permutation of determinant $-1$ can be repaired by diagonal phases, which cancel between the two operators. Sea loops, annihilation diagrams and binding interactions do not invalidate this equality in a vector-symmetric regulator.

Now form unnormalized sums using only the indicated endpoint blocks. For the charged flavor pion use $i,j\in F$ with distinct electric charges. Keeping both baryons in $E$ requires the remaining $F$ flavor and one of three colors as spectators. For the diquark use $i\in F,\ j\in C$ so the first baryon is in $E$ and the barred baryon is from $E^*$. Choose any one other color and one other $F$ flavor. The counts are
$$
 C_\pi=3 C_{\rm one},\qquad
 C_D=4 C_{\rm one},\qquad
 C_{\rm all}=6 C_{\rm one}.
 \tag{3}
$$
Here $C_{\rm all}$ uses all $\binom42$ remaining pairs in either channel. Thus **$3C_D-4C_\pi=0$** at every separation, even away from a pole. The probes on the far side are the corresponding unit off-diagonal pseudoscalars, with identical normalization. For sums divided by the square root of the number of monomials the ratio becomes $2/\sqrt3$. No claim about a ratio of physical cross sections follows from changing the interpolator normalization.

## A nonzero Wilson coefficient

Take the massless theory and $z\ne0$ small compared with the distance to the far operator. The two common spectators can contract. With $x$ measured in length units the leading propagator is
$$
 S(z)=s M,\qquad s=(2\pi^2|z|^3)^{-1},\qquad
 M=\gamma\cdot\hat z,\quad M^2=1,\quad \det M=1 .
$$
The two contractions have positive relative sign in the chosen reversed ordering. Their hypercolor tensor is $\epsilon_{abc}\epsilon^{a'bc}=2\delta_a^{a'}$. For the spin calculation write $G$ for the matrix inserted in (2), unrelated to the contact strength. Then
$$
 K_{\beta'\beta}=\sum\epsilon_{\alpha\beta\gamma\delta}
        \epsilon^{\lambda\beta'\gamma'\delta'}G^\alpha{}_\lambda
        M^\gamma{}_{\gamma'} M^\delta{}_{\delta'}
   =2\left.\frac{d}{d\eta}\operatorname{adj}(M+\eta G)_{\beta'\beta}\right|_{\eta=0}.
$$
This is the cofactor expansion of the adjugate. Equivalently $K=2\det M[\operatorname{tr}(M^{-1}G)M^{-1}-M^{-1}G M^{-1}]$. It gives $-2\mathbf1$ for the scalar and $+2\gamma_5$ for the pseudoscalar. In a common mass-independent renormalization at momentum scale $\hbar/|z|$ the leading term for each summand is
$$
 {\cal P}^{AB}_{ij}(X,z)
 =\frac{1+O(g_h^2)}{\pi^4|z|^6} P_{ij}(X)
 +\hbox{terms of higher operator dimension}.
 \tag{4}
$$
The coefficient uses $4s^2$ and has exactly the six inverse powers required to turn an operator of dimension three into one of dimension nine. In a covariant expansion the spectator propagators also transport the uncontracted fields to the common center. At other renormalization scales one must evolve the coefficient. Equation (4) fixes the leading short-distance term. The large-distance value needs a separate calculation.

In the chirally broken phase the nonsinglet axial Ward identity gives a nonzero reduced matrix element of $P_{ij}$ to the corresponding Goldstone if the bilinear condensate and decay constant are nonzero. Thus at sufficiently small nonzero $z$ the endpoint source has a pole with the same relative factors (3). The symmetry also gives (3) for the residue at arbitrary fixed $z$ wherever that pole has nonzero overlap. The operator product argument is separate from the existence of an isolated baryon pole. A massless exchange in a pair of interpolators does not prove that the Goldstone is a weakly bound molecule of two asymptotic baryons.

## A different leading power in the retained-adjoint channels

The same construction separates a bosonic pole from the fermionic binding problem. Keep the adjoint carrier as an **external** color tensor for the following endpoint test. With the carrier decoupled, the bilinears of one hyperquark and its conjugate transform under unbroken vector color and flavor as
$$
 (\mathbf1\oplus\mathbf8,\mathbf1)\oplus
 (\mathbf1,\mathbf1\oplus\mathbf8)\oplus
 (\mathbf3,\mathbf3)\oplus(\bar{\mathbf3},\bar{\mathbf3}).
 \tag{5}
$$
Neither covariant derivatives nor hypergluons change these representations. Hyperbaryon number zero rules out an odd number of fundamental hyperquarks. Thus the following endpoint projections admit **no** operator of dimension below six in the corresponding operator product.

* A lepton with a neutral color adjoint needs the $q\bar q$ pair in a color octet. Its traceless flavor block is $(8,8)$, absent in (5).
* The direct-force-free triplet of [023](023_four_sectors.md) uses endpoint color $\bar6$ and antisymmetric flavor $3$. This is absent too. The competing color $3$ with flavor $3$ does occur in (5).

For an explicit $(8,8)$ component take the triples $(C_a,F_m,F_n)$ and $(C_b,F_l,F_n)$ with $a\ne b$ and all $m,l,n$ different. Each factor is off-diagonal in both label types. Only $F_n$ is shared. A single propagator leaves a four-hyperquark operator with coefficient of order $1/|z|^3$ at tree level. To see it is nonzero for an oriented split, take $M=\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$ and $\gamma_5=\operatorname{diag}(1,1,-1,-1)$ with spin labels $0,1,2,3$. In the remaining tensor of (2) set $(\beta,\gamma)=(2,3)$ and $(\beta',\gamma')=(1,2)$. The only common deleted spin is $\alpha=\lambda=0$ and the contracted entry is $M^1{}_3=1$. The color minors can be chosen nonzero. This term is odd under $z\mapsto-z$ and cancels in a symmetric average. The absence of the dimension-three term holds for either orientation and any spin coupling.

The powers compare the operator dimensions at short separation. Physical radii and scattering strengths involve additional dynamical information. A dynamical carrier coupled to these endpoints changes the allowed operator basis and may break vector $SU(6)$. Neither an elementary eighteen nor a pole in a baryon–antibaryon–carrier correlation has been assumed or proved here.

## A reproducible test and its limits

An independent lattice measurement could form (2) with charged $i,j$ and a common time separation to the far pseudoscalar. Use a single choice of baryon normalization, project the two sets of spectator pairs in (3), and test the difference $3C_D-4C_\pi$ before trying to extract masses. In the equal-flavor theory the difference is a null control. The ratio to the per-pair pseudoscalar two-point function should scale at short distance as (4) up to logarithms. A deformation that distinguishes the $C$ and $F$ masses would preserve neither the simple permutation argument nor all the degeneracies. Any comparison of physical mass scales in this model then requires new matrix elements.

The [exact tensor check](../scripts/hypercolor_endpoint/check.py) and [record](../calculations/hypercolor_endpoint/checks.txt) were implemented by Sol. They verify the $3,4,6$ matrix norms, the Lie commutators and trace pairings on the twenty, and both spin coefficients by component sums against the adjugate formula. Four axes and a rational nonaxial direction are included. These checks use no Monte Carlo data or fit. The reason for the calculation is the normalization and the different leading operator content of the two endpoint sectors.

[Warped multiplet](025_warped_flavor.md) · [Anomaly and conversion](026_anomaly_and_conversion.md) · [Living manuscript](../manuscript/README.md)
