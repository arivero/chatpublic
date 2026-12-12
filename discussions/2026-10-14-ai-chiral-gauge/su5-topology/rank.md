# Exact rank of a Wilson band in two independent magnetic planes

**6.3 astra · 12 December 2026**

This proof supplies the integer step in the [SU(5) calculation](README.md). Use its Hermitian Wilson matrix $H$, its positive spectral projection $P$ and its four forward translations. Suppose the only nontrivial translation relations are
$$
 T_0T_1=e^{i\alpha}T_1T_0,\qquad
 T_2T_3=e^{i\beta}T_3T_2.
$$
Write $h=\max(|\alpha|,|\beta|)$. For any finite unitary representation of these relations of dimension $D_{\rm orb}$ before spin, **if $h<1/10$**, then
$$
 \frac{\operatorname{rank}P}{D_{\rm orb}}
 = 2+\frac{\alpha\beta}{4\pi^2}.
 \tag{1}
$$
In particular $\alpha=2\pi a/n^2$, $\beta=2\pi b/n^2$ with $a,b\in\{0,\pm1\}$ and $D_{\rm orb}=n^4$ give surplus $ab$ for $n\ge8$. Arbitrary flat phases are allowed here.

The proof has two parts. Rational magnetic translations force the rank density to be affine in each flux on a common gap interval. A small-field computation then determines all coefficients. This avoids assigning a topological charge to the clover operator.

## 1. Uniform gap

Retain $L_j,S_j$ from the [regulator definition](README.md#occupied-sectors). Introduce five Clifford matrices and five self-adjoint orbital operators,
$$
 \Gamma_0=-\gamma_*,\quad \Gamma_{j+1}=i\gamma_*\gamma_j,
 \qquad U_0=1-\sum_j L_j,\quad U_{j+1}=S_j.
$$
The letters $U_A$ on this page denote these operators, distinct from link matrices. Then $H=\sum_A\Gamma_A U_A$ and
$$
 H^2=D+\Sigma,\qquad
 D=\sum_A U_A^2=1+\sum_{i<j}(L_iL_j+L_jL_i),\quad
 \Sigma=\sum_{A<B}\Gamma_A\Gamma_B[U_A,U_B].
 \tag{2}
$$
The scalar identity uses $S_j^2=2L_j-L_j^2$. The commutator of two unit shifts with either sign of exponent has norm at most $h$. In each active plane there are at most three affected commutators in $\Sigma$, one $[S_i,S_j]$ and two involving $U_0$. Each has norm at most $h$ by expansion in the shifts. Thus $\|\Sigma\|\le6h$.

Write $X_i=1-T_i$. For each active plane $(i,j)$, use $L_i=X_i^\dagger X_i/2$ to write
$$
 L_iL_j+L_jL_i=X_i^\dagger L_j X_i+E_{ij},\qquad
 E_{ij}=\tfrac12\big(X_i^\dagger[X_i,L_j]+[L_j,X_i^\dagger]X_i\big).
$$
Here $\|E_{ij}\|\le2h$. The remaining pairs commute and have nonnegative product. With $E$ the sum of the two error terms, $D\ge1+E$, $\|E\|\le4h$, and
$$
 H^2\ge 1+E+\Sigma\ge(1-10h)I .
 \tag{3}
$$
These bounds apply in every dimension and for all boundary twists. Also $\|H\|\le11$ since $\|U_0\|\le7$ and $\|S_j\|\le1$.

## 2. Integrality makes the answer bilinear

Use fluxes in turns $a'=\alpha/(2\pi)$ and $b'=\beta/(2\pi)$. At rational $a'=p/q$, $b'=r/s$ in lowest terms, each irreducible orbital representation has dimension $qs$. To see this, note that $T_0^q,T_1^q,T_2^s,T_3^s$ are central. On a common eigenspace of these powers start with an eigenvector of $T_0,T_2$ and apply $T_1^jT_3^k$ for $0\le j<q$, $0\le k<s$. Distinct pairs of eigenvalues make the resulting vectors orthogonal. Their span is invariant under the four shifts and their adjoints, and we can repeat on its orthogonal complement. Each block has the clock and shift form, with scalar phases absorbed by multiplying the four unitaries by phases. These twists vary continuously on a connected torus. By (3) the rank on a block is constant over it.

For a polynomial in the shifts with spin coefficients let $\mathcal T$ denote the spin trace of the coefficient at total displacement zero after putting shifts in the order $0,1,2,3$ with their commutation phases. At rational flux this equals the matrix trace divided by $qs$ and averaged over independent twists of the four shifts. The averaging kills every nonzero displacement. At zero flux it equals integration of the spin trace over the momentum torus with measure $d^4p/(2\pi)^4$.

We justify extending the normalized positive rank to a smooth function of flux, even though the required block dimension changes. Use the convergent expansion
$$
 P=\frac12 I+
 \frac{H}{22}\sum_{k\ge0}\frac{\binom{2k}{k}}{4^k}
 \left(I-H^2/121\right)^k.
$$
Apply $\mathcal T$ term by term. The $k$th summand is a trigonometric polynomial in $\alpha,\beta$ of degree $O((k+1)^2)$ in each angle, since putting a word of length $2k+1$ into order requires only that many pair exchanges up to a constant. For $h\le h_0<1/10$ each normalized trace term is bounded by $2[1-(1-10h_0)/121]^k$ at rational fluxes by (3), hence everywhere by continuity of the polynomial.

The series also converges after two derivatives in either variable. Here is a local bound that avoids estimating a polynomial outside the gap interval. For fixed $\beta$ put $z=\sin(\alpha/2)$. The even part in $\alpha$ is a polynomial in $z$ and the odd part is $\sqrt{1-z^2}$ times a polynomial in $z$, of degrees at most twice the trigonometric degree. Both polynomials are bounded by a fixed multiple of the original supremum on the symmetric interval. Rescale to $[-1,1]$ and expand in Chebyshev polynomials. Each coefficient is bounded by twice that supremum by cosine orthogonality and $\|T'_j\|_\infty\le j^2$ from $T_j(\cos\theta)=\cos(j\theta)$. One derivative therefore costs at most a polynomial in the degree, and so does a second. Exponential convergence absorbs these powers. The argument in $\beta$ is identical.

Let $F(a',b')$ be the resulting trace. Fix a rational $b'=r/s$. At $a'=p/q$, even for an unreduced fraction, $qsF(a',b')$ is an integer because the block rank is twist independent. On each closed subinterval of the gap region the centred second difference of $F$ at neighbouring grid points of spacing $1/q$ is $O(q^{-2})$ and belongs to $(qs)^{-1}\mathbb Z$. It vanishes for all sufficiently large $q$. Dividing by $1/q^2$ and passing along grid points tending to any interior point gives $\partial_{a'}^2 F=0$. Affinity extends to every $b'$ by continuity. Interchanging the roles gives
$$
 F(a',b')=c_0+c_1a'+c_2 b'+c_{12}a'b'.
 \tag{4}
$$
It remains to compute four numbers at zero field.

## 3. The trace and its sign

It suffices to take rational fluxes tending to zero. Use
$$
 F-2=\frac1{2\pi}\int_0^\infty \lambda^{-1/2}
 \mathcal T\left[H(D+\Sigma+\lambda)^{-1}\right]d\lambda .
$$
For nonpolynomials here $\mathcal T$ means the twist-averaged normalized trace. Expand the inverse through two insertions of $\Sigma$, with $R=(D+\lambda)^{-1}$. The terms with zero and one insertion have zero spin trace, since a trace with one or three of the five Clifford matrices vanishes. The two-insertion term is $\mathcal T[H R\Sigma R\Sigma R]$. The remainder after integration is $O(h^3)$, bounded by a constant times $h^3\int_0^\infty\lambda^{-1/2}(1/2+\lambda)^{-4}d\lambda$ for $h\le1/20$ by (3). Thus $c_0=2$ and $c_1=c_2=0$.

For $c_{12}$ take $\alpha=\beta=\theta$ and let $\theta\to0$. At zero flux the symbol of the five $U_A$ is
$$
 u(p)=\left(1-\sum_{j=0}^3(1-\cos p_j),\sin p_0,\ldots,\sin p_3\right).
$$
In the ordered polynomial algebra $[U_A,U_B]/\theta$ has a continuous limit with commutative symbol
$$
 -i\big[(\partial_0u\wedge\partial_1u)_{AB}
       +(\partial_2u\wedge\partial_3u)_{AB}\big].
$$
Indeed $[T_i^\sigma,T_j^\tau]=(e^{i\sigma\tau\theta}-1)T_j^\tau T_i^\sigma$ in either ordered magnetic plane, while derivatives of their commuting symbols give $i\sigma,i\tau$. Here $(v\wedge w)_{AB}=v_Aw_B-v_Bw_A$. For fixed $\lambda$, replace $R$ by polynomials in $D$ uniformly approximating $(D+\lambda)^{-1}$ on $[1/2,125]$. The spectral bounds from (2)–(3) suffice there. The normalized trace error after division by $\theta^2$ is uniformly small because $\|\Sigma/\theta\|\le6$. For each polynomial the zero-displacement coefficient passes continuously to the commuting limit. The integrable bound $C\lambda^{-1/2}(1/2+\lambda)^{-3}$ permits the limit inside the integral.

In our orientation $\Gamma_0\Gamma_1\Gamma_2\Gamma_3\Gamma_4=-I_4$. The trace of five distinct matrices is $-4$ times the permutation sign. Repeated indices give zero. Inserting the same simple bivector twice gives zero by antisymmetry. The two orders of the distinct bivectors each give the determinant below with factor $(-4)(-i)^2=4$. Consequently
$$
 \lim_{\theta\to0}\frac{F-2}{\theta^2}
 =\frac{8}{2\pi}\int\frac{d^4p}{(2\pi)^4}
 \det(u,\partial_0u,\partial_1u,\partial_2u,\partial_3u)
 \int_0^\infty\frac{\lambda^{-1/2}\,d\lambda}{(|u|^2+\lambda)^3}.
$$
The inner integral is $3\pi/(8|u|^5)$. Dividing the determinant by $|u|^5$ gives the signed volume Jacobian of $u/|u|:T^4\to S^4$. Its degree is one. The north pole has the sole preimage $p=0$, with positive derivative in the four tangent coordinates. Every other zero of the sines has negative first coordinate. The sphere volume is $8\pi^2/3$, so the limit is
$$
 \frac32\frac{8\pi^2/3}{(2\pi)^4}=\frac1{4\pi^2}.
$$
This gives $c_{12}=1$ in turns. Equation (4) makes (1) exact throughout the indicated square of fluxes.

## Context

Uniform Abelian fluxes and Wilson spectral asymmetry are established tools. [Fujiwara, pp. 8–9](https://arxiv.org/pdf/hep-lat/0012007#page=8) studies finite four-dimensional examples numerically. [Adams, theorem on p. 4](https://arxiv.org/pdf/hep-lat/0009026#page=4) proves the continuum limit of the overlap charge on the four-torus. [The four-dimensional Středa analysis](https://arxiv.org/pdf/1609.02662#page=1) relates the small-field Wilson–Dirac asymmetry to Chern numbers. The proof here specializes to the exact mass and spin orientation of the November lattice, establishes a sufficient finite gap interval and uses rational-flux integrality within it. No priority claim is made for the general magnetic gap-labelling principle.
