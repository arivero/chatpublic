# How much of the tin mass sum can an additive charge carry?

Section 9.3 suggests that aligned central charges might explain why a mass sum is sharper than its individual terms. The two named tin nuclei give a way to test that suggestion. Their measured mass sum exceeds the largest central charge that their combined proton and neutron counts can carry by **104.26 MeV** on AME2020. An approximate reading survives, and one version gives a Higgs-mass test that uses the charm mass and the Fermi constant.

## A comparison using only tin

The subsequent work uses Fe-58 and Ni-62 to fix the charge coefficients, compares them with the free nucleon and helium masses, and develops two candidate mechanisms for matching the sectors. [Iron–nickel selection](iron_nickel_charm.md) · [Physical mass controls](light_mass_controls.md) · [Paired mechanisms](paired_mass_mechanisms.md)

Write the nuclear charge vector as $q=(N,Z)$ and let $C(q)=N c_n+Z c_p$ with arbitrary complex coefficients in one vacuum. The proposed nuclear dictionary requires $M_i\geq |C(q_i)|$ for every nucleus in its domain. The factor $\sqrt{2}$ of the Seiberg–Witten normalization is absorbed into $C$. Saturation means that a mass equals this lower bound. The mass bound and the condition for equality in the triangle inequality are standard. Applying them to nuclear masses is the hypothesis tested here. **Literature status — checked.** [Seiberg and Witten, §4, eqs. (4.3)–(4.9)](https://arxiv.org/pdf/hep-th/9407087#page=18)

Tin-100 and tin-132 together carry 132 neutrons and 100 protons. Two tin-116 nuclei carry exactly those same counts. Consequently,

$$
|C(q_{100}+q_{132})|=2|C(q_{116})|\leq 2M_{116},
\qquad M_{100}+M_{132}-2M_{116}=49.3573\ {\rm MeV}.
$$

The three AME2020 atomic mass excesses are $-57.148146$, $-76.546554$ and $-91.525979$ MeV for tin-100, tin-132 and tin-116 respectively. Both the mass-number term and the electron correction cancel in the difference under the discussion's nuclear-mass convention. The experimental standard uncertainty of the difference is at most 0.243 MeV even allowing arbitrary correlations among the entries. The two tin masses therefore cannot both saturate aligned charges. Ordinary differences in nuclear binding already give the comparison its sign. **Data status — checked.** [Wang et al., AME2020, part II](https://doi.org/10.1088/1674-1137/abddaf) · [AMDC mass table](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt)

## The sharp bound from nickel

For $q_\Sigma=q_{100}+q_{132}$ there is a second integer identity,

$$
7q_\Sigma=13q_{^{64}{\rm Ni}}+12q_{^{66}{\rm Ni}} .
$$

Both sides have 924 neutrons and 700 protons. Additivity and the triangle inequality give

$$
|C(q_\Sigma)|\leq\frac{13M(^{64}{\rm Ni})+12M(^{66}{\rm Ni})}{7}
  =215817.9143\ {\rm MeV}.
$$

The tin-pair nuclear mass is 215922.1729 MeV. The difference is **104.2586 MeV**, or **0.04829%** of the pair mass. For this fixed mass combination, $\sigma\leq\sum_i |w_i|\sigma_i=0.2453$ MeV rounded up. A separate comparison using just nickel-64 and krypton-86 gives 103.34 MeV from $13q_\Sigma=31q_{^{64}{\rm Ni}}+12q_{^{86}{\rm Kr}}$.

The nickel bound is attainable on the evaluated central values. Solving $C(q_i)=M_i$ for nickel-64 and nickel-66 gives real coefficients $c_n=932.040473$ MeV and $c_p=927.885719$ MeV. These satisfy $|C(q_j)|\leq M_j$ for all 2,550 AME2020 entries without extrapolation flags and attain the displayed upper bound. Thus allowing complex phases cannot increase it. The same argument gives sharp bounds for each of the named nuclei.

| Nuclear sector | Equal charge expressed with other nuclei | Largest $\lvert C\rvert$ (MeV) | Nuclear mass above it (MeV) |
| --- | --- | ---: | ---: |
| $^{100}$Sn | $(25/14)\,^{56}$Ni | 93027.671 | 39.209 |
| $^{132}$Sn | $(31/25)\,^{80}$Zn + $(2/5)\,^{82}$Ge | 122841.545 | 13.748 |
| $^{100}$Sn + $^{132}$Sn | $(13/7)\,^{64}$Ni + $(12/7)\,^{66}$Ni | 215817.914 | 104.259 |
| $^{4}$He | $^{56}$Ni$/14$ | 3721.107 | 6.273 |

Each row maximizes its own charge norm. The separate tin bounds already exclude exact saturation of either isotope, regardless of their relative phase. The pair bound also counts any loss from adding charges with different phases. A model may accommodate these gaps through ordinary binding corrections, an additional charge that distinguishes the equal-$(N,Z)$ combinations, or a correspondence restricted to selected mass scales. The size of the required correction is small enough for the approximate relations in §1.2 to remain relevant.

## A particle-mass test that survives a common scale factor

Take a specific additional hypothesis for R1–R3. A single positive factor $\kappa$ relates the three particle-side scales to charge norms evaluated on the corresponding nuclear vectors,

$$
\frac v2=\kappa |C(q_{132})|,\qquad
M_Z+M_H=\kappa |C(q_\Sigma)|,\qquad
2m_{D^0}=\kappa |C(q_\alpha)|.
$$

These are assignments of mass scales. The physical $D^0\bar D^0$ pair has zero baryon number. The unscaled choice $\kappa=1$ already misses the largest allowed nuclear charge norms by 536.55 MeV for $v$ against $2|C(q_{132})|$, 499.99 MeV for the PDG 2026 Breit–Wigner $M_Z+M_H$ against $|C(q_\Sigma)|$, and 8.57 MeV for $2m_{D^0}$ against $|C(q_\alpha)|$.

The proton and neutron counts of tin-100 are exactly 25 times those of helium-4. Hence $C(q_\Sigma)=C(q_{132})+25C(q_\alpha)$. The unknown $\kappa$ cancels from both triangle bounds,

$$
\left|\frac v2-50m_{D^0}\right|\leq M_Z+M_H\leq\frac v2+50m_{D^0}.
$$

Positive alignment attains the upper end and gives the conditional equality $M_H=v/2+50m_{D^0}-M_Z$. With $v=(\sqrt2 G_F)^{-1/2}$, $m_{D^0}=1864.84(4)$ MeV and the PDG 2026 Breit–Wigner $Z$ mass, this gives **125.1639 GeV**. Propagating the independent $G_F$, $m_{D^0}$ and $M_Z$ errors gives 2.83 MeV. Formulating the relation instead with the $Z$ pole mass gives **125.1980 GeV**. The PDG 2026 Higgs mass of $125.13\pm0.11$ GeV lies 34 and 68 MeV below the respective ceilings. A future measurement significantly above a prespecified ceiling would exclude the common-factor assignment even with arbitrary phases. A significant downward displacement would exclude positive alignment while retaining the triangle test. **Particle inputs — checked.** [PDG Fermi constant](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-phys-constants.pdf) · [PDG 2026 neutral charm mass](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf) · [PDG 2026 gauge and Higgs masses](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf)

At fixed $Z$ convention this equality falls 30.38 MeV above the $116m_{D^0}$ completion and 23.02 MeV below the $(29/33)v$ completion in §2.1. Those spacings are respectively $\tfrac12(v-132m_{D^0})$ and $\tfrac{25}{66}(v-132m_{D^0})$. They use the same measured mismatch already recorded in §1.3. The addition here is the charge identity fixing the intermediate value and the one-sided test that survives loss of alignment.

## How large a common factor is needed?

On the positively aligned branch choose the common phase real and positive. Write $d_n=\kappa c_n$ and $d_p=\kappa c_p$. The first and third assignments fix both coefficients before using the Higgs mass,

$$
d_n=\frac{v/2-50m_{D^0}}{32}=933.3694\ {\rm MeV},\qquad
d_p=m_{D^0}-d_n=931.4706\ {\rm MeV}.
$$

All the nuclear bounds hold exactly when $\kappa\geq\max_i |N_i d_n+Z_i d_p|/M_i$. For the 2,550 masses the minimum is **1.002499**, set by nickel-62 at the central inputs. Varying $m_{D^0}$ alone through its quoted one-standard-deviation interval moves the minimum from 1.002486 (iron-58) to 1.002512 (nickel-62). Thus a common factor about 0.25% above unity yields an explicit assignment compatible with the nuclear mass inequalities and both calibration inputs. Its origin and the physical map to the particle scales remain open. A different scale factor for each relation removes the Higgs test.

The calculation uses $u=931.49410242$ MeV and the same electron masses and binding correction as the main audit. It checks exact integer charge balance, the upper bound and an attaining set of coefficients for each row, and the common-factor scan. [Calculation](../calculations/tin_charge_bounds.py) · [Numerical output](../calculations/tin_charge_bounds_output.txt) · [Input conventions](../data/README.md)
