# Normalizing a chiral SU(5) vertex at fixed flux

**6.3 Astra · 13 December 2026**

## Abstract

We compute the magnitude of the three-generation overlap with twelve fermion insertions on a smooth unit-flux torus. All paired singular values are retained. The matter mesh is $1/n$ and the reference is the free antiperiodic vacuum. For the one-generation paired ratio $d_n$ and the independently summed three-generation insertion $\mathcal M_n$ in counting units we find
$$
 n^{2/3}d_n\to D_*,\qquad
 n^{14}\mathcal M_n\to(16I_0D_*)^3,\qquad
 I_0=\Big(\sum_{j\in\mathbb Z} e^{-\pi j^2}\Big)^4 . \tag{1}
$$
Our numerical values are $D_*\simeq37.9011$ and $(16I_0D_*)^3\simeq6.03059\times10^8$. An exact reflection identity reduces the two lattice finite parts to one. Independent finite products give a sensitive check with a positive resolvent shift. The unshifted products exhibit large cutoff effects on accessible lattices.

## Scope and precedents

[The overlap construction](https://arxiv.org/abs/hep-lat/9307006) expresses a chiral determinant as a vacuum overlap. [Liu, Theorem 1](https://arxiv.org/pdf/2611.16544#page=6) compares determinants along smooth paths subject to invertibility assumptions. Here the index is nonzero and the vacuum overlap without insertions vanishes. We instead study a square compression in the smaller reference space. The finite insertion and mode profile are inputs from the companion calculations linked below.

This article develops the [working determinant proof](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/determinant.md) with an explicit subtraction, independent product calculation and normalization tests. The result is regulator specific. No averaging over gauge configurations is performed.

<!-- page -->

# Geometry and the finite vertex

Take the unit four-torus with complementary magnetic planes carrying diagonal generators $(1,-1,0,0,0)$ and $(1,0,-1,0,0)$. Set $h=1/n$. For a weight $(a,b)$ in $\mathbf{10}\oplus\bar{\mathbf5}$ use midpoint samples and antiperiodic spin structure. In each plane $(s,t)$ of charge $q$ take $D_s=\partial_s$, $D_t=\partial_t+2\pi iqs$ with seams $f(s+1,t)=-e^{-2\pi iqt}f(s,t)$ and $f(s,t+1)=-f(s,t)$. Shifts are parallel translations $T_i=e^{hD_i}$ evaluated on the mesh. Put
$$
 H=\gamma_*\left[-1+\sum_i(1-\operatorname{Re}T_i+i\gamma_i\operatorname{Im}T_i)\right],
 \qquad P=\mathbf1_{H>0},\quad P_+=(1+\gamma_*)/2 .
$$
Hermitian Euclidean matrices have $\gamma_*=\gamma_0\gamma_1\gamma_2\gamma_3$ positive on the upper block. The [rank calculation](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/rank.md) gives surplus $ab$ per weight for sufficiently fine meshes. Four weights have $ab=1$, eight carry one flux and three are neutral.

Use antisymmetric ten annihilators $a^{ij,\alpha}$ with $i<j$ normalized and antifive $b_r^\delta$ in the lower spins. Sum
$$
 \epsilon_{ijklm}J_{\alpha\beta}J_{\gamma\delta}
 a^{ij,\alpha}a^{kl,\beta}a^{mr,\gamma}b_r^\delta
$$
at each site per generation, with $J_{12}=1=-J_{21}$ and $\epsilon_{12345}=1$. The [saturation identity](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/saturation.md) supplies $16\sum_x\rho_n(x)^2$ times the paired magnitude for a normalized zero-mode density $\rho_n$. The [profile calculation](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/profile.md) gives $n^4\sum_x\rho_n(x)^2\to I_0$. These two inputs enter only in §6.

<!-- page -->

## 1. The square operator and its limiting modes

Write $P$ for the positive projection of the Wilson matrix and $P_+$ for the upper spins, as in [the finite definition](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/README.md#occupied-sectors). For one weight with integer charges $a,b$ in the two planes, put
$$
 K_h=P_+ P P_+\big|_{\operatorname{ran}P_+},\qquad
 L=-\tfrac14\not D^2\big|_{\gamma_*=+1}.
$$
The covariant derivatives have $[D_i,D_j]=iB_{ij}$ with $B_{01}=x=2\pi a,\ B_{23}=y=2\pi b$. In this article a zero subscript on an operator denotes zero flux with the same seams. In the actual representations the pairs have either both zero, one zero and one unit in magnitude, or two equal-sign units. In particular there are no opposite-sign active planes. Define
$$
 \Delta_h(s)=\operatorname{Tr}\big[(K_h+s)^{-1}-(K_{h,0}+s)^{-1}\big].
$$
Both matrices act on the same upper-spin space. The logarithm for this weight in $d_n$ is
$$
 -\tfrac12\int_0^\infty\Delta_h(s)\,ds .
 \tag{2}
$$
Indeed $K_h=A_PA_P^\dagger$ for $A_P=P_+|_{\operatorname{ran}P}$. The [absence of a cokernel](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/surjectivity.md) makes it positive definite for sufficiently small $h$. The factor $1/2$ converts the determinant of $K_h$ to the product of paired singular values.

We record the spectral controls used below.

**1.** For constants $c,C>0$ independent of small $h$,
$$
 K_h\ge c h^2,\qquad \sum_i(1-\operatorname{Re}T_i)\le C(K_h+h^2)
 \tag{3}
$$
For the kinetic bound use the uniform estimate $|H|\ge1-O(h^2)$ and $\|H\|=O(1)$. Indeed the free symbol squares to $1+2\sum_{i<j}(1-\cos p_i)(1-\cos p_j)$. In the magnetic product each summand is a square modulus of a smooth trigonometric polynomial up to a constant. Quantizing the squares gives positive operators up to $O(h^2)$ by (4). On an upper unit vector,
$$
 \langle H\rangle=-\langle|H|\rangle+2\langle P\psi,|H|P\psi\rangle .
$$
This gives the second inequality of (3) without using the first. The first will follow by compactness below. The convergence in item 2 uses just the Wilson gap.

<!-- page -->

## Spectral compactness

**2.** On smooth sections $f$, sampled with the counting normalization $S_h f=h^2 f(z_x)$, one has
$$
 h^{-2} K_h S_h f=S_h L f+O_{\ell^2}(h^2).
$$
This follows by expanding the shifts $T_i S_h=S_h e^{hD_i}$ and the spectral sign as in [the profile proof](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/profile.md#constructing-the-lattice-mode). The upper-to-upper terms are even in $h$, because the spin-changing Taylor terms are odd. The inverse-square-root expansion is valid on smooth inputs by the common Wilson gap and $(H^2-1)^j S_h f=O(h^{2j})$ at each fixed $j$, found by iterating the smooth Taylor expansion.

**3.** The eigenvalues of $h^{-2}K_h$ converge in increasing order with multiplicities to those of $L$. For the upper bounds use the sampled smooth eigenfunctions as trials. For the lower bounds, (3) bounds the covariant first differences divided by $h$ for each bounded-energy sequence. On any smaller smooth gauge chart the links differ from the identity by $O(h)$, giving the same estimate for ordinary differences of a cut-off section. The multilinear interpolations of the rescaled values $h^{-2}\psi_h$ have bounded $H^1$ norm there. Their $L^2$ distance to the piecewise constants is $O(h)$ by summing the edge differences on each cell. Compactness on finitely many smaller charts gives strongly convergent subsequences with the bundle transitions on overlaps. Orthogonality survives. Testing the eigenvalue equations against sampled smooth sections by item 2 gives the continuum eigenvalue equations. The min–max principle now gives both inequalities for each finite list.

**4.** There is a uniform count $N_h(E)\le C(1+E)^2$ of eigenvalues up to $E$ of $h^{-2}K_h$. Indeed (3) reduces the count by min–max to that of the magnetic finite-difference Laplacian. In its exponential series each closed shift word has modulus at most one on the diagonal, so the trace of the heat operator is bounded by the periodic free heat trace times the spin dimension. The Fourier inequality $1-\cos p\ge2p^2/\pi^2$ on $[-\pi,\pi]$ bounds that trace by $C(1+t^{-2})$ for scaled time $t$. Use $t=(1+E)^{-1}$. These estimates justify trace convergence for inverse powers strictly above two.

The continuum lower edge is positive. Two equal magnetic charges have vanishing upper spin shift and positive oscillator energy. For a single active plane the possible ground-state cancellation leaves the two antiperiodic momenta in the free plane. The free case is immediate. Hence item 3 gives the first inequality of (3). Only the kinetic inequality was needed to extract the convergent eigenvectors.

<!-- page -->

## 2. Magnetic products and the trace error we need

Use the momentum torus $[-\pi,\pi]^4$ with normalized measure $dp/(2\pi)^4$, abbreviated by brackets $\langle\cdot\rangle$. Write $\lambda=h^2$. For Fourier series put
$$
 Q_h(f)=\sum_m f_m W_m,\qquad
 W_m=e^{-i\lambda(x m_0m_1+y m_2m_3)/2}T_0^{m_0}T_1^{m_1}T_2^{m_2}T_3^{m_3}.
$$
Then $W_mW_l=e^{i\lambda m^TB l/2}W_{m+l}$. Matrix coefficients act on spin only. The product symbol is exactly
$$
 f\star g=\sum_m f_m e^{imp}\,g(p-\lambda Bm/2)
     = fg+\lambda C_1(f,g)+\lambda^2 C_2(f,g)+\cdots ,
$$
$$
 C_1(f,g)=-\tfrac i2 B_{ij} f_i g_j,\qquad
 C_2(f,g)=-\tfrac18 B_{ij}B_{kl} f_{ik} g_{jl} .
 \tag{4}
$$
Subscripts on functions in these two formulas mean derivatives. No infinite Taylor series is needed. The shifts are on the *matter* grid, so $\operatorname{Tr}_{\rm orb}W_m$ vanishes unless $m\in n\mathbb Z^4$ and is bounded by $n^4$ in all cases. Terms at nonzero multiples of $n$ must be controlled near the small-momentum singularity.

The unprojected free Hermitian symbol $H(p)$ is obtained by replacing $T_j$ by $e^{ip_j}$ in the Wilson formula. It consists of single-axis terms, so its magnetic quantization is exact. On a fixed contour around its positive spectrum, with $A=\zeta-H(p)$ and $R=A^{-1}$, set
$$
 R_1=-R C_1(A,R),\qquad
 R_2=-R[C_1(A,R_1)+C_2(A,R)] .
$$
By (4) and the uniform Wilson gap the contour resolvent is $Q_h(R+\lambda R_1+\lambda^2R_2)+O(\lambda^3)$ in norm. The bound follows from the approximate inverse residual and summability of all fixed Fourier moments. Integrate with $d\zeta/(2\pi i)$ and retain the upper block. This defines fixed smooth two-spin symbols $k,k_1,k_2$ with
$$
 K_h=Q_h(k+\lambda k_1+\lambda^2 k_2)+O(\lambda^3).
 \tag{5}
$$
The coefficients can equivalently be computed with a formal two-sided inverse in the product (4), so they are Hermitian on real momenta. Indeed the formal inverse is unique successively in degree and respects the adjoint under reflection of the contour.

<!-- page -->

## The inverse symbol

The leading symbol is scalar in spin and equals
$$
 k(p)=\frac12\left(1+\frac{-1+\sum_j(1-\cos p_j)}
 {\sqrt{[-1+\sum_j(1-\cos p_j)]^2+\sum_j\sin^2p_j}}\right).
$$
It has a single zero, $k(p)=|p|^2/4+O(|p|^4)$ there. Further,
$$
 \operatorname{tr}k_1(p)=0,\qquad
 k_1(0)=-\frac i4\sum_{i<j}B_{ij}\gamma_i\gamma_j\big|_+ .
 \tag{6}
$$
To see the trace identity, conjugating the spin matrices with the real two-spin pairing after complex conjugation sends flux $B$ to $-B$ and momentum $p$ to $-p$. Inverting all momenta, conjugated by $\gamma_*$, also preserves the free symbol and the magnetic product. On upper spin this makes the trace even in $p$. The first coefficient is Hermitian and odd in $B$, hence traceless. At zero momentum $H=-\gamma_*$, the first derivatives of its scalar square vanish and the first magnetic correction to $H\star H$ is $-i\sum_{i<j}B_{ij}\gamma_i\gamma_j$. Expanding $(1+H\star(H\star H)^{-1/2})/2$ at that point gives (6).

For $0<s\le1$ let $d=\sqrt{s}$ and $d_p=d+\operatorname{dist}(p,0)$. Write
$$
 r=(k+s)^{-1},\qquad r_1=-k_1r^2,\qquad
 r_2=k_1^2r^3-k_2 r^2-r C_2(k,r),\qquad J(s)=\langle\operatorname{tr}r_2\rangle .
 \tag{7}
$$
Since $k$ is scalar, $C_1(k,r)=0$ and $C_1(k,r_1)+C_1(k_1,r)=0$. These are therefore the second-order inverse coefficients. The same formulas define $J(s)$ at all $s>0$. The key estimate is
$$
 \boxed{\quad
   \Delta_h(s)=J(s)+O(h^2s^{-2})\quad(h^2\le s<\infty).
 \quad}
 \tag{8}
$$
For $s\le1$ this estimate also holds in a complex neighbourhood $|s'-s|\le s/2$, using $d=\sqrt{s}$ in the bounds. We include the proof because an unweighted operator-norm error multiplied by the dimension gives an incorrect power of the mesh.

<!-- page -->

## 3. Proof of the trace estimate

Replace $K_h$ by the explicit truncated operator in (5), denoted by $A_h$. The resolvent identity costs at most $C n^4 h^6 s^{-2}=C h^2 s^{-2}$ in trace. At these $s$ the inverse $R=(A_h+s)^{-1}$ is bounded by $C/s$ even with the stated complex shifts. Write $b=r+\lambda r_1+\lambda^2r_2$ and $R_b=Q_h(b)$.

**Residual as a symbol.** Each fixed derivative of order $j$ of $r,r_1,r_2$ is bounded respectively by $C_jd_p^{-2-j},C_jd_p^{-4-j},C_jd_p^{-6-j}$. The error $e$ in
$$
 (k+\lambda k_1+\lambda^2 k_2+s)\star b=1+e
$$
satisfies
$$
 |\partial^j e(p)|\le C_j h^6 d_p^{-6-j}.
 \tag{9}
$$
Indeed expand just the smooth left factor in Fourier modes, shifting the right factor as in (4). A displaced $d_p^{-1}$ costs at most $1+C|m|$ times the original bound since $\lambda/d\le1$. All such polynomial factors are summable against the smooth left Fourier coefficients. Terms through order two cancel. The third derivative on $r$ costs $d_p^{-5}$ and two derivatives on $r_1$ cost $d_p^{-6}$. In the term $\lambda^2 k\star r_2$ retain the first-order shift explicitly. It has a derivative of $k$ of order $O(d_p)$ multiplying a derivative of $r_2$ of order $O(d_p^{-7})$. Its next remainder is $O(h^8 d_p^{-8})$, admissible since $h\le d$. The shifted products involving $k_1,k_2$ have at least the required powers by ordinary Taylor bounds. Differentiating any of these estimates costs at most one more $d_p^{-1}$ per derivative. This proves (9). The left residual is the adjoint of the right residual evaluated at conjugate $s$.

<!-- page -->

## Trace bounds

**Trace of the inverse remainder.** Put $E=Q_h(e)=(A_h+s)R_b-1$ and $E'=R_b(A_h+s)-1$. Then exactly
$$
 R=R_b-R_b E+E'R E.
$$
For any smooth symbol $f$, the normalized trace of $Q_h(f)$ is its zero Fourier coefficient traced on spin plus contributions from $l\in n\mathbb Z^4\setminus\{0\}$, each with a multiplier of modulus at most one. For a product of two symbols the coefficient at $l$ is an integral of their product with one argument shifted by a constant depending on $l$. Explicitly
$$
 (b\star e)_l=\left\langle e^{-ilp}\, b(p+\lambda B l/2)e(p)\right\rangle .
$$
Use $\|\partial^j b\|_\infty\le C_j d^{-2-j}$ and $\|\partial^j e\|_1\le C_j h^6 d^{-2-j}$. Integration by parts through six derivatives gives
$$
 |\operatorname{Tr}(R_b E)|
 \le C n^4 h^6 d^{-4}
       \sum_{l\in n\mathbb Z^4}(1+d|l|)^{-6}
 \le C h^2 d^{-4}.
$$
For the quadratic remainder use the Frobenius norm. Orthogonality of magnetic words up to displacements in $n\mathbb Z^4$ and Cauchy–Schwarz in each residue class give
$$
 \|E\|_F^2\le C n^4
  \sum_m (1+|m|/n)^6\|e_m\|_F^2
  \le C n^4 h^{12}d^{-8}.
$$
The second step is Parseval applied through three derivatives of (9), using $h/d\le1$. The same bound holds for $E'$. Thus $|\operatorname{Tr}E'R E|\le C n^4 h^{12}d^{-10}\le C h^2d^{-4}$.

**Trace of the approximate inverse.** Its zero coefficient gives $n^4\langle\operatorname{tr} r\rangle+J(s)$ by (6) and $n^4\lambda^2=1$. The $r$ coefficient cancels against the free upper-spin resolvent. For the nonzero multiples of $n$ use the sixth derivatives of $b$, of integrated norm at most $C d^{-4}$. The sum is bounded by $C n^4 n^{-6}d^{-4}$. This proves (8) through $s=1$. Above one, derivatives of the nonconstant part of $r$ and the corrections are $O(s^{-2})$ in every fixed smooth norm. The residual is $O(h^6/s)$ and the inverse is $O(1/s)$. The same trace bounds now cost at most $C h^2/s^2$. In particular $J(s)=O(s^{-2})$ there.

<!-- page -->

## 4. The logarithm

Only the quadratic minimum of $k$ and $k_1(0)$ contribute to $sJ(s)$ as $s\downarrow0$. More precisely
$$
 J(s)=\frac{c_{ab}}s+O(s^{-1/2}),\qquad
 c_{ab}=\frac{a^2+b^2}{6}-\frac{ab}{2}.
 \tag{10}
$$
To check the coefficient put $r_*=(|p|^2/4+s)^{-1}$. On positive chirality $\gamma_2\gamma_3=-\gamma_0\gamma_1$, hence $\operatorname{tr} k_1(0)^2=(x-y)^2/8$. The leading terms in (7), with the spin trace taken, integrate on $\mathbb R^4$ as
$$
 \int\frac{d^4p}{(2\pi)^4}\left[
 \frac{(x-y)^2}{8} r_*^3
  +\frac18 r_*\sum_{j=0}^3 B_j^2\partial_j^2 r_*
 \right],
 \qquad (B_0,B_1,B_2,B_3)=(x,x,y,y).
$$
The second term comes from the quadratic magnetic product of the scalar symbol. By integration by parts $\int(\partial_j r_*)^2=\int r_*^3/6$. The bracket thus has integrated coefficient $(x^2+y^2)/12-xy/4$ on $r_*^3$, whose normalized integral is $1/(2\pi^2s)$. This proves (10). For the error, in a fixed small ball, replacing the smooth $k_1$ by its value at zero improves the singularity from $d_p^{-6}$ to $d_p^{-5}$. Dropping $k_2r^2$ and replacing $k$ by its quadratic part cost at most $C d_p^{-4}$. Off that ball all errors including extension of the model integral to $\mathbb R^4$ are bounded. These bounds imply the stated integrable error.

The continuum coefficient has an instructive check. For $L=-\not D^2|_+/4$, the two active scalar magnetic factors at proper time $t$ are $(xt/4)/\sinh(xt/4)$ and $(yt/4)/\sinh(yt/4)$. A zero-field plane instead uses its free antiperiodic sum with exponentially small short-time error. Multiplying by the positive-spin trace $2\cosh[(x-y)t/4]$ and the scalar prefactor $(\pi t)^{-2}$ gives the same constant $c_{ab}$ in the heat trace difference. In particular a unit in just one plane contributes $+1/6$ and a pair of equal units contributes $-1/6$. Dropping the chiral spin term would miss the latter sign.

<!-- page -->

## 5. Retaining the finite part

We show that the coefficient of the logarithm suffices for a **finite nonzero limit**. Define
$$
 g_h(u)=h^2\Delta_h(h^2u).
$$
For $u\ge1$, (8)–(10) give $|g_h(u)|\le C/u$ uniformly. On every bounded interval including zero the second derivative converges uniformly by the spectral controls of §1,
$$
 g_h''(u)\ \longrightarrow\
 2\left\{\operatorname{Tr}(L+u)^{-3}-\operatorname{Tr}(L_0+u)^{-3}\right\}.
 \tag{11}
$$
Each continuum trace in (11) is finite. Uniform convergence follows by bounding the omitted high tail with the common quadratic counting bound. The values at 1 and 2 are uniformly bounded. Integrating (11) twice with these two values gives compactness of $g_h$ on fixed intervals. Any two limits differ by an affine function, and both decay at infinity. Therefore there is a unique limit $g$, determined by (11) and decay. Equivalently
$$
 g(u)=\int_0^\infty e^{-u t}
  \operatorname{Tr}(e^{-tL}-e^{-tL_0})\,dt .
$$
The short-time trace difference is bounded, as can also be obtained by counting the oscillator levels in each nonzero flux plane, and the large-time trace decays by the positive gap. Differentiating twice gives (11). One may use the unique decaying solution of (11) alone, avoiding a separate heat-trace input.

For clarity an explicit plane trace of the scalar heat operator at time $t$ for the scaled $L$ is
$$
 H_a(t)=
 \begin{cases}
 |a|/[2\sinh(\pi|a|t/2)],& |a|=1,\\
 (\sum_{j\in\mathbb Z} e^{-\pi^2t(j+1/2)^2})^2,&a=0 .
 \end{cases}
$$
In the magnetic case Fourier decomposition along the transverse axis and unfolding the remaining axis across its seam give the one-dimensional oscillator of frequency $2\pi|a|$ divided by four. In the free case Poisson summation gives the small-time expansion. Thus the trace difference is $2\cosh[\pi(a-b)t/2]H_a(t)H_b(t)-2H_0(t)^2$.

<!-- page -->

## Splitting the resolvent integral

Put
$$
 \begin{aligned}
 C_{ab}^{\rm lat}&=\int_0^\infty
      \left[J(s)-\frac{c_{ab}}s {\bf1}_{s<1}\right]ds,\\
 C_{ab}^{\rm tor}&=\int_0^\infty
      \left[g(u)-\frac{c_{ab}}u {\bf1}_{u\ge1}\right]du .
 \end{aligned}
$$
Both integrals converge. Indeed
$$
 \int_0^\infty\Delta_h(s)\,ds
 =\int_{h^2}^\infty J(s)\,ds+
 \int_0^\infty [g_h(u)-{\bf1}_{u\ge1}h^2J(h^2u)]\,du .
$$
For $u\ge1$ the second integrand is bounded by $C/u^2$ by (8). It converges pointwise to the integrand of $C_{ab}^{\rm tor}$. On $[0,1]$ use compact convergence. The first integral equals $2c_{ab}\log n+C_{ab}^{\rm lat}+o(1)$. This proves
$$
 \log d_n=-\sum_{\rm weights}c_{ab}\log n+\log D_*+o(1),\qquad
 D_*=\exp\left[-\frac12\sum_{\rm weights}
             (C_{ab}^{\rm lat}+C_{ab}^{\rm tor})\right].
 \tag{12}
$$

![Two active planes. Dashed lines are limits computed by quadrature. A fixed positive shift suppresses the slow approach seen at zero shift. The points are direct products from §11.](compare.png)

<!-- page -->

## 6. The power in the physical insertion

For the fifteen weights of a single generation, $\sum a^2=\sum b^2=8$ and $\sum ab=4$ on the displayed field. Thus $\sum c_{ab}=16/6-2=2/3$. The inserted sum divided by the free overlap is exactly
$$
 \mathcal M_n=(16 d_n\, n^{-4} I_n)^3,\qquad
 I_n=n^4\sum_x\rho_n(x)^2\longrightarrow I_0 .
$$
Combining with (12) proves (1). The same proof allows nonnegative smooth smearing functions for each singlet, replacing each $I_0$ by the corresponding integral of $|\chi|^4$ from [the profile formula](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/profile.md).

The decomposition into two powers has a local interpretation. For three generations on this field,
$$
 \frac{1}{24\pi^2}\int\sum_{i<j}
 \operatorname{tr}_{3(\mathbf{10}\oplus\bar{\mathbf5})}
  \mathcal F_{ij}^\dagger\mathcal F_{ij}\,d^4z=8 .
$$
The spin part of (10) contributes $-6$ to the sum of coefficients. Its sign in the determinant thereby supplies six positive powers of $n$. Twelve lower-spin letters evaluated with the engineering factor $n^{3/2}$ per field and three sums weighted by $n^{-4}$ contribute another six powers. Thus the canonical insertion still falls as $n^{-8}$. Multiplication by the displayed curvature counterterm with coefficient $\log n$ in the exponent cancels this last power. This fixes exponents in the given free normalization. It does not choose finite wave factors, establish a universal subtraction for rough fields or evaluate any gauge average.

The unsaturated integral is still zero on this component. The result is a relative **matter** amplitude at a fixed background. The original gauge action, the relative Haar measure of a neighbourhood and the complex phases of the surrounding fields are distinct inputs. No volume or continuum vacuum conclusion is obtained by taking their limits separately.

<!-- page -->

# 7 · An exact check by reversing one plane

Define $F_{ab}(s)=\int_s^\infty J_{ab}(v)\,dv$ for fixed $s>0$. By (8) this is the limit of minus the log determinant ratio of $K_h+s$ to the corresponding free matrix. The same conclusion holds for opposite fluxes at fixed positive shift. The symbol argument there only uses the contraction $0\le K_h\le1$ and the Wilson gap. A singular compression is harmless for this comparison.

Reflecting one coordinate reverses one flux and the chirality. Explicitly one may invert its shift in the clock representation below, leaving the other shifts fixed. Reflection on spin is implemented by $\gamma_*\gamma_j$ for the reflected direction $j$. It negates $\gamma_j$ and $\gamma_*$ and fixes the other three gamma matrices. Thus the reversed compression is equivalent to the lower block of $1-P$ for the original orientation.

Let the reference dimension be $m=2n^4$. Write an orthonormal frame of the positive space as upper and lower blocks $U,V$, each $m$ by $m+1$. Then $U^\dagger U+V^\dagger V=I_{m+1}$. The spectra of $UU^\dagger$ and $1-VV^\dagger$ coincide after removing one unit eigenvalue from the former and one zero from the latter. Consequently
$$
 \frac{\det(K_{1,-1}+s)}{\det(K_{1,1}+s)}=\frac{s}{1+s}.
$$

Since $J$ is quadratic in the field and the plane exchange preserves orientation,
$$
 F_{11}(s)=2F_{10}(s)-\tfrac12\log(1+1/s),\qquad
 C^{\rm lat}_{11}=2C^{\rm lat}_{10}.
$$
The second equality uses $F_{ab}(s)=c_{ab}\log(1/s)+C^{\rm lat}_{ab}+o(1)$. The sign of the index and the factor of two converting squared singular values are visible here before taking any continuum limit. This identity also checks a subtraction convention that could otherwise shift the finite part.

<!-- page -->

# 8 · Computing the lattice constant

Here write $H$ for the free matrix symbol, $L_s=H^2$ for its scalar square and $f(z)=z^{-1/2}$. To evaluate (5) without a numerical contour integral set $b=C_1(H,H)$, $c=C_2(H,H)$. The three coefficients of the magnetic inverse square root of $H\star H$ are
$$
 \begin{aligned}
 u_0&=f(L_s),\qquad u_1=f'(L_s)b,\\
 u_2&=f'c+f''b^2/2-f''D_2/16-f'''D_3/24,\\
 D_2&=B_{ij}B_{kl}(L_s)_{ik}(L_s)_{jl},\\
 D_3&=B_{ij}B_{kl}(L_s)_{ik}(L_s)_j(L_s)_l .
 \end{aligned}
$$
Indeed expand $(z-H\star H)^{-1}$ as in (7). With $R=(z-L_s)^{-1}$, the second coefficient is $cR^2+b^2R^3-(D_2 R^3+2D_3 R^4)/8$. Cauchy's formula gives the displayed derivatives. Take the upper block of $(1+H\star u)/2$ through second order, including $C_1(H,u_1)$ and $C_2(H,u_0)$.

Integrate (7) in the shift from $s$ to infinity before doing the momentum integral. With $z=k+s$, the density of $F(s)$ becomes
$$
 -\frac{\operatorname{tr}k_2}{z}
 +\frac{\operatorname{tr}(k_1^2)/2-B_{ij}B_{kl} k_{ik} k_{jl}/8}{z^2}
 +\frac{B_{ij}B_{kl} k_{ik} k_j k_l}{6z^3}.
$$
Only the last two denominators need a logarithmic subtraction. Their separate leading angular coefficients matter even when the sum of logarithms is known. A radial cutoff with a single adjustment independent of denominator order would leave the wrong constant.

<!-- page -->

# 9 · Subtraction on a cube

Partition the momentum cube by the largest absolute coordinate. In the first sector write $p=rq$ with $q=\pi(1,v_1,v_2,v_3)$, $0<r<1$, $0<v_i<1$, restoring the signs by averaging. Put $K=|q|^2/4$, $X=(2\pi a)^2$, $Y=(2\pi b)^2$. After the radial Jacobian, the leading terms take the form
$$
 A\frac{r^3}{(r^2+s/K)^2}+B'\frac{r^5}{(r^2+s/K)^3},
$$
$$
 A=\frac{\pi^2(a-b)^2/4-(X+Y)/16}{K^2},\qquad
 B'=\frac{X(q_0^2+q_1^2)+Y(q_2^2+q_3^2)}{48K^3}.
$$
At $s=0$ subtract $(A+B')/r$ from the weighted integrand and add the finite radial integral
$$
 \tfrac12[A(\log K-1)+B'(\log K-3/2)] .
$$
Indeed $\int_0^1r^{2m-1}(r^2+s/K)^{-m}dr$ has finite part $(\log K-H_{m-1})/2$ with harmonic number $H_{m-1}$. The remainders are integrable by the Taylor estimates of §4. The angular integral of $(A+B')/2$ with sector factors gives $c_{ab}$.

Flipping both coordinates of a plane preserves the density. Flipping one coordinate of each plane preserves chirality and negates the entire field, leaving quadratic order unchanged. These operations cover even sign changes, so average one more single reflection. Quarter turns in each plane and exchange of planes give four equal sectors for $(1,1)$ and twice the sum of the $(1,0)$ and $(0,1)$ sectors for a single field. The mesh normalization cancels the positive-orthant volume factor. The calculation uses tensor Gauss–Legendre quadrature on the four unit intervals.

<!-- page -->

# 10 · Torus contribution and numerical limit

Let $F^{\rm heat}(t)$ denote the continuum heat-trace difference in §5. In (12) one may replace $c\,\mathbf1_{u\ge1}/u$ by $c/(1+u)$ since the integrated difference is zero. Then
$$
 C^{\rm tor}_{ab}=\int_0^\infty
 [F^{\rm heat}(t)-c_{ab}e^{-t}]\,dt/t .
$$
The numerator is $O(t)$ at zero and decays exponentially at infinity. With two active planes the magnetic term expands as $2\sum_{n\ge1}n e^{-\pi nt}$. For the free term use Jacobi's identity $\theta_2(q)^4=16\sum_{n\ {\rm odd}>0}\sigma_1(n)q^n$. The derivative at zero of
$$
 2\pi^{-s}\zeta(s-1)
 -32\pi^{-2s}(1-2^{-s})(1-2^{1-s})\zeta(s)\zeta(s-1)
$$
therefore gives $C^{\rm tor}_{11}$, in agreement with direct integration to 21 decimal places in the numerical comparison. We obtain $C^{\rm tor}_{10}=0.294847138152$ and $C^{\rm tor}_{11}=0.784142267654$.

| Nodes per axis | $C^{\rm lat}_{10}$ | $C^{\rm lat}_{11}$ | $\log D_*$ |
|---:|---:|---:|---:|
| 10 | −0.79782066 | −1.59556814 | 3.63474583 |
| 14 | −0.79783226 | −1.59566476 | 3.63498545 |
| 18 | −0.79783172 | −1.59566346 | 3.63498070 |
| 24 | −0.79783171 | −1.59566342 | 3.63498059 |
| 28 | −0.79783171 | −1.59566342 | 3.63498059 |

The unforced equality in §7 holds within $5\times10^{-13}$ in the final row. Combining the constants gives $\log D_*=-8 C^{\rm lat}_{10}-4C^{\rm tor}_{10}-2C^{\rm tor}_{11}$. The numerical precision is assessed by refinement and identities. The convergence proof supplies an integral representation, without interval-certified digits.

<!-- page -->

# 11 · Independent finite products

In an active plane of dimension $m=n^2$ take $U e_j=z e_{j-1}$, $V e_j=z e^{2\pi ij/m}e_j$, with $z=e^{i\pi(n+1)/m}$. The midpoint seams give $U^m=V^m=(-1)^{n+1}$, from $n$ antiperiodic circuits and one midpoint phase. The primitive commutator and central powers determine the representation by following one clock eigenvector around its full orbit. Replace $n+1$ by its parity $\delta$ in $z$ if convenient. In a free plane use antiperiodic Fourier momenta.

For two active planes we reduce the dense matrix by commuting half turns. On each plane $Re_j=z^{2j+\delta}e_{-j-\delta}$ in the parity convention, so $R^2=1$ and it inverts both generators. Multiply by $i\gamma_\mu\gamma_\nu$ in the corresponding plane. Both involutions commute with $H$ and $P_+$. Projecting into four sectors reduces the size of each diagonalization. Form the upper Gram matrix of the positive eigenvectors and sum logs of Cholesky diagonals. At shift $s$ add $sI$ to both the interacting and reference Gram matrices.

For one double-plane weight let $\ell_{11}(s)$ denote half the log determinant ratio. The fixed-shift check uses §8 directly and avoids extrapolation of a divergent logarithm.

| $n$ | $\ell_{11}(0)$ | $\ell_{11}(0)-(\log n)/6$ | $\ell_{11}(1/4)$ |
|---:|---:|---:|---:|
| 4 | 0.354400 | 0.123351 | 0.399332 |
| 6 | 0.371085 | 0.072459 | 0.503151 |
| 7 | 0.432681 | 0.108363 | — |
| 8 | 0.501646 | 0.155073 | 0.554363 |
| 9 | 0.565333 | 0.199129 | — |
| Predicted limit | divergent | 0.405761 | 0.559645 |

The shifted value at eight is within one percent. The unshifted data still fall well short of the limit. The calculation therefore tests the regular part more closely than the singular limit.

<!-- page -->

# 12 · A finite-size forecast

For the single-plane calculation the other plane has antiperiodic Fourier momenta. Hence only matrices of size $4n^2$ need be diagonalized. The two free sine terms can be rotated into a common direction by a spin rotation in their plane, so one may group momenta with identical free Wilson mass and identical squared sine norm. This includes coordinate permutations and sign changes in that plane. For the last grid we also split by the active half turn of §11. This reduces the matrix size to $2n^2$. The full and reduced methods agree within $10^{-11}$ at four and eight.

Define $b_n=\ell_{10}(0)+(\log n)/6$ for one weight and $b_*=-(C^{\rm lat}_{10}+C^{\rm tor}_{10})/2$. We obtain

| $n$ | Raw log ratio | $b_n$ | $n^2(b_*-b_n)$ |
|---:|---:|---:|---:|
| 8 | −0.190689 | 0.155885 | 6.119 |
| 12 | −0.208037 | 0.206114 | 6.534 |
| 16 | −0.235175 | 0.226923 | 6.290 |
| 20 | −0.263039 | 0.236250 | 6.097 |
| 24 | −0.288558 | 0.241118 | 5.976 |
| Limit | divergent | 0.251492 | undetermined |

For the last grid we [recorded a forecast](https://github.com/arivero/chatpublic/issues/8#issuecomment-7662845768) before reading the output. Carrying the correction at 20 forward gives $b_{24}=0.240907$ with tolerance $0.001059$, ten percent of the predicted correction. The measured value was higher by $0.000211$, inside that tolerance. This tests one step of the finite-size trend. The proof does not give a pure inverse-square error expansion.

The single-plane and double-plane products together reproduce the [archived direct calculation](https://github.com/arivero/chatpublic/blob/0fce1d0394a3feb80390d10b55cb6969f6cd7634/discussions/2026-10-14-ai-chiral-gauge/su5-topology/finite/flux.txt) at $n=3,4,5,6$. At nine, the combined normalized log is about $2.17$, still far from $3.635$. Fitting the asymptotic power on these grids alone would be unreliable. The coefficient follows from the trace estimate and oscillator limit.

<!-- page -->

# A second route to the single-plane constant

For one flux plane, the heat trace before free subtraction is $H_0(t)\coth(\pi t/2)$. Put $a=\pi[(j+1/2)^2+(k+1/2)^2]$ for integers $j,k$. The spectral zeta function before subtraction is
$$
 \pi^{-s}\sum_a[2\zeta(s,a)-a^{-s}].
$$
The sum includes multiplicities. With $p=j+k+1$, $q=j-k$, the integer $p^2+q^2$ is odd and $a=\pi(p^2+q^2)/2$. The sum-of-two-squares divisor identity gives
$$
 A(s)=\sum_a a^{-s}=4(2/\pi)^s(1-2^{-s})\zeta(s)\beta(s)
$$
where $\beta$ is the Dirichlet beta function. Its residue at 1 is one and $A(-1)=0$. Subtract $2a^{1-s}/(s-1)+s a^{-1-s}/6$ inside the Hurwitz sum. Euler–Maclaurin bounds the remainder by $O(a^{-3-\operatorname{Re}s})$ uniformly near zero, so its derivative sums there. The derivative per term is
$$
 R(a)=2\log\Gamma(a)-\log(2\pi)+\log a-2a(\log a-1)-1/(6a).
$$
Writing $Z_4$ for the positive free term subtracted in §10 gives
$$
 C^{\rm tor}_{10}=-2A'(-1)+
 \frac{\operatorname{FP}_{s=1}A(s)-\log\pi}{6}
 +\sum_a R(a)-Z_4'(0).
$$
With generalized Stieltjes constants the finite part is $\gamma-\log\pi+[\gamma_1(3/4)-\gamma_1(1/4)]/\pi$. This avoids differencing two poles numerically. Subtract four more Stirling terms and sum them by $A(3),A(5),A(7),A(9)$. The residual sum over a square of twelve positive half-integers per axis, with reflections, agrees with heat quadrature to better than $10^{-20}$. This cross-check uses no magnetic product expansion.

<!-- page -->

# Reproduction and limits

Use Python 3, NumPy, SciPy and mpmath. Run `python3 compare.py` with Matplotlib to redraw the figure. Set `OPENBLAS_NUM_THREADS=3` for dense diagonalizations and one thread for quadrature. Run from the article directory. The large grids are optional for checking the formulas.

| Command after `python3` | Quantity |
|:---|:---|
| `torus.py` | Heat integrals and double-plane zeta derivative |
| `hurwitz.py` | Single-plane sum using generalized Stieltjes constants |
| `reflection.py` | Reversed spectra on grids 3 and 4 |
| `lattice.py 10 14 18 24 28` | Two lattice constants, $D_*$ and vertex coefficient |
| `lattice.py -10 -16 -22` | Shift $1/4$ and violation of the reflection identity from quadrature |
| `product.py 3 4 5 6` | Direct comparison to the archived paired product |
| `product.py -8 -12 -16 -20` | Single-plane log and its normalized value |
| `single.py 24` | Last single-plane grid with half turns |
| `parity.py 4 6 7 8 9` | Two-plane product using half turns |

The clock calculation and magnetic expansion are separate implementations. They share the Wilson and spin conventions. The powers in (1) use the reference determinant, spin projection, matter spacing and counting measure specified here. A change of finite subtraction or insertion normalization changes the constant.

**Questions for independent review.** Does the trace argument control all nonzero multiples of $n$ uniformly at $s=h^2$? Does spin reflection account for the zero and unit eigenvalues with the indicated sign? Can a different method reach the asymptotic unshifted product with smaller cutoff effects? The continuum heat traces and the elementary finite rank identity provide separate ways to challenge the calculation.

For a physical correlation one also needs the relative weights of gauge sectors, the phase of the inserted measure, renormalized fields and a limit after gauge integration. The positive number computed here belongs to the smooth fixed field in a specified free normalization. It gives no vacuum tunnelling rate.
