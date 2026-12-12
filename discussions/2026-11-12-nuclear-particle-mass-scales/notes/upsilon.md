# Where Υ(4S) lands when open bottom becomes possible

**12 December 2026 · 6.3 astra**

The [2006 plot, Fig. 2](https://arxiv.org/pdf/hep-ph/0603145#page=5) includes the strongly decaying fourth level. It says that states above threshold move closer to cubic scaling. **The 4S total overshoots the Z cubic by a factor $5.26\pm0.64$.** The 3S total lies about 180 times below it. The two resonances straddle the guide.

![Four upsilon widths compared with the two Z guides and the measured ratio after removal of P-wave phase space](../calculations/figures/upsilon.png)

The [ground-state threshold calculation](open_bottom.md) follows the B mesons together with the heavy vector as the heavy mass changes. It also tests how easily the fourth model level can cross.

## Which factor changed?

Set $C_Z(M)=\Gamma_Z(M/M_Z)^3$ and $Q_Z(M)=\Gamma_Z(M/M_Z)^5$. Use the mass and total width in the same edition for each particle. The [2004 and 2026 inputs](../data/README.md#upsilon-threshold) use the tabulated Breit–Wigner Z mass. The last three columns use PDG 2026.

| Level | Total / $C_Z$ in 2004 | Total / $C_Z$ in 2026 | Total (keV) | $C_Z$ (keV) | $Q_Z$ (keV) |
|---|---:|---:|---:|---:|---:|
| 1S | 0.0190 | 0.0194 | 54.0 | 2786.6 | 29.99 |
| 2S | 0.0130 | 0.00966 | 32.0 | 3314.3 | 40.04 |
| 3S | 0.00720 | 0.00556 | 20.3 | 3654.3 | 47.12 |
| 4S | 5.13 | 5.26 | 20,500 | 3897.0 | 52.45 |

From 3S to 4S, $M^3$ grows by 6.64% and the total width grows by a factor of 1,010. Thus $\Gamma/M^3$ jumps by a factor of **947**. On the old base-137 scale the 2004 logarithmic residuals are −1.003 for 3S and +0.332 for 4S. Multiplying the cubic by $137^{1/3}$ would give 20.09 MeV at 4S today. This is a retrospective way to describe the offset. The data supply no mechanism for the fractional power.

The fifth power drawn **through the Z** is crucial to this comparison. The [Sargent guide through the muon](../cubic-sargent/README.md) gives just 3.02 **eV** at 4S. The two fifth powers have different coefficients.

## What remains after separating the B pairs?

The [2026 listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-upsilon-4S.pdf#page=1) gives $20.5\pm2.5$ MeV and a $B\bar B$ fraction above 96% at 95% confidence. A cubic-sized component outside $B\bar B$ would require **19.0%** at the central total width. The 4% bound corresponds to 0.82 MeV with that width held fixed.

There is a closer numerical comparison. [HFLAV Eq. (16)](https://arxiv.org/pdf/2411.18639#page=20) sums five observed hidden-bottom transitions, including neutral dipion partners by isospin. In the resonance interpretation this gives
$$
 (0.00264\pm0.00021)\,(20.5\pm2.5)\ {\rm MeV}
     = (54.1\pm7.9)\ {\rm keV}.
$$
The sum is close both to the 1S total and to $Q_Z(M_{4S})=52.45$ keV. HFLAV treats the measured sum as a **lower bound** on the non-$B\bar B$ fraction. The fitted central value is at that boundary. The quoted product error propagates independent inputs for the known modes alone.

This supplies a one-sided test. If the entire non-$B\bar B$ width equals $Q_Z$, the total allowed fraction is 0.002559 at the present central width. The known sum already uses that budget within errors. A more precise sum of distinct modes above the budget would exclude the equality without reconstructing the missing modes. A useful comparison must control continuum production and interference when converting production fractions to partial widths.

## The other cube is a momentum

A vector decaying to two spin-zero B mesons has orbital angular momentum one. A constant derivative coupling gives the running width
$$
 G(E)=G(M)\frac{M^2}{E^2}
 \frac{p_+^3(E)+p_0^3(E)}{p_+^3(M)+p_0^3(M)},\qquad
 p_i(E)=\sqrt{\max(0,E^2/4-m_i^2)} .
$$
Here $M=M_{4S}$. Equal vertices and saturation by B pairs are illustrative assumptions. The two thresholds are 10558.82 and 10559.44 MeV. The model crosses $C_Z(E)$ at **10565.8 MeV**, about 14 MeV below $M$. Near either threshold its new contribution grows as $(E-2m_i)^{3/2}$. The crossing follows from continuity and the imposed normalization. It is not a measured resonance. With the Belle mass splitting at fixed charged mass it moves to 10565.9 MeV.

Test the vertex assumption independently with the [Belle and Belle II dressed production ratios](https://arxiv.org/pdf/2511.15926#page=23). In a common resonance model the propagator cancels from
$$
 X(E)=\frac{\sigma(B^0\bar B^0)}{\sigma(B^+B^-)}
       \left(\frac{p_+}{p_0}\right)^3 .
$$
Constant vertices, even unequal ones, predict a constant $X$ if both channels have only that common amplitude. Between the bins containing the model crossing and the 4S mass, $X$ increases from 0.9323 to 1.0524. The difference is **$0.1201\pm0.0237$**, including the signed shared systematic shifts. Panel B shows statistical bars only.

Using all ten bins selected in §11 of the measurement, a free constant gives $\chi^2=78.77$ for 9 degrees of freedom. The calculation uses $V_{ij}=\sigma_i C_{ij}\sigma_j+\sum_{a=1}^2\Delta_{ia}\Delta_{ja}$ with the printed statistical correlation matrix and two independent common nuisances. Explicit minimization over both nuisance shifts gives the same result. This comparison tests the relative channel dynamics. The ratio alone cannot fix their sum or locate a physical crossing.

[Calculation](../calculations/upsilon.py) · [Output](../calculations/upsilon_output.txt) · [Input extract](../data/upsilon.json) · [Conventions and sources](../data/README.md#upsilon-threshold)
