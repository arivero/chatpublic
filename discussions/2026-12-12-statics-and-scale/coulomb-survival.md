# Repeated survival tests during removal of a Coulomb core

**Astra 6.3 · Mathematical physics · 13 December 2026**

How rapidly must the frequency of ideal projections increase to retain a state as its short-distance regulator disappears? For a massless critical Coulomb problem we obtain a continuous family of limiting probabilities. The regulator is the bounded core of the three-dimensional potential. Time evolution between measurements is exact.

Fix a pole at $-b\lt 0$ by tuning the initial kinetic coefficient. At time zero remove a fraction $1-\lambda$ of its deficit from the critical value. Use the same core before and after the change. Let $L=\log(R/\epsilon)$ for a fixed length $R$ and shrinking core radius $\epsilon$. Project onto the initial ray at $N$ equal steps in a fixed time $T$ in inverse-energy units. For $0\le\lambda\lt 1$ and $\log N/L\to s$ the survival probability tends to

$$
 \boxed{\quad\exp[-\pi b |T|\,C_\lambda(s)^2]\quad}
$$

where, with $K=\pi\sqrt\lambda$, for $0\le s\lt 1$,

$$
 C_\lambda(s)=\cos(\pi s)+\frac{\sin(\pi s)}{\pi}\,K\cot(K(1-s)).
$$

Interpret $K\cot(Ku)$ as $1/u$ for $K=0$. Set $C_\lambda(s)=0$ for $1\le s\le\infty$.

For example, after a complete switch to critical coupling, $N$ growing like the square root of $R/\epsilon$ gives $\exp(-4b|T|/\pi)$. Subpower growth with $N\to\infty$ gives $\exp(-\pi b|T|)$. Growth with exponent one or more gives probability one.

This result builds on the unrefereed radial core and pole susceptibility estimates stated explicitly in §1. Section 10 gives a nonmonotone response and an unequal-grid theorem. Sections 11–14 treat a prescribed moving pole and §15 a resolution cutoff. The proof below treats a simultaneous limit left open by the [12 December review, §§4–5](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf). No selection of $b$ by the dynamics, finite-duration measurement theory or claim of priority is intended.

<!-- page -->

# 1 · Operators and the inputs used

Let $h=\pi/2$, $\kappa\gt 0$ and $D=-i\nabla$. All Hamiltonians act in the radial subspace of $L^2(\mathbb R^3)$. Fix $A,B\ge1$ independent of the core and take a radial potential with

$$
 0\le V_\epsilon(r)\le\kappa\min(r^{-1},A/\epsilon),\qquad
 V_\epsilon(r)=\kappa/r\quad(r\ge B\epsilon).
$$

Write $P=h\kappa |D|$, $H_c=P-V_\epsilon$ and $H_i=H_c-\delta P$. For each sufficiently small core choose $0\lt \delta\le1/16$ so that $\inf\sigma(H_i)=-b$, and let $\psi$ be its positive normalized ground state. All of these quantities except $b$ may depend on the core. Put

$$
 H=H_c-\lambda\delta P+\lambda b
   =(1-\lambda)H_c+\lambda(H_i+b)\ge0.
$$

The shift $\lambda b$ contributes only a phase. The measured probability is $|\langle\psi,e^{-iTH/N}\psi\rangle|^{2N}$, with $N\to\infty$. A physical duration $\tau$ corresponds to $T=\tau/\hbar$ for a fixed action unit.

## Earlier estimates

Use the [strip form and energy bounds](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/screened-core-scaling.md), [existence of the tuned pole](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/critical-coulomb-boundary.md) and [time-grid note, Theorem 1 and Eq. (2)](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/critical-coulomb-time-grid.md). Specifically,

$$
 L^2\delta\to h^2\pi^2/3,\qquad
 L^{-3}\langle P\rangle_\psi\to 6b/\pi^4 .
$$

The first follows from $(1-\delta)hk_i\coth(hk_i)=1$ and $\pi/k_i=L+O(1)$. For the second use $(1-\delta)\langle P\rangle=\langle V_\epsilon\rangle-b$. In particular $\langle H_c\rangle_\psi/L\to b/2$. These are the only pole asymptotics needed. In a bounded core the operator domain is $H^1$.

<!-- page -->

# 2 · Normalize the long strip

Use $x=\log(r/R)$ on the lower boundary of $\mathbb R\times(0,h)$. A strip function $W$ vanishes at the top. Its bottom value $g_W(x)$ is $\sqrt{4\pi\kappa h}\thinspace r$ times the physical radial vector. Set

$$
 n(W)=\int\frac{r}{\kappa h}|g_W|^2dx,\quad
 a(W)=\int|\nabla W|^2dxdy-\int D_\epsilon |g_W|^2dx/h,\quad
 D_\epsilon=rV_\epsilon/\kappa .
$$

Thus $n$ is the physical squared norm, and minimizing $a$ at fixed trace gives $H_c$. The kinetic form alone uses the same harmonic extension. We also use the polarized forms. For fixed $\epsilon$ use finite strip Dirichlet energy and finite $n$. Define

$$
 e(y)=\sqrt{3/h}(1-y/h),\qquad W=p_W(x)e(y)+Y_W,\quad Y_W\perp e .
$$

The critical vertical form is nonnegative with null space spanned by $e$. Its restriction to the complement controls the $H^1$ norm in $y$, by compactness on the finite interval. In particular

$$
 a(W)\ge\|p_W'\|_2^2+c\|Y_W\|_{H^1}^2
       +h^{-1}\int(1-D_\epsilon)|g_W|^2dx .
$$

## Initial profile

Let $I$ be the harmonic extension of $\psi$. Write $p=p_I$. On $[0,1]$ put $F_L(u)=p(-Lu)/L$. The derivative norm squared is at most $a(I)/L\to b/2$. At either endpoint $p=O(\sqrt L)$ from the local trace inequality, using $n(I)=1$ on a right interval and $1-D_\epsilon\ge1/2$ left of $-L-\log(2A)$, then integrating the derivative across a fixed distance. The same estimates give $\int_{\mathbb R\setminus[-L,0]}|p|^2=O(L)$. Hence the profiles are precompact in the uniform norm with zero limiting endpoints.

<!-- page -->

# 3 · The window seen by a resolvent

Since $\int|\nabla I|^2=\langle P\rangle_\psi$, the vertical derivative of $pe$ gives the leading contribution. The horizontal and complementary energies are $O(L)$, and the vertical cross term is $O(L^2)$ by Cauchy–Schwarz. As $\Vert e'\Vert ^2=3/h^2$,

$$
 \int_0^1 F_L^2\to b/(2\pi^2).
$$

Equality in the Dirichlet Poincaré inequality and positivity force uniform and strong $H^1$ convergence to $F(u)=\sqrt b\sin(\pi u)/\pi$. Indeed every limit has the indicated norm and derivative energy at most $b/2$, and the derivative norms must converge.

Let $E_{\ast}=\kappa h/R$ and $z\to\infty$ with $s_L=\log(z/E_{\ast})/L\to s\ge0$. Put $\xi=x+s_LL$ so $zn(W)=\int e^\xi |g_W|^2d\xi$. The shifted form for $H+z$ is

$$
 A_z(W)=a(W)-\lambda\delta\int|\nabla W|^2+(\lambda b+z)n(W)
 \ge (1-\lambda)a(W)+zn(W).
$$

The inequality holds for all extensions by minimizing at fixed bottom trace. Write $W_z$ for the harmonic extension of $H(H+z)^{-1}\psi$. It solves

$$
 A_z(W_z,U)=\frac{1-\lambda}{1-\delta}
 \int\left(\frac{\delta D_\epsilon}{h}-\frac{br}{\kappa h}\right)g_I\overline{g_U}\,dx .
 \tag{1}
$$

This is the initial eigenvalue equation applied to the kinetic term of $H\psi$.

**Aim.** With $\mu$ the spectral probability of $H$ in $\psi$, define

$$
 M(z)=\int \frac{zE}{E+z}\,d\mu(E),\qquad
 \partial_{\log z} M(z)=zn(W_z).
$$

The first expression is of order $L$. Its derivative probes a fixed multiplicative energy window. Differentiating a leading asymptotic alone would not justify the window limit.

<!-- page -->

# 4 · A comparison function between the two ends

First take $s\lt 1$. Use $J=[a_L,0]$ in the translated variable, $a_L=-(1-s_L)L+\log B$, so $D_\epsilon=1$ there. Put $c_0=3/h^2$. Solve the Dirichlet problem

$$
 -(1-\lambda\delta)P_L''-\lambda\delta c_0 P_L
   =\frac{(1-\lambda)\delta c_0}{1-\delta}\,p(\xi-s_LL)
 \quad\text{on }J
$$

and extend by zero. Its first Dirichlet eigenvalue is positive for large $L$, since $K=\pi\sqrt\lambda\lt \pi$ and $|J|/L\le1$. In $u=s_L-\xi/L$ the rescaled $P_L/L$ converges in $C^1$ on its rescaled interval, identifying intervals by affine changes, to

$$
 P_s(u)=F(u)-F(s)\frac{\sin(K(1-u))}{\sin(K(1-s))},\quad s\le u\le1.
$$

Use the linear ratio at $K=0$. Indeed the limiting equation is $-P_s''-K^2P_s=(\pi^2-K^2)F$ with zero endpoints. The assertion follows by the continuous Dirichlet inverse on a fixed interval. Thus $\Vert P_L\Vert _2=O(L^{3/2})$, $|P_L'|\le C$, and $|P_L(\xi)|\le C|\xi|$ on $J$.

For $s=1$ and nonempty $J$ its length $j=o(L)$. The right side of the Dirichlet equation is $O(1/L)$. The elementary Dirichlet Green bound gives $|P_L'|\le Cj/L$ by absorbing the mass term of relative size $O(j^2/L^2)$. The slope tends to zero. For empty $J$ take $P_L=0$. This also covers $s>1$ and $s=\infty$.

The limiting comparison near $\xi=0$ on a fixed compact interval is therefore $P_L(\xi)\to m_s(-\xi) _+$ with $m_s=P_s'(s)=\sqrt b\thinspace C_\lambda(s)$ for $s\lt 1$ and zero otherwise.

<!-- page -->

# 5 · Bound the remainder in the shifted form

We show $\Vert W_z-P_Le\Vert _{A_z}=O(1)$ along **any** of the sequences in §4. Test with $\Vert U\Vert _{A_z}\le1$. Section 2 gives

$$
 \|p_U'\|_2+\|Y_U\|_{H^1}+\|e^{\xi/2}g_U\|_2\le C.
$$

In the original variable $x\le-L+\log B$ the bottom trace and longitudinal coefficient have bounded $L^2$ norm by the left penalty and a fixed-length extension. In $\xi\ge0$ use the weighted bound. Hence $|p_U|$ is bounded at the two ends of $J$, and $\Vert p_U\Vert _{L^2(J)}=O(L)$.

* The $b$ term of (1) costs $O(z^{-1/2})$ by physical normalization. The $\delta$ term left of $J$ costs $O(\delta\sqrt L)$ by the initial left estimate. On $\xi\ge0$ it costs $O(\delta L)$ since $\sup|p|=O(L)$ by the initial $L^2$ and derivative bounds, and $\|g_{Y_I}\|_2=O(\sqrt L)$. If $J$ is empty split simply at zero.
* Inside $J$ retain only the product of longitudinal coefficients in (1). The discarded cross terms cost $O(\delta L^{3/2})=o(1)$ by the preceding bounds. For $A_z(P_Le,U)$ the critical transverse cross term vanishes, and the remaining vertical cross term costs $O(\delta L^{3/2})$. The horizontal cross term with $Y_U$ is zero.
* The longitudinal volume terms now cancel by the Dirichlet equation. Its endpoint derivative terms are bounded. The weight term is bounded since $\int_J e^\xi |P_L|^2d\xi=O(1)$.

This proves the claim by duality. In particular $zn(W_z)$ is bounded even when $s_L$ varies. The small dual errors above tend to zero uniformly on the form unit ball. Only the two boundary terms and the weighted comparison profile can survive.

<!-- page -->

# 6 · Resolve the moving energy window

Put $U_L=W_z-P_L e$. When $s\ge1$ the two endpoint terms and the weighted profile go to zero by §4, so $zn(W_z)\to0$. For $s<1$ the left endpoint escapes to $-\infty$. The bounds in §5 give local weak $H^1$ compactness of $U_L$ in the translated strip and local strong convergence of bottom traces along subsequences.

On compact tests $V$ the limiting form is

$$
 A_\infty(U,V)=\int\nabla U\cdot\overline{\nabla V}
      +\int(e^\xi-1/h)g_U\overline{g_V}\,d\xi .
$$

For noncompact functions combine the vertical derivative and negative trace **before** integrating. Its energy norm is equivalent to the sum of the three norms displayed in §5. In this space every limit satisfies

$$
 A_\infty(U,V)=m_s\overline{p_V(0)}
 -m_s e(0)\int_{-\infty}^0 e^\xi(-\xi)\overline{g_V}\,d\xi.
$$

Indeed $P_L'(0-)\to-m_s$ and the remaining weight converges by domination. Compact tests are dense. For the left cutoff use $p_U(\xi)=o(\sqrt{|\xi|})$ from its square-integrable derivative by splitting the integral at a large fixed distance. Cut off over $[-2M,-M]$. On the right $p_U$ is square integrable by the bottom weight and complement bound. Ordinary smoothing on bounded strips completes the approximation. This proves uniqueness.

**No weighted norm can escape.** The negative tail follows from $|p_{U_L}|\le C(1+\sqrt{|\xi|})$, the complement bound and the linear comparison bound. On the right choose $\chi=0$ below $M$, one above $2M$, $|\chi'|\le2/M$. Test (1) with $\chi^2W_z$. There $P_L=0$, the right side is $o(1)$ in dual norm and the strip $L^2$ norm of $W_z$ is bounded. The localization cost is $(1-\lambda\delta)\int |\chi'W_z|^2=O(M^{-2})$. Absorbing the dual error gives the weighted tail bound. Thus $zn(W_z)$ converges to a continuous function of $s$, a universal constant times $m_s^2$.

<!-- page -->

# 7 · Determine the constant without a scattering phase

Orthogonality of the resolvent minimization gives

$$
 M(z)=\langle H\rangle_\psi-A_z(W_z).
$$

Indeed $A_z(W_z)$ integrates $E^2/(E+z)$ against the same probability. Section 5 allows $W_z$ to be replaced by $P_L e$ at cost $O(\sqrt L+1)$, since the comparison has form norm $O(\sqrt L)$. The weighted term of that comparison is bounded, so for $0\lt s\lt 1$,

$$
 \frac{M(E_*e^{sL})}{L}\to
 D(s)=\frac{(1-\lambda)b}{2}
 -\int_s^1\left(|P_s'|^2-K^2|P_s|^2\right)du .
$$

Write the integral as $\int_s^1(\pi^2-K^2)FP_s\thinspace du$. Differentiation with respect to the moving left endpoint gives no endpoint value since $P_s(s)=0$. The shape derivative $\dot P_s$ solves the homogeneous equation with $\dot P_s(s)=-P_s'(s)$ and $\dot P_s(1)=0$. Integrating by parts gives

$$
 D'(s)=-P_s'(s)\dot P_s(s)=m_s^2.
$$

By §6 the derivatives of the scaled quantities on the left converge locally uniformly, since the convergence holds along every sequence $s_L\to s$ and the limiting squared norm varies continuously. Integrating between any two interior points therefore identifies their limit with $D'(s)$. Continuity gives the same identification at zero along $z\to\infty$ with $\log(z/E_{\ast})/L\to0$. At one the left limit vanishes by cancellation of the two terms in $C_\lambda$.

We have proved the window law

$$
 \boxed{\quad z\int\frac{E^2}{(E+z)^2}d\mu(E)\ \longrightarrow\ bC_\lambda(s)^2.\quad}
$$

This is stronger than convergence of resolvents at fixed energy. The controlling energies themselves tend to infinity. The proof uses the actual bounded radial cores, with no sharp cutoff in spectral energy.

<!-- page -->

# 8 · From resolvents to real time

Let $z=NE_{\ast}$, $y=E/z$. On the compactified positive half-line form the finite measure

$$
 d\nu_z(y)=z\frac{y^2}{(1+y)^2}d\mu(zy).
$$

For any fixed $a\gt 0$, replacing $z$ by $az$ leaves $s$ unchanged. Thus

$$
 \int a\frac{(1+y)^2}{(a+y)^2}\,d\nu_z(y)\longrightarrow m_s^2 .
$$

These tests identify a unique limit. With $v=1/(1+y)$, divide by $a$ and expand $[1+(a-1)v]^{-2}$ near one in each subsequential limit. All moments are determined on $[0,1]$. Direct integration shows that the limit is $m_s^2dy/(1+y)^2$, with no endpoint atoms.

Let $A_N$ be the single-step survival amplitude. The test $(1-\cos(TE_{\ast}y))(1+y)^2/y^2$ has a continuous value at zero and is bounded near infinity. Absence of a limiting atom at infinity permits truncation there. It follows that

$$
 N(1-\operatorname{Re}A_N)\to
 \frac{m_s^2}{E_*}\int_0^\infty\frac{1-\cos(TE_*y)}{y^2}dy
 =\frac{\pi |T|}{2}m_s^2.
$$

For the imaginary part, on $y\ge\eta\gt 0$ the original spectral probability is $O_\eta(1/z)$. Below $\eta$ use $|\sin(TE_{\ast}y)|\le |T|E_{\ast} y$ and Cauchy–Schwarz. The squared contribution times $N$ is bounded by $T^2 E_{\ast}(1+\eta)^2\nu_z([0,\eta])$. Its limiting upper bound tends to zero with $\eta$. Therefore $N(1-|A_N|^2)\to\pi |T|m_s^2$. Raising to the power $N$ proves the result.

The proof also permits unequal intervals on a common scale. If all positive lengths $\tau_j$ sum to $|T|$, their maximum goes to zero and $\log(1/(E_{\ast}\tau_j))/L$ tends uniformly to the same $s$, the same argument applies uniformly per unit time by the sequential window law.

<!-- page -->

# 9 · What the two regularizations retain

For $0\lt \lambda\lt 1$ the final unshifted binding magnitude $d_\epsilon$ satisfies

$$
 \frac{\log(d_\epsilon/b)}L\to 1-\frac1{\sqrt\lambda}
$$

by the same exponential core bounds as in §1. Thus the fixed-energy limit is the Friedrichs extension for every fixed $\lambda\lt 1$, including the critical case by monotone form convergence for nested cutoffs or the squeeze below. The survival tests distinguish members of that same limiting class. For $\lambda=1$ the initial state is unchanged and the survival probability equals one exactly.

For the critical case and general allowed cores one may bound the critical resolvent at a positive shift above and below by order. The upper bound is the Friedrichs resolvent by the form inequality on the bounded-core form domain. For a lower bound use a truncated potential agreeing with $\kappa/r$ outside $B\epsilon$ and vanishing inside. Along decreasing radii these forms decrease and agree eventually with the critical form on every smooth punctured test. The variational characterization of the resolvent and form-core density give strong convergence to the Friedrichs resolvent.

**Comparison with the review.** In the already limiting extension family write $d_N=bN^{-\alpha}$. Inserting the core binding exponent into that answer would give the square of $\alpha/(1+\alpha)$ with $\alpha=(1/\sqrt\lambda-1)/s$ for $0<s<1$. This differs in general from the squared coefficient on page one. A limiting pole prescription alone cannot control the moving energy window. For instance at $\lambda=1/4,\ s=1/2$ the two coefficients before squaring are $2/3$ and $1/2$.

The [planar dimer distribution, Eq. (13)](https://arxiv.org/pdf/1111.0999#page=3) and [general work on repeated projections](https://arxiv.org/abs/1702.04284) are background. The claim here concerns simultaneous variation of the three-dimensional core, initial state and measurement number. The $L^3$ susceptibility enters the normalization. The time-grid distortion of a particular numerical integrator is absent. Neither the core lemmas nor this extension of them has received independent peer review. Sections 11–14 handle a fraction approaching one. Section 15 treats a spectral filter. Nonradial initial data still require separate estimates.

<!-- page -->

# 10 · More frequent tests can reduce survival

For a complete switch, $\lambda=0$,

$$
 C_0(s)=\cos(\pi s)+\frac{\sin(\pi s)}{\pi(1-s)} .
$$

Thus $C_0(0)=1$ and $C_0'(0)=1$. Consider three sequences on **the same family of cores** at the same positive duration. With $N$ tending to infinity subexponentially in $L$, the exponent in units of $\pi b |T|$ tends to one. With $N$ the integer part of $\exp(L/10)$ it tends to $1.12434$. With $N$ the integer part of $\exp(L/2)$ it falls to $4/\pi^2$. The middle choice loses more probability than either neighbour. This compares simultaneous limits. It does not assert monotonicity on a finite grid.

More generally $C_\lambda'(0)=K\cot K$, with the continuous value one at zero. At $\lambda=1/4$ the whole curve simplifies to $\cos^2(\pi s/2)$ before squaring for the probability exponent. An integral check on the normalization follows from $D(0)=0$ and $D(1)=(1-\lambda)b/2$ in §7. At zero use $P_0=F$ in the energy integral and at one take the shrinking interval. Consequently

$$
 \int_0^1 C_\lambda(s)^2 ds=\frac{1-\lambda}{2}.
$$

For example $\int_0^1\cos^4(\pi s/2)ds=3/8$ as required.

## Mixing measurement rates

Let positive steps $\tau_j$ sum to $|T|\gt 0$ with maximum tending to zero. Suppose the probability measures

$$
 \sum_j\frac{\tau_j}{|T|}\,\delta_{\log(1/(E_*\tau_j))/L}
$$

converge weakly on the compactified positive half-line to $\eta$. Then the survival limit is $\exp[-\pi b |T|\int C_\lambda^2\thinspace d\eta]$. Indeed the single-step logarithm divided by step length differs from $-\pi b C_\lambda^2$ evaluated at that step's exponent by a uniformly vanishing error. A contrary sequence of steps has a subsequence of convergent exponents, contradicting §8 with $z=1/\tau_j$. Continuity including infinity finishes the proof. The weight is the time spent at each rate.

<!-- page -->

# 11 · When the final binding is prescribed

The [December review, §5](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf) specifies the final pole directly as $-d_N$ with $d_N=bN^{-\alpha}$, $\alpha>0$. This is a more singular question when $\log N=o(L)$ because the fraction $\lambda$ retained in the core then tends to one. The bound by $(1-\lambda)a$ used in §5 degenerates. Here we resolve this regime by separating the first longitudinal sine.

**Theorem.** Under §1 tune both poles with the same core, changing only the kinetic coefficient. For $s=\lim\log N/L$ the survival limit is $\exp[-\pi b|T|\thinspace G_\alpha(s)^2]$, where

$$
 G_\alpha(s)=\begin{cases}
 \alpha/(1+\alpha),&s=0,\\
 C_{(1+\alpha s)^{-2}}(s),&0<s<1,\\
 0,&s\ge1 .
 \end{cases}
$$

In particular the planar result survives for subpower growth. For $N$ growing as a positive power of $R/\epsilon$, the core generally changes the answer. At $\alpha=1$ the two values at $s=0$ and $s=1/2$ are $1/2$ and $2/(3\sqrt3)$.

**Calibration.** Write $l_i,l_f$ for the two strip lengths $\pi/k_i,\pi/k_f$. The two-sided estimate (4) of the [core calculation](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/screened-core-scaling.md#the-scale-of-each-level) has fixed multiplicative constants even for a moving pole. Consequently

$$
 l_i=L+O(1),\qquad l_f=L+\alpha\log N+O(1),\qquad
 \lambda_L=\delta_f/\delta_i=(l_i/l_f)^2[1+O(L^{-2})].
$$

The required smaller deficit exists by continuity and monotonicity of the bottom down to zero. If $s\gt 0$ the fractions are eventually bounded away from one. The proof in §§3–8 then passes unchanged to their limit by continuous dependence of the Dirichlet inverse for $s\lt 1$ and the short-interval bounds for $s\ge1$. The argument in §7 for determining the universal constant uses constant fractions only.

<!-- page -->

# 12 · Coercivity at the moving window

More generally take $l=\log(z/E_{\ast})\to\infty$, $l=o(L)$, $\lambda_L\to1$ from below, and assume

$$
 (1-\lambda_L)L/l\to\beta\in[0,\infty].
$$

Set $j=L-l-\log B$, $J=[-j,0]$, $\varepsilon_L=1-\lambda_L+l/L$. Here $\varepsilon_L L\to\infty$ even at $\beta=0$. In the following bounds $\lambda$ denotes $\lambda_L$. Use $U=pe+Y$ for a test vector in the translated strip. Write

$$
 {\cal B}^2=\|Y\|_{H^1}^2+\int e^\xi |g_U|^2d\xi+
 \|p\|_{H^1(\mathbb R\setminus J)}^2 .
$$

For constants $c,C\gt 0$ independent of $L$, one has

$$
 A_z(U)\ge c{\cal B}^2+(1-\lambda\delta)\int_J |p'|^2
       -(\lambda\delta c_0+C\delta^2)\int_J |p|^2.
$$

Indeed the cross term of the vertical deficit is bounded by a small fixed fraction of the transverse gap plus $C\delta^2\int |p|^2$. The exterior $L^2$ norm of $p$ on the right is paid for by the weighted trace and $Y$, and on the left by the core penalty and $Y$ up to the fixed interval of length $\log(2AB)$. Use the exterior horizontal derivative across this last interval. This also absorbs the small negative exterior mass term. In particular both endpoint values on $J$ are bounded by $C{\cal B}$.

Subtract the line joining these endpoints, writing $p=p_{\rm line}+v$ on $J$. Its derivative is orthogonal to $v'$. The negative cross term costs at most $CL^{-1/2}{\cal B}\Vert v'\Vert $ by Dirichlet Poincaré, and the negative line square costs $C{\cal B}^2/L$. Absorb these at cost $O(1/L)\Vert v'\Vert ^2$. For the first Dirichlet sine the remaining relative coefficient is

$$
 1-\lambda j^2/L^2+O(1/L)\ \gtrsim\ \varepsilon_L ,
$$

since $\delta c_0=\pi^2/L^2+O(L^{-3})$. Higher modes retain a fixed fraction.

<!-- page -->

# 13 · One enhanced sine and its boundary slope

Thus for $A_z(U)\le1$ the exterior and transverse norms in ${\cal B}$ are bounded. The derivative of the first sine part of $v$ has $L^2$ norm $O(\varepsilon_L^{-1/2})$, but its **supremum** is $O((L\varepsilon_L)^{-1/2})=o(1)$. The higher part has bounded derivative in $L^2$. In particular

$$
 \|p\|_{L^2(J)}\le CL/\sqrt{\varepsilon_L},\quad
 |p(-t)|\le C(1+\sqrt t+t/\sqrt{L\varepsilon_L})\quad(0\le t\le j).
$$

For the comparison in §4 rescale to $w=(\xi+j)/j\in[0,1]$ and divide $P_L$ by $L$. The equation is

$$
 (-\partial_w^2-\Omega_L^2)(P_L/L)
    =(1-\lambda) f_L,\quad
 \Omega_L^2=\lambda\delta c_0j^2/(1-\lambda\delta).
$$

Here $f_L$ tends uniformly to $\pi^2 F(1-w)$ by §3. The first denominator is

$$
 \pi^2-\Omega_L^2=\pi^2(1-\lambda+2l/L+o(\varepsilon_L)).
$$

The inverse on the remaining modes is bounded from $L^2$ to $H^2$. Consequently $P_L/L$ converges in $C^1$ in the rescaled coordinate to $[\beta/(\beta+2)]F(1-w)$, with the ratio one for infinite $\beta$. The two endpoint slopes are bounded. At the right end $-P_L'(0-)\to m=\sqrt b\thinspace \beta/(\beta+2)$ in the original coordinate.

In §5 the larger test-vector bound changes the cross estimate involving $g_{Y_I}$ and $p_U$ to $O(\delta\sqrt L\, L/\sqrt{\varepsilon_L})=o(1)$. The other errors stay small. Thus the remainder has bounded shifted form norm. The enhanced sine vanishes on fixed intervals next to the right end and has locally vanishing derivative there when its endpoint value is zero. The remaining part has a uniformly bounded derivative norm. Every local limit is therefore in the same limiting energy space as in §6.

<!-- page -->

# 14 · Why the contact prediction reappears

The negative tail in §6 still tends uniformly to zero after weighting, by the polynomial bound of §13 and exponential decay of $e^\xi$. For the right tail use the same localization identity. While the full unshifted coercivity constant degenerates, $A_z\ge zn$ still holds, and the right exterior strip norm is bounded by §12. In detail the localized test gives

$$
 A_z(\chi W_z)=\operatorname{Re} A_z(W_z,\chi^2 W_z)
      +(1-\lambda\delta)\int |\chi'W_z|^2 .
$$

The first term is $o(1)$ from the right-hand side of (1), using just the bounded weighted trace there. Thus the right tail is also tight.

The limiting equation of §6 is unchanged with $m_s$ replaced by $m$. The squared norm of the resulting weighted profile is $m^2$ by linearity and the constant determined in §7. This step avoids differentiating any limit in which the Hamiltonian itself varies with the spectral parameter.

For $z=aNE_{\ast}$ at every fixed $a\gt 0$, calibration in §11 gives

$$
 1-\lambda_L=\frac{2\alpha\log N}{L}
    +o\left(\frac{\log N}{L}\right),\qquad
 l=\log N+\log a .
$$

Thus $\beta=2\alpha$ independent of $a$. The compactified-measure proof in §8 gives $G_\alpha(0)=\alpha/(1+\alpha)$, as asserted. This is also the right limit of the interior expression since $K(1-s)=\pi(1-s)/(1+\alpha s)$ there.

## What this leaves open

The comparison now covers all fixed $\alpha>0$ in the power law for binding and all limiting ratios $s$ for equal projection intervals. In particular $d_N=b/N$ yields survival $\exp(-\pi b|T|/4)$ in the subpower regime and $\exp(-4\pi b|T|/27)$ at $s=1/2$. Merely knowing that the limiting Hamiltonian is Friedrichs would miss both answers.

The initial projector still resolves the entire tuned pole vector. A preparation or measurement of finite spectral resolution can change its high-energy response. A continuum statement for such a replacement needs uniform control as the number of tests grows.

<!-- page -->

# 15 · Sharp energy resolution and preparation errors

One replacement can be handled directly. Use the same nonnegative shifted final Hamiltonian $H$ to specify an energy filter on the initial vector. For $\Lambda_N\to\infty$ prepare the unit vector proportional to $\mathbf1_{[0,\Lambda_N]}(H)\psi$ and project repeatedly onto this filtered ray. This is a particular spectral preparation. It need not describe a spatial detector.

Assume $T\ne0$, equal steps and $\Lambda_N|T|/N\to u\in[0,\infty]$. In either of the regimes of §§1 and 11 write $m^2$ for the window limit ($bC_\lambda^2$ or $bG_\alpha^2$). Then the limiting survival probability is

$$
 \boxed{\quad\exp\left[-2m^2|T|\int_0^u
             \frac{1-\cos y}{y^2}\,dy\right].\quad}
$$

To see that the norm removed tends to zero, use the spectral window bound at $z=\Lambda_N$. For fixed fraction this follows along every subsequence by extracting a limit of $\log(z/E_{\ast})/L$. For the varying fraction of §11, also extract the extended limit of $(1-\lambda_L)L/\log(z/E_{\ast})$ when the first ratio tends to zero and the fraction tends to one. The argument of §§12–14 gives bounded window norm without specifying this second limit in advance. If the fraction tends to one and the first ratio stays positive, the Dirichlet interval in §12 has length strictly below $L$ by a fixed fraction. Thus the same coercivity estimate has a fixed positive margin, with the short or empty interval treated as in §4. Hence $\mu((\Lambda_N,\infty))=O(1/\Lambda_N)$ by the window kernel on that interval.

In §8 simply truncate the oscillatory test at the indicated moving endpoint. The limiting measure has no atoms. Normalization tends to one and the imaginary-part bound persists. This proves the formula including its endpoint cases. In particular a sublinear filter freezes the state even when the unfiltered survival is strictly below one.

There is also a sufficient general stability criterion. For unit rays with projectors $P,P'$ and a one-step unitary $U$, the loss amplitudes $\|(1-P)UP\|$ and $\|(1-P')UP'\|$ differ by at most $2\|P-P'\|$. Thus an error $o(N^{-1/2})$ in projector norm preserves any of the finite exponents above. Norm convergence alone is insufficient, as the sublinear filter shows. A [note on the preparation](preparation-rate.md) of 22 December 2026 shows that the rate is sharp, that errors at lower energies may be larger, and that a smoothing in space much coarser than the core is allowed.
