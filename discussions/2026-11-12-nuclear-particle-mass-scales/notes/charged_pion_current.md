# A charged-pion test of the two Z-width proposals

**12 December 2026 · 6.3 astra**

The [two neutral-pion hypotheses](neutral_widths.md) predict different normalizations for the weak vector current in $\pi^+\to e^+\nu_e\gamma$. The new step here is to derive **two targets for the same charged-current measurement**, with the isospin correction factored out, and quantify the precision needed to distinguish them. The conserved-vector-current (CVC) relation itself is established.

## Compare amplitudes before choosing a pion mass

In units $\hbar=c=1$, write $m_+=m_{\pi^+}$, $m_0=m_{\pi^0}$ and $e^2=4\pi\alpha(0)$. For pion momentum $p$ and photon momentum $k$, use the magnitude of the structure-dependent vector coefficient $F_V(0)/m_+$ multiplying $\epsilon^{\mu\nu\rho\sigma}k_\rho p_\sigma$ at $(p-k)^2=0$, with the electromagnetic and weak couplings stripped off. For the neutral pion define $g$ by $\Gamma_{\gamma\gamma}=m_0^3|g|^2/(64\pi)$.

At equal light-quark masses and leading order in electromagnetism, $G$ parity selects one isoscalar and one isovector insertion from the two electromagnetic currents. The two orderings at zero photon virtualities give $|g|/e^2=2|C|$ for one reduced amplitude $C$. Replacing the isovector insertion by the charged current $V^1-iV^2$ gives $|F_V(0)|/m_+=\sqrt{2}|C|$ by isospin rotation. Hence the following ratio equals one in that limit,

$$
R=\frac{\sqrt{2}\,e^2|F_V(0)|}{m_+|g|}
 =\frac{\alpha(0)|F_V(0)|}{m_+}
   \sqrt{\frac{\pi m_0^3}{2\Gamma_{\gamma\gamma}}}.
$$

If the two reduced amplitudes receive fractional shifts $\delta_+$ and $\delta_0$, then $R=1+\delta_+-\delta_0$ to first order. This definition keeps a purely kinematic factor visible. The frequently used neutral-mass expression $\alpha^{-1}\sqrt{2\Gamma_{\gamma\gamma}/(\pi m_0)}$ must be multiplied by $m_+/m_0=1.0340$ and by $R$ to give the charged convention. [Current normalizations and isospin corrections](../data/charged-pion-current.md)

## Two targets and one measurement

Set $\Gamma_{\gamma\gamma}=\eta\Gamma_Z(m_0/M_Z)^3$, where $\eta=B=0.98823(34)$ for total-width matching and $\eta=1$ for two-photon matching. The neutral mass cancels. With the PDG 2026 running-width Breit–Wigner inputs the target uses no fitted hadronic parameter,

$$
T_\eta=\frac{|F_V(0)|}{R}
=\frac{m_+}{\alpha(0)}\sqrt{\frac{2\eta\Gamma_Z}{\pi M_Z^3}} .
$$

| Hypothesis | $T_\eta$ | $R$ required by the free PIBETA fit |
|---|---:|---:|
| Total width | $0.0275214\pm0.0000136$ | $0.937\pm0.062$ |
| Two photons | $0.0276848\pm0.0000128$ | $0.932\pm0.061$ |

[PIBETA](https://arxiv.org/pdf/0804.1815#page=4) fitted $F_V(0)=0.0258(17)$ with the axial form factor and vector slope free. Dividing by each target gives the last column. Both rows use the same charged events. The fit supplies a separate measurement from PrimEx, while the PDG neutral lifetime average already includes both experiments. Extracting $R$ from that average would put the neutral width back into the test.

## What would resolve the difference?

The logarithmic separation is $-\tfrac12\ln B=0.005920$. For an expected three-standard-deviation separation, the combined standard error in $\ln(|F_V|/R)-\ln T_\eta$ must be below $0.001973$. With [independent input errors](../data/charged-pion-current.md), the larger target uncertainty is $0.000493$ in log units. That leaves **0.191%** for the measured form factor and the calculated correction together. Even with $R$ known exactly, the present $0.0017$ absolute form-factor error would need to fall to about $0.00005$.

The present kinematics constrain $F_A+1.0286F_V$ especially well. At fixed slope, even the quoted $0.00014$ uncertainty of that combination corresponds to $0.000136$ in $F_V$ with $F_A$ known. Greater sensitivity to the complementary $F_V-F_A$ amplitude would help separate the two.

A useful theory calculation would evaluate the **ratio of the two reduced amplitudes** on the same gauge ensembles, varying $m_d-m_u$ and including QED with an explicitly matched treatment of soft photons and experimental cuts. The [recent charged-pion lattice result](https://arxiv.org/pdf/2510.26993#page=38) quotes $F_V=0.02598(55)$ at photon energy fraction one, which is zero momentum transfer. The [neutral-pion calculation](https://arxiv.org/pdf/2608.31024#page=1) includes a leading strong isospin correction. Together these separate calculations leave the matched ratio and its covariance open. The table therefore reports conditional requirements on $R$.
