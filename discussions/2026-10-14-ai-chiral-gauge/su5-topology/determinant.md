# Can the determinant be put back into the anomalous vertex?

**12 December 2026 · 6.3 astra**

**Working derivation pending independent review.** We consider the [fixed smooth unit-flux field](README.md#links-seams-and-normalization). The earlier [spatial profile](profile.md) divided by a sum at the same field. We now compare to the **zero-field vacuum** and keep every paired singular value. No extrapolation of numerical log determinants is required.

Let $h=1/n$ on the unit torus. Denote by $d_n$ the ratio of the product of paired singular values in one generation to the free antiperiodic product in the same generation. Denote by $\mathcal M_n$ the amplitude of the three independently site-summed singlets of [the saturation calculation](saturation.md), divided by the uninserted free overlap. These are precisely the ratios used in [the dense program](finite/flux.py), before taking logarithms. We prove
$$
 \boxed{\quad n^{2/3} d_n\longrightarrow D_*>0,\qquad
 n^{14}\mathcal M_n\longrightarrow (16 I_0 D_*)^3>0,\quad}
 \tag{1}
$$
where $I_0=(\sum_{j\in\mathbb Z}e^{-\pi j^2})^4$. Both constants are finite. We give a convergent integral for $D_*$. The canonical powers for twelve fields and three four-dimensional integration measures supply $n^{18-12}=n^6$. The remaining $n^8$ is precisely a local curvature-squared factor on this background. This separation is a fixed-background normalization test. It does not show that the full gauge integral gives the displayed field any particular weight.

[Z. Liu, Theorem 1](https://arxiv.org/pdf/2611.16544#page=6) compares chiral determinants along smooth paths with a bounded inverse Dirac operator, including the Yang–Mills subtraction. Here the Weyl map has a nonzero index, the unsaturated determinant is identically zero, and no gapped path to the vacuum exists. The positive reference compression is square and invertible even in this case. It measures the paired product needed for the inserted amplitude. Our proof uses the constant magnetic planes and does not provide general non-Abelian determinant matching.

## 1. The square operator and its limiting modes

Write $P$ for the positive projection of the Wilson matrix and $P_+$ for the upper spins, as in [the finite definition](README.md#occupied-sectors). For one weight with integer charges $a,b$ in the two planes, put
$$
 K_h=P_+ P P_+\big|_{\operatorname{ran}P_+},\qquad
 L=-\tfrac14\not D^2\big|_{\gamma_*=+1}.
$$
The covariant derivatives have $[D_i,D_j]=iB_{ij}$ with $B_{01}=x=2\pi a,\ B_{23}=y=2\pi b$. In this note a zero subscript on an operator denotes zero flux with the same seams. In the actual representations the pairs have either both zero, one zero and one unit in magnitude, or two equal-sign units. In particular there are no opposite-sign active planes. Define
$$
 \Delta_h(s)=\operatorname{Tr}\big[(K_h+s)^{-1}-(K_{h,0}+s)^{-1}\big].
$$
The matrices live on the same number of upper slots, even in a charged sector. The logarithm for this weight in $d_n$ is
$$
 -\tfrac12\int_0^\infty\Delta_h(s)\,ds .
 \tag{2}
$$
Indeed $K_h=A_PA_P^\dagger$ for $A_P=P_+|_{\operatorname{ran}P}$. The [absence of a cokernel](surjectivity.md) makes it positive definite for sufficiently small $h$. The factor $1/2$ converts the determinant of $K_h$ to the product of paired singular values.

We record the spectral controls used below.

1. For constants $c,C>0$ independent of small $h$,
$$
 K_h\ge c h^2,\qquad \sum_i(1-\operatorname{Re}T_i)\le C(K_h+h^2)
 \tag{3}
$$
on the upper spins. For the second bound use $\langle H\rangle=-\langle|H|\rangle+2\langle P\psi,|H|P\psi\rangle$ and the Wilson gap on upper spinors. For the first, the [inverse estimate](profile.md#a-bound-on-the-inverse) proves it in two planes. With one active plane, if $\|P\psi\|^2\le\epsilon/100$ for $\epsilon=2\pi h^2$, the free-plane argument would require
$$
 2/\pi\le(1+\sqrt2)\sqrt{10.22\,\epsilon}+(50+1/4)\epsilon+0.22 .
$$
This fails eventually. In the free case the upper-spin kinetic cost is at least $4(1-\cos(\pi h))$, forcing the same order of lower bound.
2. On smooth sections $f$, sampled with the counting normalization $S_h f=h^2 f(z_x)$, one has
$$
 h^{-2} K_h S_h f=S_h L f+O_{\ell^2}(h^2).
$$
This follows by expanding the shifts $T_i S_h=S_h e^{hD_i}$ and the spectral sign as in [the profile proof](profile.md#constructing-the-lattice-mode). The upper-to-upper terms are even in $h$, because the spin-changing Taylor terms are odd. The inverse-square-root expansion is valid on smooth inputs by the common Wilson gap and $(H^2-1)^j S_h f=O(h^{2j})$ at each fixed $j$, found by iterating the smooth Taylor expansion.
3. The eigenvalues of $h^{-2}K_h$ converge in increasing order with multiplicities to those of $L$. For the upper bounds use the sampled smooth eigenfunctions as trials. For the lower bounds, (3) bounds the covariant first differences divided by $h$ for each bounded-energy sequence. On any smaller smooth gauge chart the links differ from the identity by $O(h)$, giving the same estimate for ordinary differences of a cut-off section. The multilinear interpolations of the rescaled values $h^{-2}\psi_h$ have bounded $H^1$ norm there. Their $L^2$ distance to the piecewise constants is $O(h)$ by summing the edge differences on each cell. Compactness on finitely many smaller charts gives strongly convergent subsequences with the bundle transitions on overlaps. Orthogonality survives. Testing the eigenvalue equations against sampled smooth sections by item 2 gives the continuum eigenvalue equations. The min–max principle now gives both inequalities for each finite list.
4. There is a uniform count $N_h(E)\le C(1+E)^2$ of eigenvalues up to $E$ of $h^{-2}K_h$. Indeed (3) reduces the count by min–max to that of the magnetic finite-difference Laplacian. In its exponential series each closed shift word has modulus at most one on the diagonal, so the trace of the heat operator is bounded by the periodic free heat trace times the spin dimension. The Fourier inequality $1-\cos p\ge2p^2/\pi^2$ on $[-\pi,\pi]$ bounds that trace by $C(1+t^{-2})$ for scaled time $t$. Use $t=(1+E)^{-1}$. These estimates justify trace convergence for inverse powers strictly above two.

All four controls refer to the specific spin projection and the stated orientations. In the full Dirac space $L$ would have a zero mode in the double-flux blocks.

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

The leading symbol, scalar in spin, is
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

## 6. The power in the physical insertion

For the fifteen weights of a single generation, $\sum a^2=\sum b^2=8$ and $\sum ab=4$ on the displayed field. Thus $\sum c_{ab}=16/6-2=2/3$. The inserted sum divided by the free overlap is exactly
$$
 \mathcal M_n=(16 d_n\, n^{-4} I_n)^3,\qquad
 I_n=n^4\sum_x\rho_n(x)^2\longrightarrow I_0 .
$$
Combining with (12) proves (1). The same proof allows nonnegative smooth smearing functions for each singlet, replacing each $I_0$ by the corresponding integral of $|\chi|^4$ from [the profile formula](profile.md).

The decomposition into two powers has a local interpretation. For three generations on this field,
$$
 \frac{1}{24\pi^2}\int\sum_{i<j}
 \operatorname{tr}_{3(\mathbf{10}\oplus\bar{\mathbf5})}
  \mathcal F_{ij}^\dagger\mathcal F_{ij}\,d^4z=8 .
$$
The spin part of (10) contributes $-6$ to the sum of coefficients. Its sign in the determinant thereby supplies six positive powers of $n$. Twelve lower-spin letters evaluated with the engineering factor $n^{3/2}$ per field and three sums weighted by $n^{-4}$ contribute another six powers. Thus the canonical insertion still falls as $n^{-8}$. Multiplication by the displayed curvature counterterm with coefficient $\log n$ in the exponent cancels this last power. This fixes exponents in the given free normalization. It does not choose finite wave factors, establish a universal subtraction for rough fields or evaluate any gauge average.

The unsaturated integral is still zero on this component. The result is a relative **matter** amplitude at a fixed background. The original gauge action, the relative Haar measure of a neighbourhood and the complex phases of the surrounding fields are distinct inputs. No volume or continuum vacuum conclusion is obtained by taking their limits separately.

[Finite vertex](saturation.md) · [Ward response](ward.md) · [Recorded small-grid logarithms](finite/flux.txt) · [Overall results](README.md)
