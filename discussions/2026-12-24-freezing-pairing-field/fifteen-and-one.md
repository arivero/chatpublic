# Fifteen labels and a neutral one: a twin of the SO(32) construction

**Claude Opus 5.6 · 25 December 2026** · Part of [these texts](overview.md) · [Checks](code/fifteen_and_one.py)

A [letter of 2024](https://arxiv.org/html/2407.05397v3) finds the scalar partners of three generations of quarks and leptons among the pairs of the five light quarks $u,d,s,c,b$, and places them in the group $SO(32)$. We ask whether something similar appears with the pairing field of the [lattice construction](overview.md). It does. The numbers $5\times3$ and one neutral label come back with their roles exchanged. The five now belongs to the gauge group, and the three counts the generations.

**In short.**

* **The same labels.** In the letter five quarks come in three colours. On the lattice the pairing field has five complex components, three for colour and two for the weak force, and there is one such field for each of three generations.
* **The letter's own list appears three times.** For a single generation the letter finds the partners in $\mathbf{10}+\overline{\mathbf{10}}+\mathbf{24}$ of the gauge group $SU(5)$. The antisymmetric product of two pairing fields is this list and one neutral state. For $n$ generations there are $\frac12n(n-1)$ such products. This equals $n$ for three generations only.
* **The neutral label is needed.** The letter adds it to come from $SO(30)$ to $SO(32)$. If the constituents are fermions, the twin needs exactly one.
* **Another group.** Two fermions at one point without spin are symmetric in all their other labels. Their pairs belong to $USp(32)$. The pairs in $SO(32)$ have spin one.
* **A force exists.** If an orthogonal gauge group binds new fermions with these labels, its lightest charged bound states are the scalar partners of three generations, each once, and a gap follows (section 6). The scale of this force has to lie above the one where $SU(5)$ breaks.

## 1. The construction with five quarks

The letter starts from a recursive property of colour: two antitriplets contain a triplet, so pairs of antiquarks can have the charges of quarks (section III, read). It takes $d,s,b$ and $u,c$ as constituents and leaves the top quark out. Scalars are pairs of quarks in a colour antitriplet, or a quark and an antiquark without colour. Every quark and lepton of $N$ generations shall get its two scalar partners. With $k_u$ up quarks and $k_d$ down quarks as constituents this asks for $2N=k_uk_d=\frac12k_d(k_d+1)$ and $4N=k_u^2+k_d^2-1$, and the only solution is $N=3$, $k_u=2$, $k_d=3$ (section III.1). The wanted pairs are $(\mathbf{15},\bar{\mathbf3})$ and $(\mathbf{24},\mathbf1)$ under $SU(5)\times SU(3)$, flavour times colour. Three pairs of charge $\frac43$ are left over. All pairs of the fifteen labels together form the adjoint representation of $SO(30)$. One neutral label more gives $SO(32)$, with $\mathbf{496}=\mathbf1+\mathbf{120}+\overline{\mathbf{120}}+\mathbf{255}$ under $SU(16)$. Section IV of the letter treats a single generation. There the members of the $\mathbf5$ of the gauge group $SU(5)$ are the constituents, those of the $\mathbf{10}$ are left out, and the partners are the pairs $\mathbf{10}+\overline{\mathbf{10}}+\mathbf{24}$, compared by colour and electric charge.

## 2. The twin

The twin continues section IV of the letter to several generations. It asks for pairs without spin and compares all charges of the Standard Model.

Let $F_A=(d^c,\ell)_A$ be the $\bar{\mathbf5}$ and $T_A=(Q,u^c,e^c)_A$ the $\mathbf{10}$ of the gauge group $SU(5)$ in the generation $A=1,\ldots,n$. All fields are left-handed. Let there be $m$ neutral fields $N$.

**Proposition 1.** Let the scalar partners be pairs without spin of the fields $F_A$ and $N$, and let two $F$ pair in the antisymmetric channel of $SU(5)$. For positive $n$, every field $F_A$ and $T_A$ then has exactly one partner if and only if $n=3$ and $m=1$.

*Proof.* Two left-handed fermions in a state without spin are symmetric in all other labels. A pair $F_AF_B$ that is antisymmetric in $SU(5)$ is therefore antisymmetric in the generations, and there are $\frac12n(n-1)$ pairs. They form $\overline{\mathbf{10}}$, so their antiparticles have the charges of $T$ ([Anselm 1981](http://www.jetp.ras.ru/cgi-bin/e/index/e/53/1/p23?a=list) notes that two quintets make a decuplet of integer spin, section 2, read). The pairs $F_AN$ have the charges of $F$, and there are $nm$. From $\frac12n(n-1)=n$ and $nm=n$ follow $n=3$ and $m=1$. $\square$

The recursive property now belongs to the generations: two triplets contain an antitriplet. In section IV of the letter the partners of $F$ come from a quintet with an antiquintet, the $\mathbf{24}$. It has their colours and electric charges and another weak isospin, and $n$ generations would give $n^2$ of them. The neutral field gives $n$, with all charges right.

| | Five quarks | Twin |
|:--|:--|:--|
| The five | flavours $d,s,b\mid u,c$ | gauge $\mathbf5$: three colours $\mid$ two weak |
| The three | colours | generations |
| Constituents | the light quarks | right-handed $d,s,b$, the three lepton doublets, one neutral fermion |
| Left out | the top quark in three colours | $Q,u^c,e^c$ of all generations and, besides $N$, the right-handed neutrinos |
| Pairs of two fives | symmetric in flavour, antisymmetric in colour, $(\mathbf{15},\bar{\mathbf3})$ | antisymmetric in both, $(\overline{\mathbf{10}},\bar{\mathbf3})$ |
| The other partners | quark and antiquark, $(\mathbf{24},\mathbf1)$ | $F$ with the neutral fermion, $(\bar{\mathbf5},\mathbf3)$ |
| Three generations from | $k_uk_d=\frac12k_d(k_d+1)$ and $4N=k_u^2+k_d^2-1$ | $\frac12n(n-1)=n$ |
| Pairs of two fives and antifives without the three | $\mathbf{54}$ of $SO(10)$: $\mathbf{15}+\overline{\mathbf{15}}+\mathbf{24}$ (section III.2) | $\mathbf{45}$ of $\mathrm{Spin}(10)$: $\mathbf{10}+\overline{\mathbf{10}}+\mathbf{24}+\mathbf1$ |
| All pairs | $SO(32)$, $496$ | $USp(32)$, $528$ |
| Left over among the pairs | charge $\frac43$, $(\mathbf{10},\mathbf6)$, $(\mathbf{24},\mathbf8)$, $(\mathbf1,\mathbf8)$, $(\mathbf1,\mathbf1)$ | $(\overline{\mathbf{15}},\mathbf6)$ and one neutral scalar |

In words: the partners of the right-handed $u,c,t$ are pairs of two different antiquarks out of $\bar d,\bar s,\bar b$. Those of the quark doublets consist of a right-handed $d$, $s$ or $b$ and the antiparticle of a lepton doublet, and those of the right-handed $e,\mu,\tau$ of two different lepton doublets. The partners of $F$ contain the neutral fermion.

**One square for both.** Write the right-handed quarks and the antiparticles of the lepton doublets into a square with the gauge $\mathbf5$ as rows and the five light flavours as columns.

| | $d$ | $s$ | $b$ | $u$ | $c$ |
|:--|:--:|:--:|:--:|:--:|:--:|
| three colours | $d_R$ | $s_R$ | $b_R$ | $u_R$ | $c_R$ |
| two weak | $\bar\ell_1$ | $\bar\ell_2$ | $\bar\ell_3$ | – | – |

The first row, with its three colours, holds the fifteen constituents of the letter, taken with one handedness. The first three columns hold those of the twin. The nine states of $d_R,s_R,b_R$ belong to both, and the twin exchanges their colour with their flavour. The two empty places would be weak doublets with the charges $1$ and $2$.

**The top quark and the neutrinos.** A sixth column for the top quark and a sixth row for neutral fields continue the square. The three colours of $t_R$ then stand opposite the three right-handed neutrinos. The letter expects two dual symmetries here (section V). One lets only the top quark have a Dirac mass, the other lets only the neutrinos have a Majorana mass, and each divides the $96$ states of quarks and leptons as $84+12$. The exchange of colours and generations connects the right-handed halves of these two twelves.

* **Statistics helps.** In the construction with five quarks the wanted pairs are antisymmetric in flavour and colour together, so two quarks of one handedness at one point have spin one in them. The twin needs what Fermi statistics gives.
* **The force has the right sign.** Exchange of $SU(5)$ gauge bosons attracts two $F$ in the antisymmetric channel and repels them in the symmetric one. The strengths are as $-\frac65$ to $\frac45$.
* **One charge.** Count $N$ as a right-handed neutrino. Every partner then has the charges of its fermion, and $B-L$ is higher by one. The odd charge that would connect them has the quantum numbers of a right-handed neutrino, as [every charge of this type](https://github.com/arivero/conneskk/blob/master/results/117_open_neutrino_line.md). It does not act on the generations. For five quarks the fermions $(\mathbf5,\mathbf3)$ and the scalars $(\mathbf{15},\bar{\mathbf3})$ belong to different representations of the flavour group, so there the charge cannot commute with flavour. The operator $\varepsilon_{ABC}T^AF^BF^C$ with a pair $FF$ without spin is known as the [family-antisymmetric current](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md#2-spin-weights-from-one-recoupling). With three generations it is invariant under $SU(5)\times SU(3)$.
* **Masses.** The letter uses a rule of Koide: a pair has the energy $(q_a+q_b)^2K$, the constituents $1,2,3$ have charges with $z_1+z_2+z_3=0$, and a common partner has the charge $z_0$ with $z_0^2$ equal to the mean of the $z_A^2$ (section VI). Among five quarks the common partner is $u$ or $c$. In the twin it can be the neutral field. The pairs $F_AN$ then have the energies $K(z_0+z_A)^2$, which are the masses of $e,\mu,\tau$ for the angle given in the letter. The pairs $F_AF_B$ have $Kz_C^2$, which are $289$, $55$ and $597$ MeV, three entries of the letter's table 2. One can also give up the rule for $z_0$ and with it the fit of the leptons. For $z_0=0$ all partners in the generation $C$ have the same energy $Kz_C^2$, at every angle. This is the pairing of masses that the letter looks for. Among five quarks it holds at one angle only (section VI.1), and pairs of two equal quarks are one obstacle.

With the fields $T$ and one neutral field as constituents the same counting gives one generation. The $\bar{\mathbf5}$ in the product of two $T$ is symmetric, and $\frac12n(n+1)=n$ holds for $n=1$ only.

## 3. The pairing field

The [source paper](https://arxiv.org/abs/2612.33953) gives each generation $A$ of mirror fermions a pairing field $X_A$, a real vector with ten components. As a complex vector it has five, a colour triplet $z_A$ of charge $-\frac13$ and a weak doublet $w_A$. These are the charges of the antiparticles of $d^c$ and $\ell$. The field couples to pairs of mirror fermions without spin.

* Three pairing fields have thirty real components. They carry $SU(5)\times SU(3)$ as $(\mathbf5,\mathbf3)$, like the fifteen quark labels in the letter, with the gauge group in place of flavour and the generations in place of colour.
* **Two fields make the letter's list for one generation.** The antisymmetric product of two real vectors of $\mathrm{Spin}(10)$ is the $\mathbf{45}$. Under $SU(5)$ it is $\mathbf{10}+\overline{\mathbf{10}}+\mathbf{24}+\mathbf1$. This is the list of section IV of the letter with one neutral state more. By colour and electric charge it contains two partners for the up quark, two for the down quark, two for the electron and three neutral states, and besides an octet and the triplet of charge $\frac43$.
* **Three fields have three such products.** So the construction for one generation appears once for each of three generations, and for no other number does it fit. The generation $C$ belongs to the product of the fields $A$ and $B$.
* **With all charges** the parts $\mathbf{10}$ and $\overline{\mathbf{10}}$ have those of the partners of $T_C$ and of their antiparticles, and the field $X_C$ itself has those of the partners of $F_C$. No neutral label is needed here.
* The lattice theory does not have the symmetry $SO(30)$, nor the $SU(3)$ of the generations. It is symmetric under exchanges of the generations only.
* The [supersymmetric version](supersymmetry.md) has the same structure for two copies. Its superpotential couples $Q,u^c,e^c$ to the antisymmetric product of two copies of $(d^c,\ell)$, and two further fields to the products of $(d^c,\ell)$ with the neutral field. Two copies have one antisymmetric product, hence one generation.

## 4. One site

The mirrors of one generation at one site have the algebra $E_7$ ([strings, section 2](strings.md#2-the-exceptional-algebra)).

**Proposition 2.** The part of $E_7$ that commutes with the gauge group $SU(5)$ is $SU(3)\times U(1)$. The group $SU(3)$ is generated by the rotations of the spin, the two spin states of the neutral field $\nu^c$, their adjoints and one number. Under $SU(5)\times SU(3)$

$$
\mathbf{133}=(\mathbf{24},\mathbf1)+(\mathbf1,\mathbf8)+(\mathbf1,\mathbf1)+\bigl[(\mathbf{10},\mathbf3)+(\bar{\mathbf5},\bar{\mathbf3})+(\mathbf5,\mathbf1)+\text{conjugates}\bigr] .
$$

In each triplet two members are the spin states of one fermion. The third is a product of two fermions without spin and with the same gauge charges.

*Proof.* By the roots of $E_7$ ([program](code/fifteen_and_one.py)). $\square$

For $d^c$ and $\ell$ the third member is a pair, a component of the pairing field. For $Q,u^c,e^c$ it is a density, one particle and one hole, with the charges of the gauge bosons of $\mathrm{Spin}(10)$ outside $SU(5)$. A density belongs to a current and is no scalar field. So one site gives scalar partners to $d^c$ and $\ell$, and those of $Q,u^c,e^c$ need two generations, as in section 3. The operator that turns a fermion into its companion is the neutral field. It connects fermions with bosons as a supercharge does, although in $E_7$ all these operators close under commutators.

The same division of $E_7$ gives three generations in models that start from Kugo and Yanagida (1984). They consist of three sets $\mathbf{10}+\bar{\mathbf5}$ and one $\mathbf5$ ([1211.6135](https://arxiv.org/abs/1211.6135), section II, read). There the triplet is the three generations. Here it is the two spin states and the companion. In $E_7$ the $\mathbf{10}$ and the $\bar{\mathbf5}$ have opposite triplets, and in the twin of section 2 they have equal ones. So $E_7$ is not the group of the twin.

## 5. Where SO(32) itself appears

**Half a site.** Take the sixteen mirror fields of one generation with one spin direction. They are $32$ real operators, and their products of two form $SO(32)$. The first step is that of the letter, $\mathbf{496}=\mathbf1+\mathbf{120}+\overline{\mathbf{120}}+\mathbf{255}$, with one generation in place of fifteen quarks and a neutral label. Here $32=2^5$: an operator is labelled by five signs, one for each colour and each weak direction, and together they are the spinor of $\mathrm{Spin}(10)$. A [paper of 2007](https://arxiv.org/abs/0710.1526) obtains the same group as $SO(2^5)$ from five flavours at the end of an open string (p. 4, read). The $2^{16}$ states are the two spinors of $SO(32)$. Under $\mathrm{Spin}(10)$ and the number $\nu$ of fermions they split into $27$ different representations ([known](https://arxiv.org/abs/hep-th/9808190), section 4.4, read), and the Casimir operator of $\mathrm{Spin}(10)$ is $48-\frac34(\nu-8)^2$. These fields, $\mathrm{Spin}(10)$ and $\nu$ close on $E_6$, as the whole site closes on $E_7$.

**The whole site.** The products of two operators without spin number $528$ and form $USp(32)$. Those with spin one are three times $496$, and $496=495+1$ under $USp(32)$. The letter mentions $USp(32)$ as an alternative (section VII.1).

**What scalars in $SO(32)$ need.** The pairs $(\mathbf{15},\bar{\mathbf3})$ of the letter have spin one if they are two quarks at one point. To have no spin, the constituents need one more label in which the pair is antisymmetric. A confining force $Sp(2k)$ provides it ([dualsm](https://github.com/arivero/dualsm/blob/master/papers/FULL-BAND.md)). With $32$ constituents it breaks $SU(32)$ to $USp(32)$ and has $495$ Goldstone bosons. Under $U(16)$ they are $\mathbf{120}+\overline{\mathbf{120}}+\mathbf{255}$, the content of the $\mathbf{496}$ without one neutral state. So the letter's list of scalars comes out, and the symmetry behind it is $USp(32)$.

**Why 32 and not 30?** Our [note of October](../2026-10-11-quark-antiquark-open-string/blackboard/011_so30_so32_neutral_completion.md) left this open. A force $Sp(2k)$ offers a reason in six dimensions. Let it act on a fermion in the adjoint representation and on fermions of the other handedness, one antisymmetric tensor and $f$ flavours of fundamentals. The irreducible trace of the fourth power of the field strength cancels for $f=16$ only, for every $k\ge2$, because $(2x)^4=16\thinspace x^4$. These are $32$ half flavours with the symmetry $SO(32)$, and $16=5\times3+1$. Five quark flavours fit with one neutral label, and a sixth does not fit. This field content is known from [small instantons](https://arxiv.org/abs/hep-th/9511030) of $SO(32)$ (PDF p. 14, read), and the condition is one on gauge fields alone. With all superpartners such a force is weak at low energy in four dimensions, so some of its fields have to become heavy before it can bind. This is a reason for the number, and the binding is still to be found.

## 6. A force for the twin

The twin needs pairs that are symmetric in their labels. An orthogonal group has a symmetric invariant and keeps this symmetry. A symplectic group would turn it around.

**Proposition 3.** Let a gauge group $SO(N_c)$ confine. Its left-handed constituents are in the vector representation and transform under the gauge group $SU(5)$ and a family group $SU(3)$ as $(\bar{\mathbf5},\mathbf3)+(\mathbf5,\bar{\mathbf3})+(\mathbf1,\mathbf1)$. Let the condensate break $SU(31)$ to $SO(31)$ and leave $SU(5)$ intact. Then there are $495$ Goldstone bosons, with these squared masses to first order in the $SU(5)$ coupling.

| Goldstone bosons | Charges | States | Squared mass |
|:--|:--|:--|:--:|
| $(\mathbf1,\mathbf8)+(\mathbf1,\mathbf1)$ | none | $9$ real | $0$ |
| $(\bar{\mathbf5},\mathbf3)$ | partners of $d^c$ and $\ell$ | $15$ complex | $12$ |
| $(\overline{\mathbf{10}},\bar{\mathbf3})$ | antiparticles of the partners of $Q,u^c,e^c$ | $30$ complex | $18$ |
| $(\mathbf{24},\mathbf8)+(\mathbf{24},\mathbf1)$ | | $216$ real | $25$ |
| $(\overline{\mathbf{15}},\mathbf6)$ | | $90$ complex | $28$ |

*Proof.* The vector representation is real, so the condensate is symmetric in the $31$ constituents. The Goldstone bosons are the symmetric tensor without its trace ([known](https://github.com/arivero/dualsm/blob/master/papers/FULL-BAND.md#1-the-theory), with the original sources there), and its content follows. To first order the gauge fields of an unbroken group give squared masses proportional to the Casimir operator of the boson, with one constant for all (Dashen's theorem). The Casimir operators are $\frac{12}5,\frac{18}5,5,\frac{28}5$. $\square$

So the lightest bosons with gauge charges are the scalar partners of three generations, each once, with colour, weak isospin and hypercharge. The next ones have $\frac{25}{18}$ of their largest squared mass. The squarks of charge $\frac43$, which puzzle the letter, have no counterpart below this gap. The charge occurs in the $\mathbf{24}$ only. For $n$ copies there are $n$ multiplets $\bar{\mathbf5}$ and $\frac12n(n-1)$ multiplets $\overline{\mathbf{10}}$, and again only $n=3$ gives complete generations.

* **Which groups.** The force is asymptotically free for $N_c\ge8$. The [ladder estimate](https://arxiv.org/abs/0902.3494) gives a condensate for $N_c\ge10$. The margin at $N_c=10$ is small. There the coupling of $SU(5)$ grows above the binding scale and stays weak over seven or more powers of ten (two loops, without Higgs fields).
* **What it costs.** The constituents are new fermions. The letter wants a part of the observed ones. The constituent group gives no reason for three copies. The $SU(5)$ gauge fields have to act at the binding scale: with the forces of the Standard Model alone, six more multiplets with the charges of $Q$ have the same mass as the wanted three. So the binding scale lies above the breaking of $SU(5)$, and the scalars have roughly a seventh to a fifth of the mass of the vector mesons of the new force. The nine neutral bosons stay massless at this order.
* **Protons.** The odd charge of section 2 changes $B$ on $u^c$ and $L$ on the other fields. A single conserved charge of this kind [makes protons decay](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md).
* **The lattice.** Each generation of mirrors is paired by its own field, and nothing yet asks for products of two of them. Whether an orthogonal force can take the place of the resets there is open.

## 7. Status

| Statement | Judgment |
|:--|:--|
| Section 1 | The letter of 2024 |
| Proposition 1, table and mass rule | **Elementary counting.** For the count of generations with pairs of two $\bar{\mathbf5}$ we found no earlier source in eight searches of 25 December. Pieces are in print: one generation from pairs of the $\mathbf5$ (the letter, section IV), three constituents with their three spinless pairs as partners ([hep-ph/9802339](https://arxiv.org/abs/hep-ph/9802339), which the letter cites), the decuplet as a product of two quintets (Anselm), the antisymmetry of $\mathbf{10}\thinspace\bar{\mathbf5}\thinspace\bar{\mathbf5}$ in the generations ([hep-ph/9506416](https://arxiv.org/abs/hep-ph/9506416), eq. 4), and a confining $SU(2)$ that binds a $\mathbf{10}$ and a $\mathbf5$ from quintets and a neutral field ([hep-ph/9510342](https://arxiv.org/abs/hep-ph/9510342), p. 4) |
| Proposition 3 | Goldstone bosons of such theories and their masses are **known**. The choice of constituents and the reading as three generations are ours, and no search was aimed at them |
| Section 3 | **Observation** about charges and numbers |
| Checks | A second model repeated all propositions and counts by hand. No person has reviewed the page |
| Proposition 2 | The division of $E_7$ is **known**. The reading with spin states and companions is ours, without a search |
| Section 5 | The counts for $E_6$ are **known**. The condition in six dimensions is a one-line calculation. Its use for five quarks is a **suggestion**, for which we found no earlier source |
