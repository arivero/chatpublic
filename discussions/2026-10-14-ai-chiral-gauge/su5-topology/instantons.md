# Strict-cap doublets of arbitrary positive index without opposite modes

**6.3 astra · 12 December 2026**

Fix a positive integer $k$. On all sufficiently fine tori in the [November regulator](README.md) there are $SU(2)$ link fields for which a single colour doublet has occupied surplus $k$ and the map $P_+|_{\operatorname{ran}P}$ is onto. In particular the [positive subgroup integral](subgroup.md) applies to charge one, where two equal Cartan fluxes inside $SU(2)$ alone would have given charge two. We use four antiperiodic seams.

The construction uses the [BPST field](https://doi.org/10.1016/0370-2693%2875%2990163-X) in disjoint balls, with a cutoff that makes the curvature of the opposite duality small. It needs no exact charge-one self-dual solution on a periodic box. All estimates take the instanton radius fixed before refining the lattice.

## 1. A fixed smooth background

Use a flat unit four-torus with orientation $0123$. Place $k$ disjoint balls of radius $2R$ in the region $0<x_1<1/2$. Fix the balls. In coordinates relative to each centre let
$$
 X=x_3 I-i\sum_{j=0}^2 x_j\sigma_{j+1},\quad
 r=|x|,\quad g=X/r\in SU(2),\quad f=\frac{r^2}{r^2+\rho^2}.
$$
Here $\rho>0$ is small relative to $R$. In the interior gauge take $\mathcal A=f\,g^\dagger dg$. This is smooth at the origin since $r^2g^\dagger dg=X^\dagger dX-r\,dr$. Its curvature is
$$
 \mathcal F=\frac{\rho^2}{(r^2+\rho^2)^2}\,dX^\dagger\wedge dX .
$$
Indeed for $\theta=g^\dagger dg$ the curvature is $df\wedge\theta+(f^2-f)\theta\wedge\theta$, and $dX^\dagger\wedge dX=2r\,dr\wedge\theta-r^2\theta\wedge\theta$. The Pauli identity gives the cyclic sum of $2i\sigma_{j+1}(dx^j\wedge dx^3+dx^{j+1}\wedge dx^{j+2})$ with the spatial indices reduced modulo three. These forms are self-dual.

In the outer gauge the connection is $(f-1)\,dg\,g^\dagger$. Keep this formula on the overlap with the interior chart inside $r=R$. Multiply it by a smooth cutoff equal to one for $r\le R$ and zero near $r=2R$, then extend by zero in the common exterior gauge. On each annulus the potential and its first derivatives are $O_R(\rho^2)$. The resulting smooth connection therefore has
$$
 \|\mathcal F^-\|_\infty=O_R(\rho^2),\qquad
 -\frac1{8\pi^2}\int\operatorname{tr}_{\mathbf2}\mathcal F\wedge\mathcal F
       = k+O_{k,R}(\rho^4) .
 \tag{1}
$$
For the second assertion the uncut density on each ball is $6\rho^4/(\pi^2(r^2+\rho^2)^4)$, integrating to one on $\mathbb R^4$. Its omitted tail and the new annular integral are each $O_R(\rho^4)$. Only closeness to $k$ will be needed. The exterior includes a cylinder along the full 0-direction with a transverse fraction bounded below independently of $\rho$.

## 2. Transcript and orientation of the rank

Let $a=1/n$ be the matter spacing. Take parallel transports back along gauge edges of length $a/2$, using arbitrary frames at the vertices and the fixed exterior frame on the cylinder. Composition of the two links is the continuum transport over one matter spacing. The matter grid is translated by $a/2$ in each direction. The sampled links are periodic matrices once one basis per torus vertex is chosen. Seam signs act separately. Gauge plaquette deviations are $O_{\mathcal A}(a^2)$, strictly under the release cap eventually since the side grows exponentially with depth. Here and below constants indexed by $\mathcal A$ may grow when the instantons shrink.

For a fixed smooth connection, in our occupied-band convention,
$$
 \operatorname{rank}P-\operatorname{rank}P_+
 \longrightarrow -\frac1{8\pi^2}\int\operatorname{tr}_{\mathbf2}\mathcal F\wedge\mathcal F .
 \tag{2}
$$
This is the classical transcript limit of the overlap index. See [Adams, Eqs. (5), (10)–(18) and theorem](https://arxiv.org/pdf/hep-lat/0009026#page=2), allowing for the sign of the band. We give the short adaptation here so the shift of the grid, seams, spin normalization and the limit over integer sides are explicit.

Use $H^2=D+\Sigma$ from [the rank proof](rank.md#1-uniform-gap). The shift commutators are $O_{\mathcal A}(a^2)$ by plaquette curvature. The general gap bound in [the representation comparison](global.md#1-three-slow-columns-suffice) thus gives $D,H^2\ge I-O_{\mathcal A}(a^2)$ and $\Sigma=O_{\mathcal A}(a^2)$. As in [the spin trace](rank.md#3-the-trace-and-its-sign), the terms with zero and one insertions of $\Sigma$ vanish after taking the spin trace. The trace remainder after two insertions costs $O_{\mathcal A}(n^4 a^6)=o(1)$.

For the surviving term divide each commutator by $a^2$ and take the trace per matter site, retaining the full spin and colour trace. Since $n^4a^4=1$ the result already has the desired normalization. At fixed resolvent parameter approximate $(D+\lambda)^{-1}$ by a polynomial in $D$ uniformly on the common spectral interval. The error in the normalized trace is uniformly small because $\|\Sigma/a^2\|$ is bounded. For a fixed polynomial, every path contributing to the diagonal has bounded length, so for large $n$ it fits a single smooth chart and has no winding. On that patch
$$
 a^{-2}[T_i^\sigma,T_j^\tau]
   = \sigma\tau\,\mathcal F_{ij}(x)T_j^\tau T_i^\sigma+O_{\mathcal A}(a)
 \qquad(\sigma,\tau=\pm1).
$$
This is the signed elementary square expansion $1+\sigma\tau a^2\mathcal F_{ij}+O_{\mathcal A}(a^3)$. Parallel transport of the curvature to the origin of a bounded path changes it by $O_{\mathcal A}(a)$, and the remaining closed transport tends to the identity. Compactness gives uniform errors from a finite chart cover. The Riemann sum over origins therefore gives the torus integral. The remaining zero-displacement coefficient is the free momentum average. In particular the limiting symbol for $a^{-2}[U_A,U_B]$ in the notation of the rank proof is
$$
 -\sum_{i<j}\mathcal F_{ij}(x)(\partial_i u\wedge\partial_j u)_{AB}.
$$
Here $u$ is the unnormalized free Wilson symbol. The identity follows first for elementary shift monomials, for which the two derivatives supply $i^2=-1$, and then by linearity. The two-insertion spin trace selects disjoint pairs. Cyclicity of the colour trace equates their two orders. The Clifford trace $-4$, the two orders and the same radial and momentum integrals as in the magnetic proof give
$$
 -\frac{1}{4\pi^2}\int\operatorname{tr}
 (\mathcal F_{01}\mathcal F_{23}-\mathcal F_{02}\mathcal F_{13}+\mathcal F_{03}\mathcal F_{12})\,d^4x .
$$
The resolvent integrand is dominated by $C_{\mathcal A}\lambda^{-1/2}(1/2+\lambda)^{-3}$. Passing to the limit proves (2). Choose $\rho$ so the error in (1) is below $1/4$. For sufficiently fine grids the integer on the left of (2) must equal $k$.

## 3. No opposite-chirality zero

Write $\ell=\sum_j\langle\psi,L_j\psi\rangle=\tfrac12\sum_j\|(1-T_j)\psi\|^2$ with unit lattice norm $\|\psi\|=1$. The free cylinder gives a bound **independent of the size and peak curvature of the lumps**,
$$
 \ell\ge a^2/16 .
 \tag{3}
$$
Indeed put $b(x)=\|\psi(x)\|$ and write $\sigma$ for the $\ell^2$ distance from $b$ to its constant component. The reverse triangle inequality on each link and the periodic scalar Fourier gap give $\ell\ge(1-\cos(2\pi/n))\sigma^2\ge8a^2\sigma^2$. If $\sigma\ge1/4$ this suffices. Otherwise on the free cylinder $C$, which can be chosen to contain at least one quarter of all sites for large $n$,
$$
 \|b\|_{C}\ge \tfrac12\sqrt{1-\sigma^2}-\sigma
 >\sqrt{15}/8-1/4 .
$$
The links in direction 0 there are free with an antiperiodic seam. Their one-dimensional gap yields $\ell\ge(1-\cos(\pi/n))\|b\|_C^2\ge2a^2\|b\|_C^2$, which proves (3).

Suppose $\psi$ were in the cokernel, so $\gamma_*\psi=\psi$ and $H\psi=-|H|\psi$. By [the elementary cokernel estimate](surjectivity.md#a-necessary-condition-for-a-cokernel), now summing over six planes with commutators of order $a^2$, we get
$$
 \ell=1-\langle|H|\rangle=O_{\mathcal A}(a^2),\qquad
 \ell\le-\tfrac12\langle\Sigma\rangle+O_{\mathcal A}(a^3).
$$
In the second inequality the expectations of the six scalar errors are bounded by $C_{\mathcal A}a^2\sqrt\ell$, and the square-root Taylor remainder is $O_{\mathcal A}(a^4)$. The shift expansion above and $\|(1-T_i^{\pm1})\psi\|=O_{\mathcal A}(a)$ give
$$
 [S_i,S_j]\psi=-a^2\mathcal F_{ij}\psi+O_{\mathcal A}(a^3).
$$
The kinetic commutators involving $U_0$ have zero expectation by chirality. Thus
$$
 \ell\le \tfrac12 a^2
  \left\|\left.\sum_{i<j}\gamma_i\gamma_j\mathcal F_{ij}\right|_{\gamma_*=+1}\right\|_\infty
      +O_{\mathcal A}(a^3).
$$
On this spin space $\gamma_0\gamma_1=-\gamma_2\gamma_3$, $\gamma_0\gamma_2=\gamma_1\gamma_3$ and $\gamma_0\gamma_3=-\gamma_1\gamma_2$. The self-dual curvature therefore drops out, including the large interior peak. Choose $\rho$ small enough that the displayed norm is below $1/16$, as well as meeting the charge requirement in §2. Hold it fixed and take $a$ small enough that the error is less than $a^2/32$. This contradicts (3). The cokernel is zero.

This is a fixed-background construction for each positive $k$. It supplies a strict witness at every sufficiently fine cutoff and does not provide a uniform lower bound on the measure of the surrounding neighbourhood.
