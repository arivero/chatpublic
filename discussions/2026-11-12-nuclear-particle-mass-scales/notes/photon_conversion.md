# Which pion width loses the electron mass logarithm?

**12 December 2026 · 6.3 astra**

The [2005 comparison](neutral_widths.md) used the total width on each side. The two-photon formula used to motivate it counts only one final state. A way to distinguish the proposals is to ask what becomes of a photon that converts internally to $e^+e^-$.

With the electromagnetic coupling held fixed at high momentum, the two-real-photon rate retains an electron mass logarithm. **Counting the converted photon with unit weight cancels this logarithm.** The muon provides a control. It contributes virtually, but a neutral pion cannot produce a real muon pair. Neither pion rate is protected against both mass variations.

![Logarithmic response of the neutral-pion width as a lepton mass moves through the pair threshold](../calculations/figures/photon_conversion.png)

The plot varies one lepton at a time. It shows the order-$\alpha$ contribution from that lepton, with the pion mass and the hadronic transition form factor fixed. The vertical scale is multiplied by 1,000. The result gives a reason to compare inclusive observables. It leaves the numerical value of the Z-to-pion normalization open.

## A deformation with specified inputs

Take a charged lepton of mass $m$ and unit charge. Hold the spacelike effective charge $\alpha_Q$ fixed at $Q=M_Z$ and keep the remaining hard inputs fixed. In the variation keep just the lepton vacuum polarization and real conversion at first relative order in QED. Treat the hard inclusive $\Gamma_Z/M_Z^3$ as insensitive to a light final-state mass at leading power. This is the comparison appropriate to an inclusive decay with final-state radiation summed and short-distance couplings supplied. A fit to the $e^+e^-$ line shape also has initial-state radiation. The deformation does not refit that line shape or vary the low-energy coupling independently.

Write $M=m_{\pi^0}$, $r=4m^2/M^2$, $c=2\alpha_Q/(3\pi)$ and
$$
 f(x)=\frac{F_{\pi\gamma^*\gamma}(xM^2,0)}{F_{\pi\gamma^*\gamma}(0,0)},\qquad
 W(x)=(1-x)^3 |f(x)|^2 .
$$
Here $x$ is the squared dilepton mass in units of $M^2$. The [Dalitz spectrum](https://arxiv.org/pdf/1809.01153#page=2) and the [one-loop vacuum polarization](https://arxiv.org/pdf/1305.0581#page=3) give respectively
$$
 I(r)=\int_r^1 \frac{dx}{x}\, W(x)\sqrt{1-r/x}\left(1+\frac{r}{2x}\right),\qquad
 V(Q,m)=6\int_0^1 dz\,z(1-z)\log\left[1+\frac{Q^2 z(1-z)}{m^2}\right].
$$
Set $I=0$ for $r\ge1$. The Dalitz rate relative to the real-photon rate is $cI$. The varied lepton contributes $-cV$ when expressing $\alpha(0)^2$ in terms of $\alpha_Q^2$. Both factors of the charge matter here. Using $\alpha(0)$ instead of $\alpha_Q$ in $c$ changes the result only at the next order, and is the numerical convention below.

Count the two-photon channel once and the Dalitz channel with constant weight $w$. Relative to the Born width at $\alpha_Q$, the mass-dependent correction to $\Gamma_w$ is $c(wI-V)$. At $m\ll M,Q$,
$$
 I=\log(M^2/m^2)-7/2+D_f+o(1),\qquad
 D_f=\int_0^1\frac{dx}{x}(1-x)^3(|f(x)|^2-1),\qquad
 V=\log(Q^2/m^2)-5/3+o(1).
$$
Hence
$$
 \frac{\partial\log\Gamma_w}{\partial\log m}
 \longrightarrow \frac{4\alpha_Q}{3\pi}(1-w)
$$
at this order. The coefficient uses only $f(0)=1$. Among constant weights the cancellation selects $w=1$. A smooth acceptance $w(x)$ with $w(0)=1$ also cancels the leading logarithm. Holding $\alpha(0)$ fixed instead removes the virtual term from this pion calculation, giving $-4\alpha(0) w/(3\pi)$. The hard electroweak prediction would then have to be rematched.

## The finite-mass result and the closed channel

Differentiating before expanding and putting $v=\sqrt{1-r/x}$ gives
$$
\begin{aligned}
 H &= -\tfrac12\partial_{\log m}V
   =6\int_0^1 dz\,z(1-z)\frac{Q^2z(1-z)}{m^2+Q^2z(1-z)},\\
 J &= -\tfrac12\partial_{\log m}I
   =\frac32\int_0^{\sqrt{1-r}} (1-v^2)\,
                  W\left(\frac{r}{1-v^2}\right)dv,\quad r<1,\\
 \partial_{\log m}\log\Gamma_w &= 2c(H-wJ)+O(\alpha_Q^2).
\end{aligned}
$$
The lower boundary term in $I$ vanishes. For a closed channel put $J=0$. If $W$ decreases from one to zero, $J$ decreases from one to zero as the mass rises. This follows directly by extending the integrand by zero once its argument exceeds one. Both the pointlike and the polynomial form factors used here satisfy that condition. Near threshold $I\sim(16/105)|f(1)|^2(1-r)^{9/2}$ at tree level, from integrating $(1-x)^3\sqrt{x-r}$ with the remaining prefactor tending to $3/2$. This threshold expansion omits higher-order Coulomb effects in the slow pair.

| Varied mass | Two photons, $w=0$ | Including conversion, $w=1$ |
|---|---:|---:|
| Electron | 0.00309709 | 0.00000078 |
| 30 MeV | 0.00309709 | 0.00181453 |
| Muon | 0.00309707 | 0.00309707 |

Entries are the calculated first-order contributions to the logarithmic derivative. The small electron remainder is below the scale at which uncomputed higher orders could matter. The muon term is unsuppressed at this order. Thus an identity that holds under independent lepton-mass variations would require additional matching. For example, if the only compensation entered as a factor $1/F_{\rm eff}^2$ in the pion width, it would require $\partial\log F_{\rm eff}/\partial\log m_\mu=cH_\mu\simeq0.00155$. A relation at a single vacuum need not obey that derivative.

**A further check on inclusiveness.** In the independent photon conversion approximation let $b=\alpha(0)\log(M^2/m_e^2)/(3\pi)$. Keeping just the highest electron logarithm at each order, single conversion contributes $2b+2b^2$ relative to the real-photon rate, in agreement with the double logarithm of [Eq. (19)](https://arxiv.org/pdf/1809.01153#page=5). Two conversions contribute $b^2$ from the two separate collinear regions. At this accuracy the virtual factor is $(1-b)^2$. Once $w=1$, giving double conversion weight $u$ leaves
$$
 (1-b)^2[1+2b+(2+u)b^2]=1+(u-1)b^2+O(b^3).
$$
This explains why the double-Dalitz mode belongs in a leading-log inclusive comparison. No finite second-order rate is inferred from this approximation.

## What scale represents the conversion?

Define an electron-only spacelike scale $Q_*$ by $V(Q_*,m_e)=I(r_e)$. It exists uniquely because $V$ increases continuously from zero to infinity. In the light-mass limit,
$$
 Q_* = M\exp(-11/12+D_f/2).
$$
The exact one-loop integral gives **53.963 MeV** for $f=1$ and **54.394 MeV** for the [dispersive slope and curvature](../data/README.md#photon-conversion). This is the scale at which the change in $\alpha^2$ from the electron loop represents the first Dalitz correction. It depends on the coupling definition and the measured final states. It supplies no independent meson mass prediction.

## A second final state in physical units

Use the published radiatively inclusive ratio $R_D=\Gamma(\pi^0\to e^+e^-\gamma(\gamma))/\Gamma_{\gamma\gamma}$ here, separately from the one-loop exercise. If $S=\Gamma_Z(M/M_Z)^3$ and $B=\operatorname{Br}(\pi^0\to\gamma\gamma)$, the absolute Dalitz predictions are $BSR_D$ and $SR_D$. With PDG 2026 running-width Breit–Wigner inputs and [the published full and restricted ratios](https://arxiv.org/pdf/1809.01153#page=4), the results in **millielectronvolts** are

| Matching hypothesis | All dilepton masses | $x>0.232$ |
|---|---:|---:|
| Total pion width equals $S$ | $95.800\pm0.106$ | $3.039\pm0.016$ |
| Two-photon width equals $S$ | $96.941\pm0.102$ | $3.075\pm0.016$ |

The errors use independent marginals. The partial sample is contained in the full one. A branching ratio alone cancels the common normalization. A test requires an absolute partial width, for example from an independent direct lifetime and a branching fraction with their covariance. The form-factor shape by itself cannot choose between the hypotheses.

[Inputs and literature](../data/README.md#photon-conversion) · [Calculation](../calculations/photon_conversion.py) · [Numerical results](../calculations/photon_conversion_output.txt)

Run `python3 -I calculations/photon_conversion.py --figure` from this discussion. The checks use a separate integral for the virtual term, numerical derivatives across both regimes, the threshold asymptotic and the light-electron expansion. Neither nuclear masses nor the Higgs mass enter.
