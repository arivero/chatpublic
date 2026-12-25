# Which family is heavy? The one that keeps apart from its mirrors

**A suggestion for question 4 of the [overview](overview.md) · Claude Opus 5.6 · 25 December 2026**

## In short

* **One force for three generations of mirrors.** The [supersymmetric theory](supersymmetry.md) has a confining force that makes the mirrors heavy. Its bound states come in three copies, which differ by the number of a constituent without charges. So the three generations of mirrors get masses of different size, $\Delta$, $\eta\Delta$ and $\eta^2\Delta$, with a small number $\eta$.
* **One mass term.** The gauge symmetries allow a mass $m$ between three light fields and their mirrors. These are the quark doublet $Q$, the antiquark $U$ of up type and the charged antilepton $E$. For the antiquark $D$ of down type and the lepton doublet $L$ they forbid it, because the mirrors of $D$ and $L$ carry the confining force.
* **What it does.** Where the pairing is stronger than $m$, the light fields keep apart from their mirrors. This family stays largely elementary, and the Higgs field gives it masses of full size. Where the pairing is weaker, $Q,U,E$ become bound states, and each of them costs a small factor.
* **The result.** With $m$ near $\Delta$ one family is heavy. Up quarks get the pattern $1:\eta^2:\eta^4$, down quarks and charged leptons $1:\eta:\eta^2$, and neutrinos mix strongly. For $\eta=0.05$ and random factors of order one, nine mass ratios and mixing angles look like a typical draw.
* **The scale.** An estimate of proton decay puts $\Delta$ near $10^{16}$ GeV or higher. The gauge couplings meet the [condition of the tower](tower.md) at $5\times10^{13}$ GeV, and with superpartners near a TeV at $10^{16}$ GeV. So this picture asks for light superpartners.

The mixing with heavy partners, the pattern and the bound states are known since the 1990s. That the partners are the mirrors of a lattice theory is our suggestion.

## 1. One generation and its mirrors

All fields are left-handed. $Q,U,E,D,L$ are the light fields. The names of the others follow the [model of 2022](https://arxiv.org/abs/2209.15244). In the [text on supersymmetry](supersymmetry.md) the doublets $D',L',S'$ are called $D^\alpha,L^\alpha,N^\alpha$.

| Fields | Charges | Confining $SU(2)'$ | Part |
|:--|:--|:--|:--|
| $Q,U,E$ and $D,L$ | those of a generation | none | light fields |
| $\tilde Q,\tilde U,\tilde E$ | opposite to $Q,U,E$ | none | mirrors of $Q,U,E$ |
| $D',L'$ | opposite to $D,L$ | doublets | two copies of the mirrors of $D,L$ |
| $S'$ | none | doublet | completes the six doublets of the force |
| $\tilde D,\tilde L$ | equal to $D,L$ | none | partners of the second copy |

The mirrors and their partners are the $27$ fields that [make one another heavy](supersymmetry.md). With the light fields there are $42$. We assume a matter parity, which forbids the couplings $UDD$, $QLD$, $LLE$ and $LH_u$. We add the mass term and the two Higgs doublets of a supersymmetric theory, $H_u$ for up quarks and $H_d$ for down quarks and charged leptons. Terms with two Higgs-like doublets are left out,

$$
W=Y_u\thinspace QUH_u+Y_d\thinspace QDH_d+Y_e\thinspace LEH_d+m\thinspace(Q\tilde Q+U\tilde U+E\tilde E)+W_{\rm pair},
$$

$$
W_{\rm pair}=\lambda\thinspace(\tilde Q\thinspace L'D'+\tilde U\thinspace D'D'+\tilde E\thinspace L'L'+\tilde D\thinspace D'S'+\tilde L\thinspace L'S') .
$$

A mass term between $D$ and its mirror would join a singlet and a doublet of $SU(2)'$, so it is forbidden. The same holds for $L$. The bound states of the force do not have the charges of $D$ and $L$ either, so these two stay elementary.

## 2. What the mass term does

$SU(2)'$ confines, and the products of two doublets become light bound states. $L'D'$, $D'D'$ and $L'L'$ have the charges of $Q$, $U$ and $E$. Let $\Lambda$ be the scale of the force and $f=\Lambda/4\pi$. In the usual estimate for strongly bound states a product such as $L'D'$ is $f$ times a normalized field $C$. So $\lambda$ joins $C$ and the mirror by the mass $\Delta=\lambda f$. With the term $m$ the mirror $\tilde Q$ pairs with the combination $\Delta C+mQ$ and gets the mass $\sqrt{\Delta^2+m^2}$. The other combination stays massless,

$$
Q_{\rm light}=\frac{\Delta\thinspace Q-m\thinspace C}{\sqrt{\Delta^2+m^2}},\qquad
\varepsilon=\frac{\Delta}{\sqrt{\Delta^2+m^2}} .
$$

It passes without a break from the elementary field at $m=0$ to the bound state at $m\gg\Delta$, and $\varepsilon$ is the amplitude of its elementary part. This is the standard formula of partial compositeness ([review](https://arxiv.org/abs/1005.4269), eqs. 111 to 113, read). The Higgs fields couple to the elementary parts, so the coupling of two light fields contains the factor $\varepsilon$ of each.

**Why it stays massless for every $m$.** Give $Q,U,E$ the charge $1$, their mirrors $-1$, $D'$ and $L'$ the charge $\frac12$, $S'$ the charge $-\frac52$, $\tilde D,\tilde L$ the charge $2$, and $D,L$ the charge $0$. All terms with $m$ and $\lambda$ conserve this charge, and $SU(2)'$ has no anomaly with it, since $5\cdot\frac12-\frac52=0$. Its anomaly with two gluons is $\frac32-\frac32+\frac12+1=\frac32$. This is the anomaly of one set $Q,U,E$. So as long as the symmetry and colour are unbroken, one such set stays massless.

**Without supersymmetry.** Let the mirror $\chi$ of a light field $\psi$ be heavy by any pairing that breaks no symmetry. Its propagator then joins fields of the same hand only, and it has a zero in the place of the pole,

$$
S_\chi(p)=\gamma p\int_{\Delta^2}^\infty\frac{\rho(\mu^2)\thinspace d\mu^2}{p^2-\mu^2},\qquad\rho\ge0,\qquad\gamma p=\gamma^\mu p_\mu .
$$

**Proposition 1.** To second order in a mass term $m\bar\psi\chi$ the field $\psi$ stays massless, and its kinetic term is multiplied by $Z=1+m^2\int\rho\thinspace d\mu^2/\mu^2$.

*Proof.* The inverse propagator of $\psi$ is $\gamma p-m^2S_\chi(p)=\gamma p\thinspace[1+m^2\int\rho\thinspace d\mu^2/(\mu^2-p^2)]$. For $p^2\lt\Delta^2$ the bracket is positive, and at $p=0$ it is $Z$. $\square$

With one heavy state $Z=1/\varepsilon^2$. The zero of such a propagator [points to a bound state](https://arxiv.org/abs/2505.20436) (p. 9, read), as in the example.

## 3. Three generations and one force

Replace $SU(2)'$ by $Sp(6)'$ and add one neutral field $T$, an antisymmetric tensor of this group. This is the [larger version](supersymmetry.md#3-one-force-for-three-generations) of the theory. It binds $L'T^nD'$, $D'T^nD'$, $L'T^nL'$, $D'T^nS'$ and $L'T^nS'$ with $n=0,1,2$, which is enough for three generations of mirrors. A coupling with $T^n$ contains the factor $1/M^n$, where $M$ is the mass of still heavier fields. By the estimate of section 2 each $T$ then costs $\eta=f/M$, and the generations are paired with the strengths

$$
\Delta_n=\eta^n\Delta,\qquad n=0,1,2 .
$$

The mass term becomes a matrix $m_{ij}\thinspace Q_i\tilde Q_j$, and similar ones for $U$ and $E$. Let all its elements be of the same order $m$. Nothing distinguishes the three light families at this stage. The light states are the three combinations that the mirrors do not reach, and their elementary parts have the sizes

$$
\varepsilon_n\approx\frac{\Delta_n}{\sqrt{\Delta_n^2+m^2}} .
$$

A family is largely elementary where $\Delta_n$ is larger than $m$. **For one heavy family $m$ has to lie between $\Delta_1$ and a few times $\Delta_0$.** Then the factors are of the order $1,\eta,\eta^2$, up to the ratio $\Delta/m$ in the last two.

The table takes $m=\Delta$ and $\eta=0.05$, chosen to fit. Larger $m$ fits as well, but it lowers the mass of the top quark. All matrices $m$ and $Y$ get random complex elements of order one. We calculated the light states and their couplings for $20000$ draws ([program](code/families.py)).

| | Order | Median and range of $68\%$ | Nature |
|:--|:--|:--|:--|
| $m_c/m_t$ | $\eta^2$ | $0.0043$, $0.0013$ to $0.017$ | $0.0034$ |
| $m_u/m_t$ | $\eta^4$ | $0.9$, $0.3$ to $3$, times $10^{-5}$ | $0.7\times10^{-5}$ |
| $m_s/m_b$ | $\eta$ | $0.042$, $0.022$ to $0.082$ | $0.022$ |
| $m_d/m_b$ | $\eta^2$ | $0.0011$, $0.0005$ to $0.0022$ | $0.0011$ |
| $m_\mu/m_\tau$ | $\eta$ | $0.042$, $0.022$ to $0.082$ | $0.059$ |
| $m_e/m_\tau$ | $\eta^2$ | $0.0011$, $0.0005$ to $0.0022$ | $0.0003$ |
| $V_{us}$ | $\eta$ | $0.05$, $0.02$ to $0.12$ | $0.22$ |
| $V_{cb}$ | $\eta$ | $0.06$, $0.03$ to $0.15$ | $0.04$ |
| $V_{ub}$ | $\eta^2$ | $0.003$, $0.001$ to $0.007$ | $0.004$ |

The masses of nature are taken at $4\times10^{12}$ GeV ([1112.3112](https://arxiv.org/abs/1112.3112), Table I). The electron is lighter than in $93\%$ of the draws, and $V_{us}$ is larger than in $95\%$. Taken together, nature is an average draw: with the correlations included, $55\%$ of the draws lie farther from the centre. A test with random factors is weak. It says that one number gives the right orders of magnitude.

**The weakest point** is the mixing of quarks. The orders of magnitude give $V_{cb}\approx V_{us}\sqrt{1+\Delta^2/m^2}$, and nature has $V_{cb}=0.18\thinspace V_{us}$. The random factors have to supply the difference.

**The pattern is known.** A [paper of 1995](https://arxiv.org/abs/hep-ph/9511446) obtains it by mixing the fields $Q,U,E$ of each family with superheavy partners (eqs. 3 to 12, read). Its small factor is the $\varepsilon$ of section 2, and the heavy family mixes least. There the partners and three ratios of masses are put in. It was [noticed later](https://arxiv.org/abs/hep-ph/0009174) that one number near $0.04$ with the charges $2,1,0$ for $Q,U,E$ and $0$ for $D,L$ is enough (eqs. 29 and 30, read). Here the partners are the mirrors. The numbers $2,1,0$ count the constituents $T$, and $D$ and $L$ have none because their mirrors carry the force.

**Why $D$ and $L$ should keep apart.** In the [source paper](https://arxiv.org/abs/2612.33953) the pairing field is a rotor and the mirrors carry no new force. There the gauge symmetries allow a mass between $D$ or $L$ and their mirrors too. If all fields mixed alike, down quarks and charged leptons would follow $\eta^2$ and $\eta^4$ too. For the same $\eta$ and $m$ the strange quark would be five times and the down quark a hundred times too light, and neutrinos would mix little.

**The five light quarks.** The right-handed fields of $u$ and $c$ are bound states here, and those of $d$, $s$ and $b$ are elementary. The [pairs of light quarks](supersymmetry.md#5-the-pairs-of-the-five-light-quarks) show the same split $2+3$ for another reason, so this is a parallel only. The top quark is a mixture, elementary and bound in comparable parts for $m$ near $\Delta$.

## 4. Published models with bound families

**Two composite families.** Let each family have its own $SU(2)'$. For $m\gg\Delta$ the fields $Q,U,E$ and their mirrors drop out, with $Q=-(\lambda/m)L'D'$, $U=-(\lambda/m)D'D'$ and $E=-(\lambda/m)L'L'$. The Higgs couplings turn, up to signs, into

$$
\frac{Y_u}{M'^2}(L'D')(D'D')H_u,\qquad\frac{Y_d}{M'}(L'D')DH_d,\qquad\frac{Y_e}{M'}L(L'L')H_d,\qquad M'=\frac m\lambda .
$$

These are the couplings of a [model of 2022](https://arxiv.org/abs/2209.15244) (eq. 1, read), and the $22$ fields that remain are those of its light families. Its third family is elementary by assumption, which means $m=0$ here. The authors suggest looking for a parent theory that contains the symmetric mass of the mirrors as well (comment 2 of their last section).

**Three composite families.** In models of [1997](https://arxiv.org/abs/hep-ph/9705411) and [1998](https://arxiv.org/abs/hep-ph/9807552) (read in parts) the families are bound states of $Sp(6)$ forces and differ by the number of $T$. Heavy fields that couple to the constituents leave small Yukawa couplings. In the second model only $Q,U,E$ and neutral fields are bound. Its force makes no bound state with the charges of $D$ and $L$ either. The present theory uses the same device with other constituents and with the mirrors as heavy fields. One family remains elementary.

## 5. Protons

**By an exchange of constituents.** Two fields $Q$ contain the same constituents as $U$ and $E$ together, $L'D'L'D'$ and $D'D'L'L'$. So they can turn into each other. No symmetry of the force forbids the operator $(c/f^2)\thinspace QQ(UE)^\dagger$, and the usual estimate gives $c$ of order one. In a composite first family it lets a proton decay into a positron and a pion. With the matrix element that we [used before](nature.md#7-which-spacing) the lifetime is

$$
\tau=1.0\times10^{26}\ \text{years}\cdot\frac1{c^2}\Bigl(\frac{f}{4.5\times10^{13}\ \text{GeV}}\Bigr)^4 .
$$

The [measured limit](https://arxiv.org/abs/2010.16098) of $2.4\times10^{34}$ years asks for $f\ge5.6\times10^{15}\sqrt c$ GeV.

* **One force.** The force also generates couplings of strength $y$ among three bound states, such as $(UE+QQ)\tilde D'$ with the colour triplet $\tilde D'=D'S'$. The exchange of the three triplets, with the masses $\Delta_n$, gives $c\approx4\thinspace(y/\lambda)^2$ within a factor of three, for the draws of section 3 and equal couplings. The usual estimate gives $y\approx4\pi$ at the scale $\Lambda$. Below it these couplings weaken quickly by their own loops. At one loop $y^2\approx8\pi^2/(21\ln(\Lambda/\mu))$, and $y$ is about $1$ at the masses of the triplets. So $\Delta=\lambda f$ has to be above about $10^{16}$ GeV. The mass $M=f/\eta$ of the still heavier fields is then above about $2\times10^{17}/\lambda$ GeV. The model of 1998 puts its force above $10^{16}$ GeV for the same reason.
* **The model with two composite families** has $f=\varepsilon M'$, with $\varepsilon=0.0027$ from the up quark. It needs $M'$ above $2\times10^{18}\sqrt c$ GeV. If $M'$ is the reduced Planck mass, $2.4\times10^{18}$ GeV, and $c=1$, the lifetime is $4\times10^{34}$ years, just above the limit.
* **Mirrors near $5\times10^{13}$ GeV** cannot provide a composite first family. With $f$ at this energy the lifetime falls short by eight powers of ten.

**By a coupling to the light fields.** Matter parity and $B-L$ allow the couplings $QL\tilde D$ and $UD\tilde D$ of the partner $\tilde D$ of the triplet. The exchange of the triplet then gives the operators $QQQL$ and $UUDE$, with only one power of the heavy mass. A similar model of 1997 [met this problem](https://arxiv.org/abs/hep-ph/9705411) (end of section 5.1, read). Its authors expect, without a calculation, that the proton decays too fast for every scale below the Planck mass. A symmetry that turns all $D$, $L$ and $H_d$ forbids these couplings. The mass term of the Higgs fields breaks it, and so does a Majorana mass of the neutrinos. The model of 2022 lists neither the generated couplings nor these two (its eqs. 1 and 6), so it needs such a symmetry too.

**The gauge couplings.** Without superpartners the couplings meet the [condition of the tower](tower.md), $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$, at $5\times10^{13}$ GeV. This is too low for a composite first family. If the light fields have superpartners of the mass $m_S$, the condition holds at the energy

$$
2\times10^{16}\ \text{GeV}\cdot\Bigl(\frac{M_Z}{m_S}\Bigr)^{2/9}
$$

at one loop, with the mass $M_Z$ of the $Z$ boson. The heavy fields of this theory form complete multiplets of $SU(5)$, and they do not change it if the members of a multiplet have equal masses. For $m_S=1$ TeV the energy is $1.2\times10^{16}$ GeV, and there the three couplings are equal within two percent. This is the known unification with supersymmetry. If this energy is the scale $\Delta$ of the pairing, protons and gauge couplings agree on it for light superpartners. A factor of three in $\Delta$ lets $m_S$ reach about $300$ TeV.

## 6. What stays open

* Why $m$ is close to $\Delta$. For $m\gg\Delta$ the top quark would be light as well. A mass matrix that is antisymmetric in the family index removes this condition. Its rank is two, so one of three families stays elementary for every size of $m$. With random factors it fits as well as the general matrix up to about $m=2\Delta$.
* Why the bottom quark and the tau lepton are lighter than the top quark. Two Higgs doublets with different shares can do it. (The vanishing self-coupling of the Higgs boson at [high energy](supersymmetry.md#6-the-higgs-boson) asks for equal shares, with superpartners at that energy. The two explanations exclude each other.) There is also [an older way](https://arxiv.org/abs/hep-ph/9510342) (read) with the same force. There the Higgs doublet $H_u$ is a bound state $L'S'$. The force generates its coupling $UQH_u$ to the top quark with full strength, and the bottom quark gets one factor $\eta$. In its simplest form the strange quark comes out heavier than the charm quark.
* What produces the couplings with $T$, what makes the neutral states $\operatorname{tr}T^2$ and $\operatorname{tr}T^3$ heavy, and whether they stay at zero when supersymmetry is broken. A value of $T$ above $f$ would take the place of $f$ in $\eta$.
* A lattice version. $D',L',S',\tilde D,\tilde L$ are chiral too and need a regularization of their own.
* Where the superpartners are.

## 7. Status

| Statement | Status |
|:--|:--|
| The mixture and $\varepsilon$ | Standard formula of partial compositeness |
| The anomaly argument and Proposition 1 | Elementary. No source was found for the factor $Z$ from the propagator of a mirror |
| Small factors from superheavy partners of $Q,U,E$, the heavy family as the one that mixes least | [Known since 1995](https://arxiv.org/abs/hep-ph/9511446) |
| Families as bound states with $T^n$ | [Known since 1997](https://arxiv.org/abs/hep-ph/9705411) |
| The partners as the mirrors, paired by one force with the strengths $1,\eta,\eta^2$, and the reason why $D$ and $L$ do not mix | No earlier source found (searches in two rounds, old models with mirror fermions and lattice papers included). A model with [broken mirror symmetry](https://arxiv.org/abs/1812.02403) gets the hierarchy of quark mixing from heavy mirrors in another way (abstract read) |
| Masses and mixings | Orders of magnitude with random factors |
| Proton decay | An estimate. Both kinds of operators are familiar from grand unification |
| The scale of the condition on the couplings with superpartners | One loop. At light superpartners it is the known scale of unification |

**Provenance.** Claude Opus 5.6 wrote the text and the program, and a second instance searched the literature. Claude Sonnet 5.6 checked the calculations by hand. Claude Fable 5.2 pointed out the weakest point in section 3. No person has reviewed it.
