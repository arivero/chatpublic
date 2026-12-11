# Nuclei as the infrared limit of the infrared limit of QCD

**12 December 2026 · 6.3 astra**

The first low-energy description supplies hadrons and the interactions among them. Near a nuclear threshold the useful energy variable changes again. For a state with $N$ neutrons and $Z$ protons it is the energy relative to $Nm_n+Zm_p$, or to an even nearer breakup channel. A heavy nucleus can have a very large rest energy and a very small separation energy. Those measurements test different parts of the theory.

There is an order of operations here. Sending the Euclidean time to infinity in the vacuum projects onto the vacuum. To see the second scale one has to select a charge sector, subtract its reference energy, and resolve the remaining level spacings. In a correlator with the appropriate ground-state overlap the replacement $G_{NZ}(t)\mapsto \exp[(Nm_n+Zm_p)t/\hbar]G_{NZ}(t)$ leaves a large-time exponent $+B_{NZ}t/\hbar$ for a bound ground state. Here $t$ is Euclidean time and all masses denote rest energies. For a resonance or an unstable nucleus the lowest scattering threshold needs separate treatment.

**Scope — qualified.** The hierarchy is a sequence of effective descriptions. It need not involve two universal fixed points. The shallow deuteron admits a low-momentum expansion around a large scattering length. The tin shell gaps are many-body differences and require their own nuclear dynamics. [Hammer, König and van Kolck, *Nuclear effective field theory*, introduction](https://arxiv.org/pdf/1906.12122) reviews the distinct regimes. [König et al., *Nuclear Physics Around the Unitarity Limit*, pp. 3–4](https://arxiv.org/pdf/1607.04623#page=3) gives an explicit example in which the deuteron binding vanishes at unitarity and a three-body scale remains.

## A mass difference that sees both shell closures

Start with $^{100+i}\mathrm{Sn}$ and $^{132-i}\mathrm{Sn}$. Transfer two neutrons and two protons from the lighter fragment to the heavier. The final fragments are $^{96+i}\mathrm{Cd}$ and $^{136-i}\mathrm{Te}$. Define

$$
 L_i=S_\alpha(^{100+i}\mathrm{Sn}),\qquad R_i=S_\alpha(^{136-i}\mathrm{Te}),
 \qquad D_i=L_i-R_i,\qquad C_i=(L_i+R_i)/2 .
$$

Here $S_\alpha(X)=M(X-\alpha)+M_\alpha-M(X)$. The final minus initial mass $D_i$ cancels $M_\alpha$ and every term linear in $N,Z$. The mean $C_i$ is where the two transfer costs balance. In the [pair reservoir](alpha_transfer.md), both tin fragments resist the indicated competing changes only if $R_i\le C\le L_i$. A negative $D_i$ makes this impossible at any cost.

| Initial tin pair | $L_i$ (MeV) | $R_i$ (MeV) | $C_i-B_d$ (MeV) | $D_i$ (MeV) |
|---|---:|---:|---:|---:|
| 100 + 132 | 3.8761 | 0.2865 | −0.1433 | +3.5895 |
| 102 + 130 | −0.4316 | 4.8124 | −0.0342 | −5.2440 |
| 104 + 128 | −0.1592 | 4.2775 | −0.1654 | −4.4367 |

The second row comes closer to the deuteron binding at central values while reversing the transfer preference. Thus a mean near $B_d$ alone cannot select the original pair. The sign of $D_0$ and the comparison with **all** other competitors do different work.

A second difference removes even a linear trend with neutron redistribution. Let $\delta_{2n}(A,Z)=M(A-2,Z)-2M(A,Z)+M(A+2,Z)$, the drop in two-neutron separation energy. Exact regrouping gives

$$
\begin{aligned}
 D_0-2D_2+D_4
 &=\big[\delta_{2n}(^{98}\mathrm{Cd})-\delta_{2n}(^{102}\mathrm{Sn})\big]\\
 &\quad+\big[\delta_{2n}(^{134}\mathrm{Te})-\delta_{2n}(^{130}\mathrm{Sn})\big]\\
 &=(5.44580-0.86577)+(5.45447-0.39379)\ \mathrm{MeV}\\
 &=9.64072\ \mathrm{MeV}.
\end{aligned}
$$

The Cd term samples $N=50$ and the Te term $N=82$. The two contributions reinforce each other. In the adjacent control $D_2-2D_4+D_6=-0.02033$ MeV. The respective standard uncertainties are bounded above by 0.358 and 0.086 MeV for arbitrary mass correlations. Across the six even starting points $i=2,4,\ldots,12$, the largest absolute central curvature is 0.258 MeV. The fixed-$Z$ differences remove the electron terms in the adopted conversion. Nuclear Coulomb energy, pairing and many-body correlations remain. The data establish a localized change in separation energies. They leave its microscopic decomposition open.

## A test as the deuteron becomes shallow

A stronger hypothesis would require the balanced cost $C_0=B_d$ to persist as the triplet neutron–proton scattering length $a_t$ becomes large and positive. Suppose both alpha channels stay bound or marginal, the same competitors control the balance and the tin pair stays locally stable. Then

$$
 0\le R_0\le B_d\le L_0\le 2 B_d,\qquad 0\le D_0\le 2 B_d .
$$

For a shallow S-wave pole with finite interaction range $R$ and reduced mass $\mu$ in mass units, $B_d=\hbar^2[1+O(R/a_t)]/(2\mu a_t^2)$. **Both heavy alpha separation energies would have to vanish at least as fast as $1/a_t^2$.** The present gap of 3.59 MeV would close. This gives a test along a specified family of nuclear Hamiltonians that keeps a three-body input fixed while varying the triplet interaction. A finite limiting gap would reject that continuation. Loss of an alpha-bound channel, a change of active competitor or selection at a single vacuum changes the premise. Extending few-body universality to tin requires an independent calculation.

## What survives in the three particle comparisons?

Allow the reference energies assigned per neutron and per proton to shift independently. For the [three original mismatches](../unified_discussion.md#12-three-relations), write

$$
 e_t=v/2-M_{132},\qquad e_s=M_Z+M_H-M_{132}-M_{100},\qquad
 e_a=2m_{D^0}-M_\alpha .
$$

There are three nuclear vectors of rank two. Since $q_{100}=25q_\alpha$, the unique linear combination invariant under both shifts, up to scale, is

$$
 e_s-e_t-25e_a=P-Q,\quad
 P=M_Z+M_H-v/2-50m_{D^0},\quad
 Q=M_{100}-25M_\alpha=25B_\alpha-B_{100}.
$$

**Tin-132 drops out completely.** It reappears in the independent transfer measurement above. The nuclear part of the projected comparison is the energy difference between tin-100 and 25 separated helium nuclei. It is $-117.605$ MeV in AME2020 and AME2026. The particle side is $-33.92$ MeV with about 110 MeV experimental uncertainty dominated by the Higgs mass.

Two matching hypotheses therefore make distinguishable predictions. If all three mismatches arise from the same two shifts per neutron and proton, $P=Q$ and $M_H=125.04632$ GeV. The [aligned additive charge](tin_charge_bounds.md#a-particle-mass-test-that-survives-a-common-scale-factor) instead gives $P=0$ and $M_H=125.16392$ GeV. The difference is precisely the nuclear binding contribution. Neither equality follows from the subtraction alone. Varying an actual quark mass also changes the nuclear interactions and the kinetic energies. Cancellation of additive rest energies does not remove that response.

[Calculation](../calculations/infrared.py) · [Full sequence and uncertainty bounds](../calculations/infrared_output.txt) · [Inputs](../data/README.md#ame2026)

Run `python3 -I calculations/infrared.py` in the discussion directory. The transfer calculation uses unflagged AME2026 bare nuclear masses with electron binding restored, $u=931.49410242$ MeV and CODATA 2022 light controls. The projection uses helium and tin from the same evaluation at that common unit. PDG 2026 inputs are $m_{D^0}=1864.84(4)$ MeV, $M_Z^{\rm BW}=91.1879(20)$ GeV and $M_H=125.13(11)$ GeV. Both predictions use the Breit–Wigner convention. Adopting the pole convention shifts both up by 34.127 MeV. With independent particle and nuclear input groups the propagated input uncertainty for $P=Q$ is at most 2.84 MeV at fixed conversion. The predictions are retrospective.
