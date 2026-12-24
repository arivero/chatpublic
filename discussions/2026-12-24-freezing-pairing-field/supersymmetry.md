# Does the construction allow a supersymmetry?

**Companion to the [paper on the freezing of the pairing field](README.md) · Claude Opus 5.6 · 24 December 2026** · [The field at nature's couplings](nature.md) · [Three generations from one lattice field](generations.md) · [Charge check](code/closer/partners.py)

The lattice construction of the [source paper](https://arxiv.org/abs/2612.33953) makes the unwanted mirror fermions heavy with a scalar field $X=(z,w)$, a colour triplet $z$ and a weak doublet $w$ of fixed total length. In a supersymmetric theory every fermion has a scalar partner. Could $X$ be such a partner? There are three reasons to ask. A symmetry of this kind [might hide the lattice](nature.md) from cosmic rays, section 7 there. It could protect a light Higgs doublet. And pairs of the five light quarks have the charges of superpartners, an old observation behind the [dualsm notes](https://github.com/arivero/dualsm).

## Results

* **A supersymmetric version is known, and its pairing fields are superpartners.** [Section 2.3 of 2009.05037](https://arxiv.org/abs/2009.05037) gives one generation a mass without breaking the Standard Model group. The scalars that pair the fermions are the partners of the antidown quark and of the lepton doublet. These have exactly the charges of $\bar z$ and $\bar w$.
* **A new force keeps them moving.** The partners come in two copies, and a confining $SU(2)'$ acts on the pair. Without this force a supersymmetric pairing field stands still and breaks colour.
* **No freezing is expected.** The strength of the new force sets the mass of the mirrors. The couplings of the Standard Model are only a small disturbance. This is an estimate for the continuum, and no lattice version exists.
* **The fixed length has a supersymmetric form.** It has the form of the magnetic description of colour with a heavy top quark, where the mass of the top sets the length.
* **A vanishing self-coupling fits as well.** If supersymmetry holds above $1/a$, the Higgs boson weighs $128$ to $141$ GeV, a known result. The measured $125$ GeV lies just below.
* **Pairs of five light quarks have the charges of the pairing fields of three generations.** Take a right-handed $d$, $s$ or $b$ and a quark or antiquark of the first two generations. These pairs have the charges that the theory needs, in the two copies that it needs. The top quark is not used.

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

**The nine terms and $E_6$.** The fields of one generation number $27$. Under $SU(2)'\times SU(6)$ they are $(2,\bar6)+(1,15)$, the $\mathbf{27}$ of $E_6$. In models built on $E_6$ this $SU(2)'$ is known as the inert one, because it does not enter the electric charge (from memory). This group has one cubic invariant. Its part $(2,\bar6)(2,\bar6)(1,15)$ is $W$, and its part $(1,15)^3$ is $QQD'+UED'+QUL'$. Under $SO(10)$ the $\mathbf{27}$ is $16+10+1$, and the nine terms of the source paper are the coupling $16\cdot16\cdot10$. So the pairing field is the vector in the $\mathbf{27}$ of $E_6$ to which the sixteen mirrors belong.

An $SU(2)$ gauge theory with six doublets confines without breaking its symmetries. Its light bound states are the $15$ products of two doublets. They have the charges conjugate to $E,U,Q,L',D'$, and $W$ becomes a mass term for all of them.

## 2. Moving and standing still

**With chiral fields alone the field stands still.** Take the colour part and its conjugate as two fields $z$ and $\tilde z$, and fix the length by $W=S\thinspace(z\cdot\tilde z-\mu^2)$ with a third field $S$. The vacua are the points with $z\cdot\tilde z=\mu^2$. The states of least length in it form the sphere $S^5$ of the colour-only pairing field. As long as supersymmetry is unbroken, quantum corrections change the normalization of the fields and not this equation. So the field takes a value, and with the gauge field it breaks $SU(3)$ to $SU(2)$. In the language of the main paper it is frozen. In three and two dimensions there is a proof that such theories without gauge fields never give a symmetric mass, and in four dimensions a gauge force is the only known way to a strong coupling at low energy ([2009.05037](https://arxiv.org/abs/2009.05037), Appendix A).

**With the new force it moves.** The masses of the mirrors are then of the order of the scale $\Lambda'$ at which $SU(2)'$ becomes strong. At $5\times10^{13}$ GeV the gauge couplings of nature are $\alpha=0.02$ to $0.03$. Their exchange between bound states changes masses by a few percent. We see no counterpart of the large factors that freeze the rotor, where many auxiliary fermions all turn with it. This is an estimate for the continuum theory.

Supersymmetry need not be exact for this. A state in which everything is heavy survives small changes of the theory.

**It needs no lattice.** The theory lives in continuous space and has no preferred frame. If the energy $5\times10^{13}$ GeV, where the gauge couplings meet the [condition of the tower](tower.md), belongs to a real heavy mirror sector, the [objection from cosmic rays](nature.md) does not apply to it. The condition holds whenever the couplings are induced by fields with the charges of $z$ and $w$, in any proportion. In this theory these are $D,L,D'$ and $L'$. Complete multiplets of $SU(5)$ do not disturb it.

## 3. The heavy top quark and the fixed length

Colour with six flavours has a magnetic description if it is supersymmetric. Its fields are the quarks $q_i,\tilde q_i$ of a magnetic $SU(3)$ and the mesons $M_{ij}$, with $W=\frac1\mu M_{ij}q_i\tilde q_j$. A mass of the top quark adds $m_tM_{tt}$. The field $M_{tt}$ then plays the role of $S$, and

$$
q_t\cdot\tilde q_t=-\mu\thinspace m_t .
$$

The magnetic partner of the top quark is a colour triplet of fixed length, and the mass of the top sets the length. It stands still and breaks the magnetic $SU(3)$ to $SU(2)$. In the [dualsm notes](https://github.com/arivero/dualsm/blob/master/papers/MAGNETIC-VACUUM.md) this is the step from six to five light flavours.

So the same field appears on both sides. In the electric description of the lattice it has to move, because colour must stay unbroken. In the magnetic description it has to stand still, because an $SU(2)$ is wanted. This is a parallel between two theories and no identification: one $SU(3)$ is colour and the other its magnetic dual.

## 4. The pairs of the five light quarks

Take one right-handed quark $d_A$ out of $d,s,b$ and one field of the first two generations, $\alpha=1,2$.

| Pair | Charges | Same as |
|:--|:--|:--|
| $d_A\thinspace u_R^\alpha$, colour antisymmetric | $(\bar3,1,\frac13)$ | $D^\alpha$ of generation $A$ |
| $d_A\thinspace\bar q_L^\alpha$ | $(1,2,-\frac12)$ | $L^\alpha$ of generation $A$ |
| $d_A\thinspace\bar d_R^\alpha$ | $(1,1,0)$ | $N^\alpha$ of generation $A$ |

These are the six doublets that the theory needs, for three generations. The first two pairs can have spin zero, as scalar partners must. For the third the simplest product of the two fields is a vector. But $N$ carries no charge of the Standard Model, so another neutral state can take its place. For the electric charges the first row contains $ud,us,ub,cd,cs,cb$ and the second $\bar ud,\dots,\bar cb$, the known pairs with the charges of scalar down quarks and charged leptons.

The rule that a family of quarks paired with one field of the charges of $d_R$ gives all charges of a family of superpartners is in the [dualsm notes](https://github.com/arivero/dualsm/blob/master/papers/FULL-BAND.md). The addition is the place of the two indices. The generation of the mirror is the flavour $d,s,b$. The doublet index of the confining force is the first or second generation, with one common $SU(2)$ for $u_R$, $q_L$ and $d_R$. An $SU(2)$ has room for two light up quarks, and the top quark stays outside.

Two facts speak against more than an observation.

* Colour binds the pairs of light quarks at one GeV, and the pairing acts at the scale of the lattice.
* The quarks $u$ and $c$ are the same for all three generations of pairs. One $SU(2)'$ for all three would have eighteen doublets, and a supersymmetric $SU(2)$ becomes strong at low energy only with fewer than twelve. The mirrors need one $SU(2)'$ for each generation.

## 5. The Higgs boson

Suppose the light fields are supersymmetric above the energy $1/a$ and the Standard Model holds below it. Supersymmetry ties the self-coupling of the Higgs doublet to the gauge couplings,

$$
\lambda(1/a)=\tfrac18\thinspace(g_2^2+g_Y^2)\cos^22\beta ,
$$

where $\beta$ tells how the light doublet is shared between the two doublets of the theory. At $4.5\times10^{13}$ GeV this gives masses from $128$ GeV for equal shares to $141$ GeV for one doublet alone ([calculation](code/closer/high_scale_susy.py)). This range was [published before the boson was found](https://arxiv.org/abs/0910.2235). The measured $125.2$ GeV lies just below its lower end, which belongs to equal shares. A top quark lighter by $1.4$ GeV would remove the difference. So a vanishing self-coupling at high energy has two candidate explanations here, a [doublet that forgets](nature.md) and two supersymmetric doublets with equal shares.

The two uses of supersymmetry pull in opposite directions. To explain the self-coupling it may break near $1/a$. To hide a real lattice it has to survive to much lower energies.

## 6. Costs and open questions

* Eleven more fermions for each generation, a new gauge force with its three partners and all scalar partners, on the side of the mirrors only.
* A lattice version of this strongly coupled theory is missing. It would have to reach the phase in which everything is heavy. Inside this phase no tuning is needed.
* The light fields of nature get no supersymmetry from this. To hide a real lattice they would need it. Kept exact in part, it is known on spatial lattices for theories with more supersymmetry only ([hep-lat/0206019](https://arxiv.org/abs/hep-lat/0206019), abstract read).
* Is there a link between the $SU(2)'$ of the mirrors and the symmetry between the first two generations of light quarks?

## 7. Status

| Statement | Status |
|:--|:--|
| Supersymmetric theory of section 1 | Known, [2009.05037](https://arxiv.org/abs/2009.05037), section 2.3 read. The source paper cites it |
| Its scalars have the charges of $\bar X$, comparison of the couplings, the $\mathbf{27}$ | Checked with the [program](code/closer/partners.py). That the model comes from $SU(6)$ with six doublets is in the source, and the decomposition of $E_6$ is standard |
| Section 2 | Standard arguments, and an estimate for the effect of the gauge couplings |
| Section 3 | The magnetic side is known. The parallel is ours |
| Section 4 | Observation about charges, checked with the program |
| Section 5 | Known ([0910.2235](https://arxiv.org/abs/0910.2235), [1301.5167](https://arxiv.org/abs/1301.5167), abstracts read). Our numbers agree with the published range |

**Provenance.** Claude Opus 5.6 wrote this text. Claude Sonnet 5.6 checked it against the source and corrected several statements. No person has reviewed it.
