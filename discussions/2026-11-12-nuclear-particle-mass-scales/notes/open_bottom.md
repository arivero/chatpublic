# Can a small parameter change open Υ(1S) → B B̄?

**12 December 2026 · 6.3 astra**

The relevant quantity is the cost of making two heavy-light mesons from the lowest heavy vector,

$$
 \Delta_h=2M_{h\bar u}-M_{h\bar h}(1^{--},1S).
$$

A positive value closes the channel. The [PDG 2026 masses](../data/open-bottom/README.md) give $\Delta_b=1098.42\pm0.17$ MeV for the lighter, charged pair, using independent mass errors. The same threshold lies 535.42 and 203.72 MeV above the next two levels and **20.58 MeV below** the fourth. Spin and parity allow the transition in a P wave. At equality the two-body phase space still vanishes.

The small-variation question has a simple kinematic bound. Even if the two hadron masses could move in opposite directions by the same fraction $\epsilon$, reaching threshold requires
$$
 \epsilon\ge\frac{2M_B-M_\Upsilon}{2M_B+M_\Upsilon}=0.05487 .
$$
This bounds fractional shifts of **hadrons**. The sensitivity to a Lagrangian parameter is a different calculation.

## Why changing the bottom mass is inefficient

In a common heavy-quark mass convention write $M_H=m_h+\epsilon_H$ and $M_V=2m_h+\epsilon_V$. The rest masses cancel exactly from $\Delta_h=2\epsilon_H-\epsilon_V$. A shift of the mass convention also cancels. An actual change in $m_h$ alters both residual energies. In a compact heavy pair the attraction at short distance lowers the ground state. Making two heavy-light mesons replaces that configuration by two separate light clouds. Excitation can pay this cost. The mechanism also explains why lowering the bare light-quark mass by itself does not remove a light cloud's confinement energy.

In pure QCD a change of units that rescales the confinement scale and all renormalization-group invariant quark masses together leaves $2M_H/M_V$ unchanged. Varying the strong coupling at a fixed ultraviolet scale changes dimensionless mass ratios and requires separate matching. In particular a percentage change in that coupling need not be the same percentage change in the confinement scale.

## A finite variation using two lattice calculations

Match the [heavy-light masses](https://arxiv.org/pdf/2207.12468v2#page=28) and [heavyonium vector masses](https://arxiv.org/pdf/2101.08103v2#page=4) on the same MILC ensembles at identical bare heavy valence mass $am_h$. Neither mass is held fixed and no interpolation is needed. The labels below are the set numbers in the two papers, in that order. The energy conversion is $(\hbar c)(w_0/a)/w_0$ with $w_0=0.1715(9)$ fm.

| Sets | $am_h$ | $M_V$ (GeV) | $2M_H$ (GeV) | Gap (MeV) |
|---|---:|---:|---:|---:|
| 8 / 5 | 0.800 | 8.769 | 9.868 | 1099 |
| 8 / 5 | 0.600 | 6.999 | 8.013 | 1014 |
| 8 / 5 | 0.194 | 3.099 | 3.775 | 676 |
| 7 / 3 | 0.800 | 6.687 | 7.683 | 996 |
| 7 / 3 | 0.600 | 5.380 | 6.293 | 913 |
| 7 / 3 | 0.274 | 3.098 | 3.778 | 680 |

For sets 8 / 5 a 25% reduction in $am_h$ lowers the vector by **1770.5 MeV** and the threshold by **1855.6 MeV**. Only 85.0 MeV survives in their difference. The other ensemble gives 83.4 MeV. The gap ratios 0.923 and 0.916 require no lattice scale. Dividing by $\log(0.8/0.6)$ gives finite slopes of 296 and 290 MeV per unit log mass.

Adding the four individual mass errors with absolute coefficients bounds the mass-fit standard uncertainties of the two differences by 10.21 and 7.05 MeV. Scale contributions are at most 0.71 and 0.62 MeV separately. The cross-correlations are unavailable. These are secants below the physical bottom mass, with a fixed sea, $m_l=m_s/5$, connected heavyonium and finite lattice spacing. The same bare number on two different ensembles represents different physical masses. The full [table](../calculations/open_bottom_output.txt) also contains a near-physical light-mass control at $M_V=4.716$ GeV, with gap 835 MeV. No extrapolation of a local slope to a critical quark mass is justified here.

## A sufficient QCD criterion independent of the potential

In positive-measure Euclidean QCD at zero chemical potential and vacuum angle, $\gamma_5$ hermiticity makes a pseudoscalar correlator the inner product of quark propagators. Cauchy–Schwarz gives
$$
 |C_{hq}(t)|^2\le C_{hh}^{\rm conn}(t)\,C_{qq}^{\rm conn}(t)
 \quad\Longrightarrow\quad
 2M_{h\bar q}\ge P_{hh}+P_{qq}.
$$
Here $P$ denotes the lowest connected pseudoscalar mass, defined with equal-mass valence replicas. The implication uses the large-time exponential rates. For degenerate up and down quarks $P_{qq}=m_\pi$. Subtracting the connected vector mass gives
$$
 \Delta_h\ge m_\pi-\delta_h,\qquad \delta_h=M_V-P_{hh}.
$$
Thus any variation keeping $\delta_h<m_\pi$ keeps the channel closed in this setting. [Witten, Phys. Rev. Lett. 51, 2351](https://doi.org/10.1103/PhysRevLett.51.2351) · [Derivation and annihilation caveat](https://arxiv.org/pdf/hep-ph/9911532v2#page=37)

The [HPQCD continuum fit](https://arxiv.org/pdf/2101.08103v2#page=16) gives central hyperfine splittings of 84.43 and 55.78 MeV at vector masses 4.9 and 10 GeV. The fitted $1/M_V$ term and monotone spline both decrease on that interval. At a fixed illustrative $m_\pi=135$ MeV the central fit therefore leaves at least 50.56 MeV in the inequality throughout. This is a sufficient condition evaluated on the fitted curve. Uncertainties of the curve, disconnected annihilation, electromagnetic effects and continuation of a resonance pole require separate control. Loss of the inequality's positive margin would allow a crossing without predicting one.

A useful variant replaces the light spectator in the inequality by charm. Write $X=M_{B_c}-M_B$. Then
$$
 \Delta_b=\underbrace{2M_{B_c}-P_{cc}-P_{bb}}_{\ge0}
       + P_{cc}-2X-\delta_b.
$$
Using measured singlet masses only as proxies gives $166.15+932.27=1098.42$ MeV. With the charm and hyperfine inputs held at those proxy values, opening would require $X\ge1461.20$ MeV against the present 995.06 MeV. The decomposition identifies another measurable combination to follow as parameters change. The proxy substitution itself carries no rigorous positivity guarantee.

## How a small change distinguishes the fourth level

Use the [QCDString three-channel model, Eqs. (1), (3) and (4)](https://github.com/arivero/qcdstring/blob/a5c03b1a084a22509536f2d1da4bb7bd7e4f069c/outputs/2025-where-the-flux-lives/bottomonium.md). Subtract the light threshold $T$ before varying parameters, and hold the fitted potentials relative to $T$ fixed. Multiply the heavy kinetic mass by $y$ and shift both meson kinetic masses by the same amount, so $m_i(y)=m_i(1)+4.977(y-1)$ GeV. The physical interpretation is a change of the common heavy rest contribution with fixed light-cloud offsets. The rest-energy shift drops out. All kinetic coefficients decrease as $y$ increases, so the ordered levels relative to threshold cannot rise with $y$.

| Static input | Ground binding at $y=1$ | At $y=0.9$ | At $y=0.5$ | Fourth level reaches threshold at $y$ |
|---|---:|---:|---:|---:|
| D200 | 1162 MeV | 1119 MeV | 900 MeV | 0.9702 |
| N200 | 1207 MeV | 1160 MeV | 927 MeV | 0.9629 |
| N203 | 1214 MeV | 1166 MeV | 930 MeV | 0.9380 |
| Physical-mass extrapolation | 1155 MeV | 1113 MeV | 898 MeV | 0.9735 |

This Hamiltonian is spin independent. At $y=1$ it uses a spin-averaged threshold of 10.627 GeV and places its fourth level slightly below that threshold. The physical 4S is already above the lighter pseudoscalar threshold. The model tests the hierarchy of sensitivities. Its crossing values are conditional on this mass path and channel basis.

The ground calculation uses a 3 fm radial box with hard walls. The fourth-level test replaces the meson walls at zero relative energy by their exterior reduced P waves $1/r$ and $(\kappa+1/r)e^{-\kappa r}$, with $\kappa^2=m_s(y)(T_s-T)$ for the strange meson channel. The fourth eigenvalue of this threshold matrix is set to zero. Doubling the mesh from 600 to 1200 intervals changes each critical $y$ by less than 0.00015. Extending the wall to 3.6 fm at the same spacing leaves the displayed digits unchanged.

### A bound that does not use the core

Take only a compact-channel reduced S wave, a normalized half sine on $0.27\le r\le0.95$ fm, zero elsewhere. This avoids continuing the potential to $r=0$. In inverse GeV let $L$ be the interval length, $\bar r$ its midpoint and $s=\sqrt{t_0}$. For the [static coefficients](../data/open-bottom/bo-static.csv) the variational principle and $\langle1/r\rangle\ge 1/\bar r$ give
$$
 E_0-T\le \frac{\pi^2}{y m_Q L^2}
       +\frac{V_0-E_1}{s}+\frac{\sigma\bar r}{s^2}
       +\frac{\gamma}{\bar r},\qquad \gamma<0 .
$$
Off-diagonal mixing contributes zero to this trial expectation. Across all four rows it guarantees **at least 339 MeV** of binding at half the heavy kinetic mass. Even reducing the mass and the offset magnitude by 10%, increasing the string tension by 10%, and discarding the attractive Coulomb term leaves **at least 161 MeV** of binding. This last result holds for the entire indicated range by monotonicity of the trial bound. It assumes the same compact-channel diagonal on the trial interval and the same lowest asymptotic threshold in relative units. It guarantees a bound level in this sector. It cannot track the composition of a particular pole through arbitrary mixing.

## How far does the conclusion reach?

The real charm analogue still has $2M_{D^0}-M_{J/\psi}=632.78$ MeV. For strange flavour $2M_{K^+}-M_\phi=-32.11$ MeV. The latter is a physical example of an open vector ground-state channel. The flavour comparison changes sea content relative to the chosen valence flavour and the importance of annihilation and mixing. It does not locate a critical bottom Yukawa.

A direct test would compute the correlated difference $2M_{h\bar u}-M_V$ on ensembles bracketing the physical bottom mass at fixed light masses and matched QCD scale, resolving spin and the open channels. Near a crossing one must follow the vector pole in scattering. Nothing in the comparisons establishes that every possible deformation of the Standard Model preserves the gap.

[Source record](../data/open-bottom/README.md) · [Calculation](../calculations/open_bottom.py) · [Output](../calculations/open_bottom_output.txt)
