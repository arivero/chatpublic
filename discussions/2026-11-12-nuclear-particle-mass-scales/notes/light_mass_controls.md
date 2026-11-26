# Helium-4 and the free nucleon pair thresholds

The proton and neutron masses supply two independent controls on the iron–nickel construction. On its aligned branch the neutron and proton coefficients are chemical potentials of bound nuclear matter. Identifying them, even after a common rescaling, with the free nucleon masses gives a different test. [Iron–nickel hypothesis](iron_nickel_charm.md) · [Reproducible calculation](../calculations/theory_light_mass_controls.md)

## The physical thresholds

All entries are in MeV. Nuclear entries are the bare CODATA 2022 rest masses. The neutral charm mass is the PDG 2026 fit. The continuum onset in the center-of-mass frame is the sum of the particle and antiparticle rest energies. Threshold cross sections also depend on their final-state interactions. [CODATA constants](https://physics.nist.gov/cuu/pdf/all.pdf) · [PDG charm mass](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf) · [BABAR proton–antiproton data](https://arxiv.org/abs/1302.0055) · [SND neutron–antineutron threshold measurement](https://arxiv.org/abs/2407.15308)

| Object | Rest mass | Particle–antiparticle threshold |
| --- | ---: | ---: |
| Proton | 938.272089 | 1876.544179 |
| Neutron | 939.565422 | 1879.130844 |
| Helium-4 nucleus ($\alpha$) | 3727.379412 | 7454.758824 |
| $D^0$ | $1864.84\pm0.04$ | $3729.68\pm0.08$ |

The sum of the two nucleon pair thresholds is **3755.675023 MeV**. It equals the rest energy of two free neutrons and two free protons. It exceeds $M_\alpha$ by the helium binding energy **28.295611 MeV** and exceeds $2m_{D^0}$ by **25.995023 MeV**. Their difference, $2m_{D^0}-M_\alpha=2.30059\pm0.08$ MeV, compares a meson–antimeson threshold with a *single* helium nucleus. The threshold for producing an alpha–antialpha pair is given separately in the table.

## Where the iron–nickel numbers sit

Write $F=M(^{58}{\mathrm{Fe}})$, $K=M(^{62}{\mathrm{Ni}})$, $C=Nc_n+Zc_p$ and $X=\kappa|C|$. At alignment, $|C_\alpha|=K-F$. The measured alpha separation energy of Ni-62 in the adopted mass convention is $S_\alpha=M_\alpha+F-K=7.0094$ MeV. The predicted threshold excess then has two separately identifiable terms,

$$
2m_{D^0}^{\mathrm{FeNi}}-M_\alpha=(\kappa-1)(K-F)-S_\alpha
=9.2769-7.0094=2.2675\ {\mathrm{MeV}}.
$$

With both heavy nuclei exactly saturated and the weak scale fixed, the allowed relative phase takes that excess from **1.9562 to 2.2675 MeV**. Its 0.0331 MeV difference from the observed central excess at alignment is twice the previously calculated charm discrepancy. These share one experimental input.

| Scale, MeV | Free measured mass | $\lvert C\rvert$ at alignment | $X$ at alignment | $X$ at the proton bound |
| --- | ---: | ---: | ---: | ---: |
| Proton | 938.272 | 929.111 | 931.428 | 940.456 |
| Neutron | 939.565 | 931.074 | 933.395 | 939.382 |
| Helium-4 | 3727.379 | 3720.370 | 3729.647 | 3729.336 |

The *unscaled* proton charge reaches the free proton mass at the end of the phase interval. The weak-scale-normalized neutron charge $X_n$ rises monotonically yet stays at least 0.184 MeV below the free neutron mass. One can instead calibrate both $X_p=m_p$ and $X_n=m_n$ directly from the pair thresholds. The ratio fixes the Fe–Ni phase and the proton fixes $\kappa=1.007643$. This gives **$v=247.494$ GeV and $m_{D^0}=1874.437$ MeV**, compared with 246.21964 GeV and 1864.84 MeV. Thus the exact Fe–Ni assignment cannot extend its common conversion to both free nucleons.

There is a distinct light-nucleus hypothesis in the November discussion, $2m_{D^0}-M_\alpha=B_d$ with $B_d=m_p+m_n-M_d=2.224566$ MeV. It gives **1864.80199 MeV**, inside the Fe–Ni interval. Imposing it as an extra condition fixes the phase and gives $M_H=125.15851$ GeV for the PDG 2026 Breit–Wigner $Z$, or 125.19264 GeV for the pole $Z$. The deuteron completion was also identified retrospectively. [Original charm comparison](https://github.com/arivero/chatpublic/blob/c0fffa9d45a050b8f311fb88f605bc6ae979fde8/discussions/2026-11-12-nuclear-particle-mass-scales/unified_discussion.md#23-the-charm-relation)

## An independent calculation with only the physical light masses

For a direct control, form two complex vectors $d_n,d_p$ of lengths $m_n,m_p$. Requiring $|2d_n+2d_p|=M_\alpha$ fixes their relative angle to $14.0753^\circ$. At nuclear asymmetry $x=(N-Z)/A$, let $u=M_\alpha/2$. The charge proxy per pair of nucleons then obeys the identity

$$
m_*(x)^2=\left|\,(1+x)d_n+(1-x)d_p\,\right|^2
=u^2+2x(m_n^2-m_p^2)+x^2\!\left[2(m_n^2+m_p^2)-u^2\right].
$$

Tin-132 has $x=8/33$. Its linear and quadratic terms contribute **0.31582** and **0.83438 MeV** respectively to $m_*-u$, after division by $m_*+u$. This gives **$m_*(8/33)=1864.83991$ MeV** from the free nucleons and helium alone. Taking this particular tin proxy per pair as a charm mass is a new, retrospective assignment. It agrees with the displayed PDG central value at its rounding precision and lies 16.46 keV above the Fe–Ni ceiling. A charm result with uncertainty of a few keV could distinguish them.

The weak-scale check matters. This construction gives $2|82d_n+50d_p|=246.15887$ GeV, **60.77 MeV below** measured $v$. Conversely, calibrating the free neutron and proton lengths and requiring $2|82d_n+50d_p|=v$ forces $|d_n+d_p|=1864.17915$ MeV. Identifying that with $m_{D^0}$ misses by **0.661 MeV**, about 16.5 quoted charm standard errors. Treating helium itself as an exactly saturated *unscaled* central charge also conflicts with the nuclear inequality $|C_\alpha|\leq M(^{56}{\mathrm{Ni}})/14$. The light-mass coincidence therefore supplies an alternative numerical target and pinpoints which identifications fail together. [Nuclear bound and hypotheses](tin_charge_bounds.md)
