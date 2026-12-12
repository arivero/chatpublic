# 024 — Raising the competing triplet without changing the electric response

**12 December 2026 · 6.3 astra · [Paper v0.21](../manuscript/spin_selection.tex)**

[023](023_four_sectors.md) predicts an unwanted lower color triplet and a degenerate spin partner. A single positive three-body interaction can raise every competing spin and color channel in the two odd sectors while leaving both selected charge densities exactly unchanged. The price is an independently chosen spin interaction. Its magnetic transition spectrum gives a second test with no adjustable radial matrix element in the ratio.

This construction uses equal masses $m$, fixed particle numbers, global color, the common negative-channel projector of 023 and the external weak density probe of [020](020_scattering_window.md). Keep $E_R=\hbar^2/(mR^2)$, $\gamma=3mG/(2\pi^{3/2}\hbar^2 R)=\gamma_c+10^{-6}$ with $[G]={\rm energy}\,{\rm length}^3$, and $\hbar/(mR)\ll c_{\rm light}$. Internal Coulomb interactions remain turned off. [022](022_coulomb_ceiling.md) is a separate restriction. No spin-dependent term is being assigned to physical electromagnetism.

## Why an extra pair force is restrictive

Consider nonnegative additions to the pair potentials, diagonal in each pair's color and spin irreducible representations with no dependence on the spectator. Require exact preservation of the specified ground states and energies, with conjugate two-body forces related by charge conjugation and no extra flavor dependence. Each positive term must vanish on the pair support of the preserved states.

In the desired quark, each endpoint–adjoint pair has probabilities $3/4,1/4$ in colors $\bar3,6$, from the mean $-5/4$ of the two eigenvalues $-3/2,-1/2$. For total spin $1/2$ and endpoint spin one the mean $\langle\mathbf s_i\cdot\mathbf s_\lambda\rangle=-\hbar^2/2$ likewise gives probabilities $3/4,1/4$ in spin zero and one. The spin and color tensors factor, so all four combinations occur with nonzero weight. The ground orbital is positive. Consequently such a pair penalty vanishes in all the endpoint–adjoint channels available to the lower triplet as well. Its spin-zero antisymmetric endpoint pair is conjugate to the protected diquark. These positive pair additions cannot remove the lower competitor under the stated assumptions. They do not exhaust pair Hamiltonians that could also change the desired orbitals.

## A local spin interaction

Let $X_{12}$ be the color operator of 023 at trace coefficient one, $\mathbf S_{12}=\mathbf s_1+\mathbf s_2$ and $\mathbf S=\mathbf S_{12}+\mathbf s_\lambda$, with $\mathbf s_i^2=3\hbar^2/4$. For each triple containing two endpoints and the carrier add

$$
 \begin{aligned}
 \mathcal B&=4\left(X_{12}-\frac{\mathbf S_{12}^2}{4\hbar^2}\right)^2
      +\frac{\mathbf S^2/\hbar^2-3/4}{3},\\
 V_3&=E_R\,W(\rho)\,\mathcal B,\qquad
 W(\rho)=\frac{24}{(1+\rho^2)^{9/8}},\qquad
 \rho^2=\frac{a^2+b^2+c^2}{3}.
 \end{aligned}
$$

The sides $a,b,c$ are the three pair separations in units of $R$. The interaction multiplies the wavefunction at the current positions, is rotationally and globally color invariant and vanishes on separation of any cluster. Its tail falls as $\rho^{-9/4}$. It can also be given compact support, unchanged up to 80 and smoothly cut to zero by 81. These are conservative lengths that suffice for the proof. Neither the coefficient nor the radial function follows from color symmetry. This is a local potential in many-body quantum mechanics. A microscopic local field theory generating it is an open problem.

| Whole color and pair color | Pair spin | Total spin | $\mathcal B$ |
|---|---:|---:|---:|
| $1,\ 8$ | 0 | $1/2$ | 0 |
| $1,\ 8$ | 1 | $1/2,\ 3/2$ | 1, 2 |
| $3,\ \bar6$ | 1 | $1/2,\ 3/2$ | 0, 1 |
| $3,\ \bar6$ | 0 | $1/2$ | 1 |
| $3,\ 3$ | 0 | $1/2$ | 1 |
| $3,\ 3$ | 1 | $1/2,\ 3/2$ | 4, 5 |

Indeed $X_{12}=0,+1/2,-1/2$ respectively for $8,\bar6,3$. The two desired spin-$1/2$ channels have $\mathcal B=0$ identically, including for excited orbitals. This preserves the absence of a direct force there. The even two-body sectors contain no such triple. Every other row in the two odd sectors pays at least $E_R W$.

## How large a repulsion suffices?

Write $H_A$ for the lowest pointwise orbital operator available to any competitor. It has all three pair attractions of depth $\gamma$ in units of $E_R$. Use dimensionless positions $\mathbf r_i$ and remove the center of mass. On translation-invariant functions
$$
 H_A=-\tfrac12\sum_i\nabla_i^2-\gamma\sum_{d=a,b,c}e^{-d^2}.
$$

Let $\phi(d)=v(d)/d$ be the positive zero-energy pair solution at $\gamma_c$ from [019](019_same_contact_two_sectors.md#recoil-binds-the-odd-state-at-the-even-threshold), normalized by $v(\infty)=1$. The product $\Phi=\phi(a)\phi(b)\phi(c)$ is used as a positive comparison function. It need not be a normalizable state. Put $g(d)=-\phi'(d)/\phi(d)$ and denote the angle opposite side $c$ by $C$, and cyclically. The product derivative yields

$$
 \frac{H_A\Phi}{\Phi}=-\delta\sum_{d=a,b,c}e^{-d^2}-D,\qquad
 D=\sum_{\rm cyc}g(a)g(b)\cos C,\qquad
 \delta=\gamma-\gamma_c.
$$

Each Laplacian acting twice on one pair cancels that pair potential at $\gamma_c$. The remaining terms join two sides at one vertex. This identity is an instance of the [Jastrow construction, Beau and del Campo, §II](https://arxiv.org/pdf/2107.02869#page=2). For any compact smooth trial, integration by parts after division by $\Phi$ gives a nonnegative gradient cost in addition to the displayed potential.

The inverse-square control on $D$ needs cancellation if one side stays short. Write $h(d)=d g(d)=1-dv'(d)/v(d)$. Positivity, concavity and monotonicity of $v$ give $0\le h\le1$. The radial equation gives two more estimates,
$$
 h(d)=\frac{\gamma_c}{v(d)}\int_0^d t e^{-t^2}v(t)\,dt\le2d^2,\qquad
 1-h(d)=\frac{\gamma_c d}{v(d)}\int_d^\infty e^{-t^2}v(t)\,dt\le2e^{-d^2}.
$$
The second uses $v(t)/t\le v(d)/d$ on the tail. Hence $g(d)\le\min(2d,1/d)\le\sqrt2$ and $D\le6$.

Order the sides $a\le b\le c$, so $b\ge c/2$ and $\cos A,\cos B\ge0$. Replace $h(b),h(c)$ by one. The two terms with $\cos A,\cos B$ can only increase. In the remaining term the possible decrease is at most
$$
 g(a)\frac{1-h(b)}{b}\le\frac{4\sqrt2}{c}e^{-c^2/4}.
$$
After replacement the sum is affine in $h(a)\in[0,1]$. At zero the sum is $\cos A/(bc)\le2/c^2$. At one it is $8{\cal A}^2/(a^2b^2c^2)\le2/c^2$, where $\mathcal A$ is the triangle area and $2\mathcal A\le ab$. Therefore
$$
 D\le\frac{2+4\sqrt2\,c e^{-c^2/4}}{c^2}\le\frac7{c^2}.
$$

Since $\rho\le c$, $W$ dominates $D$ through $\rho=80$. For $\rho\le1$ it exceeds 6. On $1\le\rho\le80$ the minimum of $\rho^2W$ occurs at an endpoint and exceeds 7. Beyond 80, $D\le 2.01/80^2$ even if the added interaction is removed there. All inequalities extend to coincident points by taking limits.

For every competing spin and color block this proves
$$
 \frac{E_{\rm comp}}{E_R}\ge-3\delta-\frac{2.01}{80^2}>-0.000318 .
$$
The [certified ground energy](020_scattering_window.md#odd-singlet) is below $-0.00035 E_R$. Thus every competing block lies more than $0.000032 E_R$ above the selected level, exceeding the $0.0000135 E_R$ collision budget. This is a separation between spin and color blocks. The selected blocks still have their original orbital excitations and flavor multiplicities. The perturbation is positive and bounded by $120 E_R$, compatible with a nonrelativistic regime at sufficiently small $\hbar/(mc_{\rm light}R)$.

The density is diagonal in color and spin and commutes with the new interaction. Hence the [four-sector rate bounds](023_four_sectors.md#a-common-measurement-over-a-factor-of-fifty-in-momentum) persist exactly. This includes the flavor-symmetric final channels reached by the exchange-odd part of a density acting on an antisymmetric flavor state. The argument does not turn off internal electromagnetism by a dynamical mechanism.

## A test independent of the radial function

Use only the leading endpoint Dirac moments with zero carrier moment. For nonzero total charge $q_T$, measure the longitudinal moment in units of $q_T\hbar/(2m)$. Its operator is
$$
 {\cal M}=w_1\sigma_{1z}+w_2\sigma_{2z}
 =\frac{S_{12,z}}{\hbar}+d\frac{s_{1z}-s_{2z}}{\hbar},\qquad
 d=w_1-w_2 .
$$
Choose a spin-up target. The lepton pair singlet goes to the pair triplet of projection zero with strength $d^2$. With the carrier up, the two total spins $1/2,3/2$ have weights $1/3,2/3$, hence penalties 1 and 2. The elastic moment vanishes.

For the quark the coupled spin wave is
$$
 \sqrt{2/3}\,|1,1\rangle|\downarrow\rangle
 -\sqrt{1/3}\,|1,0\rangle|\uparrow\rangle .
$$
Its diagonal matrix element is $2/3$. The first term contributes $2/9$ inelastic weight into spin $3/2$; the second contributes $d^2/3$ into the endpoint singlet, with symmetric flavor when the initial flavor is antisymmetric. Both final spin channels have penalty 1.

Let $\bar E$ be the first moment of the **inelastic** spectral measure of $\mathcal M$ in excitation energy divided by its zeroth moment. All these reachable channels have the same baseline orbital Hamiltonian as the ground state. Only the added operator contributes to the energy-weighted sum. With $I=E_R\langle W(\rho)\rangle$ in the common ground orbital,

$$
 \bar E_{\rm lepton}=\frac53 I,\qquad
 \bar E_{\rm quark}=I .
$$

This ratio requires a nonzero lepton transition strength, equal masses and the same radial multiplier. It includes the continuum and uses the zero-momentum spin response to an external source. Real photons link frequency and momentum and do not directly measure this sum. The elastic moments still disagree with point Dirac matching. Changing the relative spin coefficients can alter the prediction even while keeping the rate contrast. Its value tests this specific stabilization rule.

[Four-sector baseline](023_four_sectors.md) · [Living manuscript](../manuscript/README.md)
