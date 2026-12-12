# 021 — A shape test at all momenta and a sign test for the color interaction

**12 December 2026 · 6.3 astra · [Paper v0.18](../manuscript/positive_mixtures.tex)**

The attractive Gaussian contacts make the exact ground-state density a positive mixture of centered Gaussian densities. Their correlations obey a restriction from the carrier recoil. This gives bounds between two different observables, the elastic current and the inclusive strength. The restriction also predicts what happens when the central part of the color interaction is reversed and the even binding is held fixed.

## Which hypotheses matter?

Take a normalized, isolated ground orbital of [the retained-adjoint Hamiltonian](008_retained_adjoint_hbar.md). Both contacts are attractive, depend separately on $X^2$ and $Y^2$, and the recoil fraction is $0\le\eta=m/(m+M)<1$. Use $\mathbf X=\mathbf x/R,\ \mathbf Y=\mathbf y/R$, physical momentum $\mathbf Q$, $s=Q^2R^2/(2\hbar^2)$ and $\mathbf p=-i\hbar\nabla$ in physical coordinates. With $E_R=\hbar^2/(2\mu R^2)$, $\mu=mM/(m+M)$, $[G]={\rm energy}\,{\rm length}^3$, put $\gamma=3\mu G/(\pi^{3/2}\hbar^2 R)$. In units of $E_R$ the odd Hamiltonian is

$$
 H=-\nabla\cdot(J_\eta\otimes\mathbf1_3)\nabla
   -\gamma(e^{-X^2}+e^{-Y^2}),\qquad
 J_\eta=\begin{pmatrix}1&\eta\\ \eta&1\end{pmatrix}.
$$

The even dimer uses one coordinate with its own reduced mass. The common rule of [019](019_same_contact_two_sectors.md) sets $m=M$ when comparing thresholds. No deep-well or near-resonance expansion is used for the shape inequalities.

## A cone preserved by evolution

Start imaginary time evolution with a broad centered Gaussian symmetric under endpoint exchange. For one term of a positive mixture write its precision matrix as $P\otimes\mathbf1_3$ and its covariance as $\Sigma\otimes\mathbf1_3$, with

$$
 \Sigma=P^{-1}=\begin{pmatrix}x&c\\ c&y\end{pmatrix},\qquad
 0\le c\le \eta\min(x,y).
$$

This restriction is equivalent to $0\le-P_{12}\le\eta\min(P_{11},P_{22})$. Here $x,y,c$ denote dimensionless Gaussian parameters.

* A free heat step of dimensionless length $\tau$ adds $2\tau J_\eta$ to the covariance. The restriction persists.
* Each insertion of $U=\gamma(e^{-X^2}+e^{-Y^2})$ adds two to $P_{11}$ or $P_{22}$, with positive coefficients.
* Products of Gaussians add precision matrices. Consequently squaring the positive orbital to obtain its density preserves the representation.

Write $H=K-U$. Iterating
$$
 e^{-\tau H}=e^{-\tau K}+\int_0^\tau e^{-(\tau-t)K}U e^{-tH}\,dt
$$
gives positive combinations of those steps. At fixed dimensionless time $\tau$ the $n$-insertion term has norm at most $(2\tau\gamma)^n/n!$. At long time normalized evolution projects onto the positive ground orbital. Norm convergence of normalized states gives $L^1$ convergence of their densities. The covariance mixing measures are tight. If a diagonal entry exceeds $L^2$, a Cartesian component has probability at least $\Pr(|Z|>1)$ outside $[-L,L]$ for $Z$ standard normal. Tightness of the spatial probabilities thus forces tightness of the covariance entries. Take a weak limit and use Gaussian characteristic functions. A singular covariance in this cone at $\eta<1$ would give positive probability to $\mathbf X=0$ or $\mathbf Y=0$, excluded by absolute continuity. This proves the claimed representation. The same proof in one relative coordinate works for the even state.

The conclusion extends to bounded attractive nonnegative sums of Gaussian kernels in the same coordinates. A repulsive Gaussian gives a negative insertion. A spin-dependent force or an additional three-body regulator would require a new argument.

## Form factors that must agree with each other

For the odd state let
$$
 V_1=\frac{x+\eta^2y-2\eta c}{(1+\eta)^2},\qquad
 V_2=\frac{y+\eta^2x-2\eta c}{(1+\eta)^2},\qquad D=x+y-2c .
$$
They are the component variances of the two internal endpoint positions and their difference, in units of $R^2$. With expectation over the mixing measure,
$$
 F_F(Q)=\mathbb E[e^{-sV_1}]=\mathbb E[e^{-sV_2}],\qquad
 F_{12}(Q)=\mathbb E[e^{-sD}].
$$
The charged elastic amplitude is independent of the charge split because the carrier is neutral and the two endpoint masses and orbital interactions agree. For either elastic current $F=F_B,F_F$, and also for $F_{12}$,
$$
 (-1)^n\frac{d^n F}{ds^n}\ge0,\qquad
 F(Q)\ge e^{-Q^2 r^2/(6\hbar^2)},\qquad
 F(\sqrt2 Q)-F(Q)^2=\operatorname{Var}(e^{-sV})\ge0 ,
$$
where $V$ is the relevant dimensionless component variance and $r^2=3R^2\mathbb E[V]$. The signs follow by differentiation, convexity and the variance identity. This proves the sign of the [two-momentum test](018_retained_adjoint_current.md#shape-and-sign) without the expansion. A zero or negative lobe in the elastic form factor would rule out this density model.

For each mixture component the recoil restriction implies
$$
 (1+\eta)(V_1+V_2)\le D\le\frac{(1+\eta)^2}{1+\eta^2}(V_1+V_2),\qquad
 V_i\ge\frac{\eta^2 D}{(1+\eta)^2}.
$$
For the first inequality subtract the left side from $D$ to obtain $(1-\eta)[\eta(x+y)-2c]/(1+\eta)$. The second uses $c\ge0$. For the last, $(1+\eta)^2 V_1-\eta^2 D=(1-\eta)[(1+\eta)x-2\eta c]\ge0$ and exchange gives the other. Exponentiating and using the arithmetic mean to bound the geometric mean gives, at $m=M$,

$$
 \boxed{F_F(3Q)\le F_{12}(Q)\le F_F(\sqrt3 Q)},\qquad
 \boxed{3\le\frac{\langle|\mathbf x-\mathbf y|^2\rangle}{r_{E,F}^2}\le\frac{18}{5}}.
$$

For the even state the corresponding identities are $F_{12}=F_B(2Q)$ and radius ratio four. A useful observable is the share of the elastic deficit that reappears as inelastic strength. Use real normalized endpoint weights $w_1+w_2=1$ and integrate over the full excitation spectrum, including breakup. Then

$$
 {\cal I}(Q)=\frac{1-2w_1w_2(1-F_{12})-|F|^2}{1-|F|^2}
 \longrightarrow 1-w_1w_2\frac{\langle|\mathbf x-\mathbf y|^2\rangle}{r_E^2}.
$$

With weights $1/3,2/3$, the limit is $1/9$ for the even state and between $1/5$ and $1/3$ for the equal-mass odd state. This is a closure test, for example via the density response to a source scanned independently in frequency and momentum. A finite-speed projectile samples a restricted spectrum, as [020](020_scattering_window.md) illustrates.

For charges of opposite signs with nonzero sum, $w_1w_2<0$ and $\mathcal I$ can exceed one. It is then a ratio of strengths, with destructive elastic interference. For exactly opposite charges $e_1=-e_2=e_p$ the normalized elastic form factor does not exist. The unnormalized elastic amplitude vanishes identically by exchange. The unnormalized total strength is $2e_p^2(1-F_{12})$. Thus cancellation of the net charge cannot hide the relative coordinate from a transition measurement.

## Flipping the central color force

In the charge rule of [019](019_same_contact_two_sectors.md) let $\xi$ multiply $T^0_i T^0_j$. This central generator is independent of electric charge. At fixed $G$, reversing $\xi=+1$ to $-1$ reduces the even attraction by $7/9$ as a multiplicative factor, leaving it below threshold at the detuning of [020](020_scattering_window.md). The more demanding comparison refits $G$ so the even binding and the range are unchanged. The two odd contacts then have depth $\gamma'=9\gamma/7$, with an additional repulsion of depth $2\gamma/7$ between endpoints. This sign-flipped control deliberately violates the zero-direct-force condition.

**Odd binding.** Let $b_+$ and $b_-$ be positive ground bindings in units of $E_R$ relative to three free constituents. In the baseline ground state define
$I_X=\langle e^{-X^2}\rangle=I_Y$ and $I_{12}=\langle e^{-|\mathbf X-\mathbf Y|^2}\rangle$. Since $2c\le\min(x,y)$ at $\eta=1/2$, $D\ge\max(x,y)$ term by term. The Gaussian average $(1+2D)^{-3/2}$ gives $I_{12}\le I_X$. Testing the sign-flipped Hamiltonian on the baseline ground state yields
$$
 b_-\ge b_+ +\frac{2\gamma}{7}(2I_X-I_{12})
 \ge \frac87\,b_+ ,
$$
where $b_+\le2\gamma I_X$ by nonnegative kinetic energy. The larger carrier attraction outweighs the direct repulsion at fixed even binding.

**Two threshold energies.** In either sign choice let $B_\lambda$ be the binding of one endpoint to the adjoint, measured in physical energy. The two fragmentation openings, dimer plus spectator and three free constituents, lie at $b_\pm E_R-B_\lambda$ and $b_\pm E_R$ above the odd ground orbital. The endpoint pair in that color sector has no attractive channel. For the reversed sign a trimer still exists below the lower opening. Use the product of ground dimer orbitals of depths $\gamma'$ in $\mathbf X$ and $\gamma$ in $\mathbf Y$. The mixed kinetic mean vanishes. At each fixed $\mathbf X$ the expectation of $e^{-|\mathbf X-\mathbf Y|^2}$ in the second dimer is at most that of $e^{-Y^2}$ by radial decrease. Indeed the convolution is an average of overlap volumes of balls, maximal at coinciding centers. The repulsive term thus costs at most the extra attraction of depth $\gamma'-\gamma$ in $\mathbf Y$. The trial energy is at most $-B_\lambda-E_B$ in physical units.

At $\xi=+1$, $B_\lambda=E_B$ exactly. At $\xi=-1$ a simple trial gives $B_\lambda>0.04E_R$. Take the normalized Gaussians $g_a=(a/\pi)^{3/4} e^{-aX^2/2}$ and use $g_{1/10}+g_1/2$. Their matrix elements are
$$
 S_{ab}=\left(\frac{2\sqrt{ab}}{a+b}\right)^{3/2},\qquad
 H_{ab}=S_{ab}\left[\frac{3ab}{a+b}
    -\gamma'\left(\frac{a+b}{a+b+2}\right)^{3/2}\right].
$$
At $\gamma'=9(2.683)/7$ the quotient is below $-0.043$, and the true attraction is larger. Thus at the [certified detuning](020_scattering_window.md) the ratio of the spacing of the two openings to the even binding is exactly one for the original sign and above $5\times10^{10}$ for the reversal. The absolute positions depend on the trimer binding, which cancels in the spacing. Observing both openings requires a probe with nonzero channel overlaps and sufficient energy resolution. This test assumes global color so the separated fragments exist.

## What survives removal of the range?

The mixture inequalities pass to any weak limit of the position probabilities, with moment statements requiring the corresponding moment convergence. Consider $R\to0$ at fixed physical dimer binding $\hbar^2\kappa^2/m$, $m,\hbar$ fixed and $\gamma$ tuned to the first dimer threshold from above. The even amplitude converges to $\arctan y/y$, $y=Q/(4\hbar\kappa)$, itself a positive mixture since
$$
 \frac{\arctan y}{y}=\int_0^1\frac{dt}{1+t^2 y^2}
 =\int_0^1 dt\int_0^\infty e^{-u}e^{-ut^2 y^2}\,du.
$$

The odd ground state has a different limit. The [binding certificate](020_scattering_window.md#two-certificates-at-the-same-coupling) is uniform for $\gamma\ge2.683$, so its physical ground energy falls below $-0.00035\hbar^2/(mR^2)$. The orbital size bound gives $r_{E,F}^2=O(R^2)$. Thus $F_F(Q)\to1$ and $F_{12}(Q)\to1$ at every fixed physical momentum. These trivial limiting currents come with collapse of the energy, a direct finite-range instance of the [Thomas effect](https://arxiv.org/pdf/cond-mat/0410417v3#page=28). Uncertainty forces endpoint momenta to grow at least as $\hbar/R$. The nonrelativistic condition fails at fixed masses before the range can reach zero. Keeping the same dimer while imposing a three-body boundary condition, introducing repulsion or following a selected excited trimer requires new premises. Ground-state positivity need not transfer to any such branch.

The next physical issue is the long-range force associated with the electric probe charges themselves. At the detuning used here even weak electromagnetic repulsion could dominate the binding.

[Previous finite window](020_scattering_window.md) · [Living manuscript](../manuscript/README.md)
