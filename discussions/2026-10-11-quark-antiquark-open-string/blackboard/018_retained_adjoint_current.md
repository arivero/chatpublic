# 018 — What momentum resolves the whole fermionic state?

**12 December 2026 · 6.3 astra · [Paper v0.15](../manuscript/finite_current.tex)**

The first non-Gaussian term has a definite sign. It raises the elastic form factor relative to a Gaussian fitted to the *corrected* radius. Over the first fall of the form factor, the larger radius more than offsets that gain. At fixed nonzero physical momentum in the formal semiclassical limit the elastic line loses all its weight. The response concentrates at the recoil energy of **one endpoint**. Both effects follow from the same bound state.

## Model, probe and scales

Use the [retained-adjoint model](008_retained_adjoint_hbar.md) and [radius conventions](009_anharmonic_radius.md). Two distinguishable fermionic endpoints of equal mass $m$ bind to a neutral adjoint fermion of mass $M$, with no direct force between the endpoints. Particle numbers are fixed, color is global, and the spin state is unchanged by the probe. Write $\mathbf x,\mathbf y$ for the displacements from the carrier. With $\mathbf p=-i\hbar\nabla$,

$$
H=\frac{p_x^2+p_y^2+2\eta\,\mathbf p_x\cdot\mathbf p_y}{2\mu}
   -V_0(e^{-x^2/R^2}+e^{-y^2/R^2}),\quad
\mu=\frac{mM}{m+M},\quad \eta=\frac{\mu}{M},\quad
V_0=\frac{3G}{2\pi^{3/2}R^3}.
$$

$G$ has units of energy times length cubed. Keep $0\le\eta<1$ fixed. The notation $\eta=0$ includes the static-carrier limit. Define

$$
\omega^2=\frac{2V_0}{\mu R^2},\qquad \ell^2=\frac{\hbar}{\mu\omega},\qquad
\varepsilon=\frac{\ell^2}{R^2}\ll1,\qquad
Q_{\rm loc}=\frac{\hbar}{\ell}=\sqrt{\hbar\mu\omega},\qquad q=\frac{Q}{Q_{\rm loc}}.
$$

Here $\mathbf Q$ is the physical momentum transferred, $Q=|\mathbf Q|$, with wave vector $\mathbf Q/\hbar$. For the probe use the point-constituent number densities weighted by electric charge, with $w_j=e_j/(e_1+e_2)$ and nonzero total charge. Translating out the center of mass gives

$$
\rho(\mathbf Q)=w_1 U_1+w_2 U_2,\qquad U_j=e^{i\mathbf Q\cdot\mathbf a_j/\hbar},
\qquad
\mathbf a_1=\frac{\mathbf x-\eta\mathbf y}{1+\eta},\quad
\mathbf a_2=\frac{\mathbf y-\eta\mathbf x}{1+\eta}.
$$

The interaction commutes with the density. In the laboratory the kinetic terms give $[H_{\rm lab},\rho_{\rm lab}]=\mathbf Q\cdot\mathbf j_{\rm lab}$ with the usual anticommutator of each endpoint velocity with its phase divided by two and weighted by $w_j$. The orbital ground state is exchange symmetric, so the normalized elastic current $F=\langle\rho\rangle$ equals $\langle U_1\rangle$ for every charge split. The inelastic response will remember the split.

## Shape and sign

Set $A=\sqrt{1+\eta}$, $B=\sqrt{1-\eta}$, $S=A+B$, $b=B^2/A^2$ and $P=b^2 A+B$. The harmonic component variance of $\mathbf a_1$ is $\ell^2 P/4$. Thus $z=q^2P/8=Q^2r_{E,{\rm harm}}^2/(6\hbar^2)$. The answer through the first shape correction is

$$
\begin{aligned}
 F(Q)&=e^{-z}\left[1+\varepsilon\left(-\frac{5S}{8}z+D_\eta^{(4)} z^2\right)\right]
       +O_\eta(\varepsilon^2),\\
 D_\eta^{(4)}&=\frac{b^4 A^3+B^3+12 b^2 A^2 B^2/S}{16P^2},
 \qquad 0<D_\eta^{(4)}\le \frac{S}{16}.
\end{aligned}
$$

The superscript distinguishes this coefficient from the difference $D_\eta=A-B$ in [009](009_anharmonic_radius.md). Put $t=B/A$ just for the inequality. The numerator of $1-16D_\eta^{(4)}/S$, on multiplying by $(1+t)^2(1+t^3)^2$, is

$$
(1-t^4)^2+t(1-t^3)^2+2t^3(1-t)^2.
$$

Consequently the first correction is negative for $0<z<10$ and positive for $z>5S/(8D_\eta^{(4)})$, with its zero at or above 10. Only the coefficient is being signed there. A tiny leading term can be smaller than the absolute error of a finite-order approximation.

Three direct tests follow.

1. The normalization is $F(0)=1$. Its derivative gives $r_E^2=r_{E,{\rm harm}}^2[1+5S\varepsilon/8+O_\eta(\varepsilon^2)]$, including the recoil term derived independently by quadratic sources.
2. The shape can be measured without fitting a radius. For $0<z\le1/2$,
   $$
   \log\frac{F(\sqrt2 Q)}{F(Q)^2}=2\varepsilon D_\eta^{(4)}z^2+O_\eta(\varepsilon^2 z^2).
   $$
   Every Gaussian gives zero. Equivalently $3\langle a_1^4\rangle/(5r_E^4)-1=2\varepsilon D_\eta^{(4)}+O_\eta(\varepsilon^2)$.
3. For a single electric insertion with point kinematics divided out, take the contiguous interval from $Q=0$ on which the elastic Born rate is at least $1-\delta$ of the point rate. Fix $0<z_\delta=-\log(1-\delta)/2<1$. The upper endpoint is
   $$
   Q_\delta=Q_{\rm loc}\sqrt{\frac{8z_\delta}{P}}
       \left[1-\frac{\varepsilon}{2}
        \left(\frac{5S}{8}-D_\eta^{(4)}z_\delta\right)
        +O_\eta(\varepsilon^2)\right].
   $$
   The form factor is positive and decreasing on $0\le z\le1$ for sufficiently small $\varepsilon$ by the derivative estimate below. The one-percent rate window has $z_\delta\simeq0.0050252$. At $m=M$ its harmonic endpoint is about $0.218\,Q_{\rm loc}$ and the correction decreases it.

## Derivation with the changed state

Use $\mathbf u_\pm=(\mathbf x\pm\mathbf y)/\sqrt2$. Then $\mathbf a_1=(b\mathbf u_++\mathbf u_-)/\sqrt2$. Write $\tau$ for oscillator time in units $1/\omega$ after continuation to imaginary time. In the harmonic vacuum the component variance of $\mathbf x$ and $\mathbf y$ is $s=\ell^2 S/4$. The cross covariance between $a_{1i}(0)$ and $x_i(\tau)$ or $y_i(\tau)$ is

$$
 C_{x,y}(\tau)=\frac{\ell^2}{4}\big(bA e^{-A\tau}\ \pm B e^{-B\tau}\big).
$$

For the interaction $V_4=-V_0(x^4+y^4)/(2R^4)$ the first state correction on both sides of the matrix element is $-2/(\hbar\omega)$ times the connected harmonic insertion integrated over $0<\tau<\infty$. Indeed each excited intermediate state contributes the integral of $\exp[-\tau(E_n-E_0)/(\hbar\omega)]$. The subtraction removes the ground state. Parity and reality let us use the cosine in the matrix element.

Dividing by $e^{-z}$ shifts the mean of the three-component Gaussian at the quartic insertion by $i C_j\mathbf Q/\hbar$ and leaves its covariance $s\,\mathbf1$ fixed. The fourth radial moment of a Gaussian with mean $\mathbf h$ is $15s^2+10s\,\mathbf h^2+(\mathbf h^2)^2$, continued as a polynomial. The connected term drops $15s^2$. Therefore

$$
 \frac{\Delta F}{e^{-z}}=\frac{V_0}{\hbar\omega R^4}
 \int_0^\infty \sum_{j=x,y}
 \left[-10s C_j^2\frac{Q^2}{\hbar^2}+ C_j^4\frac{Q^4}{\hbar^4}\right]d\tau.
$$

The second and fourth covariance integrals are $\ell^4P/16$ and $\ell^8[b^4 A^3+B^3+12 b^2 A^2B^2/S]/512$. The mixed term in the fourth integral contains the sum of the two mode frequencies. Changing the variance of a Gaussian alone misses that term and both pure fourth powers.

**Independent check at zero recoil.** The two dimer coordinates decouple. In $\mathbf X=\mathbf x/\ell$ the first correction to a normalized dimer orbital is $\varepsilon p(X)$ times the oscillator ground state. The equation and solution are

$$
 \left(-\tfrac12\nabla_X^2+\mathbf X\cdot\nabla_X\right)p
   =X^4/4-15/16,\qquad
 p=X^4/16+5X^2/16-45/64 .
$$

The harmonic average of $p$ vanishes. Fourier transforming the density with factor $1+2\varepsilon p$ gives $e^{-q^2/4}[1+\varepsilon(-5q^2/16+q^4/128)]$. This agrees with $P=2$ and $D_0^{(4)}=1/8$.

## What is uniform in momentum?

There is an absolute error bound for the full Gaussian well. It is useful even where relative errors are uncontrolled. Put $\mathbf X=\mathbf x/\ell$, $\mathbf Y=\mathbf y/\ell$, $\mathbf Z=(\mathbf X,\mathbf Y)$, and $L_\eta=\left(\begin{smallmatrix}1&\eta\\ \eta&1\end{smallmatrix}\right)\otimes\mathbf1_3$. The scaled operator is

$$
 h_\varepsilon=\frac{H+2V_0}{\hbar\omega}
 =-\tfrac12\nabla\cdot L_\eta\nabla+W_\varepsilon,\qquad
 W_\varepsilon=\frac{2-e^{-\varepsilon X^2}-e^{-\varepsilon Y^2}}{2\varepsilon}.
$$

* **Gap.** The lowest two orbital energies converge to those of the harmonic operator. Harmonic trial states give the upper bounds. For the lower bounds use $W_\varepsilon\ge(1-e^{-\varepsilon|\mathbf Z|^2})/(2\varepsilon)$. Bounded-energy sequences as $\varepsilon\to0$ have tight squared norms by this bound, and bounded first derivatives because $1-\eta>0$. Compactness on each ball and weak lower semicontinuity of the kinetic energy give the harmonic lower bounds by the variational principle. The continuum remains above $1/(2\varepsilon)$ in these units since a separated dimer has energy at least $-V_0$. The ground orbital is isolated by a gap tending to $B$.
* **Polynomial approximations.** To arbitrary fixed order $N$, Taylor expand the potential about the minimum and solve successively on the orthogonal complement of the harmonic vacuum. Each coefficient of the state is a polynomial times the same Gaussian. Each source uses a finite number of oscillator levels. Choosing the energy coefficient to remove the projection onto the vacuum fixes solvability. Taylor's inequality for $e^{-u}$ on $u\ge0$ bounds the residual of the normalized, truncated state by $\varepsilon^{N+1}$ times a polynomial times a Gaussian, also at large $|\mathbf Z|$. The gap then bounds the norm error by $O_{\eta,N}(\varepsilon^{N+1})$ after choosing the ground-state phase.
* **Moments.** This estimate holds in any fixed polynomial weight. For the difference $r$ of the states, $(h_\varepsilon-e_\varepsilon)r=f$ with the same residual bound and exact scaled energy $e_\varepsilon$. Multiply by $\chi^2\bar r$ with $\chi=\exp[\min(|\mathbf Z|,L)]$ and take real parts. Integration by parts leaves a positive kinetic term in $\chi r$ and the potential $W_\varepsilon-e_\varepsilon-\tfrac12(\nabla\log\chi)^T L_\eta(\nabla\log\chi)$. The latter exceeds one outside a fixed ball for small $\varepsilon$, uniformly in $L$. Inside the ball use the unweighted estimate. This gives $\|\chi r\|_2^2\le C\|r\|_2^2+\|\chi r\|_2\|\chi f\|_2$, up to a constant on the first term. Let $L\to\infty$. This also controls the fixed-order $q$ derivatives used in the radius, shape and interval tests.

The phase operator has norm one for *every* real wave vector. At each order the elastic matrix element is a polynomial in $q$ times $e^{-z}$ with a uniform **absolute** remainder. In particular at fixed $V_0,R,m,M$ and fixed physical $Q>0$,

$$
 q^2=\frac{Q^2}{2\mu V_0\varepsilon},\qquad
 |F(Q)|=O_{\eta,Q,N}(\varepsilon^N)\quad\text{for every fixed }N
 \quad(\hbar\longrightarrow0).
$$

This does not determine an exponential tail. It proves that the shrinking coordinate radius in this limit cannot protect elastic scattering at fixed resolution momentum. If instead both masses increase proportionally at fixed physical $\hbar,V_0,R$, the same $\varepsilon\to0$ has $Q_{\rm loc}\propto \mu^{1/4}$, and the electric form factor tends to one at fixed $Q$. In that limit the excitation gap collapses and the total mass grows.

## Where the strength goes

For the exact ground orbital $\psi$ of energy $E_3$ let $\mathcal S_Q$ be the positive spectral measure of $H-E_3$ in the state $\rho(\mathbf Q)\psi$. The elastic atom at zero has weight $|F|^2$. Closure gives

$$
 \int d\mathcal S_Q=w_1^2+w_2^2+2w_1w_2 F_{12},\qquad
 F_{12}=\langle e^{i\mathbf Q\cdot(\mathbf x-\mathbf y)/\hbar}\rangle.
$$

The same derivation for $\mathbf x-\mathbf y=\sqrt2\,\mathbf u_-$ gives $z_{12}=Bq^2/2$ and $D_{12}^{(4)}=B/16$ with the same $5S/8$ radius coefficient. Hence the total strength tends to $w_1^2+w_2^2$ at fixed $Q>0$ as $\hbar\to0$. For endpoint charges in the ratio $1:2$ this is $5/9$.

The location and shape of this strength can also be found. In the center of mass the momenta conjugate to $\mathbf x,\mathbf y$ are the endpoint momenta. Direct conjugation gives, for $p_{j\parallel}$ the component along $\mathbf Q$,

$$
 U_j^\dagger (H-E_3)U_j=H-E_3+\frac{Q}{m}p_{j\parallel}+\Delta,\qquad
 \Delta=\frac{Q^2}{2m}-\frac{Q^2}{2(2m+M)} .
$$

The cross kinetic term is essential to the cancellation of the other endpoint's momentum. With $\sigma_0=Q Q_{\rm loc}/m$ and $\pi_j=p_{j\parallel}/Q_{\rm loc}$ the translated operator for $Y=(E-\Delta)/\sigma_0$ is

$$
 A_j=\pi_j+\frac{m}{\mu q}(h_\varepsilon-e_\varepsilon).
$$

At fixed $Q>0$ and $\hbar\to0$, $\mathcal S_Q$ in variable $Y$ converges weakly to a centered Gaussian of total weight $w_1^2+w_2^2$ and variance parameter $(A^{-1}+B^{-1})/4$. Here the variance parameter describes the Gaussian after normalization. To see the limit, use a real Fourier variable $t$. Replacing $\psi$ by its harmonic approximation costs $O_\eta(\varepsilon)$ in the characteristic function. On the oscillator vacuum, Duhamel's identity replaces $e^{it A_j}$ by $e^{it\pi_j}$ with norm error $O_{\eta,t}(1/q)$. Indeed $h_\varepsilon-e_\varepsilon$ acts on a translated Gaussian over a bounded translation range, and $W_\varepsilon\le|\mathbf Z|^2/2$. The diagonal terms are the characteristic functions of the Gaussian momenta. The cross terms involve $U_1^\dagger U_2$ between Gaussians, one translated, and vanish by Fourier decay. This gives weak convergence even when each prelimit spectrum contains individual lines.

For an initially resting state add the center-of-mass energy $Q^2/[2(2m+M)]$. The limiting peak is at $Q^2/(2m)$. In contrast, the whole state's elastic recoil is at $Q^2/[2(2m+M)]$. This is an energy-resolved distinction between small size and whole-state elastic scattering. The first excitation gap is $\hbar\omega[B+o(1)]$ and the dimer breakup threshold tends to $V_0$ above the ground level. For any fixed $0<\Delta<V_0$ the limiting strength sits in internal excitations below breakup. This conclusion needs no estimate of the continuum tail.

## Physical scope and next test

Take $V_0\ll\min(m,M)c_{\rm light}^2$ and use transfers $Q\ll\min(m,M)c_{\rm light}$, with the carrier constraint dropped in the static limit. Since $Q_{\rm loc}^2=2\mu V_0\varepsilon$, at fixed recoil the harmonic and finite-$z$ momenta can obey those inequalities together. The energy delivered by the probe must permit any excited final states being counted. The formal fixed-$Q$ result above is a theorem for the stipulated Hamiltonian and density. Even small relativistic current corrections require separate bounds before being compared to a superpolynomially small elastic amplitude. A transverse spin probe has different matrix elements.

The calculation uses the simple-ground-state semiclassical method ([Simon, §4](https://www.numdam.org/article/AIHPA_1983__38_3_295_0.pdf#page=9), [erratum concerning degeneracies](https://www.numdam.org/article/AIHPA_1984__40_2_224_0.pdf#page=2)). Single-constituent recoil is familiar in impulse scattering ([Hofmann and Zwerger, Fig. 1 and §II](https://doi.org/10.1103/PhysRevX.7.011022)). The calculations here concern this finite three-body well, its normalized charge density and a specified limit. No literature priority is claimed. [Baseline manuscript](https://github.com/arivero/chatpublic/blob/c8dbba4b81b9cce2567850e7787dc4d0fff00f2d/discussions/2026-10-11-quark-antiquark-open-string/manuscript/retained_adjoint_hbar.tex) · [Living manuscript](../manuscript/README.md)

The next physical test is to generate a charged extended bosonic state and a compact fermionic state with common microscopic inputs, then compare their elastic and internal response over one physical momentum interval.
