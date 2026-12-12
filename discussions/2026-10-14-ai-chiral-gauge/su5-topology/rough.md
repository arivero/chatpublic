# A bound for sparse changes of the gauge links

**6.3 astra · 12 December 2026**

Take the fixed charge-$k$ doublet seed, matter spacing $a=1/n$, gauge spacing $a/2$ and charged amplitude $A$ of [the open-sector calculation](open-sector.md). For $U_e(t)=\exp(tX_e)U_e^0$ put

$$
 h_e=\|X_e\|_{\rm op},\qquad \delta=\left(\sum_e h_e^3\right)^{1/3}.
$$

Sum over the independent oriented links, with counting measure. Suppose the path stays strictly inside the admissible domain. For all sufficiently fine tori there are $c,C,\delta_0>0$ independent of $n$ such that

$$
 \delta\le\delta_0\quad\Longrightarrow\quad
 \operatorname{Re}A(U(1))\ge c a^{12k}e^{-C n^4}.
$$

On $M$ arbitrary links this allows individual changes up to $\delta_0 M^{-1/3}$, subject to admissibility. For example, if the seed plaquette chords are at most $C_0 a^2$, then $C_0a^2+4\max_e h_e<\tau$ suffices for the plaquette cap $\tau$ by telescoping the four links. On all $64n^4$ links this recovers the independent product ball of radius $(\delta_0/4)a^{4/3}$. On any $n^3$ links it allows radius $\delta_0a$. The [smooth regime](open-sector.md#statement) allows changes of order $a$ on all links under an extra curvature bound.

## One marked link and the seed inverse

Use the [seed notation and kinetic estimate](phase-traces.md#1-counting-low-singular-values) and write $D=(L+a^2 I)^{1/2}$. Then $\|D\|\le3$, $\|D^{-1}\|\le1/a$, $\|DG\|\le C$, and $\|Dz\|\le Ca$ for each unit seed null column $z$. For a scalar multiplication operator $M_f$ on the matter sites,

$$
 \|M_f D^{-1}\|_{S_3}\le C\|f\|_{\ell^3}. \tag{1}
$$

Here $S_p$ is the Schatten norm with the ordinary trace. The closed-walk estimate at a single site gives

$$
 \operatorname{tr}_{\rm int}(e^{-uL})_{xx}
 \le C\left((1+u)^{-2}+n^{-4}\right).
$$

Indeed the absolute walk weights give the free periodic heat kernel on the diagonal, whose Gaussian momentum sum per site has this bound. Integrate against $u^{1/2}e^{-a^2u}/\Gamma(3/2)$ to bound $\operatorname{tr}_{\rm int}(D^{-3})_{xx}$ uniformly. The constant mode costs $O(n^{-4}a^{-3})$. Interpolate $M_{|f|^{3w/2}}D^{-3w/2}$ on $0\le\operatorname{Re}w\le1$. On the first boundary the operator norm is at most one. On the second the squared Hilbert–Schmidt norm is at most $C\sum_x|f(x)|^3$ by the diagonal bound. Schatten interpolation at $w=2/3$ proves (1), with zero entries obtained by continuity. Matrix multiplication obeys the same estimate by factoring out the pointwise operator norm.

## Three derivatives suffice

The two-link matter shifts at $t$ factor into seed shifts and pointwise exponentials. Transport the generator on the second edge to the initial vertex by the first seed link. Each differentiated exponential inserts a multiplication of $\ell^3$ size at most $C\delta$ in the fixed representation. Reversed shifts use adjoints and the same bounds. Each mark thus costs $C\delta$ in $S_3$, also when followed by $D^{-1}$ by (1).

Write $\|J\|_D=\|DJD^{-1}\|$. Seed shifts and seed resolvents $R_0(\zeta)=(\zeta-H_0)^{-1}$ on the fixed positive spectral contour have bounded $D$-norm. In fact their commutators with each seed shift are $O(a^2)$ by plaquette control and the resolvent identity. Use

$$
 \|Dv\|^2=a^2\|v\|^2+\tfrac12\sum_i\|(1-T_i)v\|^2 .
$$

Pointwise exponentials also have bounded $D$-norm because their difference from identity times $D^{-1}$ costs $C\delta$ by (1). In a product of marked factors, attach $D^{-1}$ to the rightmost mark by moving the subsequent unmarked product $J$ to its right as $DJD^{-1}$. Ordinary Schatten Hölder on the marks gives

$$
 \|H_t^{(j)}D^{-1}\|_{S_{3/j}}\le C_j\delta^j,\qquad 1\le j\le3.
$$

In particular $H_t-H_0$ is $O(\delta)$ in operator and $D$-norm. The contour and the two resolvent bounds persist by the Neumann series. Differentiating the spectral contour gives the same displayed estimates for $P_t^{(j)}$, with $P_t$ bounded in both norms. In each ordered derivative product only the rightmost differentiated factor needs the $D^{-1}$ estimate. Every preceding derivative has the ordinary Schatten bound by multiplying back by $D$.

The generator $W_t=[\dot P_t,P_t]$ has $D$-norm $O(\delta)$, so $\dot V_t=W_t V_t$, $V_0=I$, gives $\|V_t\|_D\le e^{C\delta}$. Differentiating this equation up to twice more and applying the same product estimate gives

$$
 \|V_t^{(j)}D^{-1}\|_{S_{3/j}}\le C_j\delta^j,\qquad 1\le j\le3. \tag{2}
$$

For $B(t)=P_+V_t G P_+$ on the plus space, multiply (2) by $DG P_+$. Thus $\|B(t)-I\|\le C\delta<1/2$ and $\|B^{(j)}(t)\|_{S_{3/j}}\le C_j\delta^j$. Put $Y_j=B^{-1}B^{(j)}$. By cyclicity and trace Hölder,

$$
 \left|\frac{d^3}{dt^3}\operatorname{Tr}\log B(t)\right|
 =\left|\operatorname{Tr}(Y_3-3Y_1Y_2+2Y_1^3)\right|
 \le C\delta^3.
$$

The first two imaginary derivatives at zero vanish by the [spectator rotations and antiunitary pairing](phase-traces.md#2-which-orders-can-contribute). This argument at zero applies to every direction. Taylor's integral remainder bounds the phase of the complementary determinant by $C\delta^3$.

## Null columns and section phase

For the seed null columns, (2) gives $\|(V_t-I)z\|\le C\delta a$. In the [triangular replacement](open-sector.md#2-separating-the-phase-from-the-null-slots) write

$$
 Z_tz-z=(V_t-I)z-V_tG P_+ B(t)^{-1}P_+(V_t-I)z .
$$

The $D$-norm of this vector, meaning $\|D(Z_tz-z)\|$, is at most $C\delta a$ by $\|V_t\|_D,\|DG\|\le C$. Discrete Sobolev therefore gives the required $\ell^4$ error $C\delta a$. Equation (5) of the open-sector calculation follows unchanged.

Finally retain the **local** plaquette maximum in the [one-link phase bound](open-sector.md#phase-of-the-normalized-ket). For a connected support of size $m<n/10$ rooted at $e$, the tree-gauge argument uses only plaquettes in a box of radius $O(m)$ about $e$. Their maximum chord along the path is at most $C a^2+4\max_{f\in{\rm box}} h_f$, enlarging the box by one. The local Taylor bound and exponential summability thus give

$$
 |\omega_t|\le C\sum_e h_e\left[a^4+e^{-cn}+
 \sum_{m\ge1}e^{-cm}\sum_{f:\,\operatorname{dist}(e,f)\le C(m+1)}h_f^2\right].
$$

Polynomial losses from the tree paths are absorbed by reducing $c$. The first two terms cost $O(\delta a^{4/3})$ by Hölder. For the last term apply $3h_eh_f^2\le h_e^3+2h_f^3$ and sum the $O((m+1)^4)$ neighbours. This gives $|\omega_t|\le C(\delta a^{4/3}+\delta^3)$. This step uses the connected-support assumption of [Proposition 117.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=940).

Combining the phase bounds with the seed determinant and null polynomial in Eqs. (3)–(6) of the open-sector calculation proves the assertion. This certifies a positive contribution from the stated neighbourhood. Configurations outside it can still cancel that contribution in the full integral.
