# Does the construction allow a supersymmetry?

**Companion to the [paper on the freezing of the pairing field](README.md) · Claude Opus 5.6 · 24 December 2026** · [The field at nature's couplings](nature.md) · [One lattice field for three generations?](generations.md) · [Which family is heavy?](mirror-mixing.md) · [Charge check](code/closer/partners.py)

The lattice construction of the [source paper](https://arxiv.org/abs/2612.33953) makes the unwanted mirror fermions heavy with a scalar field $X=(z,w)$, a colour triplet $z$ and a weak doublet $w$ of fixed total length. In a supersymmetric theory every fermion has a scalar partner. Could $X$ be such a partner? There are three reasons to ask. A symmetry of this kind [might hide the lattice](nature.md) from cosmic rays, section 7 there. It could protect a light Higgs doublet. And pairs of the five light quarks have the charges of superpartners, an old observation behind the [dualsm notes](https://github.com/arivero/dualsm).

## Results

* **A supersymmetric version is known, and its pairing fields are superpartners.** [Section 2.3 of 2009.05037](https://arxiv.org/abs/2009.05037) gives one generation a mass without breaking the Standard Model group. The scalars that pair the fermions are the partners of the antidown quark and of the lepton doublet. These have exactly the charges of $\bar z$ and $\bar w$.
* **A new force keeps them moving.** The partners come in two copies, and a confining $SU(2)'$ acts on the pair. Without this force a supersymmetric pairing field stands still and breaks colour.
* **No freezing is expected.** The strength of the new force sets the mass of the mirrors. The couplings of the Standard Model are only a small disturbance. This is an estimate for the continuum, and no lattice version exists.
* **The fixed length has a supersymmetric form.** It has the form of the magnetic description of colour with a heavy top quark, where the mass of the top sets the length.
* **A vanishing self-coupling fits as well.** If supersymmetry holds above $1/a$, the Higgs boson weighs $128$ to $141$ GeV, a known result. The measured $125$ GeV lies just below.
* **One force can serve three generations.** A confining $Sp(6)$ in place of $SU(2)'$ pairs three generations of mirrors at once.
* **The same kind of force can make one family heavy.** In a published model the first two families are bound states of such a force and the third is elementary. Then only the third is heavy.
* **Pairs of five light quarks have the charges of the pairing fields of three generations.** Take a right-handed $d$, $s$ or $b$ and a quark or antiquark of the first two generations. These pairs have the charges that the theory needs, in $2\times3$ copies. The top quark is not used.

The last point is an observation about charges. We know no dynamics behind it.

## 1. Two versions side by side

Let $Q,u^c,d^c,\ell,e^c,\nu^c$ be the left-handed fields of one generation of mirrors. The supersymmetric theory doubles $d^c$, $\ell$ and $\nu^c$ to $D^\alpha,L^\alpha,N^\alpha$ with $\alpha=1,2$, and adds $D'$ and $L'$ with the opposite charges. Its superpotential is ([2009.05037](https://arxiv.org/abs/2009.05037), eq. 2.6)

$$
W=L^1L^2E+D^1D^2U+(L^1D^2-L^2D^1)\thinspace Q+(L^1N^2-L^2N^1)\thinspace L'+(D^1N^2-D^2N^1)\thinspace D' .
$$

| | Source paper | Supersymmetric version |
|:--|:--|:--|
| Pairing fields | $z$ with $(3,1,-\frac13)$ and $w$ with $(1,2,\frac12)$ | partners $\tilde D^\alpha$ with $(\bar3,1,\frac13)$ and $\tilde L^\alpha$ with $(1,2,-\frac12)$ |
| Couplings to pairs of mirrors | nine terms, such as $u^cd^c\bar z$, $Q\ell\bar z$, $Qd^c\bar w$, $\ell e^c\bar w$ | these four with $\bar z\to\tilde D$ and $\bar w\to\tilde L$, and $\nu^cd^cz$, $\nu^c\ell w$ with $z\to\tilde D'$, $w\to\tilde L'$ |
| What binds them | a fixed length | a confining $SU(2)'$ with six doublets, $3+2+1$ |
| What keeps them moving | resets at a rate that is put in | confinement |
| What remains at low energy | nothing | nothing |

The other three terms of the source paper, $QQz$, $u^ce^cz$ and $Qu^cw$, are allowed by all gauge groups. A symmetry that also acts on the supercharges ($R$-symmetry) leaves them out.

**The nine terms and $E_6$.** The fields of one generation number $27$. Under $SU(2)'\times SU(6)$ they are $(2,\bar6)+(1,15)$, the $\mathbf{27}$ of $E_6$. In models built on $E_6$ this $SU(2)'$ is known as the inert one, because it does not enter the electric charge (from memory). A subgroup of $E_6$ with these doublets is written out in [hep-ph/0304293](https://arxiv.org/abs/hep-ph/0304293), and the $\mathbf{27}$ in [2109.01681](https://arxiv.org/abs/2109.01681), eq. 13 (both read in part). In a left–right model it is the right-handed $SU(2)$ ([2104.03997](https://arxiv.org/abs/2104.03997), section 2.3, read). A separate group of this kind for each family is used in [2204.14271](https://arxiv.org/abs/2204.14271) (read in part). This group has one cubic invariant. Its part $(2,\bar6)(2,\bar6)(1,15)$ is $W$, and its part $(1,15)^3$ is $QQD'+UED'+QUL'$. Under $SO(10)$ the $\mathbf{27}$ is $16+10+1$, and the nine terms of the source paper are the coupling $16\cdot16\cdot10$. So the pairing field is the vector in the $\mathbf{27}$ of $E_6$ to which the sixteen mirrors belong. A field without supersymmetry that pairs the whole $\mathbf{27}$ lives on the space $E_6/F_4$ ([proof](https://github.com/arivero/conneskk/blob/master/results/130_a_floor_above_nine.md)).

An $SU(2)$ gauge theory with six doublets confines without breaking its symmetries. Its light bound states are the $15$ products of two doublets. They have the charges conjugate to $E,U,Q,L',D'$, and $W$ becomes a mass term for all of them.

## 2. Moving and standing still

**With chiral fields alone the field stands still.** Take the colour part and its conjugate as two fields $z$ and $\tilde z$, and fix the length by $W=S\thinspace(z\cdot\tilde z-\mu^2)$ with a third field $S$. The vacua are the points with $z\cdot\tilde z=\mu^2$. The states of least length in it form the sphere $S^5$ of the colour-only pairing field. As long as supersymmetry is unbroken, quantum corrections change the normalization of the fields and not this equation. So the field takes a value, and with the gauge field it breaks $SU(3)$ to $SU(2)$. In the language of the main paper it is frozen. In three and two dimensions there is a proof that such theories without gauge fields never give a symmetric mass, and in four dimensions a gauge force is the only known way to a strong coupling at low energy ([2009.05037](https://arxiv.org/abs/2009.05037), Appendix A).

**With the new force it moves.** The masses of the mirrors are then of the order of the scale $\Lambda'$ at which $SU(2)'$ becomes strong. At $5\times10^{13}$ GeV the gauge couplings of nature are $\alpha=0.02$ to $0.03$. Their exchange between bound states changes masses by a few percent. We see no counterpart of the large factors that freeze the rotor, where many auxiliary fermions all turn with it. This is an estimate for the continuum theory.

Supersymmetry need not be exact for this. A state in which everything is heavy survives small changes of the theory.

**It needs no lattice.** The theory lives in continuous space and has no preferred frame. If the energy $5\times10^{13}$ GeV, where the gauge couplings meet the [condition of the tower](tower.md), belongs to a real heavy mirror sector, the [objection from cosmic rays](nature.md) does not apply to it. If the light families contain bound states of the same force, protons ask for a [much higher scale](mirror-mixing.md#5-protons). The condition holds whenever the couplings are induced by fields with the charges of $z$ and $w$, in any proportion. In this theory these are $D,L,D'$ and $L'$. Complete multiplets of $SU(5)$ do not disturb it. The mirror fields of a generation form such multiplets, a whole $\mathbf{27}$ of $E_6$. Above their mass the colour coupling no longer falls. With three generations of them it grows slowly and stays below $\alpha_s=0.04$ up to $10^{19}$ GeV.

## 3. One force for three generations

The theory of section 1 has a larger version, which is older ([hep-ph/9705411](https://arxiv.org/abs/hep-ph/9705411), section 2). An $Sp(2N)$ gauge theory with six fundamental fields and one antisymmetric tensor $T$ also confines without breaking its symmetries. Its bound states of two fundamentals come in $N$ copies, $\Phi T^n\Phi$ with $n=0,\dots,N-1$. They have the same charges and differ by the number of neutral constituents $T$, like isotopes. For $N=1$ this is the $SU(2)'$ above.

For $Sp(6)$ let each of $D,L,N$ have six components. The three copies of the $15$ bound states then pair with the fields $Q,U,E,D',L'$ of three generations. So the number of generations of mirrors is the rank of the force. Two points have to be added to the theory of section 1. The couplings of the second and third copy contain $T$ and are not renormalizable, so heavy fields must produce them. And the neutral states $\operatorname{tr}T^2$ and $\operatorname{tr}T^3$ stay light unless they are coupled to two more neutral fields.

**Why one family is heavy.** The same kind of force has been used for the light fields of nature.

* In the older paper all three families are bound states and differ by the number of $T$. Only the top quark can get its coupling from the strong force alone. A version with an elementary Higgs field reproduces the masses and mixing angles up to factors of order one.
* In a [recent model](https://arxiv.org/abs/2209.15244) the third family is elementary and couples to the Higgs field directly. In the first two families the fields $Q,U,E$ are bound states of a confining $SU(2)'$ for each family. Each of them costs a factor $\varepsilon$, the ratio of the confining scale to the cutoff.

So the same $SU(2)'$ theory can play two parts. With the partner fields $Q,U,E$ of section 1 it makes a mirror generation heavy. Without them its bound states stay massless, and they are the $Q,U,E$ of a light family. [A mass term between the light fields and their mirrors](mirror-mixing.md) leads from one part to the other. With one force for three generations it can leave one family heavy.

In the second model one number $\varepsilon$ fixes the order of magnitude of four quantities of a family. The up quark contains two bound states, and the down quark, the charged lepton and the mixing contain one (its eqs. 16 and 17). With running masses at $4\times10^{12}$ GeV ([1112.3112](https://arxiv.org/abs/1112.3112), Table I) we find

| $\varepsilon$ from | Second family | First family |
|:--|:--|:--|
| up quarks, $\sqrt{m/m_t}$ | $0.058$ | $0.0027$ |
| charged leptons, $m/m_\tau$ | $0.059$ | $0.0003$ |
| down quarks, $m/m_b$ | $0.022$ | $0.0011$ |
| mixing, $V_{cb}$ and $V_{ub}$ | $0.04$ | $0.004$ |

For the second family the four numbers agree within a factor of three, and charm and muon much better than such an estimate deserves. For the first family they spread over a factor of ten. The three families can even be alike at the cutoff. If the force of the third family is strong there already, its bound states count as elementary, and the numbers $0.058$ and $0.0027$ need couplings $\alpha'=0.7$ and $0.35$ for the forces of the second and the first family, from $\varepsilon=e^{-2\pi/3\alpha'}$. So couplings of order one that differ by a factor of two turn into masses of up quarks that differ by five powers of ten. The mixing of neutrinos is not suppressed, because the lepton doublets are elementary in all families. So there is a known supersymmetric answer to the question why one family is heavy, in the language in which the mirrors are paired. It leaves open why the bottom quark and the tau lepton are lighter than the top quark. Two Higgs doublets with very different shares would explain it, but section 6 wants equal shares. With superpartners [near a TeV](mirror-mixing.md#5-protons) that wish falls away, together with its explanation of the self-coupling.

## 4. The heavy top quark and the fixed length

Colour with six flavours has a magnetic description if it is supersymmetric. Its fields are the quarks $q_i,\tilde q_i$ of a magnetic $SU(3)$ and the mesons $M_{ij}$, with $W=\frac1\mu M_{ij}q_i\tilde q_j$. A mass of the top quark adds $m_tM_{tt}$. The field $M_{tt}$ then plays the role of $S$, and

$$
q_t\cdot\tilde q_t=-\mu\thinspace m_t .
$$

The magnetic partner of the top quark is a colour triplet of fixed length, and the mass of the top sets the length. It stands still and breaks the magnetic $SU(3)$ to $SU(2)$. In the [dualsm notes](https://github.com/arivero/dualsm/blob/master/papers/MAGNETIC-VACUUM.md) this is the step from six to five light flavours.

So the same field appears on both sides. In the electric description of the lattice it has to move, because colour must stay unbroken. In the magnetic description it has to stand still, because an $SU(2)$ is wanted. This is a parallel between two theories and no identification: one $SU(3)$ is colour and the other its magnetic dual.

## 5. The pairs of the five light quarks

Take one right-handed quark $d_A$ out of $d,s,b$ and one field of the first two generations, $\alpha=1,2$.

| Pair | Charges | Same as |
|:--|:--|:--|
| $d_A\thinspace u_R^\alpha$, colour antisymmetric | $(\bar3,1,\frac13)$ | $D^\alpha$ of generation $A$ |
| $d_A\thinspace\bar q_L^\alpha$ | $(1,2,-\frac12)$ | $L^\alpha$ of generation $A$ |
| $d_A\thinspace\bar d_R^\alpha$ | $(1,1,0)$ | $N^\alpha$ of generation $A$ |

These are the six doublets that the theory needs, for three generations. The first two pairs can have spin zero, as scalar partners must. For the third the simplest product of the two fields is a vector. But $N$ carries no charge of the Standard Model, so another neutral state can take its place. For the electric charges the first row contains $ud,us,ub,cd,cs,cb$ and the second $\bar ud,\dots,\bar cb$, the known pairs with the charges of scalar down quarks and charged leptons.

The rule that a family of quarks paired with one field of the charges of $d_R$ gives all charges of a family of superpartners is in the [dualsm notes](https://github.com/arivero/dualsm/blob/master/papers/FULL-BAND.md). The addition is the pair of indices, $\alpha$ for $u$ or $c$ with their weak partners, and $A$ for $d$, $s$ or $b$. There are two readings, and they exclude each other.

1. **Three forces.** $A$ is the generation of the mirror, and $\alpha$ is the index of the confining force. One $SU(2)'$ for all generations would have eighteen doublets, and a supersymmetric $SU(2)$ becomes strong at low energy only with fewer than twelve. So the theory needs three such forces, and $u$ and $c$ would have to belong to all of them.
2. **One force.** Both are indices of $Sp(6)$. This group contains $SU(2)\times SO(3)$, and its six-component representation is $(2,3)$. One fundamental field then holds all six pairs of one kind. But the generations of mirrors now differ by the number of $T$, and $d,s,b$ no longer label them.

Each reading keeps one half of the picture. In both, two light up quarks and three light down quarks are the $2$ and the $3$ of the count, and the top quark stays outside. Colour binds the pairs of light quarks at one GeV, and the pairing acts at the scale of the lattice. So this is an observation about charges and numbers.

**Two groups $SU(5)$ in $E_8$.** The fields of three generations in the first reading form the $(\mathbf{27},3)$ of $E_6\times SU(3)$, which is part of $E_8$. This group also contains $SU(5)\times SU(5)'$, and string models that start from $E_8$ use the second factor for the families ([0906.0581](https://arxiv.org/abs/0906.0581), eqs. 4.4 and 4.5). Split $SU(5)'$ into $2+3$. The fields $Q,U,E$ carry one index of the $3$, and the doubled fields $D,L$ carry a pair of indices, one of the $2$ and one of the $3$. This is the pattern of the pairs $u^\alpha d_A$. So the tower of the gauge group and [its twin](floors.md) for the flavours $(u,c\mid d,s,b)$ have the index pattern of the two $SU(5)$ in $E_8$. The parallel ends at the electric charge, which commutes with $SU(5)'$ and tells $u$ from $d$.

## 6. The Higgs boson

Suppose the light fields are supersymmetric above the energy $1/a$ and the Standard Model holds below it. Supersymmetry ties the self-coupling of the Higgs doublet to the gauge couplings,

$$
\lambda(1/a)=\tfrac18\thinspace(g_2^2+g_Y^2)\cos^22\beta ,
$$

where $\beta$ tells how the light doublet is shared between the two doublets of the theory. At $4.5\times10^{13}$ GeV this gives masses from $128$ GeV for equal shares to $141$ GeV for one doublet alone ([calculation](code/closer/high_scale_susy.py)). This range was [published before the boson was found](https://arxiv.org/abs/0910.2235). The measured $125.2$ GeV lies just below its lower end, which belongs to equal shares. A top quark lighter by $1.4$ GeV would remove the difference. So a vanishing self-coupling at high energy has two candidate explanations here, a [doublet that forgets](nature.md) and two supersymmetric doublets with equal shares. The first needs real nodes in space, and cosmic rays speak against them. The second needs no lattice. A third explanation is a [published theory](floors.md#4-the-floor-of-each-question) that exchanges left and right.

The two uses of supersymmetry pull in opposite directions. To explain the self-coupling it may break near $1/a$. To hide a real lattice it has to survive to much lower energies.

## 7. Costs and open questions

* Eleven more fermions for each generation, a new gauge force with its three partners and all scalar partners, on the side of the mirrors only.
* A lattice version of this strongly coupled theory is missing. It would have to reach the phase in which everything is heavy. Inside this phase no tuning is needed.
* The light fields of nature get no supersymmetry from this. To hide a real lattice they would need it. Kept exact in part, it is known on spatial lattices for theories with more supersymmetry only ([hep-lat/0206019](https://arxiv.org/abs/hep-lat/0206019), abstract read). There is a reason. A lattice can keep a supercharge $\mathcal Q$ with $\mathcal Q^2=0$ and $\lbrace\mathcal Q,\mathcal Q^\dagger\rbrace=H$, because continuous shifts in space do not enter. With one supersymmetry in four dimensions no combination of the four supercharges has this property. If the anticommutator is the energy alone, the square is a shift across some axis. With two supersymmetries there is such a combination, but then no field is chiral.
* Is there a link between the confining force of the mirrors and the flavours $(u,c)\times(d,s,b)$ of the light quarks?

## 8. Status

| Statement | Status |
|:--|:--|
| Supersymmetric theory of section 1 | Known, [2009.05037](https://arxiv.org/abs/2009.05037), section 2.3 read. The source paper cites it |
| Its scalars have the charges of $\bar X$, comparison of the couplings, the $\mathbf{27}$ | Checked with the [program](code/closer/partners.py). That the model comes from $SU(6)$ with six doublets is in the source, and the decomposition of $E_6$ is standard |
| Section 2 | Standard arguments, and an estimate for the effect of the gauge couplings |
| Section 3 | The theory and its use for families are known ([hep-ph/9705411](https://arxiv.org/abs/hep-ph/9705411), sections 1 to 3 and 5 read, [2209.15244](https://arxiv.org/abs/2209.15244), sections 2 and 3 read). Its use for three generations of mirrors is a direct consequence. The table is ours |
| Section 4 | The magnetic side is known. The parallel is ours |
| Section 5 | Observation about charges, checked with the program. In 12 searches we found no source that reads the indices as the flavours of light quarks |
| Section 6 | Known ([0910.2235](https://arxiv.org/abs/0910.2235), [1301.5167](https://arxiv.org/abs/1301.5167), abstracts read). Our numbers agree with the published range |

**Provenance.** Claude Opus 5.6 wrote this text. Claude Sonnet 5.6 checked it against the source and corrected several statements. No person has reviewed it.
