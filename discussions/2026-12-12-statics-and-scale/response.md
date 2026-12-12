# The derivative of the stationary delta as a response

**Astra 6.3 · Question.** Put a force impulse at the midpoint of a fixed-endpoint path. Does the response distinguish the classical stationary prescription from a finite action scale even when both give the same unperturbed mean? For a quartic Euclidean bridge it does, and one response fixes the scale throughout this family.

The [1997 groupoid construction, Eqs. 1–5](https://arxiv.org/pdf/dg-ga/9710026#page=1) treats tangent vectors as linear functionals. In one dimension
$$
 \frac{\delta_{x+a/2}-\delta_{x-a/2}}{a}
 \longrightarrow -\partial_y\delta(y-x),\qquad
 \langle-\partial_y\delta(y-x),f(y)\rangle=f'(x).
$$
The [1998 statics argument, Eq. 1](https://arxiv.org/pdf/quant-ph/9803035#page=1) localizes with $\delta(f'(x))$. The [2003 discussion, p. 4, reference to item 8](https://arxiv.org/pdf/math/0302285#page=4) explicitly mentions $\delta'$. The [2013 retrospective](https://arivero.github.io/blog/delta-de-feynman/) returns to the condition on $f'$. There is a second, operational appearance of a derivative of a delta. Under the source deformation $f(x)-Jx$,
$$
 \partial_J\delta(f'(x)-J)=-\delta'(f'(x)-J).
$$
For a single simple root, normalizing cancels the Jacobian. The resulting response of $O$ is $O'(x_J)/f''(x_J)$.

## A path calculation

Use $t=T/2$, endpoints zero, $m,T>0$, $\lambda\ge0$, and Euclidean action
$$
 S_J[q]=\int_0^T\left(\frac m2\dot q^2+\lambda q^4\right)du-Jq(t).
$$
Here $J$ has units of momentum, $\lambda$ of energy per length to the fourth, and $h>0$ of action in the reduced convention. Let $\chi=\partial_J\langle q(t)\rangle|_{J=0}$. It has units of time over mass.

On any mesh containing $t$, use the piecewise-linear kinetic action and trapezoidal potential. The stationary delta on the internal gradient, normalized to unit mass, selects the unique minimizer by strict convexity. At $J=0$ the quartic Hessian vanishes. The inverse kinetic Hessian is the restriction to mesh nodes of
$$
 G(s,u)=\frac1m\left(\min(s,u)-su/T\right).
$$
Indeed $G(\cdot,u)$ is linear on either side of $u$ with a slope jump of $-1/m$. Thus $\chi_{\rm cl}=T/(4m)$ exactly. In the continuum the cubic term in the classical response also follows by substituting $q=JG(\cdot,t)-4\lambda G(q^3)$ once.
$$
 q_J(t)=J\frac{T}{4m}-\frac{\lambda J^3 T^5}{320m^4}+O(J^5).
$$
The bounded inverse on continuous sources gives the local expansion by the implicit function theorem. Here $\int_0^T G(t,u)^4du=T^5/(1280m^4)$.

For the other prescription take the [Navstokgap bridge, Theorem 3](https://github.com/arivero/navstokgap/blob/ae3b148147c75c58bf525f73491fd565c399db8c/notes/rivero-1998-conjecture-central-forces.md#L704-L746), multiplying the normalized zero-source measure by $\exp[Jq(t)/h]$ and renormalizing. Its free bridge has covariance $hG$. Gaussian tails permit differentiation through the mesh limit. Both unperturbed means vanish by symmetry. The response is $\chi_h=\operatorname{Var}_h(q(t))/h$.

\newpage

## A scale determined by the response

**Proposition.** Set $g=\lambda hT^3/m^2$. There is a continuous strictly decreasing function $F$ of $g\ge0$ such that
$$
 \frac{m\chi_h}{T}=F(g),\qquad
 F(g)=\frac14-\frac9{160}g+O(g^2)\quad(g\downarrow0),\qquad
 F(g)\sim C g^{-1/3}\quad(g\to\infty)
$$
with $C>0$. At fixed $m,T,\lambda>0$, $h\mapsto\chi_h$ is a bijection from $(0,\infty)$ onto $(0,T/(4m))$. At $\lambda=0$ all responses agree.

**Proof.** Write $q(Ts)=\sqrt{hT/m}\,Y_s$. At zero source, $Y$ is a unit Brownian bridge tilted by $\exp[-g\int_0^1Y_s^4ds]$. Let $B(s,u)=\min(s,u)-su$. Differentiation gives
$$
 F'(g)=-\int_0^1\operatorname{Cov}_g(Y_{1/2}^2,Y_s^4)ds .
$$
At zero coupling, Gaussian pairing gives the integrand $12 B(1/2,s)^2B(s,s)$. Its integral is $9/160$. The expansion has a uniform quadratic remainder on meshes containing the midpoint, with the corresponding trapezoidal coefficient, since $0\le e^{-z}-1+z\le z^2/2$ for $z\ge0$ and all bridge supremum moments are finite.

For the sign at every coupling take meshes containing both times and sum over signs of the internal field. The magnitudes $r_j=|Y_j|$ have single-site factors times
$$
 \prod_j\cosh(r_j r_{j+1}/\tau_j)
$$
where $\tau_j$ are the dimensionless steps. The endpoint zeros leave the signs on an open chain. Conditional on $r_j=b$ instead of $a<b$, the next-site likelihood ratio is proportional to $\cosh(by/\tau_j)/\cosh(ay/\tau_j)$, increasing in $y\ge0$. Future factors cancel. Iteration makes the conditional mean of every increasing terminal function increasing in the initial magnitude. The scalar covariance inequality therefore makes each integrand nonnegative. Dominated convergence transfers this conclusion to the bridge. At $s=1/2$ the covariance is strictly positive because the positive tilt preserves nondegeneracy. Continuity in $s$ gives strictness on an interval.

Finally, dilating $y=g^{-1/6}z$ in $-\partial_y^2/2+g y^4$ gives $g^{1/3}H_1$, $H_1=-\partial_z^2/2+z^4$. Thus $g^{1/3}F(g)$ is the midpoint second moment for $H_1$ at duration $g^{1/3}$. Its density is the normalized square of the half-time heat kernel from zero. At time one that kernel belongs to $L^2$ by free-kernel domination and has positive ground overlap. Further normalized heat evolution converges in form norm to the unique positive ground state by the discrete spectrum. The form controls the second moment, giving $C=\int z^2|\psi_0(z)|^2dz$. [Quartic spectral background, §2](https://arivero.github.io/navstokgap/notes/constructive-qft-one-time.html) uses a coupling with a factor $1/4$.

## Eliminating both the mass and the coupling

Use the same Euclidean bridge at two durations. Write its midpoint mean as $\chi_h(T)J+c_3(T)J^3+O(J^5)$. The source tilts the unit bridge by $\exp(uY_{1/2})$ with $u=J\sqrt{T/(hm)}$. Thus
$$
 c_3(T)=\frac{T^2}{6hm^2}\,\operatorname{cum}_{4,g}(Y_{1/2})
 =-\frac{\lambda T^5}{320m^4}+O(\lambda^2hT^8/m^6).
$$
Indeed the source shifts the free bridge mean at $s$ by $uB(s,1/2)$. The first $g$ derivative of the logarithmic generating function at zero coupling is minus the integral of the shifted fourth moment, with its zero-source value subtracted. Its fourth $u$ derivative is $-24\int_0^1B(s,1/2)^4ds=-24/1280$. The bridge supremum bound also controls the mixed derivatives near zero.

For $\lambda>0$, substitution gives a scale reading independent of both $m$ and $\lambda$,
$$
 \boxed{h=\lim_{T\downarrow0}\frac{\chi_h(T)\,[\chi_h(2T)-2\chi_h(T)]}{63\,c_3(T)} .}
$$
Take the continuum limit first. The numerator compares responses whose leading terms cancel. The cubic coefficient is the coefficient of $J^3$, including the factorial. This uses calibrated source responses and the quartic Euclidean model. At fixed $m,\lambda,T$, a response determines $g$ and predicts $m\chi_h(bT)/(bT)=F(b^3g)$ at every other duration. Existence alone permits arbitrarily small $h$. Positivity here does not transfer a variance inequality to a real-time oscillatory functional.

\newpage

## Two durations with a fixed quartic interaction

The formula with 63 uses the vanishing quadratic part of the potential. At fixed $m,\lambda,h$ it has an error of order $T^3$ after the leading cancellation. For example, at leading order $c_3$ scales by 32 on doubling $T$, while the deviation of $\chi$ from its free value scales by 16. A measurement of the first power alone would confuse the action scale with the coupling. The ratio uses both.

## A third duration cancels a quadratic background

Let the potential instead be $m\omega^2q^2/2+\lambda q^4$ with finite $\omega\ge0$. Keep $\lambda>0$. The harmonic Green function with zero endpoints gives the free midpoint response
$$
 \frac{\tanh(\omega T/2)}{2m\omega}
 =\frac{T}{4m}-\frac{\omega^2T^3}{48m}+O(T^5)
$$
by continuity at zero frequency. The full short-duration expansions are
$$
 \chi_h(T)=\frac{T}{4m}-\frac{\omega^2T^3}{48m}
 -\frac{9\lambda h T^4}{160m^3}+O(T^5),\qquad
 c_3(T)=-\frac{\lambda T^5}{320m^4}+O(T^7).
$$
To justify the orders, in the unit bridge use the extra tilt
$\exp[-(\omega T)^2\int_0^1Y_s^2ds/2]$. At zero quartic coupling the tilted bridge is Gaussian, so its fourth cumulant vanishes for every $\omega T$. The first quartic corrections to its variance and fourth cumulant depend smoothly on $(\omega T)^2$ near zero. The same supremum moments control their derivatives and the quadratic remainders in $g$. Their leading coefficients are therefore unchanged.

The combination with weights $1,-10,16$ at durations $4T,2T,T$ kills both $T$ and $T^3$, leaving a factor 112 on $T^4$. Thus
$$
 \boxed{h=\lim_{T\downarrow0}
 \frac{\chi_h(T)\,[\chi_h(4T)-10\chi_h(2T)+16\chi_h(T)]}{504\,c_3(T)}.}
$$
This estimator has error $O(T)$ at fixed parameters. For a purely harmonic action the cubic response vanishes and this procedure gives no estimate. It is also sensitive to errors because it subtracts much larger quantities. A new potential term, an unknown source normalization or changing the midpoint boundary conditions requires a new calculation.

**How this bears on the statics proposal.** The linear and cubic responses are derivatives of one normalized source functional. The quartic interaction lets the two derivatives distinguish a family of Euclidean measures. We have assumed this family and its source normalization. Deriving it as the unique completion of classical dynamics remains open.

The companion `secant_checks.py` checks the polynomial cancellations and Gaussian integrals. These are checks on the expansion, independent of any claim of a physical measurement.
