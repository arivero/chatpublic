# Reproduce the iron–nickel test

Run from the discussion directory with NumPy and SciPy. Supplying the figure flag also uses Matplotlib. The mass reader and particle inputs come from the discussion’s frozen mass conventions. [Script](theory_iron_nickel_charm.py) · [Numerical output](theory_iron_nickel_charm_output.txt) · [Research note](../notes/iron_nickel_charm.md) · [Covariance, electronic binding and primary sources](../data/iron-nickel/README.md)

    python3 -I calculations/theory_iron_nickel_charm.py | diff - calculations/theory_iron_nickel_charm_output.txt
    python3 -I calculations/theory_iron_nickel_charm.py --figure calculations/figures/iron_nickel_charm_higgs.png

## Output key

Nuclide coordinates are always neutron count followed by proton count. Energies are in MeV except where a column below specifies GeV, keV or eV. The first eight lines use AME2016. Lines 9–16 repeat them with AME2020.

| Lines | Quantities |
| --- | --- |
| 1, 9 | Number of unflagged masses, then $(N,Z,B/A)$ for the two most bound nuclei in descending order. |
| 2, 10 | $c_n,c_p,c_n-c_p$ and $M_\alpha+M_{\mathrm{Fe}}-M_{\mathrm{Ni}}$. |
| 3–5, 11–13 | Two neighboring nuclide vectors, chemical-potential difference at the change of minimizer, and the aligned charm mass from that pair. The three successive transitions bracket the Fe-58/Ni-62 choice. |
| 6, 14 | Largest $h$ in MeV², limiting nuclide vector, maximum relative phase of the Fe and Ni charges in degrees. |
| 7–8, 15–16 | $m_{D^0}$ in MeV, followed by $M_H$ in GeV for the Breit–Wigner and pole $Z$. First row is alignment, second is the proton bound. |
| 17 | Slope of the dimensionless squared-mass relation, then $dM_H/dm_{D^0}$ in like units at alignment. |
| 18 | Logarithmic sensitivity of $m_{D^0}/v$ to $M_{\mathrm{Ni}}/M_{\mathrm{Fe}}$. In keV, nuclear-only, $G_F$-only and combined standard uncertainties of the ceiling, then measured minus ceiling. Final two columns give the residual in combined standard deviations and the charm precision in keV needed for a three-standard-deviation excess if the central value persists. |
| 19 | Nuclear-only and combined standard uncertainties in keV of the lower charm endpoint, including the hydrogen mass in the covariance. |
| 20 | Upper and lower charm endpoints with NIST electronic binding for H, Fe and Ni, then the *upper* result obtained by using neutral atoms throughout the two-anchor calibration. |
| 21 | Fe-58 mass above its aligned charge in keV in the explicit alternative that fits central $m_{D^0}$ with Ni-62 saturated. |
| 22–25 | Switches for the bcc lattice, electron exchange and charge polarization, Ni-62/Ni-64 coexistence pressure in MeV/fm³, $g_{58}-g_{62}$ in eV per baryon, and its AME mass-only standard uncertainty in the same units. |

## Numerical conventions and checks

Nuclear masses use the existing AME reader with $u=931.49410242$ MeV and $m_e=0.51099895$ MeV. The binding ranking uses $m_n=939.56542052$ MeV and $m_p=938.27208816$ MeV. Particle inputs are $G_F=1.1663788(6)\times10^{-5}$ GeV$^{-2}$, PDG 2026 $m_{D^0}=1864.84(4)$ MeV, $M_Z^{\mathrm{BW}}=91.1879(20)$ GeV and $\Gamma_Z=2.4955(23)$ GeV. The alternative $Z$ is $M_Z^{\mathrm{BW}}/\sqrt{1+(\Gamma_Z/M_Z^{\mathrm{BW}})^2}$. Higgs masses quoted as endpoints use central $Z$ inputs. The plot uses PDG 2026 $M_H=125.13(11)$ GeV. [Particle constants](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-phys-constants.pdf) · [PDG neutral charm](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf) · [PDG gauge and Higgs masses](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf)

The real support test compares every unflagged mass with the two-anchor plane. The complex test intersects every norm bound with the physical phase interval. At the lower endpoint the three saturated mass squares for Fe, Ni and the proton determine the three entries of a real symmetric Gram matrix. Solving that separate linear system reproduces the phase calculation and supplies analytic derivatives for covariance propagation. The code checks the squared-mass identity against the endpoints and all the nuclear inequalities for the alternative in line 21.

For the three-species crust comparison, use equations (5)–(8) of Chamel (2020), a bcc constant $C=-1.4442307515$ and $\alpha^{-1}=137.035999084$. Set $x=p_F/m_e$, $X=1+\alpha/(2\pi)$ when exchange is enabled, and $L_Z=C\alpha Z_{\mathrm{eff}}^{2/3}/(3\pi^2)^{1/3}$ when the lattice is enabled. The effective charge with polarization follows equations (5)–(6). Switching it off sets $Z_{\mathrm{eff}}=Z$. With $\hbar=c=1$ the pressure and the Gibbs free energy per baryon are

$$
P_Z(x)=\frac{m_e^4}{\pi^2}\left[\frac{X}{8}\left\{x(2x^2/3-1)\sqrt{1+x^2}+\operatorname{asinh}x\right\}+\frac{L_Zx^4}{9}\right],
\qquad
g_i=\frac{M_i}{A_i}+Y_i m_e\left[X\sqrt{1+x_i^2}+\frac43 L_{Z_i}x_i\right].
$$

Here $M_i$ is the bare nuclear mass and $Y_i=Z_i/A_i$. Solve $g_{62}=g_{64}$ with a common $x_{\mathrm{Ni}}$, then solve $P_{26}(x_{\mathrm{Fe}})=P_{28}(x_{\mathrm{Ni}})$ before comparing iron. To propagate the covariance, use $dg_i/dP=Y_i/n_{e,i}$ and differentiate the nickel coexistence condition as well as the gap. The pressure conversion uses $\hbar c=197.3269804$ MeV fm. This deliberately restricted comparison uses pure phases. The binary compound is a literature result. [Source equations](../data/iron-nickel/chamel-2020.md) · [Compound calculation](../data/iron-nickel/chamel-fantina-2016.md)
