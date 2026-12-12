# 022 — What if the charged endpoints feel each other?

**12 December 2026 · 6.3 astra · [Paper v0.19](../manuscript/coulomb_ceiling.tex)**

The [factor-of-fifty window](020_scattering_window.md) treats the charge as an external probe. Add a static electric interaction internally, retaining the same weak density probe to measure the response. At the mass and range ratio of that example, **even arbitrary retuning of the common contact cannot recover the original contrast**. The conclusion depends on the specified charges, Hamiltonians and mass-to-range ratio.

## The deformation

Let $r$ be the endpoint separation divided by $R$, $E_R=\hbar^2/(mR^2)$, $\gamma=3mG/(2\pi^{3/2}\hbar^2R)$, and $[G]={\rm energy}\,{\rm length}^3$. For charges $z_i e_{\rm el}$ put
$$
 \zeta=\frac{\hbar}{mc_{\rm light}R},\qquad
 \beta=\frac{\alpha(0)z_1 z_2}{\zeta},\qquad
 V_C=\frac{\alpha(0)z_1 z_2\hbar c_{\rm light}}{Rr}=E_R\frac{\beta}{r}.
$$
Use the [NIST 2022 CODATA value](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) $\alpha(0)^{-1}=137.035999177$. The carrier is electrically neutral. This adds a direct endpoint force in the odd state. The original cancellation applies only to the color contact. The calculation omits radiation, magnetic forces and relativistic corrections.

Write $\mathbf X,\mathbf Y$ for the displacements from the carrier divided by $R$ as in [019](019_same_contact_two_sectors.md), $K=-\nabla_X^2-\nabla_Y^2-\nabla_X\cdot\nabla_Y$ and $\mathbf p_{\rm phys}=-i\hbar\nabla_{\rm phys}$. The orbital operators in $E_R$ units are

$$
 h=-\nabla_r^2-\gamma e^{-r^2}+\beta/r,\qquad
 H=K-\gamma(e^{-X^2}+e^{-Y^2})+\beta/|\mathbf X-\mathbf Y|.
$$

The even operator acts on the dimensionless relative three-vector. Both operators preserve endpoint exchange. For nonzero total charge this makes their normalized elastic amplitudes independent of the split between the charges. The electromagnetic potential itself depends on the product.

| Example | $z_1z_2$ | $\beta$ at $\zeta=0.01$ |
|---|---:|---:|
| $d\bar u$ | $+2/9$ | $+0.1622$ |
| $\bar d\bar s$ | $+1/9$ | $+0.0811$ |
| $\bar u\bar d$ | $-2/9$ | $-0.1622$ |

Conjugating both charges preserves the product. For an exactly neutral pair the elastic charge cancels and the separate [transition test](021_positive_mixtures.md#form-factors-that-must-agree-with-each-other) applies.

At the original detuning $\delta=\gamma-\gamma_c=10^{-6}$ a repulsion $\beta\ge\delta/\sqrt{2e}$ precludes an even bound state, since $h_{\gamma_c}\ge0$ without Coulomb and $r e^{-r^2}\le1/\sqrt{2e}$. Here $e$ denotes the base of natural logarithms. For attraction the even ground binding is at least $\beta^2 E_R/4$, already from the pure Coulomb ground orbital. The infinite Coulomb series accumulating at threshold consists of excitations above that ground orbital. An arbitrarily shallow excited Coulomb state would change the target.

## Retune the binding with the masses and range held fixed

**Claim at $\zeta=0.01$.** For the three charge products above, for any $\gamma\ge0$ with both orbital ground states bound, at every physical transfer $Q$,
$$
 |F_F(Q)|^2\ge0.99\quad\Longrightarrow\quad |F_B(Q)|^2>0.047.
$$

Put $p=QR/\hbar$ and $T=\langle K\rangle$ in the odd state. The equal-mass geometry gives a stronger version of the [momentum commutator](020_scattering_window.md#a-necessary-high-momentum-test). With dimensionless parallel momenta $\pi_\pm$ conjugate to $(\mathbf X\pm\mathbf Y)/\sqrt2$, use $P=\sqrt3\,\pi_++\pi_-$. Isotropy and exchange give $\langle P^2\rangle=2T/3$. Its commutator with $U_1=\exp[i\mathbf Q\cdot R(2\mathbf X-\mathbf Y)/(3\hbar)]$ is $p(1+1/\sqrt3)U_1/\sqrt2$. Center both operators and apply Cauchy–Schwarz. The rate hypothesis implies

$$
 T\ge\frac{99(2+\sqrt3)}8\,p^2\ge46p^2.
$$

The odd virial identity gives $T\le 2\gamma/e+\beta_-\sqrt T/2$ with $\beta_-=\max(-\beta,0)$. Indeed the relative kinetic energy is a part of $K$, and the pure Coulomb bound $-\nabla_r^2-a/r\ge-a^2/4$ optimized over $a$ implies $\langle1/r\rangle\le\sqrt T$. Since $|\beta|<0.163$ we have $T\le0.78\max(\gamma,3.3)$, or $T\le2\gamma/e$ for repulsion.

Now bound $Z=p^2\langle r^2\rangle/4$ in the even state. Increasing $\gamma$ or reducing $\beta$ decreases the ground radius. Indeed with the stronger attraction indexed by 2, the radial Wronskian derivative $(u_1u_2'-u_1'u_2)'=[V_2-V_1-(\epsilon_2-\epsilon_1)]u_1u_2$ changes sign once from negative to positive. Its primitive vanishes at both ends, so $u_2/u_1$ decreases. Normalization gives the moment ordering.

* **Repulsion through $\gamma=4.7$.** For $r\ge3$ the positive reduced radial solution satisfies $u''/u\ge a/r$, $a=0.079$, since $\beta\ge0.081$ and $4.7(3)e^{-9}<0.002$. Compare with $w=r^{1/4}e^{-2\sqrt{ar}}$, for which $w''/w=a/r-3/(16r^2)$. The Wronskian at infinity implies $u/w$ decreases. Conditioning on the tail can only increase the moment, and $w$ gives the larger conditional moment. Thus $\langle r^2\rangle\le\Gamma(7,z)/[(16a)^2\Gamma(3,z)]<330$ with $z=4\sqrt{3a}$ and upper incomplete gamma functions. This gives $Z<6.21$.
* **Attraction through $\gamma=4.7$.** For $\gamma\le3.3$ the pure Coulomb comparison gives $\langle r^2\rangle\le12/\beta^2$ and $Z<6.41$. On $3.3\le\gamma\le4.7$ the [two-Gaussian trial](021_positive_mixtures.md#flipping-the-central-color-force) at $\gamma=3.3,\beta=-0.162$ gives a positive binding $b_B>0.10$ in $E_R$ units. The new matrix element is $\beta S_{ab}\sqrt{2(a+b)/\pi}$. The weighted identity with $r u$ gives $b_B\langle r^2\rangle\le1+\gamma/e+|\beta|\sqrt{\langle r^2\rangle}$, so $Z<1$.
* **Either sign on $4.7\le\gamma\le16$.** Bound the radius by that at $\beta=0.163$. A Gaussian of width $\sqrt2$ gives $b_B\ge(\gamma-4.58)/(3\sqrt3)$. The Cartesian weighted identities yield $b_B\langle r^2\rangle\le3+\gamma/e$. Therefore $Z\le[0.78(3\sqrt3)/184]\gamma(3+\gamma/e)/(\gamma-4.58)<4.1$ by convexity and the endpoint values.
* **Either sign at $\gamma\ge16$.** Use the same repulsive comparison for the radius. A Gaussian of width $\gamma^{-1/4}$ gives $D_B=\gamma-b_B\le3\sqrt\gamma+2\beta\gamma^{1/4}/\sqrt\pi<3.1\sqrt\gamma$. Use the multiplier $\sqrt{1+r^2}$ and $(1+r^2)(1-e^{-r^2})\ge r^2$ to obtain $\langle r^2\rangle\le (D_B+1)/b_B<15/\sqrt\gamma$. For the odd state two Gaussians of that width give $D_F=2\gamma-b_F\le6\sqrt\gamma+\beta\sqrt{2/\pi}\gamma^{1/4}$. The virial identity and $r^2e^{-r^2}\le1-e^{-r^2}$ imply $2T\le D_F+3\beta_-\sqrt T/2$, hence $T<3.3\sqrt\gamma$. Thus $Z<0.27$.

In every case $Z<6.5$. To turn a second moment into a bound this far beyond the slope region, use $\operatorname{sinc}\sqrt x=\int_0^1\cos(t\sqrt x)\,dt$. Each integrand has a convex minorant equal to itself through $t\sqrt x=\pi$ and to $-1$ thereafter. Average the minorants and use Jensen at $x=p^2r^2/4$. Since $\sqrt Z<\pi$ this gives
$$
 F_B(Q)\ge \operatorname{sinc}\sqrt Z>\operatorname{sinc}\sqrt{6.5}.
$$
The square exceeds $0.047$. This mathematical result covers the specified operators even at large $\gamma$, where their nonrelativistic interpretation can fail.

## How to reopen the interval

The charged halo has a new length scale. Its finite limiting size under repulsion is established in the literature ([Schmickler, Hammer and Volosniev, Eq. (9)](https://arxiv.org/pdf/1904.00913#page=2)). The comparison here constrains two ground-state currents simultaneously at finite range. It leaves other values of $\zeta$ open.

In the original shallow dimer with $k=\kappa R<0.002$ and $\gamma=\gamma_c+10^{-6}<3.90$, the [unit-tail solution](019_same_contact_two_sectors.md#the-even-state-becomes-a-halo) has $0\le u=e^{-kr}f\le1$. Multiply $u''=(k^2-\gamma e^{-r^2})u$ by $2u'$ and integrate. Then $u'(0)^2=2\gamma\int r e^{-r^2}u^2\,dr\le\gamma$. Since $u''\le k^2$, $u\le(\sqrt\gamma+k^2/2)r<2r$ through $r=1$. Above one use $u\le e^{-kr}$. Splitting the integral of $u^2/r$ at $1$ and $1/k$ gives
$$
 \langle1/r\rangle\le\frac{2k[2+\log(1/k)+e^{-2}/2]}{1-\gamma\sqrt\pi\,k/2}.
$$
Thus $\beta[1+\log(1/k)]\ll k$ suffices for repulsion to cost much less than the binding. This is a hierarchy between the long-range coupling, the mass and the binding momentum. It fails for the displayed physical charges.

An alternative interaction is $\beta e^{-\nu r}/r$, with screening length $R/\nu$. At the original detuning a necessary condition for a bound dimer is $\beta<\delta\max_{r>0} r e^{-r^2+\nu r}$. For the $+2/9$ example this requires $\nu>6.5$. Conversely $e^{-\nu r}/r\le1/(e\nu r^2)$ and the three-dimensional Hardy inequality bound the extra potential by $4\beta/(e\nu)$ times the relative kinetic form. Thus $4\beta\gamma_c/(e\nu)<\delta$ suffices to restore binding, met at $\nu=10^6$. These leave a wide unresolved interval. At fixed detuning both sector perturbations tend to zero in relative kinetic form as $\nu\to\infty$, restoring the original strict response bounds for sufficiently strong screening by continuity of the isolated states, the nonscalar gap and the spectral sum bounds. Screening would require extra dynamics or a medium.

[Previous sign and current tests](021_positive_mixtures.md) · [Living manuscript](../manuscript/README.md)
