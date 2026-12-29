# What survives refinement of a rotation algebra?

Consider two reversible operations $U,V$ with a measurable relative phase between the two orders. Write $e(x)=\exp(2\pi i x)$ and impose

$$
UV=e(\theta)VU,\qquad W_{m,n}=U^m V^n .
$$

We take $A_\theta$ to be the universal unital $C^*$-algebra of this pair. A finite clock and shift at a rational angle give one representation. Passing to one irreducible representation fixes the values of the central observables and can change the answer to a refinement question.

The [divisibility calculation](https://github.com/arivero/chatpublic/issues/37#issuecomment-8195285703) concerns the same integer Fourier labels at different angles. Here we also intersect **operator subalgebras at a single angle**, and ask whether a physical state can follow arbitrarily fine roots. A fixed finite clock, a fixed central eigenstate and a fixed Fourier lattice each impose a different restriction. A controlled oscillator permits all subdivisions at bounded mean energy when the state has spread in the central observables.

## Intersections in one rotation algebra

For $u=(m,n)$ and $v=(a,b)$ the product and group commutator are

$$
W_uW_v=e(-\theta na)W_{u+v},\qquad
W_uW_vW_u^*W_v^*=e(\theta\det[u,v])I .
$$

The first formula is twisted convolution on the discrete group $\mathbb Z^2$. Equivalently, take the transformation groupoid of the circle rotation, with $U$ its coordinate function and $Vf(U)V^*=f(e(-\theta)U)$. At $\theta=p/q$ in lowest terms the rotation returns in $q$ steps and invariant functions depend on $U^q$. These two facts give the central modes $q\mathbb Z^2$. At irrational $\theta$ only constants are central. More directly, conjugation by $U,V$ tests $\theta n,\theta m\in\mathbb Z$ on each coefficient.

The canonical trace is $\tau(W_u)=\mathbf 1_{u=0}$. Averaging the action $\gamma_{z,w}(U,V)=(zU,wV)$ of the gauge torus gives $\tau(\cdot)I$, hence the trace is faithful. Fourier reconstruction below follows by taking the two ordinary Fejér means of this norm-continuous action on each element.

Let $M$ have integer columns $u,v$ and nonzero determinant $D$. Sending the two generators to $W_u,W_v$ embeds $A_{D\theta}$ into $A_\theta$. Indeed the map preserves the canonical trace by injectivity of $M$ on labels. Its image $B_M$ is the fixed algebra of the finite gauge subgroup

$$
K_M=\{(z,w)\in\mathbb T^2:z^m w^n=1
                 \text{ for all }(m,n)\in M\mathbb Z^2\}.
$$

The average over $K_M$ keeps exactly the Fourier coefficients in $M\mathbb Z^2$. For [Smith factors](https://math.mit.edu/~rstan/papers/snf_survey.pdf) $s_1\mid s_2$ of $M$, this group is isomorphic to $\mathbb Z/s_1\oplus\mathbb Z/s_2$. In particular

$$
\boxed{\displaystyle
\bigcap_{\operatorname{Smith}(M)=(s_1,s_2)} B_M
 = C^*(U^{s_2},V^{s_2})\simeq A_{s_2^2\theta}.}
$$

Every image lattice contains $s_2\mathbb Z^2$. Taking the two diagonal orders of $s_1,s_2$ already gives exactly that intersection. The Fourier projections commute, so their common range gives the claimed equality for the completed algebras. For all $|\det M|=r$ the same argument gives $C^*(U^r,V^r)$, using $(1,r)$ and $(r,1)$. Thus $W_{m,n}$ belongs to every index-$r$ image precisely when $r\mid g$, where $g=\gcd(|m|,|n|)$ for a nonzero label.

This tests the same Smith data that enter [Paper III, Matrices and determinantal ideals](full/Connes_tensor_geometry_full.tex#L464-L487). With a fixed normalization $c>0$, the local matrix character at a prime $p$ is $\sum_{j=1}^2 p^{-cs v_p(s_j)}$. Its derivative at $s=0^+$ is $-c\log(p)\,[v_p(s_1)+v_p(s_2)]$. For example $(p,p)$ and $(1,p^2)$ have equal determinant magnitude and equal derivative. The first intersection contains $U^p$. In the second, the first nonconstant positive power along that axis is $U^{p^2}$. The full local matrix character distinguishes them as well. The matrix here specifies an inclusion of Fourier lattices. It does not specify a Hamiltonian.

## Fixing the labels while varying the angle

There is a common algebra in which $UV=ZVU$ with $Z$ a central unitary. Evaluating $Z=e(\theta)$ gives the [continuous field of the discrete Heisenberg group](https://arxiv.org/pdf/math/0201093#page=2). Across fibres we compare **labels**. For finitely many reduced rational angles the common central labels are $\operatorname{lcm}(q_1,\ldots,q_j)\mathbb Z^2$. The full circle leaves just zero. Conversely, for a fixed nonzero $u$ the angles of centrality are exactly $g\theta\in\mathbb Z$. Their reduced denominators are all the divisors of $g$.

The integer $D=\det[u,v]$ is the oriented intersection number of the corresponding cycles on the ordinary torus, counting winding multiplicities. At one rational angle the commutator sees $D$ modulo $q$. Across the angle circle its winding is $D$. No continuous scalar choice of an $r$th root over that whole circle exists unless $r\mid D$, by multiplication of winding numbers. On fixed modes one can also recover $D$ locally,

$$
\left\|\frac{[W_u,W_v]}{2\pi i\theta}-D W_{u+v}\right\|
 =\left|\frac{e(-\theta na)-e(-\theta bm)}{2\pi i\theta}-D\right|
 \longrightarrow 0 .
$$

This comparison inside each fibre is the Fourier calculation behind [strict deformation of the torus](https://math.berkeley.edu/~rieffel/papers/deformation.pdf). The estimate need not hold for labels growing with $1/\theta$. There is also a change of arithmetic information in taking the derivative. For $\zeta=e(1/p^s)$ take the two commutators with the generators, which give the ideal $(1-\zeta^m,1-\zeta^n)$ up to units. Divide by $1-\zeta$. For $\nu=v_p(g)<s$ the [cyclotomic calculation](winding-and-restriction.md#L98-L155) gives normalized valuation $(p^\nu-1)/\varphi(p^s)\to0$. The ordinary complex limit of the two quotients gives the integer pair $(m,n)$ with valuation $\nu$. These are different limiting operations.

Monomial substitutions preserving the law at **each** angle satisfy $e((D-1)\theta)=1$ identically, hence $D=1$. At one rational angle the weaker condition is $D\equiv1\bmod q$. For $SL_2(\mathbb Z)$ the nonzero orbits are indexed by $g$. If $am+bn=g$, the rows $(a,b),(-n/g,m/g)$ send $u$ to $(g,0)$ with determinant one. Allowing positive powers as well gives exactly divisibility of $g$. The intersection of the images of all full-rank monomial endomorphisms at just $p/q$ is scalar, by using $(1+kq,1)$ and $(1,1+kq)$ as diagonal entries for every $k\ge1$.

## Roots inside a fixed algebra

The torus action gives the [two derivations of the smooth rotation algebra](https://arxiv.org/pdf/hep-th/0101093#page=5), with $\delta_j W_u=2\pi i u_j W_u$. Thus $(2\pi i)^{-1}\tau(W_u^*\delta_j W_u)=u_j$. The same two integers are the coordinates of $[W_u]$ in $K_1(A_\theta)$ in the [basis of the two generating unitaries, Theorem 3.7](https://math.hawaii.edu/~allan/Pimsner-Voiculescu.pdf#page=21).

For any $r\ge1$ a unitary $B\in A_\theta$ with $B^r=W_u$ exists exactly when $r\mid g$. In fact $r[B]=[W_u]$ is necessary and a scalar multiple of $W_{u/r}$ suffices. If divisibility fails, then for **every** unitary $B$ and scalar phase $\lambda$,

$$
\|B^r-\lambda W_u\|=2.
$$

Distance less than two gives a logarithm of the relative unitary and hence a homotopy. The obstruction uses the full algebra. For a single matrix unitary, spectral calculus always gives roots.

For the action on observables, $(\operatorname{Ad} B)^r=\operatorname{Ad}W_u$ allows a central factor in $B^r$. At $p/q$ the center is $C^*(U^q,V^q)$, so central unitaries have windings in $q\mathbb Z^2$ by the ordinary two circle degrees. The criterion becomes $\gcd(r,q)\mid g$, since $rx\equiv u\bmod q$ is then solvable and $B=W_x$ works. At irrational angle only a scalar factor is allowed. If all automorphisms are admitted, every angle admits the continuous flow

$$
\alpha_t(W_v)=e(t\Theta\det[u,v])W_v,\qquad
\alpha_1=\operatorname{Ad}W_u,\quad \Theta\equiv\theta\pmod1 .
$$

This is a gauge action for any chosen real lift $\Theta$. Its roots need not be inner. At irrational angle even inner $r$th powers can approximate this **endpoint action** on any fixed finite list of observables. Choose integers $k$ with $(rk-1)\theta$ arbitrarily close to an integer and use $B=W_{ku}$. The formula on Fourier polynomials and isometry give pointwise norm convergence. This does not approximate the implementing unitary.

## Coherent changes of scale

Suppose both displacements are divided by $d$. For all positive integers $d,r$ require

$$
U_{rd}^r=U_d,\quad V_{rd}^r=V_d,\quad
U_dV_d=z_d V_dU_d .
$$

Then $z_{rd}^{r^2}=z_d$. Holding $z_d$ constant at every depth for one ratio $r$ requires $z_1^{r^2-1}=1$. Holding it fixed for all ratios forces $z_1=1$. Dividing just one displacement gives the power $r$ instead. For comparison, $r$ independent parallel copies of the pair have commutator $z_1^r$, while the two repeated operations $U_1^r,V_1^r$ have commutator $z_1^{r^2}$.

**Regular scalar phases.** Compatibility and $z_d\to1$ as $d\to\infty$ are equivalent to

$$
z_d=e(\Theta/d^2)
$$

for a unique real $\Theta$ determined by the **whole family**. Choose principal lifts $\beta_d\to0$. Eventually $4\beta_{2d}-\beta_d$ is an integer of magnitude less than one, so $4^j\beta_{2^j}$ stabilizes at some $\Theta$. For each fixed $d$, $d^2\beta_{d2^j}-\beta_{2^j}$ also vanishes for all sufficiently large $j$. Powering back gives the formula at $d$. Uniqueness follows since $(\Theta-\Theta')/d^2$ cannot be a nonzero integer for large $d$. On a single geometric tower the same proof uses its fixed ratio. The result concerns commutator phases. The coarse phase alone leaves $\Theta$ ambiguous by any integer. Strong convergence of the two roots to the identity suffices for $z_d\to1$.

The trace-preserving embeddings $A_{\Theta/d^2}\hookrightarrow A_{\Theta/(rd)^2}$ multiply both labels by $r$. On the tower $d=b^j$, $b\ge2$, this is a [noncommutative solenoid, Theorems 3.6–3.7](https://nyjm.albany.edu/j/2018/24a-6p.pdf#page=16) with $K_1=R^2$, $R=\mathbb Z[1/b]$. On all subdivisions the direct limit is $\mathbb Q^2$ on $K_1$. The physical coordinates of a label at stage $d$ are $(m/d,n/d)$, so the consistent derivations are $\delta_j/d$. A coarse mode has unchanged physical winding coordinates even though its integral label acquires a factor $r$ at the next stage.

If changes of basis on the enlarged label module are allowed, the invariant is the ideal $xR+yR$ of a label $(x,y)$. Indeed for the real lift one can rephase $U(x)V(y)$, where $U(m/d)=U_d^m$ and $V(n/d)=V_d^n$, by $e(-\Theta xy/2)$. This gives product multiplier $e(\Theta\det[u,v]/2)$. Every $SL_2(R)$ change therefore acts on these modes, with inverse and preserved trace. The same Bézout argument sends any nonzero vector to a generator of its ideal on the first axis. Units can be absorbed by a determinant-one diagonal change. Only primes outside $b$ survive on the geometric tower. With $R=\mathbb Q$ all nonzero vectors are equivalent. A marked original lattice retains its earlier divisor test.

## The cost of closing a finite ladder

Let $D_\theta|j\rangle=e(j\theta)|j\rangle$ for $0\le j<N$. The open shift $S$ raises $j$ and kills the last mode. It satisfies $D_\theta S=e(\theta)SD_\theta$ for every $\theta$, with $S^*S=I-|N-1\rangle\langle N-1|$. Adding the wrap $T=S+\lambda|0\rangle\langle N-1|$, $|\lambda|=1$, gives a unitary and a single defect,

$$
D_\theta T-e(\theta)TD_\theta
 =\lambda(1-e(N\theta))|0\rangle\langle N-1| .
$$

For **all** pairs of $N$-dimensional unitaries the optimal operator norm error is

$$
\boxed{\displaystyle
\min_{A,B}\|AB-e(\theta)BA\|
 =2\sin\left(\frac{\pi\,\operatorname{dist}(N\theta,\mathbb Z)}{N}\right).}
$$

The principal eigenangles of $e(-\theta)ABA^*B^*$ sum to $-2\pi N\theta$ modulo $2\pi$ by the determinant. At least one has magnitude at least $2\pi\operatorname{dist}(N\theta,\mathbb Z)/N$. A cyclic pair with the nearest angle $k/N$ attains the bound. This optimizes the relation alone, with both generators free. For the related logarithmic trace obstruction see the [generalized Exel trace formula, Theorem 4.14](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/256E50605D81D875D779AE7391EBA602/S0008414X20000371a.pdf/stability_of_rotation_relations_in_calgebras.pdf#page=10).

At $\theta=\Theta/d^2$ and $N|\Theta|/d^2<1/2$ a commuting pair is optimal. Absolute error then tends to zero at fixed $N$, but the entire nonzero signal $|1-e(\Theta/d^2)|$ can be lost.

**Exact dimension.** For a coarse primitive phase $e(p/q)$ and a choice of fine scalar phase of order $L$, one needs $L/\gcd(L,d^2)=q$. Write $d=d_q d'$ with $d_q$ supported on primes dividing $q$ and $d'$ coprime to $q$. Prime by prime the smallest possible order is

$$
L_d=q\,d_q^2 .
$$

It is achieved coherently for all $d$ by $z_d=e(p h_d/L_d)$ where $h_d(d')^2\equiv1\bmod L_d$. Raising $z_{rd}$ to $r^2$ cancels the extra factors supported on $q$ and the remaining squared unit, giving $z_d$. For $q>1$ this choice fails $z_d\to1$ along $d$ coprime to $q$. A regular fixed lift $\Theta=c/q\ne0$ in lowest terms instead gives order

$$
\frac{qd^2}{\gcd(|c|,d^2)}\ \ge\ \frac{qd^2}{|c|},
$$

even for $d$ coprime to $q$.

The determinant forces the order to divide the dimension. A clock and shift of that order realize equality. Their $d$th powers decompose into [irreducible $q$-dimensional pairs](https://arxiv.org/pdf/2111.02932#page=2), and scalar rephasings of the fine generators can match one chosen coarse block. Thus the original irreducible dimension suffices exactly when $\gcd(q,d)=1$ if the fine phase may be chosen freely. In a larger space the coarse block need only reduce the powers. The roots themselves can take its states out of the block.

**A different observable.** For any diagonal time evolution $F(t)$, compare

$$
C_S(t)=\frac{\operatorname{Tr}(S^*F(t)^*SF(t))}{N-1},
\qquad
C_T(t)=\frac{\operatorname{Tr}(T^*F(t)^*TF(t))}{N}.
$$

The closed sum adds one term of modulus one, so $|C_T(t)-C_S(t)|\le2/N$ for $N\ge2$, uniformly in time. This is the first-harmonic comparison of [Navstokgap #26](https://github.com/arivero/navstokgap/issues/26) with $N=d+1$. The open ladder has integer generator $J|j\rangle=j|j\rangle$ and $[J,S]=S$. Closing it gives $[J,T]-T=-N\lambda|0\rangle\langle N-1|$. A small change in the normalized correlation can coexist with a large change in its rotation law.

## A state that obstructs regular refinement

Work on one Hilbert space with the power identities, and set $A=U_1^q$ and $B_d=V_d$ at rational coarse angle. Then

$$
A B_d=e(q\Theta/d)B_d A .
$$

If $\Theta\ne0$ and $A\psi=\lambda\psi$, then $B_d\psi$ belongs to an orthogonal eigenspace for all sufficiently large $d$. In particular $\|(B_d-I)\psi\|=\sqrt2$ for a unit vector. For just a coarse block at each depth the same proof uses $A=U_d^{dq}$ on that extension. Even a growing matrix dimension cannot supply a continuous small translation on the stipulated exact eigenstate.

There is a quantitative preparation test for $\Theta\ne0$. Suppose $\|(B_d-I)\psi\|\le C/d$ for fixed $C$, and denote expectations in $\psi$ by brackets. One may first rephase each $B_d$ to satisfy the bound, since this leaves its commutation law and variance unchanged. Center the two unitaries and apply Cauchy–Schwarz in both orders. With $\Delta A=\sqrt{1-|\langle A\rangle|^2}$ and likewise for $B_d$,

$$
|e(q\Theta/d)-1|\,|\langle B_d A\rangle|
 \le 2\Delta A\,\Delta B_d
 \le 2\Delta A\,C/d .
$$

Here $\Delta B_d$ is the minimum of $\|(B_d-zI)\psi\|$ over all complex $z$. Multiply by $d$ and use $\langle B_d A\rangle\to\langle A\rangle$, which follows from the same bound on $(B_d^*-I)\psi$. The [interference visibility](https://arxiv.org/pdf/1511.04730#page=2) of the $q$-step operation against an unchanged reference obeys

$$
\boxed{\displaystyle
|\langle U_1^q\rangle|\le
\frac{C}{\sqrt{C^2+\pi^2 q^2\Theta^2}} .}
$$

The same inequality follows by taking the small-angle limit of the [unitary uncertainty relation, Theorem 1](https://arxiv.org/pdf/0710.0723#page=4), with $\Phi=2\pi|q\Theta|/d$ for large $d$. It is a necessary condition, with no assertion about an optimizing state. The argument works for any positive integer $q$. The rational commutator picks out the first $q$ at which the operation is central in the coarse algebra.

**Finite accuracy.** Allow even the spaces and states to vary. Put $A_d=U_d^{qd}$, $B_d=V_d$ and $\varepsilon_d=\|U_d V_d-e(\Theta/d^2)V_dU_d\|$. If $|\langle A_d\rangle|\to a$ and $\Delta B_d\le C/d$, then

$$
\liminf_{d\to\infty} d^2\varepsilon_d
\ \ge\ \max\left(0,\,2\pi|\Theta|a-\frac{2C}{q}\sqrt{1-a^2}\right).
$$

Indeed moving $B_d$ past $qd$ factors costs at most $qd\varepsilon_d$ by telescoping. Thus the previous commutator inequality acquires this additive error on its right. Also $|\langle B_d A_d\rangle-\langle B_d\rangle\langle A_d\rangle|\le\Delta B_d\Delta A_d$, so $|\langle B_d A_d\rangle|\to a$. Multiplying by $d/q$ gives the result. At $a=1$ the error is at least the full leading phase signal, even with growing dimension. This test needs neither exact roots nor a specified choice of their scalar phases.

## A regular realization at fixed clock and energy scale

Use the line, $[X,P]=i\hbar I$ on Schwartz functions, $h=2\pi\hbar$, and supply a mass $M>0$, frequency $\omega>0$, pulse duration $T>0$, force $F$ and velocity $v$ with $Fv\ne0$. Let

$$
H_0=\frac{P^2}{2M}+\frac{M\omega^2 X^2}{2},\qquad
H_{\mathrm{lab}}(t)=H_0+e^{-itH_0/\hbar}G e^{itH_0/\hbar},
\qquad G\in\{\pm vP,\ \pm FX\}.
$$

Assume ideal switching and phase locking to the free oscillator, with control of both linear quadratures. The coefficients are bounded independently of subdivision. The operators are unbounded. Each instantaneous Hamiltonian is unitarily equivalent to $H_0+G$, hence bounded below by $-Mv^2/2$ or $-F^2/(2M\omega^2)$ by completing the square. On each interval the exact propagator is free evolution times the interaction-picture pulse, with the inverse free factor at the starting time. These products preserve Schwartz functions and extend by unitarity.

For interaction-picture durations $T/d$, choose $G=-FX$ and $G=vP$ respectively. Then

$$
(U_d\psi)(x)=e^{iFTx/(d\hbar)}\psi(x),\qquad
(V_d\psi)(x)=\psi(x-vT/d),\qquad
\Theta=\frac{FvT^2}{h}.
$$

These are compatible roots for every $d$ and have commutator $e(\Theta/d^2)I$. Each stage represents its rotation algebra faithfully. Arbitrary ordinary translations and modulations implement both gauge phases, so the kernel is gauge invariant and averaging a positive element of the kernel gives zero canonical trace. In particular at a rational angle the central values vary across the representation. A nonconstant multiplication phase $U_1^q$ has no normalizable eigenstate on the line.

On any unit vector of mean free energy at most $E$, the spectral theorem gives

$$
\|(V_d-I)\psi\|\le\frac{|v|T\sqrt{2ME}}{d\hbar},
\qquad
\|(U_d-I)\psi\|\le\frac{|F|T}{d\hbar}\sqrt{\frac{2E}{M\omega^2}}.
$$

During the four grouped sides the interaction-picture position and momentum offsets never exceed $|v|T$ and $|F|T$. Thus the square root of the mean free energy is bounded by $\sqrt E+|v|T\sqrt{M\omega^2/2}+|F|T/\sqrt{2M}$ throughout, independently of $d$. The first estimate supplies $C$ in the visibility test. Strong small-step convergence is compatible with $\|V_d-I\|=2$ and $\tau((V_d-I)^*(V_d-I))=2$ at every stage. The canonical trace does not model this energy-bounded preparation.

Compare a controlled loop with a freely evolving reference arm at equal elapsed time. The common free evolution cancels, leaving the group commutator as a relative phase. A single small loop lasts $4T/d$. Grouping $d$ pulses on each side gives $U_d^d V_d^d U_d^{-d}V_d^{-d}=e(\Theta)I$ in time $4T$. Repeating the small loop $d^2$ times gives that phase in time $4dT$. Grouping requires no extra switches within a side. Resolving each small loop independently would require timing and phase sensitivity increasing with depth.

The phase here measures the enclosed displacement area in units of a **supplied** $h$. The subdivisions change the area per cell. They leave $h$ fixed. In [NewtonLean #14](https://github.com/arivero/newtonlean/issues/14) a single two-state exchange admits complex unitary roots without a second Weyl generator. In [Navstokgap #26](https://github.com/arivero/navstokgap/issues/26) the trial action unit changes and the physical time is held fixed. Neither comparison supplies a closed Weyl pair in a prescribed central sector. To apply the obstruction one would have to identify both operations, test their order-dependent phase and constrain the preparation or the accessible dimension independently. Divisibility alone sets no positive lower bound on action.
