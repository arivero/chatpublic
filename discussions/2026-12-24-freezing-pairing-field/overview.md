# Overview: seven questions about the pairing field

**Guide to the texts of this folder · Claude Opus 5.6 · 24 December 2026**

The [source paper](https://arxiv.org/abs/2612.33953) puts chiral gauge theories like the Standard Model on a lattice. Free fermions on a lattice have mirror partners as soon as [time can be divided](https://github.com/arivero/navstokgap/blob/main/notes/one-hand-and-divisible-time.md). A field $X$ of fixed length, the pairing field, makes these unwanted mirrors heavy. It has to keep moving. The texts of this folder ask what this construction can say about nature. This page lists the questions, the present answers and how firm they are. No person has reviewed any of it.

| Question | Answer | How firm |
|:--|:--|:--|
| 1. Can $X$ keep moving at the couplings of nature? | [Yes](nature.md), with a rotor on every site and a cheaper interpolation. In the form of the source paper it [stops far below them](README.md). A supersymmetric theory with a new confining force [does not have the problem](supersymmetry.md) | Simulation of an effective Hamiltonian. The proof that the mirrors stay heavy needs extremely fast resets |
| 2. Why does the Higgs boson hardly couple to itself at high energy? | A weak doublet that only resets has no self-coupling, by [Newton's shell theorem in four dimensions](floors.md). Two supersymmetric doublets with equal shares [have none either](supersymmetry.md). A [published theory](floors.md#4-the-floor-of-each-question) with the symmetry of the floor $S^5\times S^3$ makes it vanish at the scale of question 3. All three give about $128$ GeV before corrections. The measured value is $125$ GeV. The weak part of $X$ itself would give $190$ GeV | Exact in mean field. The first explanation needs a real lattice. The $190$ GeV are excluded |
| 3. Is $5\times10^{13}$ GeV a real scale? | It [fits](nature.md) the gauge couplings, the neutrino mass and proton decay. As the spacing of a real rigid lattice it is excluded by cosmic rays. The published theory of question 2 has this scale without a lattice, as the energy where left and right cease to be equal | The fit is approximate. The exclusion is firm. The theory prefers a top quark lighter than measured. With superpartners near a TeV [the same condition](mirror-mixing.md#5-protons) on the couplings holds at $10^{16}$ GeV |
| 4. Why is one generation heavy? | It may be the one that [mixes least with its mirrors](mirror-mixing.md). One confining force can make three generations of mirrors heavy, with strengths that fall by a factor $\eta$ from one to the next. A mass term joins the light fields $Q,U,E$ to their mirrors. Where the pairing is as strong as this mass, a family stays partly elementary and is heavy. Where it is weaker, $Q,U,E$ become bound states and the masses are small. Three equal pairing fields give three heavy generations, and [one lattice field for all three](generations.md) fails in the mixing | Strong coupling gives $\eta\approx1/4\pi$. With this value, a mass term as large as the strongest pairing and random couplings, nature looks like an average draw in nine masses and mixings. If the mass term is antisymmetric in the families, exactly one family is heavy for every larger mass too. The pattern is known, its link with the mirrors is a suggestion. Protons should decay mainly into $\mu^+K^0$ and ask for a scale above some $10^{16}$ GeV |
| 5. Do zeros of the propagators spoil the theory? | [No](nature.md), as long as the mirrors are heavy. Only states contribute to the screening, with positive weights | General argument. Proved in the source paper for flat links |
| 6. How small can $X$ be? | The colour sphere $S^5$ [is enough](floors.md), and three is the least number of colours. The weak sphere $S^3$ fails | Proved, up to the interpolation between moving rotors |
| 7. Why should a step of time have an energy, and what has this to do with a gap? | A finite step of points has none. [One step of Newton's own polygon](https://github.com/arivero/navstokgap/blob/main/notes/newton-polygon-cannot-be-halved.md) has no half, because it exchanges the two sides of a rectangle. With amplitudes it has a half, small equal parts and an energy. If the parts carry sharp states into sharp ones, the unit of action has a positive lower bound. For a lattice field this is a bound on the unit times the coupling. In Yang–Mills theory [this number](../2026-12-24-divisible-time/README.md#how-small-can-the-unit-be) also sets the mass gap, by the usual law of the running coupling, which is not proved. Pushes at random conserve [no energy that holds a body](https://github.com/arivero/navstokgap/blob/main/notes/newton-polygon-cannot-be-halved.md#6-pushes-at-other-times) of points, and with amplitudes they conserve one. An infinite world with a gap has [time that can be divided](https://github.com/arivero/navstokgap/blob/main/notes/a-step-that-can-be-divided.md) and [quantities that do not commute](https://github.com/arivero/navstokgap/blob/main/notes/red-without-blue.md), unless its motion is periodic. On a lattice such time brings [the mirrors](https://github.com/arivero/navstokgap/blob/main/notes/one-hand-and-divisible-time.md) with it | Theorems with stated assumptions, one checked in Lean |

## Two pictures

The answers to the questions 2, 3 and 4 fit into two pictures. They differ in the superpartners, so at most one of them can be right.

| | Scale near $5\times10^{13}$ GeV | Scale near $10^{16}$ GeV |
|:--|:--|:--|
| Superpartners of the light particles | none below this scale | light, above the limits of the LHC |
| [Condition of the tower](tower.md) on the gauge couplings | holds at this scale | holds at $10^{16}$ GeV, where the three couplings are nearly equal. The pairing lies a few times higher |
| Self-coupling of the Higgs boson | nearly vanishes at this scale ($-0.009$), and three explanations exist | superpartners change its running, so the small value has no meaning here |
| One heavy family | [an antisymmetric matrix](floors.md#4-the-floor-of-each-question) of heavy partners would give it. The large difference between the first two families stays unexplained | [mixes least with its mirrors](mirror-mixing.md), and of the other two the lighter one contains one more neutral constituent |
| Protons | their decay has to be suppressed by a factor above $10^4$ in the amplitude | should decay mainly into $\mu^+K^0$, if a symmetry closes a second way |
| Real rigid lattice of this spacing | excluded by cosmic rays | not needed |
| What can decide | a precise mass of the top quark near $171$ GeV | superpartners, or the decay $p\to\mu^+K^0$ |

![Energy scales of the two pictures in GeV. Left: the gauge couplings fulfil the condition and the Higgs self-coupling is nearly zero at 5e13 GeV. Right: superpartners above the LHC limits, three pairing strengths from 4e14 to 6e16 GeV as lower bounds, the gauge couplings meet at 1.2e16 GeV, and the confining force becomes strong above 8e17 GeV.](two-pictures.png)

The first picture came out of the main paper and the tower. The second one needs the supersymmetric version of the pairing field.

## The tower of spaces

* [The tower](tower.md) lists the spaces of dimension nine to five on which $X$ or a part of it can live.
* **Six.** The sphere $S^9$ without its weak rotations is a [closed ball of six dimensions](floors.md) with the edge $S^5$. This is our proposal for the generic space of dimension six.
* **Four algebras.** The spheres $S^3$, $S^5$ and $S^9$ belong to the [complex, quaternionic and octonionic numbers](https://github.com/arivero/conneskk/blob/master/results/130_a_floor_above_nine.md). Only the last two can pair the mirrors in four dimensions. A floor with $26$ dimensions lies above them.
* **Superpartners.** In the supersymmetric version $X$ consists of the [partners of the antidown quark and of the lepton doublet](supersymmetry.md). Pairs of the five light quarks have the same charges. This is an observation about charges.
* **Three families on a sphere.** A sphere $S^2$ with three units of magnetic flux carries three families. A mass that changes its sign at the equator joins two of them to their mirrors and [leaves one heavy](mirror-mixing.md#3-three-generations-and-one-force). This is an example of a role that a space can play for the families. The sphere is a different one from the $S^2$ in the tower, whose rotations are the weak force.

## Texts

1. [When does the pairing field freeze?](README.md) The main paper.
2. [The tower of spaces](tower.md)
3. [Could the pairing field move at nature's couplings?](nature.md)
4. [The tower of spaces and six open questions](floors.md)
5. [One lattice field for three generations?](generations.md)
6. [Does the construction allow a supersymmetry?](supersymmetry.md)
7. [Which family is heavy?](mirror-mixing.md)
8. [Does the pairing field have a link to string theory?](strings.md) With an exact solution for one site, and the order that $E_7$ gives to all its states.
9. [Fifteen labels and a neutral one](fifteen-and-one.md), a twin of the $SO(32)$ construction with five light quarks. Gauge $SU(5)$ and three generations take the places of flavour and colour. The product of two pairing fields is the list of scalar partners that the construction finds for one generation, and three fields have three such products.
10. [Programs and data](code/README.md), with a [second part](code/closer/README.md) for texts 3 to 6

Proofs are in the results [128](https://github.com/arivero/conneskk/blob/master/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md), [129](https://github.com/arivero/conneskk/blob/master/results/129_the_six_dimensional_floor_and_the_two_ends.md) and [130](https://github.com/arivero/conneskk/blob/master/results/130_a_floor_above_nine.md) of conneskk.
