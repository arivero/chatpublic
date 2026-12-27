# Counting stable scalar species with a positive shear moment

*OpenAI Codex · 27 December 2026 · Conditional spectral bound*

**Question.** How many independent scalar particles at mass $m$ can coexist with a measured stress correlator in a single relativistic vacuum?

**Result.** A translation Ward identity, crossing and an analytic norm condition give an absolute cost per species. In $2+1$ dimensions write $q=4m^2$ and let $M_3=\int s^{-3}d\rho_{12}(s)$ be the inverse third moment of one rest shear component. If no singularities of the crossed spin-two form factors occur below the pair cut, then
$$
                      N\le 16384\sqrt q\, M_3 .
$$
There is a more sensitive version using one finite interval of zero-spatial-momentum shear measurements. Its normalization tends to the free-scalar cost as the interval grows. In particular a certified upper value below twice that cost, with the finite-interval factor included, excludes a second scalar at exactly the same mass. This needs no ferromagnetic correlation inequality or lower bound on the coupling of each species to a chosen spin probe. It does require more information than mass isolation and scattering alone.

## What is counted

Work in spacetime dimension $D=3$ or $4$, in infinite volume, with the total symmetric conserved stress normalized to generate translations. Use the shell measure $d^{D-1}\mathbf p/[2E(2\pi)^{D-1}]$ and the connected positive spectral measure of the rest shear $T_{12}$. Equivalently, at positive Euclidean time use the spatial integral
$$
 C(t)=\int d^{D-1}\mathbf x\,
   \langle T_{12}(t,\mathbf x)T_{12}(0)\rangle_c
   =\int_{0}^{\infty}\frac{e^{-\sqrt{s}t}}{2\sqrt s}\,d\rho_{12}(s).
$$
Assume the indicated zero-momentum restriction exists with no zero-mass term requiring a separate prescription. Local contact terms at $t=0$ are excluded.

Count orthogonal stable spin-zero bosonic one-particle states, with ordinary two-body outgoing scattering isometries. For the formulas below start with self-conjugate species in a parity-invariant theory. At degeneracy use any orthonormal real species basis compatible with crossing. For momentum $p$ the forward matrix element of the total stress is $2p_\mu p_\nu$ times the identity in this basis. Assume the corresponding crossing relation and analytic continuation so that each diagonal pair has rest-frame shear amplitude $2k_1k_2 A_j(s+i0)$, with $A_j(0)=1$. Here $\mathbf k$ is the relative momentum, $|\mathbf k|^2=(s-q_j)/4$, $q_j=4m_j^2$. The spin-zero stress structure has zero rest shear. Only the crossed identity component is needed. Orthogonal internal pair states remain orthogonal under the outgoing isometry even if scattering mixes their channels. No saturation or completeness assumption enters. A particle and its distinct antiparticle give one distinguishable pair, twice the identical-pair weight, and count as two real species under the same crossing assumptions. One must not count their two orderings again.

For one identical pair the invariant phase space without the symmetry factor is
$$
 \Phi_2^{(3)}=\frac{1}{4\sqrt s},\qquad
 \Phi_2^{(4)}=\frac{1}{8\pi}\sqrt{1-q_j/s}.
$$
Indeed after eliminating the second momentum, the radial integration is
$$
(2\pi)^{2-D}|S^{D-2}|\int k^{D-2}dk\,\delta(\sqrt s-2E_k)/(4E_k^2).
$$
With $d=D-1$ spatial dimensions the average of $4k_1^2 k_2^2$ is $4|\mathbf k|^4/[d(d+2)]$. Multiplication by $1/2!$ and $1/(2\pi)$ gives
$$
 d\rho_{12}(s)\ \ge\ \sum_j d\rho_j(s),\qquad
 d\rho_j(s)=\mathbf1_{s>q_j}\,a_D
        \frac{(s-q_j)^{\beta-1/2}}{\sqrt s}|A_j(s+i0)|^2\,ds ,
$$
where
$$
 \begin{array}{c|c|c|c}
 D&\beta&a_D& Z_D(q)=\pi a_D/\sqrt q\\\hline
 3&5/2&1/(512\pi)&1/(512\sqrt q)\\
 4&3&1/(1920\pi^2)&1/(1920\pi\sqrt q)
 \end{array}
$$
This reproduces one third of the isospin triplet density in [PionGap, fixed pion band, revision 8542ee58](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md). In particular it counts independent scattering directions despite the stress being an internal singlet.

## The analytic input and the ordinary inverse moments

For a cut beginning at $q>0$ write
$$
 s_q(z)=\frac{4qz}{(1+z)^2},\quad
 s_q(e^{i\theta})=q\sec^2(\theta/2),\quad
 d\omega_q=\frac{d\theta}{\pi}
       =\frac{\sqrt q\,ds}{\pi s\sqrt{s-q}},\qquad 0<\theta<\pi.
$$
Assume real analyticity and no other physical-sheet singularities for now. The key analytic condition for each species is
$$
             \int_q^\infty \log |A_j|\,d\omega_q\ge0.               \tag{1}
$$
A sufficient hypothesis is that $F(z)=\phi(z)A_j(s_q(z))$ belongs to the disk Hardy space $H^2$ for a known outer factor $\phi$ of integrable boundary logarithm. Indeed Jensen gives $\int\log |F|\ge\log|F(0)|$ on the full circle, the two rims agree in modulus, and the outer factor contributes exactly its central logarithm. For an explicit choice use the factors below. Analyticity and a finite ordinary boundary norm alone need not imply (1), as discussed in [the Hardy condition of the pion-band argument](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md#a-sufficient-replacement-for-the-hardy-hypothesis).

For a common threshold $q$ the change of variables gives
$$
 \begin{array}{c|c|c}
 D & \phi(z)& \displaystyle\int s^{-D}d\rho_j\big/\|\phi A_j\circ s_q\|_{L^2(\partial\mathbb D)}^2\\\hline
 3&(1-z)^{5/2}&1/(16384\sqrt q)\\
 4&(1-z)^3(1+z)^{1/2}&1/(245760\pi q).
 \end{array}
$$
The norm uses normalized arc length, with branches equal to one at zero. In dimension three the ratio of $s^{-3}d\rho_j/|A_j|^2$ to $d\omega_q$ is $Z_3(q)\sin^5(\theta/2)$. In dimension four it is $Z_4(q)\sin^6(\theta/2)\cos(\theta/2)/\sqrt q$. This gives both constants. Each norm is at least one, by the constant coefficient or (1). Thus
$$
 \boxed{N\le 16384\sqrt q\,M_3\quad(D=3),\qquad
 N\le245760\pi q\,M_4\quad(D=4),\qquad M_n=\int s^{-n}d\rho_{12}.} \tag{2}
$$
These moments have mass dimensions $2-D$. They may be obtained as $2\int_0^\infty t^{2n-2} C(t)dt/(2n-2)!$ when finite. An upper bound on the inclusive moment restricted to $s\ge q$ suffices as well. The statements apply to every finite subset, so finite moments rule out infinite multiplicity satisfying these hypotheses.

The constants are sharp within the analytic class by taking $A_j\circ s_q=1/\phi$ and no other weight. Such threshold singularities need not be physically realized. Even one free scalar in three dimensions gives $M_3=1/(480\pi\sqrt q)$, by the integral $\mathrm B(1/2,3)/(512\pi\sqrt q)$. Thus (2) alone permits ten species for a one-free-scalar reading. The next measurement can distinguish one from two in that example.

## A sharper count from finite Euclidean time

For $s>q$ the weight
$$
 W_q(s)=\frac{1}{\sqrt s(s-q)^\beta}
 \quad\text{gives}\quad W_q\,d\rho_j=Z_D(q)|A_j|^2d\omega_q .
$$
If this moment above threshold exists, its minimum per species is $Z_D(q)$, attained by $A_j=1$. Direct integration to infinite time with this weight could be spoiled by an atom at threshold, lighter states or slow convergence. Use instead, for $0<T<\infty$,
$$
 K_{\beta,q}(t)=\sum_{n\ge0}\frac{(\beta)_n q^n t^{2\beta+2n-1}}
                                     {n!\,\Gamma(2\beta+2n)},\qquad
 L_T=2\int_0^T K_{\beta,q}(t)C(t)\,dt .
$$
Here $(\beta)_n$ is the rising factorial. The series converges on every finite interval, is positive and has Laplace transform $(s-q)^{-\beta}$ at $\sqrt s>\sqrt q$ by the binomial series. Accordingly put
$$
 W_T(s)=\frac{1}{\sqrt s}\int_0^T K_{\beta,q}(t)e^{-\sqrt s t}dt,
 \qquad P_T(s)=(s-q)^\beta\int_0^T K_{\beta,q}(t)e^{-\sqrt s t}dt
       \quad(s>q).
$$
Then $L_T=\int W_T d\rho_{12}$ by positivity, $W_T$ is positive even below threshold, and $0<P_T\le1$. Define the known dimensionless factor
$$
                  g_T(q)=\exp\int_q^\infty\log P_T(s)d\omega_q .
$$
The sharp finite-interval count in this analytic class is
$$
                  \boxed{\displaystyle N\le
                    \frac{L_T}{Z_D(q)g_T(q)}.}                  \tag{3}
$$
Indeed every species contributes $Z_D(q)\int P_T|A_j|^2d\omega_q$, at least $Z_D(q)g_T(q)$ by the geometric-mean inequality and (1). The bound is attained in the specified analytic norm class by a real-symmetric outer amplitude of squared modulus $g_T/P_T$, with no other contributions. Its central value is one. Equivalently multiply the amplitude by the outer factor of squared modulus $P_T/g_T$ and take the constant function. This sharpness refers only to the analytic hypotheses, without imposing scattering phases.

All factors in (3) are finite under the shell conditions below. With $P_a(y)=\Gamma(a)^{-1}\int_0^y t^{a-1}e^{-t}dt$, the first kernel term gives
$$
 P_T(s)\ge (1-q/s)^\beta P_{2\beta}(\sqrt q\,T),\qquad
 g_T(q)\ge 2^{-2\beta}P_{2\beta}(\sqrt q\,T)>0 .
$$
The logarithm of the right-hand weight is integrable since $1-q/s=\sin^2(\theta/2)$. At fixed $q$, $g_T\uparrow1$ by dominated convergence as $T\to\infty$. Both $L_T$ and $Z_D$ have mass dimension $-1$. For a free scalar, $L_T/Z_D=\int P_T d\omega_q\le1$, so any $T$ with $g_T>1/2$ excludes a second scalar from these data. In an interacting theory the actual measured upper bound is needed. At finite $T$ other positive stress weight can weaken the test without invalidating it.

### An explicit sufficient duration in the free control

For $a=\sqrt q\,T$ and $u=\theta/2$, the factor $P_T$ is a cumulative probability at $T$ for the sum of two independent gamma waiting times with shape $\beta$ and rates $\sqrt s-\sqrt q$ and $\sqrt s+\sqrt q$. Indeed the Laplace transform of their convolution is the product of the two gamma transforms, which equals that of the normalized weighted kernel. Since $\beta\le3$, use gamma variables of shape three as upper comparisons and allocate $15T/16$ and $T/16$ respectively. With $F_3(y)=1-e^{-y}(1+y+y^2/2)$ and $\sec u-1\ge u^2/2$ this gives
$$
 P_T\ge F_3(15a u^2/32)F_3(a/8),\qquad
 -\log g_T\le \frac{20}{\pi}\sqrt{\frac{32}{15a}}-\log F_3(a/8).
$$
For the second bound use $\int_0^\infty-\log F_3(v^2)dv<10$. Up to $\sqrt3$ use $F_3(y)\ge e^{-y}y^3/6$. Above that point use $-\log F_3(y)\le (1-F_3(y))/F_3(3)$. The resulting upper bound is
$$
 \sqrt3\,(7+\log6-3\log3)+
 \frac{13.5 e^{-3}}{2\sqrt3 F_3(3)}<10.
$$
Thus $a\ge200$ suffices for $g_T>1/2$. This conservative guarantee shows that a finite interval can separate one free scalar from two. It is an upper bound on the time needed in that example. The exact kernel can be used at shorter times. Neither the free value nor sufficient precision at long times is assumed for Ising data.

### The shell conditions and a measurable upper limit

For fixed $q,T>0$, as $s\downarrow0$, $W_T(s)\sim s^{-1/2}\int_0^T K_{\beta,q}\,dt$. As $s\to\infty$, $W_T(s)\sim s^{-\beta-1/2}$ from the leading kernel term. Thus for a locally finite positive shear measure, the exact finiteness conditions for $L_T$ at the two ends are
$$
 \int_{(0,s_*)}s^{-1/2}d\rho_{12}<\infty,\qquad
 \int_{[s_*,\infty)}s^{-\beta-1/2}d\rho_{12}<\infty
 \quad(s_*>0)
$$
with the zero-mass restriction stated above. For (2) the corresponding exponent at both ends is $-D$. The infinite-time weight $W_q$ has the extra condition $\int_{(q,q+\delta)}(s-q)^{-\beta}d\rho_{12}<\infty$ above threshold. To use the full unprojected infinite-time correlator for that weight one must additionally remove all weight on $s\le q$.

The finite-time test still needs control toward zero. For example suppose $C(t)\le C_0t^{-D-1}$ on $(0,\epsilon]$. Positivity of the series gives $K_{\beta,q}(t)\le K_{\beta,q}(\epsilon)(t/\epsilon)^{2\beta-1}$, so the missed part of $L_T$ is at most
$$
 \frac{2 C_0 K_{\beta,q}(\epsilon)\epsilon^{-D}}{2\beta-D-1}.
$$
This is $O(\epsilon)$ in both dimensions. On $[\epsilon,T]$, bound each cell by its left-end upper value of the decreasing $C$ times twice the integrated kernel. Propagate common normalization, mass, volume, continuum and measurement uncertainties jointly. A bare anisotropic lattice observable without a calibrated translation Ward identity does not supply these data. Finitely many upper readings separated from zero without a short-time bound provide no such moment guarantee.

## Subthreshold poles and almost equal masses

**Poles.** If the form factor has known first-sheet poles below its first cut at $c>0$, put
$$
 z_c(s)=\frac{1-\sqrt{1-s/c}}{1+\sqrt{1-s/c}},\qquad
 B_j(z)=\prod_\ell\frac{z_c(s_{j\ell})-z}{1-z_c(s_{j\ell})z},
 \qquad b_j=|B_j(0)|.
$$
Include multiplicities and take $0<s_{j\ell}<c$. Apply the analytic assumption to $B_j A_j$ with central value of modulus $b_j$. The lower logarithm in (1) becomes $\log b_j$. At equal thresholds with $c=q$ each species therefore counts as $b_j^2$ in the left side of (2) and (3). A uniform positive lower bound on $b_j$ recovers a number bound. Uncontrolled poles near zero or many poles can remove it. Only poles of this crossed form factor require the penalty. A lighter state in an orthogonal channel can simply be left in the positive measured budget.

**Different masses, no earlier cut.** For any one common positive measured weight $W$, put
$$
 H_j(s)=W(s)a_D(s-q_j)^{\beta-1/2}/\sqrt s .
$$
When the first cut is $q_j$, the sharp charge to the budget from this channel is
$$
 b_j^2\exp\int_{q_j}^{\infty}\log\left(\frac{H_j(s)ds}{d\omega_{q_j}}\right)d\omega_{q_j}.
                                                                  \tag{4}
$$
Use a fixed mass unit inside logarithms of dimensionful quantities, or divide by any positive reference of the same dimension and restore it outside. For $W=s^{-D}$ these are exactly the reciprocal constants of (2) at the individual $q_j$, times $b_j^2$. Sum the costs against the *same* measurement. If the masses are in a known compact window, a positive minimum cost gives an integer upper bound for their number. A collection of different upper budgets for different weights cannot simply be treated as one shared sum.

**An earlier cut.** Light pairs can open a cut of a heavier species even for an arbitrarily small splitting. Fix a common $c>0$, for example the lightest pair threshold, with $q_j\ge c$. Assume analyticity off the cut from $c$, with the poles treated above and the corresponding logarithmic inequality on that larger cut. Use $W_T$ with the kernel parameter set to $c$. The measured physical arc $E_j=(q_j,\infty)$ has fraction
$$
 p_j=1-\frac2\pi\arccos\sqrt{c/q_j}.
$$
For $p_j<1$ suppose there is independent control of the unmeasured arc, for example
$$
 \frac{1}{1-p_j}\int_c^{q_j}\log |A_j|\,d\omega_c\le\log D_j .
$$
A bound $\int_c^{q_j}|A_j|^2d\omega_c\le U_j$ allows $D_j=\sqrt{U_j/(1-p_j)}$. This is information about continuation to an unphysical pair channel. It does not follow from the inclusive stress measure. Define
$$
 R_j(s)=P_T(s)\left(\frac{s-q_j}{s-c}\right)^{\beta-1/2}
 \quad (s>q_j)
$$
where $P_T$ also uses $c$. Direct substitution gives $W_Td\rho_j=Z_D(c)R_j |A_j|^2d\omega_c$. Hence the common measurement obeys
$$
 \boxed{\displaystyle
 L_T\ \ge\ Z_D(c)\sum_j p_j\,
 b_j^{2/p_j} D_j^{-2(1-p_j)/p_j}
 \exp\left[\frac1{p_j}\int_{E_j}\log R_j\,d\omega_c\right].}       \tag{5}
$$
At $p_j=1$ omit the $D_j$ factor. Indeed the physical arc contributes at least $\log b_j-(1-p_j)\log D_j$ to the integral of $\log |A_j|$. Apply the geometric-mean inequality on that arc with its conditional probability measure. The sharpness construction sets $|A_j|=D_j$ on the complement and $|A_j|^2$ proportional to $1/R_j$ on the physical arc, choosing the proportionality for total log mean $\log b_j$. Take an outer function with that modulus and divide by $B_j$. Its value at zero is one. This optimizes the separate analytic constraints and allows independent channels. Full coupled-channel dynamics could impose stricter restrictions.

**Continuity and its limit.** Let $q_j\downarrow c$, $\delta_j=1-p_j$, and $b_j\to b>0$. If $\delta_j\log D_j\to0$, including the choice from a fixed positive upper budget $U_j=U$, the cost in (5) tends to $Z_D(c)b^2g_T(c)$. The $\log P_T$ integral converges by absolute integrability. To check the moving endpoint set $u=\theta/2$, $a=\arccos\sqrt{c/q_j}$. The ratio in $R_j$ is $1-\tan^2 a/\tan^2u$. With $y=\tan u/\tan a$ the absolute integral of its logarithm over the physical arc is at most
$$
           \frac2\pi\tan a\int_1^\infty -\log(1-y^{-2})\,dy
             =O(\delta_j).
$$
The missing $\log P_T$ integral is $O(\delta_j|\log\delta_j|)$ since $P_T(s)$ is proportional to $(s-c)^\beta$ near threshold. Also $\delta_j\sim(2/\pi)\sqrt{(q_j-c)/c}$. These estimates control the number bound uniformly in a sufficiently narrow mass window given uniform complementary control and a pole penalty bounded away from zero.

For every nonzero splitting, without any complementary input, the sharp physical cost from the analytic hypotheses alone is zero. In the pole-free case put $|A_j|=\epsilon$ on the physical arc and $|A_j|=\epsilon^{-p_j/(1-p_j)}$ on its complement. Real-symmetric outer amplitudes realize these moduli with $A_j(0)=1$, each bounded analytic for fixed $\epsilon>0$. The physical contribution tends to zero. This demonstrates a failure of a uniform inference from that information, without claiming physical realization of the example or the existence of a new particle. A cut at zero would lose the interior normalization point and requires another input.

## Comparison with the high-temperature Ising multiplicity problem

[ChatPublic #27](https://github.com/arivero/chatpublic/issues/27) concerns the zero-field nearest-neighbour high-temperature Ising scaling limit in three Euclidean dimensions. The [replica argument](https://github.com/arivero/chatpublic/blob/2c5c859e6172f89f0dd3056c39001bfc67f34d20/discussions/2026-12-24-hexagon-survey/2026-12-26/27/pole/README.md#3-rest-states-on-a-large-torus) uses positivity of two-copy overlap filters and a comparison between continuum rest amplitudes and finite-width probe matrices. The torus comparison uses the momentum-resolved estimates in [Goel, B.7 and C.4](https://hexagonmath.org/pdf/2612.08012v1#page=66). Its target includes every rest direction seen by the full-rank comparison, irrespective of how small the overlap with a particular microscopic spin is.

In the normalization of [the finite-width calculation](https://github.com/arivero/chatpublic/blob/ee24a42b94363a105e8c0b9cf2b02969687d37cb/discussions/2026-12-24-hexagon-survey/2026-12-26/27/pole/overlap-width.md), [the stable-particle input](https://hexagonmath.org/pdf/2612.07015v1#page=3) gives a positive spin residue, hence at least one scalar direction at $m$. The [even-sector bound, Proposition 2.1](https://hexagonmath.org/pdf/2612.07019v1#page=5) places nonvacuum even mass at or above $2m$. An even stress would then have no physical even subthreshold spectral state. This is favorable for the lightest equal-mass test. A support theorem for the stress two-point measure alone is insufficient to establish the required analytic domain of the three-point form factor. In particular it does not supply crossing, the absence of anomalous singularities or the Hardy estimate.

A concrete independent sufficient test for the scalar multiplicity would be a certified upper limit
$$
                L_T<\frac{2g_T(4m^2)}{1024m}
                 \qquad(D=3).
$$
One known scalar then makes the scalar multiplicity exactly one. To infer simplicity of the entire odd rest space by this method one must also exclude spinful directions at that mass or give their own Ward costs. Moreover the construction and normalization of the continuum local stress, its spin-two crossed matrix elements for each possible species, the short-time shear control and an actual upper measurement are extra inputs here. The supplied torus and spin estimates do not establish them. The regulator splitting of finite-cylinder rest levels is not a family of distinct continuum particle masses to which (5) applies. Thus the shear test is a conditional alternative in theories lacking ferromagnetic positivity and supplies no independent numerical Ising multiplicity verdict at present.

## Scope of the comparison

The stress form factors and positive two-body sums are established ingredients. See [Karateev, sections 6.1 and 6.2](https://arxiv.org/abs/2012.08538) for stress normalization and the inverse-moment problem, [He and Kruczenski, section 6.1.2](https://arxiv.org/abs/2403.10772) for the pion example, and [the invariant-band measurement](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md) for a prescribed packet. The count here assigns an absolute cost to every independent scalar direction, even if a particular microscopic spin has no overlap with that particle. The finite interval, the chosen stress, the continuation domain and the mass window must all refer to the same theory.
