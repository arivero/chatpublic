# Winding and the cost of refinement

The same clock can be easy to halve as a matrix and impossible to halve as a pair of reversible operations. We will follow that distinction from a precessing orbit to a filled fermion sea. Keep the two integers $(12,18)$ in mind. A detector can read them as zero, as six particles, or as the obstruction to taking a fourth root.

**Starting point.** We use Hamilton's equations, complex matrices and Fourier series. We introduce the operator algebra and the index as we need them. Read through Check 4.3 for the main argument. The final variational calculation explains why a sine-Gordon profile appears.

## When does the wave come back?

Draw the ray from a fixed center through the closest point of a bound orbit. In the special-relativistic Coulomb problem the next closest approach generally lies on a different ray. How should a wave fit around an orbit that may never close?

Lorentz put this question to de Broglie about relativistic hydrogen at the [1927 Solvay meeting, printed p. 133](https://solvayinstitutes.be/wp-content/uploads/2025/10/Proceedings-Physics-1927.pdf#page=146). The orbit is a rosette. De Broglie appealed to *pseudoperiods*, times when the separate motions return arbitrarily close to their starting points. He argued that phase agreement at these near returns would give Sommerfeld's separate quantum conditions. Let us examine which phase data an orbit supplies.

On a regular invariant torus let $\chi$ be the radial angle and $\varphi$ the azimuthal angle variable, both of period $2\pi$. Their rates are $\omega_r$ and $\omega_\varphi$. An exact return after time $T$ means
$$
 T(\omega_r,\omega_\varphi)=2\pi(m,n).
$$
This tests a ratio of frequencies. If $g=\gcd(m,n)$, the orbit has traversed its primitive circuit $g$ times. For an irrational ratio there is no nonzero exact return.

Now hold time fixed and transport a scalar phase around a spatial cycle. Write $I=(J_r,L)$ for the radial and angular actions, each equal to the corresponding integral of $p\,dq$ divided by $2\pi$. With trial reduced action $a>0$, the phase factor on a cycle of winding $(m,n)$ is
$$
 \exp\!\left[\frac{2\pi i}{a}(mJ_r+nL)\right].
$$
We have set aside caustic phases and boundary twists. Single-valuedness on the whole torus tests $(1,0)$ and $(0,1)$ separately. One closed orbit tests only one linear combination. The temporal factor $e^{-iET/a}$ belongs to evolution and should be kept separate.

Even a dense orbit can miss a phase ambiguity. On the covering plane, add $\lambda(\varphi-\omega_\varphi\chi/\omega_r)$ to a phase in radians. This addition is constant along the lifted flow, for every real $\lambda$. Around a pure azimuthal turn it changes by $2\pi\lambda$. A near-return test of the phase accumulated *along the flow* cannot detect that change. The added term changes transverse derivatives, so it would change the prescribed momentum field. The point is to isolate what a test along one trajectory can establish on its own.

## The slow frequency inside a fast orbit

For a particle of mass $\mu$ in a fixed attractive potential $-\gamma/\rho$, put $b=\gamma/c$. On the regular relativistic branch $L>b$, $J_r>0$, the [radial action integral](https://arivero.github.io/navstokgap/notes/action-unit-dimensional-selection.html#sommerfeld-energies-and-quantum-coulomb-thresholds-c130) gives
$$
 Q=J_r+\sqrt{L^2-b^2},\qquad H(I)=\frac{\mu c^2 Q}{\sqrt{Q^2+b^2}} .
$$
Hamilton's equations give $\omega=\nabla_I H$. Take the ratio of its two components. The common factor $dH/dQ$ cancels, leaving
$$
 \frac{\omega_\varphi}{\omega_r}=\frac{L}{\sqrt{L^2-b^2}} .
$$
For $b=3a$ and $L=5a$ the ratio is $5/4$. The perihelion advances by $\pi/2$ per radial period. Four radial periods give five turns.

![A precessing orbit](figures/orbit.svg)

Take $J_r=5a/4$. The circuit passes the phase test since $4(5/4)+5(5)=30$. Yet the radial cycle alone gives $e^{2\pi i(5/4)}=i$.

Now supply a lattice of modes $I=a(\ell+\alpha)$, with integer vector $\ell$ and a fixed offset $\alpha$. Shifting the lattice origin by $a\alpha$ changes the actions at which we sample $H$. It cancels in the displacement $ak$ between labels $\ell$ and $\ell+k$. The signed transition frequency is
$$
 \frac{H(I+ak)-H(I)}a
 =\int_0^1 k\cdot\nabla H(I+uak)\,du .
$$
For $k=(-1,1)$ this transfers one unit from radial to angular action. As $a\to0$ at fixed $k$ and with the initial actions approaching a regular $I$, we recover $\omega_\varphi-\omega_r$, the rate of $\varphi-\chi$. At finite spacing we average that rate over an interval.

For a different limit, keep the initial and final tori fixed and send $(a,k)$ to $(a/r,rk)$ for a positive integer $r$. The energy gap stays fixed and the frequency multiplies by $r$. The old actions fit the refined lattice precisely when $(r-1)\alpha$ is integral, since the new label is $r\ell+(r-1)\alpha$. A half-unit radial shift with integral angular labels therefore allows every odd $r$. See [Bohr's correspondence argument, §3, (30)–(31)](https://www.ub.edu/hcub/hfq/sites/default/files/Bohr_1918.pdf#page=33) and the [Kepler calculation, §§1–3](https://arivero.github.io/navstokgap/notes/kepler-winding-refinement.html).

## Why a transition has two indices

Label a transition $j\to i$ by the arrow $(i,j)$. The Ritz combination rule follows by cancelling the common level,
$$
 \Omega_{ij}+\Omega_{jk}=\Omega_{ik},\qquad
 \Omega_{ij}=(E_i-E_j)/a .
$$
The arrows form the **pair groupoid**. Their matrix units $e_{ij}=|i\rangle\langle j|$ obey $e_{ij}e_{k\ell}=\delta_{jk}e_{i\ell}$. Composition requires the same intermediate state. A coincidence of two numerical frequencies cannot supply that state.

[Connes' tangent groupoid](https://arxiv.org/pdf/math/9802102v3#page=5) gives this rule a continuous limit on a smooth space. At positive deformation parameter $\varepsilon$, operator kernels compose by integrating over the common intermediate point. In a local chart keep $(x-y)/\varepsilon$ finite. At zero the two endpoints meet, tangent vectors add at one base point, and Fourier transformation turns their convolution into multiplication of classical symbols. For the secant above take $(x,y)=(I+ak,I)$ in action space. Choosing a reference action $S_0$ and setting $\varepsilon=a/S_0$ keeps the tangent coordinate $S_0 k$ fixed. Neither the arrow law nor subdivision of elapsed time fixes that scale.

A transition remembers where it started. Next we will build a finite example in which two paths to the same endpoint disagree by a phase.

## A clock that forgets how far it went

Take $N$ orthonormal states $|j\rangle$, with $j$ read modulo $N$. A shift $V$ advances the pointer. A clock $U$ records the position as a phase. Write $e(x)=\exp(2\pi i x)$ and set

$$
V|j\rangle=|j+1\rangle,\qquad
U|j\rangle=e(j/N)|j\rangle .
$$

Shift first and the clock reads $j+1$. Read first and it reads $j$. The output states differ by the same phase for every input,

$$
UV=e(1/N)VU .
$$

The phase becomes observable if the two orders are applied on coherent arms of an interferometer. In a single arm a scalar phase disappears from every expectation value.

There is a useful failure to test. Change the clock phase to $e(j/q)$ but keep the cyclic shift on $N$ states. Every interior edge has the desired factor $e(1/q)$. Across the closing edge from $N-1$ to zero the mismatch has magnitude $|1-e(N/q)|$. Closure now requires $q\mid N$.

![The price of closing a shift](figures/clock.svg)

Return to the matched clock $q=N=6$. The operation $U^{12}V^{18}$ is the identity. So is $U^6$, and so is doing nothing. We will recover a distinction between the first operation and doing nothing by keeping track of which operations give rise to these matrices.

### Check 4.1

Suppose we halve both displacements of the six-level clock. We ask for two unitaries $A,B$ with $A^2=U$, $B^2=V$ and $AB=zBA$ for a scalar $z$. Can the same six levels suffice? What dimension does the fine commutation law require?

#### Solution

Moving two copies of $A$ past two copies of $B$ makes four crossings, so $z^4=e(1/6)$. Thus $z=e((1+6k)/24)$. The numerator is coprime to 24 for every integer $k$. Taking determinants of $AB=zBA$ in dimension $d$ gives $z^d=1$, hence $24\mid d$. Take the standard clock $A$ and shift $B$ of size 24. On the six vectors

$$
\frac{|2j\rangle+|2j+12\rangle}{\sqrt{2}},\qquad 0\le j<6 ,
$$

$A^2$ has eigenvalue $e(j/6)$ and $B^2$ advances $j$ cyclically. The individual fine operations can leave this subspace.

The obstruction uses the joint commutation law. A single unitary matrix always has a square root by diagonalization.

## Two intersections that detect the same divisor

Keep the relation $UV=e(\theta)VU$ and allow all its unitary representations. The resulting algebra $A_\theta$ is called the rotation algebra or noncommutative two-torus. Start with finite sums of the modes

$$
W_u=U^m V^n,\qquad u=(m,n)^{\mathsf T},
$$

and complete in the supremum of the operator norms over the representations. At $\theta=0$ these are the ordinary Fourier modes of a two-torus. Even at $\theta=1/6$ we have imposed no relation $U^6=1$. Multiplying $U,V$ by independent scalar phases preserves their commutation law and lets us distinguish every Fourier label.

For $v=(a,c)^{\mathsf T}$ the same crossing count gives

$$
W_uW_vW_u^*W_v^*=e\big(\theta(mc-na)\big)I .
$$

The determinant $mc-na$ is the signed intersection number of the two cycles on an ordinary torus. This counts repeated traversals. At a single rational angle the phase reads only a residue of this integer.

### Vary the angle and keep the labels

A central mode commutes with both generators. Testing the two coordinate vectors in the determinant formula gives

$$
m\theta,\ n\theta\in\mathbb Z .
$$

At a reduced angle $p/q$ the central labels are $q\mathbb Z^2$. The common central labels at $1/2$ and $1/3$ are therefore $6\mathbb Z^2$. Across all angles only the zero label remains. Reverse the question and fix $u=(12,18)^{\mathsf T}$. The allowed denominators of centrality are $1,2,3,6$, precisely the divisors of $g=\gcd(12,18)=6$. We have intersected sets of labels in a common integer lattice.

![Which labels survive?](figures/lattice.svg)

### Keep the angle and vary the subalgebra

Inside a single $A_\theta$, pick two modes whose columns form an integer matrix $L$ with $|\det L|=r$. Products and adjoints of the two modes reach precisely the sublattice $L\mathbb Z^2$. Let $B_L$ be the closed algebra they generate. Every such lattice contains $r\mathbb Z^2$, by the adjugate formula. The two diagonal choices $(r,1)$ and $(1,r)$ already have intersection $r\mathbb Z^2$. Hence

$$
\bigcap_{|\det L|=r}B_L=C^*(U^r,V^r),
$$

where $C^*$ denotes the closed algebra generated by the indicated unitaries. To see why completion introduces no extra modes, average the substitutions $U\mapsto e(j/r)U$ over $j=0,\ldots,r-1$. The average keeps exactly the first exponents divisible by $r$. The corresponding average for $V$ commutes with it. Both averages are norm contractions, so the calculation on polynomials passes to the completion.

This second intersection takes place among actual observables. The mode $(12,18)$ belongs to every index-six subalgebra of this form. It fails the index-four test because 18 is not divisible by four. See [the operator intersection proof](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/torus-refinement.md#intersections-in-one-rotation-algebra) for the version with prescribed Smith factors.

## What must a root preserve?

Changing generators by an integral matrix of determinant one preserves the crossing phase for every angle. For our example, take $b=(-1,1)$ as the first row and calculate

$$
\begin{pmatrix}-1&1\\-3&2\end{pmatrix}
\binom{12}{18}=\binom{6}{0} .
$$

This changes $W_u$ into $U^6$ up to a scalar phase. In general Bézout's identity gives a row $b$ with $bu=g$. The second row $(-n/g,m/g)$ completes the matrix. The gcd is invariant because an integral inverse recovers the original labels.

Taking powers multiplies a label by the exponent. Could a complicated superposition of modes provide a fourth root of $U^6$? The answer uses a topological fact about the rotation algebra. Its group $K_1$ records continuous deformation classes of unitaries after allowing extra identity blocks. Multiplication adds classes. The [rotation-algebra calculation, Theorem 3.7](https://math.hawaii.edu/~allan/Pimsner-Voiculescu.pdf#page=21) gives two integer coordinates, with $[U]=(1,0)$ and $[V]=(0,1)$.

Thus $B^r=W_u$ implies $r[B]=u$, so $r\mid g$. Conversely $W_{u/r}$ works after a scalar rephasing whenever $r\mid g$. If divisibility fails, every unitary $B$ has $\|B^r-W_u\|=2$. Indeed distance less than two would exclude $-1$ from the spectrum of the relative unitary. Its continuous logarithm would furnish a path between the two operations. The six-dimensional clock lost this obstruction when it identified $U^6$ with the identity.

### Changing the algebra at each scale

Now divide both displacements by $r$. Supply a real number $\Theta$ with $e(\Theta)=e(\theta)$ and take

$$
U_r^r=U,\quad V_r^r=V,\quad
U_rV_r=e(\Theta/r^2)V_rU_r .
$$

The crossing count recovers the coarse phase. The coarse observation alone leaves the integer part of $\Theta$ undetermined.

At a rational coarse angle $p/q$, the operator $U^q$ is central. Prepare an exact eigenstate $\psi$ of $U^q$. Since

$$
U^q V_r=e(q\Theta/r)V_r U^q ,
$$

the vector $V_r\psi$ lies in an orthogonal eigenspace for all sufficiently large $r$ if $\Theta\ne0$. Such a prepared state cannot experience $V_r$ as a continuous small displacement, however large the Hilbert space.

Here is a physical way to change the preparation. On the line, take a momentum kick $p_0$ and a translation $x_0$, both nonzero, and put $h=2\pi\hbar$. The operators

$$
U_r=\exp(ip_0 X/(r\hbar)),\qquad
V_r=\exp(-ix_0 P/(r\hbar))
$$

satisfy all three relations with $\Theta=p_0 x_0/h$. Acting on a wavefunction shows directly that $V_r$ translates it by $x_0/r$. For a state of finite oscillator energy,

$$
\|(V_r-I)\psi\|
 \le |x_0|\|P\psi\|/(r\hbar),
$$

and the kick has the analogous estimate using $X$. The multiplication phase $U^q$ has no normalizable eigenstate here. The exact preparation assumed above has disappeared. [Phase-locked oscillator pulses](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/torus-refinement.md#a-regular-realization-at-fixed-clock-and-energy-scale) implement these operations in the interaction picture. The elementary area decreases like $r^{-2}$ with $h$ held fixed.

## Where the six particles come from

Return to the adapted coordinates in which the mode is $U^g$. To see its first winding as a particle count, use a representation in which $U$ is now the shift. On integer modes $j\in\mathbb Z$ set

$$
U|j\rangle=|j+1\rangle,\qquad
V_\beta|j\rangle=e^{i\beta-2\pi i j\theta}|j\rangle .
$$

The minus sign in the exponent preserves the original commutation law. Supply a free chiral fermion with one-particle energies $\Delta(j+1/2)$, where $\Delta>0$. Fill the negative modes $j<0$ and call the occupied projection $P_-$. The reference state is $\Omega$.

![Moving a filled sea](figures/sea.svg)

The shift $U^6$ leaves exactly six new occupied modes, $0$ through $5$. The compression $T=P_-U^6P_-$ on the negative modes is onto and kills the vectors $|-6\rangle,\ldots,|-1\rangle$. Its Fredholm index, $\dim\ker T-\dim\ker T^*$, is therefore $+6$. This sign counts a particle as positive. With a finite lower edge to the filled band there would also be six holes at that edge. The sea convention measures the upper boundary after removing the lower cutoff.

The creation operators anticommute. Up to phase the shifted vacuum is
$c^\dagger_5\cdots c^\dagger_0\Omega$. A charge-conserving laboratory needs a system supplying the six particles. Mathematically the Fock space includes all relative charge sectors. The same calculation in the other direction measures the second winding. A shift by six costs $\Delta(1/2+3/2+\cdots+11/2)=18\Delta$ because the six occupied levels must be distinct. Thus the original pair $(12,18)$ gives the same gcd as the pair $(6,0)$ in the adapted frame. The choice of frame matters physically. It specifies which angular direction the apparatus uses to order the energy levels.

### What the fermion Hamiltonian measures

Allow $M$ species and a smooth unitary $B$. Grouping terms by shift length gives $B=\sum_\ell U^\ell b_\ell(V)$, with rapidly decaying matrix coefficients. Let $\tau_M$ keep the constant Fourier coefficient and take its matrix trace divided by $M$. Define

$$
p_\ell=\int_0^{2\pi}\frac{1}{M}
 \operatorname{Tr}\big(b_\ell(e^{it})^* b_\ell(e^{it})\big)
 \frac{dt}{2\pi}.
$$

These probabilities sum to one by unitarity. A shift of length $\ell$ takes an initial mode $k$ to $k+\ell$ with matrix amplitude $b_\ell(e^{i\beta-2\pi i k\theta})$. Averaging uniformly over $\beta$ gives the same squared weight per species $p_\ell$ at every crossing.

Why do we count only crossings? The occupation matrix after acting is $B_\beta P_- B_\beta^*$, where $B_\beta$ denotes $B$ evaluated in this representation. Above the sea its diagonal gives particle probabilities. Below the sea we count empty states from the complementary matrix $B_\beta(1-P_-)B_\beta^*$. Thus positive shifts contribute particles, negative shifts contribute holes. Smoothness makes the total crossing probabilities summable, the condition for [implementation on the polarized Fock space](https://arxiv.org/pdf/math-ph/9805010#page=5).

The implementing unitary $\widehat B_\beta$ sends a creation operator $c^\dagger(f)$ to $c^\dagger(B_\beta f)$ under conjugation. A common phase rotation of all fields commutes with this substitution. Consequently it can change the implementer only by a scalar phase, by irreducibility. This phase is a character of the charge circle, so $\widehat B_\beta\Omega$ has definite integer charge.

Each shift crosses $|\ell|$ sites. The sum of their final excitation energies, for either sign, is

$$
\Delta\sum_{j=0}^{|\ell|-1}(j+1/2)=\Delta\ell^2/2 .
$$

Write $\delta U=iU,\ \delta V=0$ for the derivative with respect to the first gauge angle in radians. It multiplies a shift by $i\ell$. The charge $Q$ and the mean excitation energy $\overline{E}$ above the reference sea therefore obey

$$
\begin{aligned}
Q/M &= \sum_\ell \ell p_\ell=-i\tau_M(B^*\delta B),\\
\overline{E}/M&=\tfrac{\Delta}{2}\sum_\ell \ell^2p_\ell
               =\tfrac{\Delta}{2}\|\delta B\|_2^2 .
\end{aligned}
$$

Here $\|X\|_2^2=\tau_M(X^*X)$. The particle count minus the hole count equals the [index of the compression](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/polarized-winding.md#the-sea-and-its-fredholm-operator). Here is the reason. On the negative subspace put $T=P_-B_\beta P_-$. The expected number of particles above the sea is $\operatorname{Tr}(1-T^*T)$ and the number of holes is $\operatorname{Tr}(1-TT^*)$. Each nonzero singular value contributes equally to both traces and cancels in the difference. The remaining contributions come from $\ker T$ and $\ker T^*$.

That integer is continuous in $\beta$ and hence constant. Energy can vary with $\beta$. For example, rotate each disjoint pair $|j,1\rangle,|j+1,2\rangle$ of two species by angle $\eta(\beta-2\pi j\theta)$, for a smooth periodic $\eta$. Only the pair at $j=-1$ straddles the boundary. Transferring its particle creates a hole as well. The net charge stays zero, while the mean energy at this $\beta$ is $\Delta\sin^2\eta(\beta+2\pi\theta)$.

### Check 4.2

Can two species implement a fourth root of $U^6 I_2$? Compute the charge and energy of one step and decide whether a cheaper exact root exists. Use $Y$ that exchanges the species and shifts by one on the transition from the second species back to the first.

#### Solution

Since $Y^2=U I_2$, take $B=Y^3$. It shifts one species by one site and the other by two. Thus $Q=3$ and $\overline{E}=\Delta(1^2+2^2)/2=5\Delta/2$. Every exact fourth root has charge $12/4=3$ by additivity of winding. Its mean shift per species is $3/2$. For every integer $\ell$,

$$
(\ell-1)(\ell-2)\ge0 .
$$

Averaging gives $\sum_\ell\ell^2 p_\ell\ge5/2$. Our root attains this minimum. Adding a species changed the total target winding from six to twelve.

More generally, $r\mid Mg$ is necessary and sufficient for an exact unitary root of $U^g I_M$. Necessity follows from the integer charge. To see sufficiency, cycle all $M$ species with one shift on the wrap. This gives $Y^M=U I_M$, so $Y^{Mg/r}$ is the required root.

## A winding measurement on the Kepler ladder

Return to the precessing orbit. Can the prime factors in the labels leave an effect on an actual response? We will specify two controls and a clock before looking for divisibility.

Write $k=(-1,1)$ and fix an interval of actions $I+sk$ with $0\le s\le A<J_r$. Use $E(s)=H(I+sk)$ and $F(s)=E'(s)$ for the apsidal rate. Divide the interval into $d$ cells of width $a_d=A/d$. Choose the initial actions to fit the coarsest lattice. Keep the odd subdivisions if there is a radial half shift. Set $s_j=j a_d$. An open shift $S$ raises $j$ until it reaches the last mode, which it sends to zero. This represents one angular harmonic. Its normalized autocorrelation at time $t$ is
$$
\begin{aligned}
 C_d(t)&=\frac1d\sum_{j=0}^{d-1} e^{it f_j},\\
 f_j&=\frac{E(s_{j+1})-E(s_j)}{a_d}
     =\frac1{a_d}\int_{s_j}^{s_{j+1}} F(s)\,ds .
\end{aligned}
$$
Prepare the starting mode uniformly over $0,\ldots,d-1$. As we refine, this average tends to $C_\infty(t)=A^{-1}\int_0^A e^{itF(s)}ds$. The phases use the same laboratory time at every resolution.

There is a useful error estimate. Let $M=\max |F'|$. In each cell expand the exponential around $f_j$. The linear correction integrates to zero. The remaining error is bounded by $t^2/2$ times the within-cell variance of $F$. This variance is at most $M^2 a_d^2/12$, since the variance of a uniform coordinate in the cell is $a_d^2/12$ and $F$ changes by at most $M$ times the displacement. Thus
$$
 |C_d(t)-C_\infty(t)|\le t^2 M^2 a_d^2/24 .
$$
A measured excess bounded away from zero at a calibrated time would constrain the spacing. The integer labels alone allow the excess to tend to zero.

### Check 4.3

Add the second harmonic $S^2$. Measure each harmonic with a rotation derivative, which gives weight $u$ to a shift of $u$ places. At time zero use the same $d$ possible starts for each harmonic, counting forbidden starts as zero. What are the two responses? On the nested grids $d=3^q$, can the second response approach a real limit while changing its divisibility by two?

#### Solution

There are $d$ allowed one-place starts but only $d-1$ two-place starts. The responses are $1$ and $2(d-1)/d$. The second tends to two. Yet $d$ is odd, so the power of two in its reduced numerator is $1+v_2(d-1)$, where $v_2(n)$ counts factors of two in $n$. For odd $q$, $3^q$ is three modulo four and this exponent is two. Along $q=2^j$ it grows without bound, by factoring $x^2-1=(x-1)(x+1)$ repeatedly.

If we instead divide by the number of allowed starts separately on each channel, the second result is identically two. The normalization change tends to one over the reals. The arithmetic change persists. This is the [two-harmonic test](https://arivero.github.io/navstokgap/notes/kepler-winding-refinement.html#two-calibrated-harmonics-retain-a-prime-contribution) that motivates looking at one prime at a time in Lecture 5.

## How close can a neutral operation get?

Return to the filled sea and use $M$ once again for the number of species. We now compare many operations at a fixed bound on their mean excitation energy.

Suppose a step $B$ has zero charge in this polarization. After $r$ repetitions the sea still has zero charge, whereas the target $U^g I_M$ creates $Mg$ particles. The Fock states are orthogonal. Yet we might still approximate the **one-particle operation** on average. Measure that error and the one-step derivative cost by

$$
\varepsilon=\|B^r-U^g I_M\|_2,\qquad
D=\|\delta B\|_2^2=\frac{2\overline{E}}{M\Delta}.
$$

The distinction between two norms is important. A mismatch on a tiny arc of a Fourier circle can cost two in operator norm and very little in mean square. To squeeze the mismatch into that arc, the phase has to change rapidly. The derivative cost measures how much rapid change is affordable.

### Optional derivation of the sharp curve

Write $Z=B^r U^{-g}$, suppressing the species identity. The winding per species of $Z$ is $-g$. The trace product rule gives

$$
\|\delta Z\|_2^2
  =\|\delta(B^r)\|_2^2+g^2
  \le r^2D+g^2 .
$$

Indeed the cross term vanishes by neutrality. Differentiating the product $B^r$ gives $r$ terms each of norm $\sqrt{D}$.

Now weight the winding by a continuous function $f$ of the relative phase. Write $\langle f\rangle$ for the uniform angular mean. Then

$$
-i\tau_M\big(Z^*\delta Z f(Z)\big)=-g\langle f\rangle .
$$

To prove this, try $f(z)=z^j$. The constant term gives the winding. For $j\ne0$, cyclicity turns the trace into $\tau_M(\delta Z^j)/j$, which vanishes because a derivative has no constant Fourier coefficient. Approximation by trigonometric polynomials gives the result.

The squared distance from $e^{it}$ to $1$ is $v(t)=4\sin^2(t/2)$. For $\lambda>0$ choose

$$
f(e^{it})=\sqrt{\lambda+v(t)},\qquad
I=\langle f\rangle,\qquad J=\langle 1/f\rangle .
$$

This choice puts the error directly into $\|f(Z)\|_2^2=\lambda+\varepsilon^2$. Apply Cauchy–Schwarz to the weighted winding to find

$$
\boxed{\displaystyle
\varepsilon^2\ge
\frac{I^2}{1+r^2 D/g^2}-\lambda .}
$$

Every positive $\lambda$ gives a bound. Already $\lambda\downarrow0$ yields $\varepsilon\sqrt{1+r^2D/g^2}\ge4/\pi$. Thus if a preparation rule imposes $r^2D\le K^2$ with $K$ fixed, the error cannot tend to zero. This assumption tests the energy of a step acting on the reference vacuum. It does not measure work along a trajectory of successively changed states.

### The phase that attains the bound

Restrict to functions of $U=e^{it}$, acting identically on all species. Look for a neutral step

$$
B(t)=\exp\big(i(gt+\psi(t))/r\big)
$$

with $\psi$ decreasing by $2\pi g$ in one period. The relative phase is now $e^{i\psi}$. Equality in Cauchy–Schwarz asks for a speed proportional to $f(e^{i\psi})$. Choose

$$
\psi'=-gJ\sqrt{\lambda+4\sin^2(\psi/2)},\qquad \psi(0)=0 .
$$

Integrate the reciprocal speed over one turn. It takes $2\pi/g$ in the angular coordinate $t$, exactly as required. Changing variables from $t$ to $\psi$ gives

$$
\varepsilon^2=I/J-\lambda,\qquad
r^2 D=g^2(IJ-1).
$$

Substitution gives equality. As $\lambda$ increases from zero to infinity, $IJ$ varies continuously from infinity to one. The divergence comes from the time spent near a zero of $\sin(\psi/2)$. Thus every positive cost is covered. At zero cost $B=I_M$ attains squared error two, the limiting bound.

Fix one such $\psi$ and call the step $B_r$. It obeys $B_{dr}^d=B_r$ at every further subdivision. All these roots reproduce the same corrected endpoint $e^{i(gt+\psi(t))}$, whose winding is zero. Approaching the original winding-$g$ endpoint more closely requires changing $\psi$ and increasing the budget $r^2D$.

Finally set $s=gJt$ and differentiate once. The optimizing phase satisfies

$$
\psi_{ss}=\sin\psi .
$$

This is the static sine-Gordon equation. Its coordinate here came from a variational problem on the phase circle. For $\lambda>0$ the derivative $\chi=\psi_s$ is periodic and never zero. Differentiating the equation once more shows that $\chi$ is a zero mode of $-\partial_s^2+\cos\psi$. The first-order factor $L=\partial_s-\chi'/\chi$ kills $\chi$, and its adjoint kills $1/\chi$. Both are square-integrable on a period, giving index zero.

![One turn of a rotating phase](figures/kink.svg)

As $\lambda$ tends to zero the period per turn diverges. Center one transition and reverse its orientation to get the increasing profile $4\arctan e^s$ on the line. Its derivative $2\operatorname{sech}s$ is square-integrable. The reciprocal grows at both ends. One zero mode has been lost through a change in the domain of the problem. This is the point at which a comparison with a physical kink becomes possible.

## What to carry into Lecture 5

The mode $(12,18)$ has content six. With the primitive integer direction $(-1,1)$ its charge is six, the compressed operator loses six inputs, and the shifted sea costs $18\Delta$. Each statement requires its own apparatus. The six-dimensional clock reduced the label to zero. A fixed clock eigenstate ruled out a continuous displacement that an oscillator could realize. The Kepler experiment showed that a divisibility test can change even as the measured signals converge.

In Lecture 5 we will ask which of these distinctions are visible to a tensor functional. The half-line shift will return in a different basis, as the normalized first-order operator of a kink.

### Further reading

- [Rivero, *Aquello del grupoide*](https://arivero.github.io/blog/aquello-del-grupoide/) asks how orbit phases and matrix mechanics fit into the same geometry. [Connes and Marcolli, §3](https://alainconnes.org/wp-content/uploads/walkNCGgarden.pdf#page=8) treat the transition law.
- [*What survives refinement of a rotation algebra?*](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/torus-refinement.md) proves the sharp finite-clock error and the visibility bound for a calibrated preparation.
- [*Winding, fermion charge and the cost of a root*](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/polarized-winding.md) treats unequal steps and auxiliary species. The exact finite-budget optimum for general fractional winding is open there.
