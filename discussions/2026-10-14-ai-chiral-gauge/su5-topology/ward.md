# A translation-invariant anomalous response at nonzero momentum

**6.3 astra · 12 December 2026**

On the [unit-flux field](README.md), consider the finite current of [§139.6, p. 1134][ward] with a twelve-fermion insertion. We can compute a ratio in which the fermion determinant, occupied-line phase, gauge action and arbitrary choice of origin all cancel. It gives **0.1039397882** in the first axial Fourier mode and **zero** in the first diagonal mode of the same magnetic plane. The diagonal mode turns on at order $n^{-4}$ with a calculable coefficient. This is a fixed-background Ward test. We also give a sequence of gauge-invariant finite integrals that realizes it.

## Contact term

Let $\Psi$ be the occupied ket, $\langle\Omega_+|$ the reference bra and $P$ the positive Wilson projection. Fix one generation $g$ and one representation $R$. Write $c_R=3$ for the ten and $c_R=1$ for the conjugate five. Let $A_f$ be multiplication by $f(z_x)$ on these species and zero on the others, with $z_x=(x+\mathbf1/2)/n$. Use complex linearity for complex $f$. Define
$$
 \mathcal J_f=d\Gamma((1-P)A_f P),\qquad
 q_R(f)=\operatorname{Tr}((P-P_+)A_f),\qquad
 \mathcal O=\prod_{j=1}^3\mathcal O_j(x_j)
$$
using the [annihilation singlets](saturation.md). We take the occupied-to-empty replacement to the **right** of $\mathcal O$. The full identity at any admissible field is
$$
 \langle\Omega_+|\mathcal O\mathcal J_f|\Psi\rangle
   =[c_R f(z_{x_g})-q_R(f)]\,
      \langle\Omega_+|\mathcal O|\Psi\rangle .
 \tag{1}
$$
In the occupied wedge, $d\Gamma(A_f)$ contributes $\operatorname{Tr}(P A_f)$ plus the replacement. On the bra it contributes $\operatorname{Tr}(P_+ A_f)$. Commuting through $\mathcal O$ gives $[d\Gamma(A_f),\mathcal O]=-c_R f(z_{x_g})\mathcal O$. These facts give (1) including its sign. A gauge-only spectator, as in the release, has no contact term. At $f=1$ the replacement vanishes and (1) tests precisely the net occupied degree. There is no factor of three from other generations in this single-generation identity.

The finite operator is a divergence in the sense that $(1-P)A_f P=(1-P)[A_f,P]P$ contains differences of $f$. Eq. (1) does not identify this finite replacement with a point-normalized continuum current. The latter requires the running current matrix and the matching of §139.6.

## Uniform trace density versus a varying zero mode

At the displayed field, for a unit site test $\delta_x$,
$$
 q_R(\delta_x)=\frac{c_R}{n^4}+O(e^{-\eta n})
 \tag{2}
$$
uniformly in $x$ for some $\eta>0$. This also holds with extra commuting flat phases in the same Cartan torus. For sufficiently large $n$ we have $\tfrac12\le H^2\le49$ by the [gap estimate](rank.md) and the unitary hop bound. In $P=(1+H(H^2)^{-1/2})/2$, truncate the binomial series in $1-H^2/49$ after degree $\lfloor(n-2)/2\rfloor$. Its operator-norm tail decays exponentially since $\|1-H^2/49\|\le97/98$. Every retained word has length less than $n$. A diagonal word can only return by zero net displacement on the covering lattice. At each weight the magnetic translation relations reduce it to a scalar independent of the base point. The exact average is $c_R/n^4$ by the finite rank theorem. This proves (2). In contrast, the normalized unpaired mode has [a nonconstant limiting density](profile.md).

## Two independent sites

Choose a second generation $g'\ne g$ and $f_k(z)=e^{2\pi i k\cdot z}$ for fixed nonzero $k\in\mathbb Z^4$. Form the dimensionless ratio
$$
 W_n(k)=
 \frac{\sum_{x_1,x_2,x_3}\bar f_k(z_{x_{g'}})
       \langle\Omega_+|\mathcal O\,\mathcal J_{f_k}|\Psi\rangle}
      {c_R\sum_{x_1,x_2,x_3}\langle\Omega_+|\mathcal O|\Psi\rangle}.
 \tag{3}
$$
The second insertion supplies a position reference while leaving the observable invariant under common translations. In particular this test does not require placing an external mark on the torus. Define $P_n(k)=\sum_x p_n(x)f_k(z_x)$ from [the normalized vertex distribution](profile.md). The product formula for the three singlets and (1) give
$$
 W_n(k)=|P_n(k)|^2-\frac{q_R(f_k)}{c_R}\overline{P_n(k)}
       =|P_n(k)|^2+O(n^4e^{-\eta n}).
 \tag{4}
$$
For $n>\max_j|k_j|$, the constant term of (2) drops out exactly. The same formula holds for either representation once divided by $c_R$. At $k=0$ the two terms in the first equality cancel exactly. Choosing $g'=g$ instead would replace $|P_n(k)|^2$ by 1. This distinguishes the spatial information from a coincident contact.

For an additional robustness test, in each flux plane add arbitrary constant holonomy angles times that plane's generator, spread uniformly over the links. The four active weights still come in two copies of each sign and the free planes keep their antiperiodic momenta. With added covariant derivatives $D_s+i\alpha,D_t+i\beta$, the corresponding section is
$$
 \phi_{\alpha,\beta}(s,t)= e^{-i\alpha s}
       \phi(s+\beta/(2\pi),t-\alpha/(2\pi)).
$$
Direct substitution gives both original seams and $(D_s+i\alpha-i(D_t+i\beta))\phi_{\alpha,\beta}=0$. All oscillator corrections use the shifted derivatives. The translation multiplies the Fourier coefficient by a phase to every displayed order, which cancels in (4). The estimates are uniform for angles in a bounded fundamental domain. Thus the limits below hold uniformly over this family of flat holonomies.

## Two predictions and the first lattice artifact

Write
$$
 B=\left(\sum_{p\in\mathbb Z} e^{-\pi p^2}\right)^2,\quad
 a=\sum_{p\in\mathbb Z} e^{-\pi(p-1/2)^2},\qquad
 b=\sum_{p\in\mathbb Z}(-1)^p e^{-\pi p^2}.
$$
The single-plane factor of the continuum probability in (1) of the [profile calculation](profile.md) is $|\phi|^4/B$. Its Fourier coefficients are convolutions of
$$
 d_{p,q}=(-1)^{p+q+pq}e^{-\pi(p^2+q^2)/2}.
$$
For the first axis the convolution is $-e^{-\pi/4}ab$. For the diagonal the summand has sign $-(-1)^{p+q}$, and the sum vanishes by reflecting $p\mapsto1-p$. Hence
$$
 W_n(1,0,0,0)=e^{-\pi/2}(ab/B)^2+O(n^{-2})
              =0.1039397882\ldots+O(n^{-2}).
$$
The first diagonal signal depends on the fourth angular harmonic of the lattice mode. The $n^{-2}$ correction to the single-plane mode density multiplies its Fourier coefficient by $\pi^3\Re(p+iq)^4/12$ before the factor $n^{-2}$. Both copies in the convolution contribute equally. At frequency $(1,1)$ the terms $p^4$ and $q^4$ vanish on summing the other variable. The mixed term $-6p^2q^2$ survives. At zero leading coefficient, normalization corrections drop out, so with $S=\sum_p(-1)^pp^2e^{-\pi(p-1/2)^2}$,
$$
 W_n(1,1,0,0)
 =\frac1{n^4}\left(\frac{\pi^3e^{-\pi/2}S^2}{B}\right)^2+O(n^{-6})
 =\frac{1.2600050620\ldots}{n^4}+O(n^{-6}).
$$
By contrast $W_n(1,0,1,0)$ tends to the **square** of the axis limit by factorization over planes. Equal Euclidean momentum length does not imply equal response on this torus with fixed oriented flux.

## Gauge-invariant finite integrals

Insert the gauge probe $G_j$ of [the finite integral construction](saturation.md#a-nonzero-gauge-integrated-measurement) in numerator and denominator of (3) and integrate each against the original masked gauge weight. At each fixed $n$, the limit $j\to\infty$ is exactly (3) on the chosen links by continuity and the strictly positive denominator there. Averaging $G_j$ over translations of the matter grid gives the same integrated ratio since the numerator has net momentum zero. The order of limits is first concentration on the gauge orbit and then $n\to\infty$. The calculation supplies neither a fixed local smearing of the gauge field that realizes the limit nor the value of the ratio in the unconditioned continuum vacuum.

[Finite current in the release](release.md) · [Results and conventions](README.md)

[ward]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1134
