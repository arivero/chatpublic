# Free-mass controls for the iron–nickel study

The program reads the six bare CODATA 2022 rest masses and the AME2020 Fe–Ni charge solution. Quantities are in MeV unless indicated. The charm mass and both $Z$ conventions are those of the iron–nickel study. [Script](theory_light_mass_controls.py) · [Output](theory_light_mass_controls_output.txt) · [Light-mass discussion](../notes/light_mass_controls.md) · [CODATA extract](../data/iron-nickel/codata2022-rest-masses.tsv)

    python3 -I calculations/theory_light_mass_controls.py | diff - calculations/theory_light_mass_controls_output.txt

| Line | Quantities |
| --- | --- |
| 1 | $2m_p$, $2m_n$, their sum, $M_\alpha$, $2M_\alpha$, $2m_{D^0}$. |
| 2 | Alpha binding energy, free quartet above the measured charm pair, measured charm pair above alpha, deuteron binding energy and the charm–alpha excess above deuteron binding. |
| 3 | $S_\alpha(^{62}\mathrm{Ni})$ with the CODATA alpha, aligned scale increment $(\kappa-1)(K-F)$, and their difference. |
| 4–5 | At alignment and at the proton limit, $\kappa$, unscaled proton, neutron and helium norms, the three scaled norms, and scaled helium minus the physical helium mass. |
| 6 | Phase variable $h$ (MeV²) fixed by $m_n/m_p$, conversion fixed by the free proton, implied $v$ in GeV and implied $m_{D^0}$ in MeV. |
| 7 | Neutron–proton angle in degrees from the measured helium mass, mass proxy per pair at $x=8/33$, its linear and quadratic increments above $M_\alpha/2$, inferred $2X_{132}$ in GeV and its shortfall from $v$ in MeV. |
| 8 | Charm mass from measured $v,m_n,m_p$ in the direct free-charge assignment, measured minus calculated charm mass, and twice that calculated mass minus $M_\alpha$. |
| 9 | Charm mass from the additional deuteron-binding equality, selected $h$ (MeV²), and the two correlated Higgs masses in GeV (Breit–Wigner then pole $Z$). |
| 10–11 | $h$, isoscalar period length, coefficient of $B[(N-Z)/B]^2$ for the unscaled protected norm at alignment and at the proton bound. |
| 12 | Triton–helion splitting from the free-$n,p,\alpha$ quadratic form, measured bare splitting, and required difference of corrections. |
