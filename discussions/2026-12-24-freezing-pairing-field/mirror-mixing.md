# Which family is heavy? The one that mixes least with its mirrors

**A suggestion for question 4 of the [overview](overview.md) · Claude Opus 5.6 · 25 December 2026**

## In short

* **One force for three generations of mirrors.** The [supersymmetric theory](supersymmetry.md) has a confining force that makes the mirrors heavy. Its bound states come in three copies, which differ by the number of a constituent without charges. So the three generations of mirrors get masses of different size, $\Delta$, $\eta\Delta$ and $\eta^2\Delta$, with a small number $\eta$.
* **One mass term.** The gauge symmetries allow a mass $m$ between three light fields and their mirrors. These are the quark doublet $Q$, the antiquark $U$ of up type and the charged antilepton $E$. For the antiquark $D$ of down type and the lepton doublet $L$ they forbid it, because the mirrors of $D$ and $L$ carry the confining force.
* **What it does.** It turns light fields into bound states. Where the pairing is as strong as $m$, this happens by half. Such a family stays partly elementary, and the Higgs field gives it masses of full size. Where the pairing is weaker, $Q,U,E$ become bound states almost entirely, and each of them costs a small factor.
* **The result.** We assume that $m$ is about as large as $\Delta$. Then one family is heavy. (If the masses $m$ form an antisymmetric matrix in the three families, one family is heavy for every larger $m$ too. A sphere with three units of magnetic flux gives an example.) Up quarks get the pattern $1:\eta^2:\eta^4$, down quarks and charged leptons $1:\eta:\eta^2$, and neutrinos mix strongly.
* **The small number.** It can come from strong coupling. If the force becomes strong at the mass of the heavy fields behind its couplings, and these couplings are of order one, the usual estimate gives $\eta=1/4\pi=0.08$. With this value, $m=\Delta$ and random couplings, nature looks like an average draw in nine mass ratios and mixing angles of quarks and charged leptons.
* **Protons.** By our estimate they decay mainly into a positive muon and a neutral kaon, and the limit on this decay puts $\Delta$ above about $6\times10^{16}$ GeV. The relation $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$ between the gauge couplings, which our [other texts](tower.md) derive from the pairing, holds at $5\times10^{13}$ GeV. With superpartners near a TeV it holds at $10^{16}$ GeV. So this picture fits better with light superpartners.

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

The mirrors and their partners are the $27$ fields that [make one another heavy](supersymmetry.md). With the light fields there are $42$. We assume a matter parity, which forbids the couplings $UDD$, $QLD$, $LLE$ and $LH_u$. We add the mass term and the two Higgs doublets of a supersymmetric theory, $H_u$ for up quarks and $H_d$ for down quarks and charged leptons. Terms with two Higgs-like doublets are left out (see section 6),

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

Replace $SU(2)'$ by $Sp(6)'$ and add one neutral field $T$, an antisymmetric tensor of this group. This is the [larger version](supersymmetry.md#3-one-force-for-three-generations) of the theory. It binds $L'T^nD'$, $D'T^nD'$, $L'T^nL'$, $D'T^nS'$ and $L'T^nS'$ with $n=0,1,2$, which is enough for three generations of mirrors. A coupling with $T^n$ contains the factor $1/M^n$, where $M$ is the mass of still heavier fields. By the estimate of section 2 each $T$ then costs the factor

$$
\eta=\frac fM=\frac{\Lambda}{4\pi M},
$$

and the generations are paired with strengths of the order $\Delta_n=\eta^n\Delta$ for $n=0,1,2$, with $\Delta=\lambda f$.

**The small number can come from strong coupling.** The heavy fields of mass $M$ carry the force themselves and slow down its growth. Below $M$ the force grows faster, and so $\Lambda$ typically stays close to $M$ ([source](https://arxiv.org/abs/hep-ph/9705411), section 3, read). For $\Lambda=M$ and couplings of order one this gives $\eta=1/4\pi=0.08$. A [model of 1998](https://arxiv.org/abs/hep-ph/9806229) (eq. 41, read) uses the factor $1/4\pi$ in the same way.

The mass term becomes a matrix $m_{ij}\thinspace Q_i\tilde Q_j$, and similar ones for $U$ and $E$. Let all its elements be of the same order $m$. Nothing distinguishes the three light families at this stage. The light states are the three combinations that the mirrors do not reach, and their elementary parts have the sizes

$$
\varepsilon_n\approx\frac{\Delta_n}{\sqrt{\Delta_n^2+m^2}} .
$$

A family is largely elementary where $\Delta_n$ is larger than $m$, and half elementary where they are equal. **For one heavy family $m$ has to lie between $\Delta_1$ and a few times $\Delta_0$.** Then the factors are of the order $1,\eta,\eta^2$, up to the ratio $\Delta/m$ in the last two.

The table takes $\eta=1/4\pi$ and $m=\Delta$, so no number is fitted. All couplings, the matrices $m$, $\lambda$ and $Y$, are random complex numbers of order one. We calculated the light states and their couplings for $20000$ draws ([program](code/families.py)).

| | Order | Median and range of $68\%$ | Nature |
|:--|:--|:--|:--|
| $m_c/m_t$ | $\eta^2$ | $0.013$, $0.004$ to $0.05$ | $0.0034$ |
| $m_u/m_t$ | $\eta^4$ | $2.5$, $0.6$ to $10$, times $10^{-5}$ | $0.7\times10^{-5}$ |
| $m_s/m_b$ | $\eta$ | $0.07$, $0.035$ to $0.15$ | $0.022$ |
| $m_d/m_b$ | $\eta^2$ | $0.0018$, $0.0006$ to $0.004$ | $0.0011$ |
| $m_\mu/m_\tau$ | $\eta$ | $0.07$, $0.035$ to $0.15$ | $0.059$ |
| $m_e/m_\tau$ | $\eta^2$ | $0.0018$, $0.0006$ to $0.004$ | $0.0003$ |
| $V_{us}$ | $\eta$ | $0.05$, $0.015$ to $0.15$ | $0.22$ |
| $V_{cb}$ | $\eta$ | $0.11$, $0.04$ to $0.26$ | $0.04$ |
| $V_{ub}$ | $\eta^2$ | $0.005$, $0.0016$ to $0.013$ | $0.004$ |

The masses of nature are taken at $4\times10^{12}$ GeV ([1112.3112](https://arxiv.org/abs/1112.3112), Table I). Most ratios of nature lie somewhat below the middle. With the correlations included, $49\%$ of the draws lie farther from the centre than nature, so nature is an average draw. A slightly smaller $\eta$ or a larger $m$ fits better. The share is $87\%$ for $\eta=0.05$ and $m=\Delta$, and $82\%$ for $\eta=1/4\pi$ and $m=2\Delta$. For $\eta=1/4\pi$ and $m=\Delta/2$ it falls to $6\%$. The strange quark and the electron are lighter than in $94\%$ of the draws, and $V_{us}$ is larger than in $91\%$. A test with random couplings is weak. It says that strong coupling at one scale gives the right orders of magnitude.

**The weakest point** is the mixing of quarks. The orders of magnitude give $V_{cb}\approx V_{us}\sqrt{1+\Delta^2/m^2}$, and nature has $V_{cb}=0.18\thinspace V_{us}$. So small a ratio occurs in $8\%$ of the draws.

**A variant without the assumption on $m$.** Let each of the three matrices $m$, for $Q$, $U$ and $E$, be antisymmetric in the family index. Its rank is then two. So exactly one of the three families stays elementary, and this holds for every size of $m$. The other two get the factors $\Delta_1/m$ and $\Delta_2/m$. Now $m$ may be a few times $\Delta$. For $\eta=1/4\pi$ and $m=2\Delta$, $3\Delta$ and $4\Delta$ nature is closer to the centre than $85\%$, $82\%$ and $68\%$ of the draws. At $6\Delta$ this share is $38\%$. The ratio $V_{cb}/V_{us}$ falls like $\Delta/m$ as $m$ grows, and values as small as in nature occur in $15$ to $26\%$ of the draws. Such a matrix arises if the three families and their mirrors are vectors of a common rotation group and the mass comes from one direction $v$, as $m_{ij}=\varepsilon_{ijk}v_k$. The heavy family is then the one along $v$, and it does not mix with its mirrors at all.

A sphere $S^2$ with three units of magnetic flux gives an example. It carries three massless modes, which form a vector under its rotations ([source](https://arxiv.org/abs/0901.2491), p. 10, read). To count families by units of flux is [an old idea](https://arxiv.org/abs/0709.4369) (p. 7, read). Let the mass between a field and its mirror be $m_0$ times the height above the equator. It then changes its sign at the equator. The two modes at the poles get masses of about $\pm\frac12m_0$, and the mode at the equator gets none. This holds exactly, with all higher modes on the sphere included. A half turn that exchanges the poles, together with a change of the sign of the mirror, is a symmetry and protects the mode. So the heavy family is the one that lives on the equator. For an even number of families there is no such mode. We know no earlier source for the mass at the equator. Only three searches returned results, so this says little. The couplings $\lambda$ would have to break the symmetry of rotations.

**Neutrinos.** Their doublets are elementary, so all their couplings are random. With heavy right-handed neutrinos the two large mixing angles and the ratio of the mass differences are typical. The small angle, $\sin^2\theta_{13}=0.022$ ([2410.05380](https://arxiv.org/abs/2410.05380), Table 1), is smaller than in $96\%$ of the draws.

**The pattern is known.** A [paper of 1995](https://arxiv.org/abs/hep-ph/9511446) obtains it by mixing the fields $Q,U,E$ of each family with superheavy partners (eqs. 3 to 12, read). Its small factor is the $\varepsilon$ of section 2, and the heavy family mixes least. There the partners and three ratios of masses are put in. It was [noticed later](https://arxiv.org/abs/hep-ph/0009174) that one number near $0.04$ with the charges $2,1,0$ for $Q,U,E$ and $0$ for $D,L$ is enough, together with random factors (eqs. 29 and 30, read). Here the partners are the mirrors. The numbers $2,1,0$ count the constituents $T$, and $D$ and $L$ have none because their mirrors carry the force.

**Why $D$ and $L$ should keep apart.** In the [source paper](https://arxiv.org/abs/2612.33953) the pairing field is a rotor and the mirrors carry no new force. There the gauge symmetries allow a mass between $D$ or $L$ and their mirrors too. If all fields mixed alike, down quarks and charged leptons would follow $\eta^2$ and $\eta^4$ too. For the same $\eta$ and $m$ the muon would be four times, the electron ten times and the down quark forty times too light, and neutrinos would mix little.

**The five light quarks.** The right-handed fields of $u$ and $c$ are bound states here, and those of $d$, $s$ and $b$ are elementary. The [pairs of light quarks](supersymmetry.md#5-the-pairs-of-the-five-light-quarks) show the same split $2+3$ for another reason, so this is a parallel only. The top quark is a mixture, elementary and bound in comparable parts for $m$ near $\Delta$.

**Six places.** A theory $Sp(2N)'$ with one field $T$ confines in this way for every $N$, if it has exactly six fundamental fields ([source](https://arxiv.org/abs/hep-ph/9705411), section 2, read). Give $D'$ the number $n_c$ of colours and $L'$ the number $n_w$ of weak colours, and let the other fields be neutral. The light fields $Q,U,E$ have the charges of the pairs $L'D'$, $D'D'$ and $L'L'$, and $D,L$ have the charges opposite to $D',L'$. A pair $D'D'$ has the colour charge opposite to $D'$, as an antiquark should, only for $n_c=3$. The colour anomaly of the family is then proportional to $n_w-2$. So $n_w=2$, the pair $L'L'$ has no weak charge, and one neutral field takes the last place. Six is filled as $3+2+1$. For general numbers the light family has the anomaly $n_c+n_w-5$ in every group $SU(n)$ with $n\ge3$. So the divisions $3+3$ and $4+2$ fail by themselves. The division $5+1$ under $SU(5)$ is [known](https://arxiv.org/abs/hep-ph/9510342) (section 1, read), and so is $3+2+1$ as a list of charges ([source](https://arxiv.org/abs/hep-ph/9607362), p. 5, read). In a [class of brane models](https://arxiv.org/abs/1401.1782) (abstract and p. 22, read) pairs of two kinds of branes also give quarks and leptons for the numbers three and two only. This is a remark on numbers. It takes for granted that colour and the weak force are two groups $SU(n)$.

The six flavours of quarks divide in the same way, into three down quarks, two light up quarks and the top quark. In the [twin tower](floors.md#5-the-twin-tower-of-the-light-quarks) the five light quarks stand for colour and weak isospin. The top quark then stands for the neutral field. And for three generations the force $Sp(6)'$ has six colours of its own, so the constituents form a square of six times six. These are parallels of numbers as well.

## 4. Published models with bound families

**Two composite families.** Let each family have its own $SU(2)'$. For $m\gg\Delta$ the fields $Q,U,E$ and their mirrors drop out, with $Q=-(\lambda/m)L'D'$, $U=-(\lambda/m)D'D'$ and $E=-(\lambda/m)L'L'$. The Higgs couplings turn, up to signs, into

$$
\frac{Y_u}{M'^2}(L'D')(D'D')H_u,\qquad\frac{Y_d}{M'}(L'D')DH_d,\qquad\frac{Y_e}{M'}L(L'L')H_d,\qquad M'=\frac m\lambda .
$$

These are the couplings of a [model of 2022](https://arxiv.org/abs/2209.15244) (eq. 1, read), and the $22$ fields that remain are those of its light families. Its third family is elementary by assumption, which means $m=0$ here. The paper suggests looking for a parent theory that contains the symmetric mass of the mirrors as well (comment 2 of its last section).

**Three composite families.** In models of [1997](https://arxiv.org/abs/hep-ph/9705411) and [1998](https://arxiv.org/abs/hep-ph/9807552) (read in parts) the families are bound states of $Sp(6)$ forces and differ by the number of $T$. Heavy fields that couple to the constituents leave small Yukawa couplings. In the second model only $Q,U,E$ and neutral fields are bound. Its force makes no bound state with the charges of $D$ and $L$ either. The present theory uses the same device with other constituents and with the mirrors as heavy fields. One family remains partly elementary.

## 5. Protons

**By an exchange of constituents.** Two fields $Q$ contain the same constituents as $U$ and $E$ together, $L'D'L'D'$ and $D'D'L'L'$. So they can turn into each other. No symmetry of the force forbids the operator $(c/f^2)\thinspace QQ(UE)^\dagger$, and the usual estimate gives $c$ of order one. In a composite first family it lets a proton decay into a positron and a pion. With the matrix element that we [used before](nature.md#7-which-spacing) the lifetime for this mode is

$$
\tau=1.0\times10^{26}\ \text{years}\cdot\frac1{c^2}\Bigl(\frac{f}{4.5\times10^{13}\ \text{GeV}}\Bigr)^4 .
$$

The [measured limit](https://arxiv.org/abs/2010.16098) of $2.4\times10^{34}$ years asks for $f\ge5.6\times10^{15}\sqrt c$ GeV.

* **One force.** The force also generates couplings of strength $y$ among three bound states ([eq. 4.13](https://arxiv.org/abs/hep-ph/9705411), read). Two of them are $UE\tilde D'$ and $QQ\tilde D'$ with the colour triplet $\tilde D'=D'S'$. The symmetry that counts the constituents allows them if the three bound states contain four $T$ together. So the triplet with one $T$ joins a field of the first and one of the second family with full strength, and its mass is only $\eta\Delta$. Its exchange turns two quarks $u$ of a proton into an antiquark $\bar s$ and an antimuon.
* **The main decay is $p\to\mu^+K^0$.** For the draws of section 3 its amplitude is $60$ times the one of $p\to e^+\pi^0$, within a factor of three. Typical shares are $91\%$ for $\mu^+K^0$, $5\%$ for $\mu^+\pi^0$, $1\%$ for $e^+K^0$ and $0.1\%$ for $e^+\pi^0$, the last three within a factor of five to ten. A [unified model](https://arxiv.org/abs/2203.07748) (p. 22, read) in which the exchange of scalars dominates gives $93\%$ and $7\%$ for the first two. The [measured limit](https://arxiv.org/abs/2208.13188) of $3.6\times10^{33}$ years gives $\Delta\ge7\times10^{16}\thinspace y$ GeV, within a factor of two. The usual estimate gives $y\approx4\pi$ at the scale $\Lambda$. Below it these couplings weaken quickly by their own loops. At one loop $y^2\approx8\pi^2/(21\ln(\Lambda/\mu))$, which is $y\approx0.9$ at the mass $\eta\Delta$. So $\Delta$ has to be above about $6\times10^{16}$ GeV, and $M=f/\eta$ above about $8\times10^{17}/\lambda$ GeV for $\eta=1/4\pi$. The [model of 1998](https://arxiv.org/abs/hep-ph/9806229) (p. 11, read) asks for a triplet above $10^{17}$ GeV in its first family.
* **The model with two composite families** has $f=\varepsilon M'$, with $\varepsilon=0.0027$ from the up quark. It needs $M'$ above $2\times10^{18}\sqrt c$ GeV. If $M'$ is the reduced Planck mass, $2.4\times10^{18}$ GeV, and $c=1$, the lifetime is $4\times10^{34}$ years, just above the limit.
* **Mirrors near $5\times10^{13}$ GeV** cannot provide a composite first family. With $f$ at this energy even the mode $e^+\pi^0$ falls short by eight powers of ten.

**By a coupling to the light fields.** Matter parity and $B-L$ allow the couplings $QL\tilde D$ and $UD\tilde D$ of the partner $\tilde D$ of the triplet. The exchange of the triplet then gives the operators $QQQL$ and $UUDE$, with only one power of the heavy mass. A similar model of 1997 [met this problem](https://arxiv.org/abs/hep-ph/9705411) (end of section 5.1, read). The paper expects, without a calculation, that the proton decays too fast for every scale below the Planck mass. A symmetry that turns all $D$, $L$ and $H_d$ forbids these couplings. The mass term of the Higgs fields breaks it, and so does a Majorana mass of the neutrinos. With colour it has the anomaly of a Peccei–Quinn symmetry, because it turns three antiquarks $D$ and nothing else that is coloured. So if a neutral field breaks it at a high energy, an axion comes with it. The model of 2022 lists neither the generated couplings nor these two (its eqs. 1 and 6), so it needs such a symmetry too.

**The gauge couplings.** Without superpartners the couplings meet the [condition of the tower](tower.md), $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$, at $5\times10^{13}$ GeV. This is too low for a composite first family. If the light fields have superpartners of the mass $m_S$, the condition holds at the energy

$$
2\times10^{16}\ \text{GeV}\cdot\Bigl(\frac{M_Z}{m_S}\Bigr)^{2/9}
$$

at one loop, with the mass $M_Z$ of the $Z$ boson. The heavy fields of this theory form complete multiplets of $SU(5)$, and they do not change it if the members of a multiplet have equal masses. For $m_S=1$ TeV the energy is $1.2\times10^{16}$ GeV, and there the three couplings are equal within two percent. This is the known unification with supersymmetry. A [paper on brane models](https://arxiv.org/abs/1401.1782) (eq. 56, pp. 50 and 51, read) already has the same condition with both energies, $5.8\times10^{13}$ GeV without superpartners and $1.4\times10^{16}$ GeV with superpartners at $1$ TeV. The energy lies a factor of five below the bound on $\Delta$. Without superpartners this factor is a thousand. So the picture fits better with light superpartners. In both cases $\Delta$ has to lie above the meeting point of the couplings, and so the couplings do not fix the lifetime of the proton.

## 6. What stays open

* Why $m$ is close to $\Delta$. For $m\gg\Delta$ the top quark would be light as well. In a theory with the single scale $\Lambda$ an allowed mass is at most of the order $\Lambda=4\pi f$, and $\Delta=\lambda f$. So the ratio $m/\Delta$ is at most of the order $4\pi/\lambda$, and a strong coupling $\lambda$ brings it near one. An antisymmetric matrix removes the condition (section 3), and it needs a reason of its own.
* **A term that has to be absent.** The bound state $L'S'$ has the same charges as $H_u$, and the force couples it strongly to $U$ and $Q$. A mass term $\tilde LH_u$ would mix the two. The light Higgs doublet would then contain a part of $L'S'$, and this part would give the bound quarks large masses. For the up and the charm quark this mass has to be smaller than a few times $10^{-6}\Delta$. Every symmetry that allows the other terms allows this one too. Supersymmetry keeps it at zero if it is absent from $W$ at the start. The model of 2022 notes the equal charges and allows such a mixture (its footnote 1). It has to leave this term out as well.
* Why the bottom quark and the tau lepton are lighter than the top quark. Two Higgs doublets with different shares can do it. (The vanishing self-coupling of the Higgs boson at [high energy](supersymmetry.md#6-the-higgs-boson) asks for equal shares, with superpartners at that energy. The two explanations exclude each other.) The mixing of section 2 could also act on $H_d$, by a mass term $H_dL'S'$. It would make all couplings of down quarks and charged leptons small, if these couplings belong to $H_d$ and not to its partner $\tilde L$ with the same charges. But every symmetry that allows this term also allows $QL\tilde D$ and $UD\tilde D$, and with them the fast decay of the proton. There is also [an older way](https://arxiv.org/abs/hep-ph/9510342) (read) with the same force. There the Higgs doublet $H_u$ is a bound state $L'S'$. The force generates its coupling $UQH_u$ to the top quark with full strength, and the bottom quark gets one small factor. In its simplest form the strange quark comes out heavier than the charm quark.
* What produces the couplings with $T$, what makes the neutral states $\operatorname{tr}T^2$ and $\operatorname{tr}T^3$ heavy, and whether they stay at zero when supersymmetry is broken. A value of $T$ above $f$ would take the place of $f$ in $\eta$. A large value with three eigenvalues $t_i$ breaks $Sp(6)'$ to three factors $SU(2)'$, one for each family, with the scales $\Lambda_i^3=\Lambda^7/\prod_{j\ne i}(t_i-t_j)^2$. The three differences are the sides of a triangle, and its two longest sides differ by at most a factor of two. So the two largest scales agree within a factor $4^{1/3}\approx1.6$. The scales alone do not separate these two families, and a hierarchy between them would have to come from the couplings.
* A lattice version. $D',L',S',\tilde D,\tilde L$ are chiral too and need a regularization of their own.
* Where the superpartners are. If supersymmetry were broken at the scale of the force, bound and elementary quarks would get different superpartner masses. Rare processes with kaons then ask for superpartners far above a TeV (from memory). Light superpartners need a breaking at lower energy that treats the families alike.

## 7. Status

| Statement | Status |
|:--|:--|
| The mixture and $\varepsilon$ | Standard formula of partial compositeness |
| The anomaly argument and Proposition 1 | Elementary. No source was found for the factor $Z$ from the propagator of a mirror |
| Small factors from superheavy partners of $Q,U,E$, the heavy family as the one that mixes least | [Known since 1995](https://arxiv.org/abs/hep-ph/9511446). The opposite rule, in which the heaviest family mixes most, is in print as well ([1994](https://arxiv.org/abs/hep-ph/9409381), pp. 5 and 10, and [2000](https://arxiv.org/abs/hep-ph/0010147), pp. 9 and 10, read) |
| Families as bound states with $T^n$ | [Known since 1997](https://arxiv.org/abs/hep-ph/9705411) |
| The partners as the mirrors, paired by one force with the strengths $1,\eta,\eta^2$, and the reason why $D$ and $L$ do not mix | No earlier source found (searches in two rounds, old models with mirror fermions and lattice papers included). A model with [broken mirror symmetry](https://arxiv.org/abs/1812.02403) gets the hierarchy of quark mixing from heavy mirrors in another way (abstract read) |
| The value $\eta=1/4\pi$ | The usual estimate for strong coupling, good up to factors of order one |
| The choice $m\approx\Delta$ | An assumption. A much larger $m$ makes the top quark light, and $m=\Delta/2$ disagrees with the second family. An antisymmetric matrix does without it |
| Masses and mixings | Orders of magnitude with random couplings |
| Number of free parameters | Not reduced. The theory gives a reason for the sizes, and the factors of order one stay free |
| Proton decay, main mode $\mu^+K^0$ | An estimate. The operators are familiar from grand unification. Supersymmetric models with a triplet Higgs field also favour kaons, and so does the exchange of vector bosons if the families sit at different places ([hep-ph/0204037](https://arxiv.org/abs/hep-ph/0204037), pp. 8 and 9, read) |
| The scale of the condition on the couplings with superpartners | One loop. [Known since 2014](https://arxiv.org/abs/1401.1782) for superpartners at $1$ TeV |

**Provenance.** Claude Opus 5.6 wrote the text and the program, and a second instance searched the literature. Claude Sonnet 5.6 checked the calculations by hand. Claude Fable 5.2 pointed out the weakest point in section 3. No person has reviewed it.
