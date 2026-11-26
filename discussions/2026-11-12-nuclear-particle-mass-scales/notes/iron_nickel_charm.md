# What iron-58 and nickel-62 predict for charm

If the two most tightly bound nuclei saturate the same additive charge, the tin–charm assignment gives **$m_{D^0}\leq1864.82345$ MeV**. Equality corresponds to aligned charges. Allowing an arbitrary relative phase and imposing the mass bound on all 2,550 unflagged AME2020 entries gives a lower endpoint of **1864.66779 MeV**, set by the free proton. The accompanying Higgs-mass prediction varies along a single curve. The PDG 2026 charm result, $1864.84\pm0.04$ MeV, is 16.55 keV above the ceiling, a difference of 0.41 standard deviations. The choice of the two nuclei was made after inspecting the charm fit. [Starting hypothesis](tin_charge_bounds.md) · [PDG charm fit](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf) · [Calculation and numerical output](../calculations/theory_iron_nickel_charm.md)

The free nucleon pair thresholds and the physical helium-4 mass give separate tests of the charge assignment. The two proposed mechanisms address its nuclear shape and its relative normalization. [Physical mass controls](light_mass_controls.md) · [Joint Skyrme–duality and scalar–coupling constructions](paired_mass_mechanisms.md)

## Why these two nuclei?

Rank the evaluated bare nuclei by binding energy per nucleon $b=(Nm_n+Zm_p-M)/A$. In both AME2016 and AME2020, nickel-62 is first and iron-58 second. Let $F=M(^{58}\mathrm{Fe})$, $K=M(^{62}\mathrm{Ni})$, and $q=(N,Z)$. The unique real charge $C_0(q)=Nc_n+Zc_p$ saturating both is fixed by the two nuclear masses.

$$
32c_n+26c_p=F,\qquad 34c_n+28c_p=K,\qquad
c_n=931.073567,\quad c_p=929.111437\ {\mathrm{MeV}}.
$$

Every mass in the unflagged tables obeys $M_i\geq C_0(q_i)>0$. There is a thermodynamic reason to consider this plane. At zero temperature, make an ideal mixture of separated nuclei at fixed proton fraction $Y$. Its minimum rest energy per baryon is the lower convex envelope of $M_i/A_i$ against $Y_i=Z_i/A_i$. Between $Y_{\mathrm{Fe}}=26/58$ and $Y_{\mathrm{Ni}}=28/62$, a mixture of Fe-58 and Ni-62 attains that envelope. Throughout this interval the neutron and proton chemical potentials are fixed at $c_n,c_p$.

Equivalently, scan $\eta$ in $\min_i(M_i+\eta Z_i)/A_i$. At $\eta=m_n-m_p$ this selects the largest $b$, hence Ni-62. Increasing $\eta$ first brings Fe-58 into equilibrium with it. The difference in their $b$ values, 2.232 keV per baryon, is divided by the small charge-fraction difference $Y_{\mathrm{Ni}}-Y_{\mathrm{Fe}}=3/899$. This adds 0.669 MeV to $m_n-m_p$, giving $\eta=c_n-c_p=1.96213$ MeV. The ideal mixture selects the coefficients over a finite composition interval. Evaluating the same plane at tin-132 or helium-4 extrapolates beyond that interval. [AME2016, part II](https://www-nds.iaea.org/amdc/ame2016/AME2016-b.pdf) · [AME2020, part II](https://doi.org/10.1088/1674-1137/abddaf)

The adjacent changes of minimizer test how much the particle result depends on the chosen pair. Each line below independently imposes positive alignment and both mass equalities.

| Nuclear pair in order of increasing $\eta$ | $\eta$ (MeV) | Assigned $m_{D^0}$ (MeV) |
| --- | ---: | ---: |
| Fe-56 and Ni-62 | 0.96585 | 1865.06556 |
| Ni-62 and Fe-58 | 1.96213 | 1864.82345 |
| Fe-58 and Ni-64 | 2.67042 | 1864.65135 |

A single saturated Ni-62 admits the entire interval of slopes between the first two rows. The second saturation is what makes the 17 keV comparison possible.

## The aligned result and its uncertainty

Write $t=(82,50)$ for tin-132, $a=(2,2)$ for helium-4 and $s=t+25a$ for the tin pair. The extra hypothesis maps $v/2$, $2m_{D^0}$ and $M_Z+M_H$ to $\kappa |C(t)|$, $\kappa |C(a)|$ and $\kappa |C(s)|$, respectively, with one positive $\kappa$. Since $q_{\mathrm{Ni}}-q_{\mathrm{Fe}}=a$, alignment fixes the isoscalar coefficient $c_n+c_p=(K-F)/2$. Eliminating $\kappa$ gives an expression in the nuclear mass ratio $r=K/F$,

$$
\frac{m_{D^0}}{v}
=\frac{c_n+c_p}{2(82c_n+50c_p)}
=\frac{3(r-1)}{4(149-133r)}.
$$

The AME2016 and AME2020 central values are 1864.823390 and 1864.823451 MeV. These evaluations share data. With the AME2020 Fe–Ni covariance included, the mass inputs contribute 0.497 keV of standard uncertainty and $G_F$ contributes 0.480 keV, giving **0.691 keV** in quadrature. This quantifies the input precision conditional on the model. Replacing the electronic binding fit by NIST total binding energies moves the result by $-0.019$ keV. Using neutral atomic masses as the charge-bearing objects changes the hypothesis and gives 1864.94259 MeV. The prescribed objects are bare nuclei. [Covariance and atomic inputs](../data/iron-nickel/README.md)

Exact saturation matters more than the mass-table error. For example, retain Ni-62 saturation and let the real Fe-58 charge fall **13.182 keV** below its mass. That plane still obeys every nuclear inequality and reproduces the PDG central charm value exactly. A theory claiming the keV precision of the aligned result must control differential binding corrections on this scale.

## What survives arbitrary complex phases

Keep both nuclei exactly saturated. Choose $C_{\mathrm{Fe}}=F$, $C_{\mathrm{Ni}}=K e^{i\theta}$ and put $h=4FK\sin^2(\theta/2)$. The Fe and Ni charge vectors are linearly independent. For $q=u q_{\mathrm{Fe}}+w q_{\mathrm{Ni}}$ the full family obeys

$$
u=\frac{28N-34Z}{12},\qquad w=\frac{32Z-26N}{12},\qquad
|C(q)|^2=(uF+wK)^2-uw h.
$$

The coefficients of $h$ for $a,t,s$ are $1,19817/9,4292/9$. Write $A=C_0(a)$, $T=C_0(t)$ and $S=C_0(s)$. The normalized squared observables are

$$
U=\left(\frac{4m_{D^0}}v\right)^2=\frac{A^2+h}{T^2+(19817/9)h},\qquad
V=\left(\frac{2(M_Z+M_H)}v\right)^2=\frac{S^2+(4292/9)h}{T^2+(19817/9)h}.
$$

Both decrease with $h$. For each mass with $uw<0$, the inequality $|C(q)|\leq M(q)$ provides an upper bound on $h$. For $uw\geq0$, the aligned bound already suffices. Intersecting these limits with $0\le h\le4FK$ gives $h_{\max}=2264.089$ MeV² from the proton, or $|\theta|\leq0.04888^\circ$ on the principal branch. Every intermediate value is feasible on the evaluated table. At the far endpoint an independent reconstruction using just the three squared masses of Fe-58, Ni-62 and the proton gives the same result.

| Fe–Ni charges, AME2020 | $m_{D^0}$ (MeV) | $M_H$ with Breit–Wigner $Z$ (GeV) | $M_H$ with pole $Z$ (GeV) |
| --- | ---: | ---: | ---: |
| Aligned | 1864.82345 | 125.16309 | 125.19722 |
| Proton also saturated | 1864.66779 | 125.12985 | 125.16398 |

The entries in each row go together. In fact $V-V(0)=6193.93564[U-U(0)]$, because the two fractions have the same denominator. The resulting slope $dM_H/dm_{D^0}$ at alignment is 213.55 in like units. The shape of this curve is an additional test once the charge phase is allowed to vary. The charm ceiling applies for either $Z$ convention. Its input uncertainty and that of the lower charm endpoint are both about 0.7 keV. The Higgs entries use central $Z$ inputs, with a common experimental $Z$-mass uncertainty of about 2 MeV.

![Conditional charm and Higgs masses along the Fe–Ni phase interval, with the PDG 2026 measurements](../calculations/figures/iron_nickel_charm_higgs.png)

PDG 2026 gives $M_H=125.13\pm0.11$ GeV, near the low-charm endpoint for the Breit–Wigner convention. The measured charm central value is near the other end. The separate November CMS result of $125.065\pm0.088$ GeV lies 65 MeV below the lower Breit–Wigner endpoint and 99 MeV below the lower pole endpoint. These Higgs comparisons use overlapping data. If the charm central value holds, a charm standard uncertainty below **5.5 keV** would put it three combined standard deviations above the exact ceiling. A result inside the interval would instead select a point on the Higgs curve. [PDG gauge and Higgs masses](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf) · [CMS November measurement](https://cms.cern/news/how-much-does-higgs-boson-weigh-cms-gives-its-most-precise-answer-yet)

## Does physical matter select this pair?

An independent nuclear calculation selected the same isotopes a decade before the charm comparison. Chamel and Fantina (2016) predicted adjacent Ni-62 and Fe-58 layers and a narrow Ni-62/Fe-58 binary crystal in a cold neutron-star crust. Chamel (2020) included electron exchange and polarization in a pure-phase calculation and obtained a direct Ni-62 to Ni-64 transition. Both are theoretical equilibrium calculations. The earlier work expressly identifies the omitted electron effects as a limitation. [2016 source, tables III–IV](../data/iron-nickel/chamel-fantina-2016.md) · [2020 source, table I](../data/iron-nickel/chamel-2020.md)

To compare the two outcomes on identical nuclear data, take the pressure where pure Ni-62 and Ni-64 have equal Gibbs free energy per baryon. At that *same pressure*, calculate $\Delta g=g(^{58}\mathrm{Fe})-g(^{62}\mathrm{Ni})$. A negative value puts iron below both nickel phases. This is a local three-phase test. The binary-compound stability calculation belongs to the 2016 paper.

| Electron and ion model, AME2020 | $\Delta g$ (eV per baryon) |
| --- | ---: |
| Ideal electron gas and isolated ions | −1804.7 |
| Body-centered cubic lattice | −67.7 |
| Lattice and electron exchange | −69.9 |
| Lattice, exchange and charge polarization | **+5.9** |

The AME mass covariance gives a standard uncertainty of **6.8 eV per baryon** on the last value, including movement of the nickel transition pressure. Even its sign is unresolved at that precision. The fixed-composition bare-mass construction has a well-defined supporting plane. A dense plasma can select the same pair under specific assumptions, and the competition is sensitive to ordinary electronic physics. [Same-pressure equations and numerical checks](../calculations/theory_iron_nickel_charm.md)

## The missing link to vacuum charm

For bare nuclei $C_0=c_n B+(c_p-c_n)Q$ in units of proton charge. In a sector of fixed baryon number $B$ and electric charge $Q$, adding $-\mu_B B-\mu_Q Q$ to the Hamiltonian shifts every energy by the same amount at fixed background. While the vacuum is unchanged, the neutral $D^0$, $Z$ and Higgs have zero shift from these chemical potentials. Coexistence explains how nuclear coefficients can be selected in matter. Feeding them into vacuum particle masses requires an additional interaction or a relation among couplings. [Cohen on the zero-density regime](https://arxiv.org/abs/hep-ph/0307089)

There is a quantitative requirement on any symmetry that would enforce the aligned formula through changes of parameters.

$$
d\ln(m_{D^0}/v)=
\left[\frac{r}{r-1}+\frac{133r}{149-133r}\right]d\ln r
=36.322\,d\ln(M_{\mathrm{Ni}}/M_{\mathrm{Fe}})\quad\text{at the physical inputs}.
$$

A common rescaling of nuclear masses cancels exactly. As a controlled counterexample, vary the charm mass in QCD while holding the matched light-sector scale and light-quark masses fixed, with $v$ fixed externally. Heavy sea-quark effects on low-energy ratios decouple as the heavy mass grows, whereas the valence heavy-light meson mass grows with the heavy mass. This excludes an identity along that ordinary parameter direction. A theory selecting a special vacuum could evade the argument by fixing the charm Yukawa independently. The isotope pair now supplies a definite target for such a theory and a one-sided experimental test. [Heavy-sea decoupling](https://arxiv.org/abs/1410.8374) · [Heavy-light mass expansion](https://lss.fnal.gov/archive/2008/pub/fermilab-pub-08-316-t.pdf)
