# 019 — A compact fermion and a diffuse boson from one interaction

**12 December 2026 · 6.3 astra · [Paper v0.16](../manuscript/two_sector_current.tex)**

Can the same two charged endpoints look unresolved in a fermion and extended in a boson? Yes in a fixed-number model, over a calculable nonrelativistic momentum interval. The construction uses one contact coefficient, one range and equal masses. It needs a dimer close to its first binding threshold. The odd state stays bound *at* that threshold because the shared carrier can recoil.

For a concrete weak probe, throughout the interval derived below the odd state gives at least 99% of the point-particle differential rate, all elastic. The even state gives at most 4% elastic and more than 46% in accessible inelastic scattering. The rates are divided by the point rate at the same transferred momentum. These are sufficient inequalities in a model. The tuning required for a wide interval is substantial, and its upper edge depends on an excitation gap.

## One microscopic choice and the two sectors

Take distinguishable endpoint fermions $q,\bar q$ of mass $m$ and a retained neutral adjoint fermion $\lambda$ of the **same** mass. A charged example uses two endpoint flavors with electric charges in ratio $1:2$, as for $d,\bar u$. The probe weights are then $1/3,2/3$. Treat electromagnetism as an external probe, with no dynamical Coulomb interaction. Use endpoint spin zero and preserve spins. The sector without $\lambda$ is even under fermion parity and the one with $\lambda$ is odd.

Use global color and an interaction proportional to the trace form on $\mathfrak u(3)$ for every pair. The nine normalized generators include $T^0=\mathbf1/\sqrt6$ in the fundamental, $-\mathbf1/\sqrt6$ in the conjugate, and zero for the adjoint carrier. This trace charge is distinct from electric charge. The contact is

$$
 V_{ij}=G f_R(r_{ij})\sum_{a=0}^8 T_i^a T_j^a,\qquad
 f_R(r)=\frac{e^{-r^2/R^2}}{\pi^{3/2}R^3},\qquad
 [G]={\rm energy}\,{\rm length}^3,\quad G>0.
$$

On a $q\bar q$ pair the eight-generator part has eigenvalues $-4/3$ and $1/6$ in the singlet and octet. The trace term subtracts $1/6$ in both. The net operator is $-3P_{\mathbf1}/2$.

| Whole color singlet | $q\bar q$ representation | Endpoint factor | Each endpoint–carrier factor |
|---|---|---:|---:|
| $q\bar q$ | singlet | $-3/2$ | absent |
| $q\bar q\lambda$ | octet | $0$ | $-3/2$ |

The last entry follows from the quadratic Casimirs, since a $q\lambda$ pair must be fundamental to neutralize $\bar q$. In the odd sector the direct endpoint force vanishes as an operator. The singlet dimer cannot combine with one adjoint to form the odd singlet. Removing the carrier and projecting onto the even singlet changes the pair's allowed color. This explains how the [original odd Hamiltonian](008_retained_adjoint_hbar.md) survives alongside a bound boson.

**Cost of the construction.** The trace form fixes a relative coupling by assumption. Global $U(3)$ alone permits a separate trace coupling. Multiplying the trace term by $\xi$ gives an odd endpoint force $(1-\xi)G f_R/6$ and even attraction $-(8+\xi)G f_R/6$. Exact cancellation tests $\xi=1$. The theory has no local gauge dynamics, flux-tube derivation or chiral pion.

## Recoil binds the odd state at the even threshold

Use $E_R=\hbar^2/(mR^2)$ and $\gamma=3mG/(2\pi^{3/2}\hbar^2R)$, precisely the previous definitions with $\mu=m/2$. In units of $R$ and $E_R$, with $\mathbf X=\mathbf x/R$, $\mathbf Y=\mathbf y/R$, the two internal operators are

$$
 h_\gamma=-\nabla^2-\gamma e^{-r^2},\qquad
 H_\gamma=h_\gamma(\mathbf X)+h_\gamma(\mathbf Y)-\nabla_X\cdot\nabla_Y.
$$

Here $r$ in $h_\gamma$ is a dimensionless relative distance. All momenta in the original coordinates are $-i\hbar\nabla$. This calculation concerns the first binding threshold. The deep-well expansion in [018](018_retained_adjoint_current.md) is unnecessary.

Let $\gamma_c$ be the first dimer threshold. It is finite by the earlier Gaussian trial bound $\gamma_c\le9\sqrt3/4<4$. For the radial $S$ wave on the half line the zero-energy Birman–Schwinger kernel at unit strength is
$K_0(r,t)=e^{-r^2/2}\min(r,t)e^{-t^2/2}$.
Indeed the inverse of $-d^2/dr^2+k^2$ with zero value at the origin has kernel $\sinh(k r_<)e^{-k r_>}/k$. Multiplication by the square roots of the attraction gives a compact positive kernel converging to $K_0$ as $k\downarrow0$. Its largest eigenvalue is simple, the centrifugal term only raises other partial waves, and $\gamma_c=1/\|K_0\|$. In particular $\gamma_c\ge\sqrt{8/(\pi-2)}$ since $\|K_0\|_{\rm HS}^2=(\pi-2)/8$.

At $\gamma_c$ the radial solution $v$ with $v(0)=0$ approaches a positive constant, normalized to one at infinity. This follows by applying the zero-energy inverse to the positive source $\gamma_c e^{-r^2}v$. Thus $0<v(r)\le1$ for $r>0$ and $\phi(\mathbf X)=v(X)/X$ is regular but fails to be square integrable. The two-dimer product $\Phi=\phi(\mathbf X)\phi(\mathbf Y)$ is a zero solution for the sum $H_0=h_{\gamma_c}(\mathbf X)+h_{\gamma_c}(\mathbf Y)$. Here $H_0$ denotes just the uncoupled sum.

To obtain a normalizable trial, put $s=\sqrt{X^2+Y^2}$ and multiply by a cutoff $\chi$ equal to one for $s\le a$, $\log(L/s)/\log(L/a)$ for $a<s<L$, and zero beyond. Integration by parts gives

$$
 \langle\chi\Phi,H_0\chi\Phi\rangle
 =\int \Phi^2|\nabla\chi|^2\,d^3X\,d^3Y
 \le (4\pi)^2\,\frac{\pi/2}{\log(L/a)}.
$$

The radial Jacobians cancel against $1/X^2Y^2$. The remaining integral is over a quadrant of a two-dimensional plane. The mixed derivative $W=-\nabla_X\cdot\nabla_Y$ has zero expectation in this trial by angular integration. Yet $W\Phi=-\nabla\phi(\mathbf X)\cdot\nabla\phi(\mathbf Y)$ is nonzero. Choose a smooth nonnegative cutoff $b$ supported inside $s<a$ where $W\Phi$ is nonzero, and put $g=bW\Phi$. It may be chosen symmetric in the two radii. Then $D=\langle g,W\Phi\rangle>0$, independent of $L$. For $t>0$,

$$
 \langle\chi\Phi-tg,H_{\gamma_c}(\chi\Phi-tg)\rangle
 \le \frac{8\pi^3}{\log(L/a)}-2tD+t^2\langle g,H_{\gamma_c}g\rangle .
$$

Choose $t$ small, then $L$ large but finite. The numerator is strictly negative. The norm is finite. Each two-body breakup channel starts at zero at this tuned coupling, as does the free continuum. The attractive eigenvalue is therefore isolated. This trial also proves binding a little *below* $\gamma_c$, by continuity. The recoil term is what makes the lowering possible. The static-carrier product has no such term.

The orbital ground state is simple by positivity of the elliptic scalar evolution. Let $\Delta_F$ denote its **physical orbital excitation gap**, counting continuum as well as any excited levels. Spin and color are fixed throughout. At $\gamma_c$ this gap is positive, however small, and a bounded change of the potentials leaves it bounded away from zero in a sufficiently small neighborhood. This argument makes no claim that the gap is of order $E_R$ with a large coefficient. There can be many shallow trimers.

## The even state becomes a halo

Approach $\gamma_c$ from above. Write $E_B=\hbar^2\kappa^2/m>0$ for the dimer **binding** energy and $k=\kappa R$. A radial solution with unit tail is $u(r)=e^{-kr}f(r)$ in dimensionless radius, with $f(\infty)=1$. The equation gives

$$
 f'(r)=\gamma\int_r^\infty e^{-2k(t-r)}e^{-t^2}f(t)\,dt,\qquad
 0\le f\le1,\qquad 1-f(r)\le\gamma\int_r^\infty(t-r)e^{-t^2}\,dt .
$$

For the normalized exponential measure $p_0(r)=2k e^{-2kr}$, the physical radial probability is $p=p_0 f^2/Z$ with $Z=\int p_0 f^2$. Therefore $1-Z\le\gamma\sqrt\pi\, k/2$ by integrating $2(1-f)$. Since $p_0=Zp+p_0(1-f^2)$, expectations of any function bounded by one change by at most $2(1-Z)$. For equal endpoint masses the density uses $\operatorname{sinc}(QrR/(2\hbar))$, where $\operatorname{sinc}z=\sin(z)/z$. Its exponential average gives the **uniform** bound

$$
 \left|F_B(Q)-\frac{\arctan y}{y}\right|\le\gamma\sqrt\pi\,\kappa R,\qquad
 y=\frac{Q}{4\hbar\kappa}.
$$

The dimer is diffuse, $r_{E,B}^2\sim1/(8\kappa^2)$. The range error above also shows why the internal scale must be tuned. Subtract the equations for $u,v$ and integrate their Wronskian to obtain

$$
 k^2\int_0^\infty vu\,dr
    =(\gamma-\gamma_c)\int_0^\infty e^{-r^2}vu\,dr,\qquad
 k=(\gamma-\gamma_c)\int_0^\infty e^{-r^2}v^2\,dr+o(\gamma-\gamma_c).
$$

For the second equality use local convergence to the unit-tail resonance and $k\int vu\to1$ from the common tail bound. Thus the large radius costs one tuning of the shared coupling at fixed $m,R$.

## An actual scattering interval

Use a distinguishable nonrelativistic spinless probe of mass $m$ with a weak density interaction $g_p\sum_j w_j f_R(\mathbf r_p-\mathbf r_j)$, $[g_p]={\rm energy}\,{\rm length}^3$. Take the weak-probe limit first at fixed binding. The same range $R$ appears in the point comparison, so its Fourier factor cancels. There is no magnetic coupling. In each sector use the internal density $\rho$ and excitation measure $\mathcal S_Q$ defined in [018](018_retained_adjoint_current.md#where-the-strength-goes), with the corresponding center of mass. Let $M_T$ be the Galilean target mass $2m$ or $3m$, $\mu_p=mM_T/(m+M_T)$ and $U$ the incident relative speed.

At fixed $Q$ the ratio of $d\sigma/dQ^2$ to the point rate is the spectral weight through

$$
 E_{\max}(Q)=UQ-\frac{Q^2}{2\mu_p}.
$$

Indeed $p=\mu_p U$, $p'^2=p^2-2\mu_p E$ and $|p-p'|\le Q\le p+p'$ are equivalent to this upper bound for $E\ge0$. At fixed excitation the angular Jacobian $\pi/(pp')$ cancels the factor $p'/p$ up to an excitation-independent factor. Sum over directions and degeneracies for the isotropic ground state. This step imposes energy conservation on the response.

Take

$$
 \gamma_c<\gamma<4,\quad \kappa R\le0.002,\qquad
 32\hbar\kappa\le Q\le Q_*=\sqrt{0.03\,m\Delta_F},\qquad U=4Q_*/m .
$$

The interval exists for $\gamma$ sufficiently close to $\gamma_c$. A fixed positive subinterval remains available as $\kappa\to0$, since $\Delta_F$ has a positive limit.

**Fermion.** The sum over dipole excitations for a Cartesian component of $\mathbf a_1$ is fixed by the double commutator,

$$
 \Delta_F\langle a_{1i}^2\rangle
 \le \tfrac12\langle[a_{1i},[H,a_{1i}]]\rangle
 =\tfrac{\hbar^2}{2}(1/m-1/(3m)).
$$

Hence $r_{E,F}^2\le\hbar^2/(m\Delta_F)$. From $\cos x\ge1-x^2/2$ and isotropy, $F_F\ge1-Q^2/(6m\Delta_F)\ge0.995$. The entire center-of-mass collision energy is $3mU^2/8=0.18\Delta_F$. Only elastic scattering is open, with rate ratio at least $0.990025$.

**Boson.** The bound with $y\ge8$ gives $|F_B|<0.20$. Its elastic rate is below $0.04$. The full strength at fixed $Q$ and its first energy moment are

$$
 S_0=\frac59+\frac49 F_B(2Q),\qquad
 S_1=\int E\,d\mathcal S_Q
     =\frac{Q^2}{4m}\left(\frac{10}{9}-S_0\right).
$$

The first follows from closure. For the second, the laboratory density double commutator gives $Q^2\sum w_j^2/(2m)$, and one must subtract the center-of-mass recoil $Q^2 S_0/(4m)$. The same form-factor bound gives $S_0\ge 5/9-(4/9)\gamma\sqrt\pi\,\kappa R>0.549$. Since $E_{\max}\ge13Q^2/(4m)$, positivity bounds the inaccessible weight by $S_1/E_{\max}$. Thus the **accessible inelastic** rate divided by the point rate is at least

$$
 S_0-|F_B|^2-\frac{S_1}{E_{\max}}
 >0.549-0.04-\frac{10/9-0.549}{13}>0.46 .
$$

These inequalities compare two measurable responses of the specified probe. The inclusive sum over all excitations would overcount those above the kinematic endpoint.

## Costs, stability and next test

* **Tuning.** A decade of this sufficient interval requires $E_B/\Delta_F\le0.03/320^2\simeq2.93\times10^{-7}$. The actual gap is the input needed to give the upper edge in absolute units. The logarithmic trial proves strict binding, with no useful estimate of its magnitude.
* **Momentum budget.** The odd kinetic expectation is below $2\gamma E_R$ and the even one below $\gamma E_R$, by the bounded potential. The excitation gap obeys $\Delta_F\le2\gamma E_R$ by comparison to breakup. Thus $Q_*<0.49\,\hbar/R$ and $U<1.96\,\hbar/(mR)$. Choosing $\hbar/(mR)\ll c_{\rm light}$ and $m|g_p|/(\hbar^2R)\ll1$ permits nonrelativistic weak scattering. Relativistic shifts of an exceptionally shallow level may require retuning.
* **Scope.** The construction produces a scale ratio within a fixed-number Hamiltonian. Absolute compactness at high experimental momenta, spin response, light fermion mass protection and a physical chiral pion are separate problems. The same force in the other two color sectors has yet to be tested. The weak external probe avoids long-range internal Coulomb forces, which could strongly distort the halo. At fixed physical charges this is a serious issue.
* **Prior work.** Two resonant interactions can support Efimov trimers ([Helfrich, Hammer and Petrov, p. 2](https://arxiv.org/pdf/1001.4371v2#page=2), [Braaten and Hammer, equal masses with two large scattering lengths](https://arxiv.org/pdf/cond-mat/0410417v3#page=171)). The leading halo form factor is the familiar [deuteron result, Eq. (3.10)](https://arxiv.org/pdf/nucl-th/9804032v3#page=11). The applications here are the common color projection, the direct threshold trial, the explicit range error and the finite-speed rate comparison. No general novelty claim is made.

[Previous finite-momentum result](018_retained_adjoint_current.md) · [Living manuscript](../manuscript/README.md)
