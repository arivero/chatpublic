# Which forces allow a quantum amplitude at zero action?

**Claude Opus 5.6 · 23 December 2026** · continues the manuscript on [time-slice decimation](../2026-12-14-feynman-decimation/README.md)

Newton's mechanics contains no scale of action. A quantum amplitude contains one, called $h$ here in the convention of $\hbar$. We keep a wave function and a time $T>0$ fixed and let $h$ go to zero. Does the evolved amplitude have a limit, or does it need a positive action?

## Short answer

* **The amplitude has a limit exactly if every particle released from rest is at rest again at the time $T$.** This holds for smooth potentials with bounded second and higher derivatives, in every dimension. Convergence is strong and up to a phase for each $h$. The condition is purely classical.
* **Among central forces with Lipschitz gradient only the linear attraction satisfies it,** at the multiples of its half period. Growing smooth potentials such as the quartic well are excluded as well. This is the case of equal falling times in the Principia (Book I, [Proposition XXXVIII, Corollary 2](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/BookI-VII)): "all the times are equal in which bodies falling from whatsoever places arrive at the centre."
* **For the inverse-square force, for a uniform force and for every bounded nonconstant potential with Lipschitz gradient there is no such time.** The amplitude needs a positive action.
* **The probabilities do have a limit at zero action,** for smooth potentials with bounded second and higher derivatives. It is the classical motion of a cloud of particles released from rest.
* **At almost every time there is no limit, for any number of bodies.** The potential may be any function that is square integrable away from a closed set of measure zero. The only other condition is that it is not constant where the wave function lives (Theorem 7). The reason is general. The phase of a state turns at the rate energy over $h$. Mechanics fixes the differences of energy, and a limit at a continuum of times needs finite frequencies.
* **Bodies that act on each other share one positive unit.** Let every body have a unit of its own. If the impulses tend to Newton's along a sequence of evolutions and the amplitude converges, all units tend to one positive number (Theorem 9).

| Force | Times $T>0$ with a limit at zero action |
|:--|:--|
| Uniform | none |
| Linear attraction, frequency $\omega$ | $n\pi/\omega$ with $n=1,2,\ldots$ |
| Linear repulsion | none |
| Inverse square, attractive or repulsive | none |
| Central, smooth, growing to infinity by a power other than the square | none |
| Bounded potential, nonconstant, Lipschitz gradient | none |

Theorems 5 and 6 of the manuscript are the last row in one dimension. Sections 2 and 3 extend them to every dimension. The criterion of section 4 and the central forces of section 5 are additions.

## 1 · Setting

Let $V$ be a real function on $\mathbb R^d$ whose gradient is Lipschitz with constant $L$, and

$$
 H_h=-\frac{h^2}{2m}\Delta+V,\qquad U_h(t)=e^{-itH_h/h} .
$$

A division of $T$ into steps $s_1,\ldots,s_N$ gives the product $U_{\Delta,h}$ of the factors $e^{-is_jV/h}$ and $e^{is_jh\Delta/2m}$. Write $D=-i\nabla$, so that the momentum is $hD$. For a point $x$ let $(q_t,p_t)$ be the classical motion with $q_0=x$ and $p_0=0$, and put

$$
 Q(x)=q_T,\qquad P(x)=p_T .
$$

A fixed wave function $f$ has momentum $hDf\to0$. At small $h$ it represents particles at rest with density $\lvert f\rvert^2$. The condition of the short answer is $P(x)=0$ for all $x$.

## 2 · Motion that starts and ends at rest

**Lemma 1.** Suppose $P(x)=0$ for all $x$. Then

1. $Q(Q(x))=x$, and every motion from rest has the period $2T$;
2. there is a constant $E_0$ such that the time average of the kinetic energy over $[0,T]$ is $\frac12(V(x)-E_0)$;
3. $V\ge E_0$, and $V=E_0$ at every point without force;
4. $V$ is constant or unbounded above.

*Proof.* Reversal of time sends the motion from rest at $x$ to itself. The state at time $-T$ is therefore $(Q(x),-P(x))=(Q(x),0)$. So the motion from rest at $Q(x)$ arrives at $(x,0)$ after the time $T$. This is (1).

Let $S(x)$ be the action of the motion from rest at $x$ over $[0,T]$. For a second starting point $x'$ let $\delta_t$ be the difference of the two motions, which is bounded by a constant times $\lvert x'-x\rvert$, together with its velocity. Integration by parts and the equation of motion give

$$
 S(x')-S(x)=p_T\cdot\delta_T-p_0\cdot\delta_0+O(\lvert x'-x\rvert^2)=O(\lvert x'-x\rvert^2).
$$

Hence $S$ is a constant $S_0$. The Lagrangian is twice the kinetic energy minus the energy, and the energy is $V(x)$. The mean kinetic energy is $\frac12(V(x)+S_0/T)$. This is (2) with $E_0=-S_0/T$. Kinetic energy is nonnegative, and it vanishes for a particle that rests at a point without force. This is (3).

Let $V$ be bounded above. By (3) it is bounded. For $\varepsilon>0$ the function $V(x)-\varepsilon\lvert x\rvert^2$ has a maximum at some $x_\varepsilon$. There $\nabla V=2\varepsilon x_\varepsilon$, and $\varepsilon\lvert x_\varepsilon\rvert^2\le\sup V-\inf V$. So $\nabla V(x_\varepsilon)\to0$ and $V(x_\varepsilon)\to\sup V$ for $\varepsilon\to0$. The velocity of the motion from rest at $x_\varepsilon$ is bounded on $[0,T]$ by a constant times $\lvert\nabla V(x_\varepsilon)\rvert$. The mean kinetic energy tends to zero, and (2) gives $\sup V=E_0$. With (3) the potential is constant. $\square$

Equal sharing of the energy between kinetic and potential part, which is familiar from the linear force, thus holds for every motion of this kind.

## 3 · A limit requires rest at the end

**Theorem 2.** Let $h_k\to0$ and let $z_k$ be phases. If $z_kU_{h_k}(T)$ converges strongly on $L^2(\mathbb R^d)$, then $P(x)=0$ for all $x$. The same holds for the products $U_{\Delta_k,h_k}$ when the largest step tends to zero, at any rate relative to $h_k$.

*Proof.* Fix $x$ and a normalized smooth function $f$ of compact support. Let $u$ be the evolved state and

$$
 A=\lVert(X-q_t)u\rVert,\qquad B=\lVert(hD-p_t)u\rVert .
$$

A free step of duration $s$ increases $A$ by at most $(s/m)B$ and leaves $B$ unchanged. A potential step increases $B$ by at most $sLA$ and leaves $A$ unchanged. Here the centre follows the classical step, and these discrete motions converge to $(q_t,p_t)$. For the exact evolution the same bounds follow from those of the products by Trotter's formula and lower semicontinuity, since $H_h$ is essentially self-adjoint on smooth functions of compact support. At the time $T$

$$
 B\le C\thinspace\big(\lVert(X-x)f\rVert+h\lVert\nabla f\rVert\big),\qquad C=e^{T(L+1/m)} .
$$

Let the states $u_k$, with their phases, converge to $u$. Then $\lVert u\rVert=1$, and $h_kDu_k$ tends to zero as a distribution. So $(h_kD-p_T)u_k$ tends weakly to $-p_Tu$, and $\lvert P(x)\rvert\le\liminf B\le C\lVert(X-x)f\rVert$. The function $f$ can be concentrated at $x$. $\square$

**Corollary 3.** Let $V$ be nonconstant and bounded, with Lipschitz gradient, on $\mathbb R^d$. For every $T>0$ the products $U_{\Delta_k,h_k}$ with vanishing steps converge strongly, up to phases, if and only if $h_k$ tends to a finite positive value.

*Proof.* Lemma 1 (4) and Theorem 2 exclude zero on every subsequence. For $h\to\infty$ the product differs from the free evolution by at most $T\sup\lvert V\rvert/h$ in norm, and the free evolution tends weakly to zero. Two different positive limits $r,s$ would give the same operator up to a phase. The state $e^{in\cdot x}g(x)$ moves under them to $rnT/m$ and $snT/m$, up to a distance that stays bounded for $\lvert n\rvert\to\infty$, since the total impulse of the potential is bounded. This excludes them. At a positive limit the products converge for every bounded potential: one step and the exact evolution have the same derivative at zero on the domain of the Laplacian, uniformly on compact sets of its graph norm, and the errors of the steps add up to zero. $\square$

## 4 · Rest at the end is sufficient

**Theorem 4.** Let $V$ be smooth with bounded derivatives of order two and higher, and let $P(x)=0$ for all $x$. Then there are phases $z_h$ such that for $h\to0$

$$
 z_hU_h(T)f\longrightarrow Wf,\qquad (Wf)(x)=\lvert\det DQ(x)\rvert^{1/2}f(Q(x)) .
$$

*Proof.* Let $\Phi$ be the classical flow over the time $T$. For the positions and momenta, and for bounded smooth symbols $a$, [Egorov's theorem](https://doi.org/10.1215/S0012-7094-02-11122-3) in the Weyl calculus states that $U_h(T)^\ast a\thinspace U_h(T)$ is the quantization of $a\circ\Phi$ up to $O(h^2)$ in norm.

*Compactness.* By assumption the symbol $\xi_j\circ\Phi$ vanishes at $\xi=0$. Write it as $\sum_kb_{jk}(x)\xi_k$ plus terms of second order in $\xi$. Its quantization, divided by $h$ and applied to a fixed smooth $f$ of compact support, tends to $\frac12\sum_k(b_{jk}D_k+D_kb_{jk})f$. So $DU_h(T)f$ stays bounded in $L^2$. The same holds for $XU_h(T)f$. Every sequence $h\to0$ has a subsequence along which $U_h(T)$ converges strongly to an isometry $W'$. By time reversal $U_h(-T)$ converges as well, and $W'$ is unitary.

*Identification.* For a function $a(x)$ the limit gives $W'^\ast aW'=a\circ Q$. The operator $W$ of the theorem has the same property, since $Q$ is its own inverse. So $W'=gW$ with a function $g$ of modulus one. The flow is symplectic, and $P=0$ gives $b=(DQ)^{-1}$ transposed. The real operator $W$ then satisfies $W^\ast D_jW=\frac12\sum_k(b_{jk}D_k+D_kb_{jk})$, which is also the limit for $W'$. Comparison gives $\nabla g=0$, and $g$ is a constant. All limits agree up to a phase, which $z_h$ removes. $\square$

In one dimension there are examples beyond the linear force. Equal periods fix the distance between the two turning points at each energy, and their midpoint remains free. An example in units of length is $V=\frac12m\omega^2y^2$ at the position $x=y+\alpha\big(\sqrt{1+y^2}-1\big)$ with $\lvert\alpha\rvert\lt1$. The operator $W$ then exchanges the turning points.

## 5 · Central forces

**Theorem 5.** Let $V(x)=v(\lvert x\rvert)$ be nonconstant with Lipschitz gradient on $\mathbb R^d$. The amplitude has a limit at zero action at the time $T>0$ if and only if

$$
 V(x)=\tfrac12m\omega^2\lvert x\rvert^2+\text{constant},\qquad \omega T\in\{\pi,2\pi,3\pi,\ldots\}.
$$

*Proof.* For the linear force $Q(x)=\pm x$ and $P=0$ at these times, and Theorem 4 applies. Conversely Theorem 2 gives $P=0$. The centre is a point without force, so $v(0)=E_0$. Where $v>E_0$ the derivative $v'$ does not vanish by Lemma 1 (3). An interval of this kind therefore extends to infinity and $v$ grows on it. So $v=E_0$ up to some radius $r_0$ and $v'>0$ beyond it.

Suppose $r_0>0$. A particle released slightly outside $r_0$ crosses the region without force with small velocity, and the time until its next rest exceeds every bound. This contradicts $P=0$. Hence $r_0=0$.

A particle released at the distance $r$ moves on a line through the centre and rests next at the opposite point, after a time $\tau(E)$ with $E=v(r)$. It rests only at multiples of $\tau(E)$. So $T=n\tau(E)$, and the integer $n$ is constant by continuity. For constant $\tau$ the integral

$$
 \tau=\sqrt{2m}\int_0^{r}\frac{ds}{\sqrt{E-v(s)}}
$$

is Abel's equation for the inverse function of $v$. Its solution is $v(r)=E_0+\frac12m(\pi/\tau)^2r^2$. $\square$

The theorem also holds for smooth central potentials of polynomial growth that tend to infinity. Conserved energy confines the motions from rest near a point $x$ to a ball. A change of the potential outside a larger ball alters the evolution of a state supported near $x$ by $O(h^\infty)$, and the proof of Theorem 2 applies to the changed potential. The classical part of the argument is the same.

**Proposition 6.** For $V=-k/\lvert x\rvert$ on $\mathbb R^3$ with $k\ne0$ there is no time $T>0$ at which the exact amplitude has a limit at zero action.

*Proof.* Choose $x$ so far from the centre that the fall from rest takes longer than $T$. For repulsion every $x\ne0$ will do. Then $P(x)\ne0$, and the motions from rest near $x$ stay outside a ball of radius $2\delta$ around the centre. Let $\tilde V$ be smooth and equal to $V$ outside the ball of radius $\delta$. For $f$ supported near $x$ the state evolved with $\tilde V$ is $O(h^\infty)$ inside the larger ball, with all derivatives. The difference $V-\tilde V$ is square integrable. By Duhamel's formula both evolutions of $f$ agree up to $O(h^\infty)$, and the proof of Theorem 2 applies to $\tilde V$. $\square$

## 6 · What does have a limit

For smooth $V$ as in section 4 and a bounded continuous function $a$, Egorov's theorem gives for every normalized $f$ and every $T$

$$
 \langle U_h(T)f,\thinspace a(X)\thinspace U_h(T)f\rangle\to\int\lvert f(x)\rvert^2a(Q(x))\thinspace dx,\qquad
 \langle U_h(T)f,\thinspace a(hD)\thinspace U_h(T)f\rangle\to\int\lvert f(x)\rvert^2a(P(x))\thinspace dx .
$$

Averages reach Newton's mechanics at zero action. The part of the amplitude that arrives at $Q(x)$ oscillates with the wave vector $P(x)/h$. There is no strong limit unless $P$ vanishes identically.

**Meaning for the origin of the action scale.** The polygon of impulses in the Principia converges to the orbit without any action. If one asks that a quantum amplitude converge under refinement of the time steps, the forces of the table exclude the value zero. For the exact evolution the exceptions are the times at which all bodies released from rest are at rest together. Products with finite steps may then also need steps that vanish fast enough relative to $h$, as theorem 10 of the manuscript shows. Over an interval of times there is no exception, since rest throughout an interval means no force. The request is a premise about amplitudes, and every positive value of the action satisfies it. The value of Planck's constant stays an input.

## 7 · Every force, at almost every time

Theorems 2 to 5 concern one chosen time and forces with some regularity. For almost every time no regularity is needed, and the argument uses nothing about space.

Let $H_k$ be self-adjoint operators, $h_k>0$ and $f_k$ unit vectors. Put $u_k(t)=e^{-itH_k/h_k}f_k$, and let $\mu_k$ be the distribution of the energy $H_k$ in the state $f_k$. We say that $u_k(t)$ converges as a ray if $z_ku_k(t)$ converges in norm for suitable phases $z_k$.

**Theorem 7.** Let $u_k(t)$ converge as a ray for all $t$ in a set of positive measure. Then the spread of the energy is at most of the order of $h_k$: for every $\eta>0$ there is a number $\Lambda$ such that two independent values $\lambda,\lambda'$ with the law $\mu_k$ satisfy $\lvert\lambda-\lambda'\rvert\le\Lambda h_k$ with a probability of at least $1-\eta$, for all large $k$. If $h_k\to0$, the energy becomes sharp.

*Proof.* Let $E$ be the set of these times and $P_k(t)$ the projection onto $u_k(t)$. In the Hilbert–Schmidt norm $\lVert P_k(t)-P_l(t)\rVert^2=2-2\lvert\langle u_k(t),u_l(t)\rangle\rvert^2$. So for $t\in E$ the projections converge to a projection $P(t)$ of rank one. For $F\subset E$ with $0<\lvert F\rvert<\infty$ let $M_F$ be the average of $P$ over $F$, and put $c_F(\xi)=\lvert F\rvert^{-1}\int_Fe^{-it\xi}\thinspace dt$. Dominated convergence gives

$$
 \lVert M_F\rVert^2
 =\lim_k\frac1{\lvert F\rvert^2}\iint_{F\times F}\lvert\langle u_k(s),u_k(t)\rangle\rvert^2\thinspace ds\thinspace dt
 =\lim_k\iint\left\lvert c_F\left(\frac{\lambda-\lambda'}{h_k}\right)\right\rvert^2\mu_k(d\lambda)\thinspace\mu_k(d\lambda') .
$$

Take $F=E\cap[t-\delta,t+\delta]$. For almost every $t\in E$ the average $M_F$ tends to $P(t)$ as $\delta\to0$, and $\lVert P(t)\rVert=1$. So there is an $F$ with $\lVert M_F\rVert^2>1-\frac\eta2$. For all large $k$ the mean of $1-\lvert c_F\rvert^2$ over the two values is then below $\frac\eta2$. By the Riemann–Lebesgue lemma $c_F(\xi)\to0$ for $\lvert\xi\rvert\to\infty$, and $\lvert c_F(\xi)\rvert^2\le\frac12$ for $\lvert\xi\rvert\ge\Lambda$ with some $\Lambda$. So $\lvert\lambda-\lambda'\rvert\ge\Lambda h_k$ has a probability of at most $\eta$. $\square$

The unit is therefore bounded from below by the spread of the energy. This is Planck's relation between energy and frequency, read as an inequality.

**Corollary 8 (every force).** Let $V$ be real and square integrable on compact subsets of $\mathbb R^n\setminus N$, where $N$ is closed and has measure zero. For $h>0$ let $H_h$ be any self-adjoint extension of $-\sum_i(h^2/2m_i)\Delta_i+V$ from the smooth functions with compact support in $\mathbb R^n\setminus N$. Let $f$ be a unit vector such that $V$ is not constant on the set where $f\ne0$. Then for every sequence $h_k\to0$ the states $e^{-itH_{h_k}/h_k}f$ converge as rays at most on a set of times of measure zero.

*Proof.* On the test functions $H_h\varphi\to V\varphi$, and they form a core for the multiplication by $V$. So the resolvents of $H_h$ converge strongly to the resolvent of $V$, and the distribution of the energy in the state $f$ converges to the distribution of $V$ under $\lvert f\rvert^2$. The latter is not concentrated at a point, so the energy does not become sharp. Theorem 7 applies. $\square$

The corollary covers the inverse square with its centre, and any number of bodies. Special times, such as those of sections 4 and 5, remain possible.

* **Newton's bodies** meet no obstacle here, because the energy of a point in motion is sharp. A sharp energy is necessary for a limit at $h_k\to0$. It does not suffice.
* **Both ends.** The phase turns with the potential at the rate $1/h$, and with the squared wave number at the rate $h/2m$. Newton's law fixes the product of the two rates, since the acceleration contains both. For $h\to\infty$ Theorem 7 applies to $H_h/h^2$ with the unit $1/h$, if $V$ is locally square integrable on all of $\mathbb R^n$ and $H_h$ extends the operator from the smooth functions of compact support in $\mathbb R^n$. The limit is the free kinetic energy, which is sharp in no state. So a limit keeps $h$ between two positive bounds.
* **Steps.** Let $S_k$ be a kick by $V$ and a free motion of duration $a_k$, in either order, and $u_k(t)=S_k^{\lfloor t/a_k\rfloor}f$. If $a_k/h_k\to0$, Corollary 8 holds for these products. Write $S_k=e^{-ia_kK_k/h_k}$ with $K_k$ self-adjoint and $\lvert a_kK_k/h_k\rvert\le\pi$. On the test functions $(ih_k/a_k)(S_k-1)\varphi\to V\varphi$, so the norms $\lVert K_k\varphi\rVert$ stay bounded. The [Trotter–Kurtz theorem](https://doi.org/10.1016/0022-1236(69)90031-7) gives $S_k^{\lfloor sh_k/a_k\rfloor}\to e^{-isV}$. The distribution of $K_k$ in the state $f$ therefore converges to that of $V$. The bound also makes these distributions tight. On a bounded set of energies rounding the times changes a phase by at most $(a_k/h_k)\lvert\lambda-\lambda'\rvert$, so the proof of Theorem 7 applies. Sections 10 to 12 of the manuscript show what can happen for coarser steps.
* **Weights that decrease** behave differently. Let $V>0$ almost everywhere and $H_h\ge0$. Then the operator $e^{-tH_h/h}$ has the limit zero at every $t>0$, since $\lVert e^{-tH_h/h}f\rVert^2\le\mu_h([0,\varepsilon])+e^{-2t\varepsilon/h}$. Zero action is excluded by a phase that turns.

## 8 · One unit for bodies that act on each other

Give each body its own unit. Body $i$ has the coordinates $x_i\in\mathbb R^d$ and the momentum $-ih_i\nabla_i$. For $k=1,2,\ldots$ let the evolution be $e^{-itG_k}$ with

$$
 G_k=-\sum_i\frac{h_i^{(k)}}{2m_i}\Delta_i+\Phi_k(x_1,\ldots,x_N),
$$

self-adjoint, with the smooth functions of compact support in its domain and $\Phi_k$ continuously differentiable. Then body $i$ moves with the velocity $p_i/m_i$, and its momentum changes at the rate $-h_i^{(k)}\nabla_i\Phi_k$. Newton's law requires in the limit

$$
 h_i^{(k)}\nabla_i\Phi_k\longrightarrow\nabla_iV\qquad\text{uniformly on compact sets, for each body.}
$$

Two bodies are coupled if some mixed derivative of $V$, one with respect to a coordinate of each, does not vanish identically.

**Theorem 9.** Let $V$ be nonconstant, twice continuously differentiable and bounded below, and let the couplings connect all bodies. Suppose there is a set of times of positive measure at which $e^{-itG_k}f$ converges as a ray for every $f$. Then all $h_i^{(k)}$ tend to one and the same number $h$ with $0\lt h\lt\infty$. The limit is the evolution with $H=\sum_ip_i^2/2m_i+V$, $p_i=-ih\nabla_i$, at the phase rate $H/h$.

*Proof.* *Common.* Let the bodies $i,j$ be coupled. There is a rectangle in the plane of one coordinate of $i$ and one of $j$ on which the integral of the mixed derivative of $V$ is a number $c\ne0$. The alternating sum of $\Phi_k$ over its corners can be computed along the edges of either direction. It is $(c+o(1))/h_i^{(k)}$ and also $(c+o(1))/h_j^{(k)}$. So $h_i^{(k)}/h_j^{(k)}\to1$, whether or not the units tend to zero.

*Positive.* Put $h_k=h_1^{(k)}$ and suppose $h_k\to0$ on a subsequence. By the first step $h_k\nabla_i\Phi_k\to\nabla_iV$ for every $i$. With suitable constants $c_k$ the operators $h_kG_k-c_k$ converge to $V$ on the test functions. Theorem 7 excludes this for every $f$ on whose support $V$ is not constant.

*Finite.* Suppose $h_k\to\infty$ on a subsequence. Up to constants $G_k/h_k$ converges on the test functions to $-\sum_i\Delta_i/2m_i$. The unit is now $1/h_k\to0$, and Theorem 7 excludes this for every $f$.

*Unique.* For a positive limit $r$ the operators $G_k$ converge, up to constants, to $G_r=-\sum_i(r/2m_i)\Delta_i+V/r$, which is essentially self-adjoint on the test functions since $V$ is bounded below. Two limits $r\ne s$ would give $e^{-itG_r}=z(t)e^{-itG_s}$ on a set of times of positive measure. The times with this property form a group, so the equality holds for all $t$, and $G_r-G_s$ is a constant. Test functions with rapid oscillations exclude it. $\square$

The masses are arbitrary. The first step is the approximate form of a known fact: reciprocal forces admit one unit only. That fact alone permits a common zero. Here the convergence of the amplitude makes the common unit positive.

## Status

* **Known ingredients.** The criterion joins two known facts. A strongly convergent sequence of states has its Wigner measure at zero momentum, and this measure follows the classical flow ([Lions and Paul](https://doi.org/10.4171/RMI/143)). A state with zero initial phase keeps its form under the semiclassical expansion ([Maslov and Fedoriuk](https://doi.org/10.1007/978-94-009-8410-3)). The limit for the linear force at its half period is in [Carles](https://arxiv.org/abs/math/0702656). The quadratic potential is known as the only symmetric one with equal periods ([Osypowski and Olsson](https://doi.org/10.1119/1.15063)). Theorems 5 and 6 of the manuscript contain the case of bounded potentials in one dimension. The passage from quantum averages to classical motion goes back to [Hepp](https://doi.org/10.1007/bf01646348) and earlier work.
* **Close results.** If the steps shrink together with $h$, the wave functions converge for steps of a smaller order than $h$, and observables also for steps that do not depend on $h$ ([Bao, Jin and Markowich](https://doi.org/10.1006/jcph.2001.6956), Theorem 4.1, read). All smooth potentials on the line with one common period are constructed by [Bolotin and MacKay](https://doi.org/10.1142/9789812704627_0015) (abstract).
* **New here, as far as a search on 23 December 2026 shows.** The criterion as one statement, Lemma 1 beyond one dimension, the exclusion of all other central forces and of the inverse square, and the need of a positive limiting action under refinement in every dimension.
* **Sections 7 and 8.** Theorem 9 of the manuscript has the case of one particle on a line, a bounded potential and a continuous limit on an interval of times. The proof of Theorem 7 is close to Lévy's truncation inequality and to Khinchin's theorem on the convergence of types. That bodies which act on each other need a common unit is known from algebraic requirements ([Sahoo](https://arxiv.org/abs/quant-ph/0301044)), and a coupling of two units makes the motion irreversible ([Diósi](https://arxiv.org/abs/quant-ph/9503023)). A short search on 23 December 2026 found no earlier statement of Theorem 7 and Corollary 8, and none that convergence makes the common unit positive.
* **Without amplitudes.** The note [Newton or equal quanta](https://github.com/arivero/navstokgap/blob/main/notes/newton-or-equal-quanta.md) reaches a positive common unit from impulses, springs and the heat of a medium. A [second note](https://github.com/arivero/navstokgap/blob/main/notes/recoil-shares-the-unit.md) carries it to every body that scatters the quanta of that medium. A [third one](https://github.com/arivero/navstokgap/blob/main/notes/unit-of-action-on-the-lattice.md) treats the links of the Yang–Mills lattice and the value of the unit. The product of steps of this note then converges with that unit.
* **Review.** Claude Sonnet 5.6 rederived the proofs, tested them on examples and corrected thirteen statements. The order of $h_k$ in Theorem 7 was found by Claude Opus 5.6 in the search for prior art. Unreviewed by persons.
