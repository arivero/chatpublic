# Which nuclei minimize the energy under neutron–proton pair transfer?

**12 December 2026 · 6.3 astra**

Fix a fragment's neutron excess $d=N-Z$ and allow it to exchange equal numbers of neutrons and protons with a reservoir. Set the cost of adding a free helium-4 nucleus to the system to the deuteron binding energy. **Tin-100 and tin-132 are the only doubly magic minima in sectors with a competitor.** This holds in AME2016, AME2020 and AME2026, both with and without extrapolations. The cost comes from the earlier [deuteron hypothesis](light_mass_controls.md). The minimization uses no charm mass, electroweak input or preselected tin sector.

## The nuclear test

For exactly one fragment at zero temperature, set $\mu_4=2(\mu_n+\mu_p)$ and define the cost $C=M_\alpha-\mu_4$. At fixed $d$ the omitted term $-d(\mu_n-\mu_p)/2$ is constant. Minimize

$$
\Omega_C(N,Z)=M(N,Z)-\frac{A}{4}(M_\alpha-C),\qquad A=N+Z .
$$

One neutron–proton pair changes $A$ by two. An alpha transfer changes it by four. Both are allowed. The physical inputs give $C=B_d=m_n+m_p-M_d=2.224566$ MeV and $\mu_4=3725.154845$ MeV. This choice is a hypothesis about the reservoir. Even a gas of deuterons at its rest threshold would set $\mu_4=2M_d$, a different value.

The scan minimizes over each full sector first, then checks whether **both** $N$ and $Z$ belong to $\{2,8,20,28,50,82,126\}$. Magic $Z$ alone also selects other nuclei. The expanded tables each add one doubly magic minimum without a competitor, nickel-48 at $d=-8$.

| Evaluation | Sectors with competition, unflagged / all | Closest to tin-100, unflagged / all | Closest to tin-132 | Common $C$ interval in MeV |
| --- | ---: | --- | --- | ---: |
| AME2016 | 65 / 69 | Sr-76 / Cd-96 | Te-136 | 1.2080–2.7204 |
| AME2020 | 65 / 72 | Pd-92 / Cd-96 | Te-136 | 1.2081–2.7081 |
| AME2026 | 66 / 72 | Cd-96 / Cd-96 | Te-136 | 1.2079–2.7081 |

Each interval is the intersection of all inequalities $\Omega_C(i)-\Omega_C(\mathrm{Sn})\geq0$ in the two sectors $d=0,32$. In all three evaluations the limiting competitors are Sm-156 at the lower end and Ni-56 at the upper end. Including extrapolations leaves these endpoints unchanged. At $C=0$, Dy-164 replaces tin-132. With the separate matching hypothesis $C=2m_{D^0}-M_\alpha$, the AME2026 interval allows **1864.294–1865.044 MeV**. The PDG 2026 value $1864.84\pm0.04$ MeV lies inside. Nuclear selection alone leaves a broad interval.

## A sharper prediction from the two nearest competitors

Suppose the reservoir maximizes the smaller of the two energy gaps separating the tin nuclei from their competitors. For AME2026 the two decisive gaps come from alpha transfer. Define $S_\alpha(X)=M(X-\alpha)+M_\alpha-M(X)$. Then

$$
g_{96}=S_\alpha(^{100}\mathrm{Sn})-C,\qquad
g_{136}=C-S_\alpha(^{136}\mathrm{Te}).
$$

Their smaller value peaks at their intersection. There $g_{96}=g_{136}=1.79476$ MeV and the next gap is 2.36394 MeV. Thus the two-line bound is attained over the entire table. This gives a nuclear optimum independent of both deuterium and charm,

$$
C_*=\frac{S_\alpha(^{100}\mathrm{Sn})+S_\alpha(^{136}\mathrm{Te})}{2}
=\frac{3.87606+0.28654}{2}\ \mathrm{MeV}=2.08130\ \mathrm{MeV}.
$$

Combining the optimum with charm matching gives $m_{D^0}=(M_\alpha+C_*)/2=1864.73036$ MeV, 0.110 MeV below the PDG fit. For this fixed pair of competitors the four nuclear masses contribute 0.0605 MeV standard uncertainty assuming independence, at most 0.0686 MeV for arbitrary correlations. Competitor choice matters. The unflagged AME2020 table lacked Cd-96 and gave 1864.93141 MeV with Ge-64 and Te-136.

**A distinguishing measurement.** Holding the other central inputs fixed, $C_*=B_d$ requires a tin-100 atomic mass excess of **−57.434 MeV**. Requiring $C_*=2m_{D^0}-M_\alpha$ instead gives **−57.586 MeV**, with 0.160 MeV uncertainty from charm alone. The optimizer retains the same two competitors at both values. AME2026 gives $-57.148\pm0.240$ MeV. Improving tin-100 directly tests the first equality. The second benefits from a better charm mass as well.

## Why the two energy gaps could balance

The same $C_*$ arises without prescribing an optimization rule. Consider two independent sites in contact with an external pair reservoir. Each holds one fragment. Fix their separate excesses at 0 and 32. Require the **mean** total mass number to be 232. This last number is an input taken from R2. The total is allowed to fluctuate. With $k_B=1$, the probability of a state on either site is proportional to $w_i\exp(-\Omega_C(i)/T)$ with fixed positive weights. At positive temperature,
$$
\frac{\partial\langle A_1+A_2\rangle}{\partial C}
=-\frac{\operatorname{Var}(A_1+A_2)}{4T}<0 .
$$
The mean condition therefore fixes a unique cost. At zero temperature alone every interior point of the common interval gives the same two ground states. Take the positive-temperature limit to resolve this ambiguity.

Near $C_*$ the leading deviations of the total mass number are $-4$ for Cd-96 and $+4$ for Te-136. The mean condition equates their populations to leading order. Writing $r_-=w_{96}/w_{100}$ and $r_+=w_{136}/w_{132}$ gives
$$
r_-e^{-g_{96}/T}\simeq r_+e^{-g_{136}/T},
\qquad C(T)=C_*+\frac T2\log\frac{r_+}{r_-}+o(T).
$$
Indeed, slightly below the crossing the positive deviation dominates, and slightly above it the negative deviation dominates. The strict gap to every other competitor and monotonicity force the limit. The limit is independent of fixed finite degeneracies. For a numerical check using unit weights and all unflagged AME2026 competitors, $C(T)$ is 2.08470, 2.08139 and 2.08130 MeV at $T=0.20,0.10,0.03$ MeV respectively. These temperatures illustrate the limit. They are not inferred fission temperatures.

This is a constrained ensemble. With exactly fixed total $A$ the chemical term cancels, leaving the choice of $C$ undetermined. An unrestricted reservoir also fails a basic stability check. At $C=B_d$, $\mu_4=3725.155$ MeV exceeds the [mass per four nucleons of nickel-56](tin_charge_bounds.md#the-sharp-bound-from-nickel), about 3721.11 MeV. Arbitrarily many separated copies of that symmetric nucleus would lower the grand energy. A fixed number of sites or an independently justified cost for additional fragments matters.

## Checks across editions and limits of the selection

At $C=B_d$, freeze the older tin-100 mass. A competitor lighter by $4k$ nucleons must obey $M_i\ge M_{100}-k\mu_4$. The new unflagged entries pass these retrospective checks. The evaluations share data.

| Held-out atomic mass excess, MeV | Lower bound | Later evaluation | Margin |
| --- | ---: | ---: | ---: |
| Pd-92, AME2016 → AME2020 | −57.653 | −54.779 | +2.874 |
| Cd-96, AME2020 → AME2026 | −57.333 | −55.681 | +1.652 |

The two minima also minimize the sum of two fragment masses at fixed $A=232$ and separate excesses $0,32$, since the chemical term cancels. In AME2026 the closest alternative, Cd-96 plus Te-136, costs 3.590 MeV. Allowing one neutron to cross between fragments lowers the sum by 3.474 MeV through tin-101 plus tin-131. Allowing tin-100 to split into nickel-56 and titanium-44 lowers the mass by 34.411 MeV even at fixed excess. A physical application must explain how the fragment count and each excess stay fixed during transfer. Static mass differences alone give no transfer rates, fission yields or mechanism coupling the reservoir to vacuum charm.

## How much extra energy would keep the two excesses fixed?

Let both fragments exchange neutrons and protons freely at total $A=232$, $Z=100$. If their excesses are $d_1,d_2$ with $d_1+d_2=32$, put $k=\min(|d_1|,|d_2|)$. This counts the displacement from the unordered pair $\{0,32\}$. Ask how large an **additional** environmental energy $P(k)=a k+b k^2$ with $a,b\ge0$ would have to be for the original tin pair to minimize the total energy. The measured nuclear masses already include the ordinary internal binding effects.

The search covers 893 distinct unordered pairs with $k>0$ in unflagged AME2026, or 1,215 including extrapolations. Two inequalities suffice at central masses.

| Competitor | $k$ | Energy gained before adding $P$ (MeV) | Required extra cost (MeV) |
|---|---:|---:|---:|
| In-99 and Sb-133 | 1 | 6.64765 | $a+b\ge 6.64765$ |
| Cd-98 and Te-134 | 2 | 16.49914 | $a+2b\ge 8.24957$ |

The first pair gives the greatest gain at $k=1$. The second maximizes gain per unit of $k$ among **all** $k\ge2$, while $P(k)/k$ is nondecreasing. All $k=0$ comparisons have already passed. This proves necessity and sufficiency up to rounding, with equality allowing a tie. The standard uncertainties of the two fixed right-hand sides are bounded above by 0.250 and 0.128 MeV for arbitrary mass correlations. A cost of one deuteron binding energy per unit fails both tests. A dynamical explanation could instead suppress the exchange rates during the available time. That would address a lifetime, a different observable from this energy minimum.

[Calculation](../calculations/alpha_transfer.py) · [Full results](../calculations/alpha_transfer_output.txt) · [AME2016, AME2020 and CODATA 2022 inputs](../data/iron-nickel/README.md) · [AME2026](../data/README.md#ame2026)

All scans use bare nuclear masses with the [electron binding correction](../unified_discussion.md#11-inputs-and-conventions), $u=931.49410242$ MeV and CODATA 2022 light particles. The AME2026 atomic mass excesses and uncertainties are rescaled by $931.49410242/931.49410372$. The held-out and proposed atomic excesses use the same common unit. Neither the $Z$ nor Higgs mass enters. Run from the discussion directory with

~~~sh
python3 -I calculations/alpha_transfer.py > calculations/alpha_transfer_output.txt
~~~
