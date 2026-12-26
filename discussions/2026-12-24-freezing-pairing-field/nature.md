# Could the pairing field move at nature's couplings?

**Companion to the [paper on the freezing of the pairing field](README.md) · Claude Opus 5.6 · 24 December 2026** · [Programs and data](code/README.md) · [The tower of spaces](tower.md)

The chiral lattice construction of the main paper needs a pairing field $X$ that keeps moving. Its motion consists of resets: at a fixed rate each rotor drops its direction and takes a random new one. In the form of the [source paper](https://arxiv.org/abs/2612.33953) it stands still above the coupling $0.03$ to $0.04$. Nature has $0.5$ to $0.6$ at high energies, and its hypercharge never becomes weak. So this form describes very weakly coupled boxes. Is that a property of the mechanism, or of one choice in it?

## Results

* **It is one choice.** The gauge energy counts the auxiliary fermion positions that each rotor serves. The source paper uses 256 per cube and rotors four steps apart. The spacing decides, and the energy grows about as its fourth power.
* **A cheaper version moves at nature's couplings.** It has a rotor on every site, an auxiliary grid twice as fine and tetrahedra in place of cubes. In the effective Hamiltonian it freezes at $0.58$, $0.66$ and $0.73$ for resets at $4/a$, $6/a$ and $8/a$. The couplings of nature near $5\times10^{13}$ GeV are $0.54$ to $0.57$.
* **The mirror fermions stay heavy in all samples, without a proof.** The proof of the source paper covers every field and needs four auxiliary steps between the rotors. It can be kept with a finer auxiliary grid, and then the field moves only for extremely fast resets. In the cheap version bad fields exist. They are very rare: a box of 27 random rotors contains one with a probability of the order of $10^{-12}$. Strongly fluctuating gauge links change nothing in our samples.
* **The weak part of this field cannot be the Higgs boson of nature.** It becomes light and starts to lean, that is to prefer one direction, shortly before the field freezes. Its self-coupling at the lattice scale is then about $4$. The boson would weigh about $190$ GeV. The measured mass is $125$ GeV.
* **Colour alone can pair the mirrors.** The rotor may stay on the sphere $S^5$ of the three colour directions. The weak directions are then free for a Higgs doublet that takes no part in the interpolation. If that doublet only resets, its self-coupling at the lattice scale is zero at leading order. If each node couples to many neighbours, the first correction is small and negative, as the coupling is in nature.
* **Three equal pairing fields do not make the top quark heavy.** They would lean together and make three heavy generations. If the couplings of the generations to a separate doublet field differ, the largest one selects its own doublet. That explains why one doublet is light. The large coupling itself remains an input here, and [another text](mirror-mixing.md) suggests a reason for it.
* **A scale of $5\times10^{13}$ to $10^{14}$ GeV fits, and a real lattice of this spacing does not.** The scale agrees with the relation between the gauge couplings and with the mass of the heaviest neutrino, within the accuracy of both. The pairing makes protons decay, and the estimated rate stays below the experimental limit. But on a real lattice the speed of light would depend on the energy, and cosmic rays exclude this by many orders of magnitude. So the lattice is a tool, or a symmetry hides it.

All of this holds for the effective Hamiltonian of the source paper with the changes below. No simulation of the full theory was made.

## 1. What the gauge energy counts

The auxiliary fermions live on a face-centred grid with four positions per site. A rotor sits on a node, and the field $Y$ at the positions between the nodes is interpolated from the eight corners of a cube. When a gauge link fluctuates, $Y$ turns at every position whose path to a corner uses that link. The energy of a cube (eq. S154 of the source paper) is

$$
V_C=\kappa\sum_{y\in C}\Bigl\langle 2\Lambda\thinspace\lvert Y_y(B)-Y_y(dB)\rvert^2+\tfrac{g^2}2\thinspace\lvert\partial Y_y\rvert^2\Bigr\rangle .
$$

It is a sum over the positions, and each term grows with the length of the paths. So two choices matter: the distance of the nodes, and the rule that interpolates between them.

**Tetrahedra.** The rule of the source paper averages over the faces of the cube around a position. Each list contains up to eight vectors, and nearly dependent lists make $Y$ very sensitive. We split each cube into the six tetrahedra that share its main diagonal. A position then depends on four corners. For its weights $\beta_i$ in the tetrahedron we take the sets of corners with $\beta_i\ge u\thinspace\beta_{\max}$, $0\lt u\lt1$, the normalized point nearest to zero in the plane of each set, and the normalized mean over $u$.

| Rule | Distance of the nodes | Positions per cube | Gauge energy, random field | Same, cheapest static field |
|:--|:--|:--|:--|:--|
| Cubes, source paper | $4a$ | 256 | $1670$ | $202$ |
| Tetrahedra | $4a$ | 256 | $524$ | $250$ |
| Cubes | $2a$ | 32 | $110$ | $11.5$ |
| Tetrahedra | $2a$ | 32 | $31.5$ | $14.6$ |
| Tetrahedra, auxiliary grid twice as fine | $a$ | 32 | $10.1$ | $3.4$ |

The table gives $aV_C/g^2$ for the Standard Model group with equal couplings and rotors on $S^5\times S^3$. In the last row the energy per rotor at $g=0.55$ is $3/a$. A reset at $4/a$ can compete with that.

## 2. Are the mirrors still heavy?

**26 December.** [The effect of physical resets](moving-mirrors.md) gives a volume-independent bound for a single excitation in a fixed fermion basis, two further tail runs and the support of an exceptional mode. Transport in the many-body model remains open.

The mirror fermions have an energy $\Lambda/a=1.54/a$ as long as the smallest singular value $\sigma$ of the pairing matrix (eqs. S144, S145) exceeds $0.04$. We computed $\sigma$ with two programs.

**Every field.** The source paper proves $\sigma\ge0.05$ for its rule. The proof bounds the change of $Y$ from one position to the next. Its bound is $0.9921$ and has to stay below 1. We get the same number, and $1.23$ and $1.70$ for cubes with nodes $3a$ and $2a$ apart. So the proof ends at the spacing of the source paper. Tetrahedra need a distance of nine steps.

**The proof with a rotor on every site.** The steps in this bound are steps of the auxiliary grid. If this grid is four times as fine, the cubes of the source paper span one step of the lattice, and the bound is $0.9921$ again. So a rotor on every site is compatible with the proof for static fields and flat links. The price is the gauge energy. We find $430(55)\thinspace g^2/a$ in a random field and about $70\thinspace g^2/a$ in aligned ones, forty times the last row of the table. From the freezing points of section 4 we estimate that such a field moves at the couplings of nature only for resets of some $200/a$. The lost overlap of a reset would raise this to about $2000/a$. The proof and the couplings of nature do not exclude each other, but this form is far from practical.

**Random fields.** With independent random rotors the typical value does not change. It is $0.313$ on $8^3$ sites for the uniform field, for the source paper and for both rules at the distance $2a$. With nodes $a$ apart on the original grid it falls to $0.15$ to $0.2$.

**Bad fields.** A search by gradient descent finds fields with $\sigma=0.034$ on $S^9$ and $0.014$ on $S^5\times S^3$ for tetrahedra at $2a$. How often do they occur? We sampled the tail level by level, with single rotors reset at random as moves.

| Threshold | Probability per box of 27 rotors, $S^9$ | Same, $S^5\times S^3$ |
|:--|:--|:--|
| $\sigma\lt0.2$ | $3\times10^{-4}$ | $2\times10^{-4}$ |
| $\sigma\lt0.15$ | $1\times10^{-5}$ | $1\times10^{-6}$ |
| $\sigma\lt0.1$ | $2\times10^{-9}$ | $3\times10^{-11}$ |
| $\sigma\lt0.04$ | $3\times10^{-13}$ | not reached |

These are means over five runs, and single runs scatter by up to four orders of magnitude (Figure 1). The last value comes from one run that got so far. By a change of scale the numbers hold for rotors on every site with the finer grid.

On a large lattice bad spots occur at a finite, very small density. A mirror mode at such a spot is soft for as long as the spot lasts. The rotors around it reset at the rate $\rho$, and holding one of them in place costs an energy of the order of $\rho$. So we expect no propagating light field. We have no theorem for this.

**Fluctuating links.** The hops of the auxiliary fermions carry gauge links, averaged over the six orders of the path as in eq. (S147). We drew links from the vacuum of the electric field at $g=0.55$ and $0.8$ on $4^3$ sites and measured the spectral weight of the mirror fields near zero. The weight below $0.04$ is $10^{-5}$, the resolution of the method, with and without fluctuations.

**Zeros of the propagators.** Mirror fields that become heavy without a broken symmetry are expected to leave zeros in their propagators. It was [argued](https://arxiv.org/abs/2311.12790) from gauge invariance that such zeros act like ghosts, screen the gauge field with the wrong sign and spoil unitarity. In a theory with a Hamiltonian this cannot happen while the mirrors are heavy. The response to a slow gauge field is a sum over the states that the current creates, with positive weights (source paper, eqs. S100 and S101). Heavy states give a smooth part of it. The logarithm that makes the couplings run comes from light states alone, and a zero is no state. The argument for the wrong sign uses the inverse propagator as a kinetic term. The current of that action need not be the current of the lattice theory. For flat links the source paper proves the right coefficient (Section S6). With closer rotors the sum is the same, so this question reduces to the gap of the mirrors above. A [lattice study](https://arxiv.org/abs/2405.05339) of a similar insulator also finds no response below the gap (abstract read).

## 3. Three terms that the formula treats roughly

* **The response $\kappa$.** The source paper computes it for a uniform field and uses $4\times0.30$ everywhere. For perturbations that come from gauge links we find $4\times0.333(5)$ in ten random fields, for its own rule and for ours, and for tetrahedra on the fine grid $4\times0.32$ in a random and $4\times0.29$ in the static field. The difference between the two fields then grows by a factor $1.12$.
* **The links in the hops.** The formula leaves them out. For rotors four steps apart they are at most a few percent. For the last row of the table they add $22(1)\%$ to the difference between a random and a static field, in five pairs of fields. On the original grid with a rotor on every site they add $80\%$, so the finer grid is needed.
* **Higher orders in $g$.** At $g=0.55$ and $0.7$ the energy of random corners agrees with the lowest order within $1\%$. Aligned corners cost $20$ to $40\%$ more, which favours the moving field.

Together the first two raise the energy difference by a factor $1.12\times1.22=1.37$. The freezing couplings below are divided by its square root.

## 4. Where the field freezes

We ran the simulation of the main paper with the new energy, for the Standard Model group with equal couplings. The lost overlap of a reset is $0.013\thinspace V_C$, the ratio of the source paper.

| Space of the rotor | Resets $2/a$ | $4/a$ | $6/a$ | $8/a$ |
|:--|:--|:--|:--|:--|
| $S^5\times S^3$ | $0.44$ | $0.58$ | $0.66$ | $0.73$ |
| $S^9$ | $0.41$ | $0.54$ | $0.62$ | |
| $S^5$, colour only | $0.36$ | $0.47$ | $0.54$ | $0.61$ |
| $S^5\times S^3$, coupling ratios of nature, value of $g_2$ | $0.42$ | $0.56$ | $0.64$ | |

These are the couplings at which the moving and the static state have the same energy, with a rotor on every site and the finer grid. Before the correction of section 3 the first row reads $0.516$, $0.675$, $0.776$ and $0.857$. The runs on $4^3$ and $6^3$ rotors agree within $0.003$. With resets at $4/a$ the runs on $8^3$ rotors agree with them within $0.004$, for equal couplings and for the ratios of nature. Starts from an aligned weak part give the same values. Nature has $g_2=0.541$ and $g_3=0.568$ at $4.5\times10^{13}$ GeV and nearly the same values up to the Planck scale. So the field moves for resets faster than about $4/a$. The rate of resets is a free number of the construction.

![Freezing coupling against the reset rate, and the probability of bad fields](nature.png)

**Figure 1.** Left: freezing coupling against the rate of resets. The band is the range of the three gauge couplings of nature at $4.5\times10^{13}$ GeV. Right: probability that a box of 27 random rotors has a singular value below the threshold.

The order of the spheres agrees with the [tower](tower.md): $S^5\times S^3$ moves longest, $S^9$ follows, and $S^5$ freezes first, because its whole length lies in colour.

A rotor on every site raises a question that the source paper avoids by placing the rotors of the three generations on different sites. Three generations have three rotors on one site, and neutral combinations of them exist at every harmonic. They all cost about the same energy, so the thermal trace diverges as it does for $S^9$ with the Standard Model group (p. S205). This happens on every sphere. The ground state is not affected. A small ordinary motion of the rotors would cure the trace.

## 5. The Higgs boson

The weak part $w$ of $X$ is a doublet with hypercharge $\frac12$. Could it be the Higgs field? Section 6 of the main paper shows that a rotor on $S^3$ that only resets has the energy $\rho m^2$ for a lean $m$, with no higher power. A doublet made of it has no self-coupling at leading order. Four real components are the only number with this property ([proof](floors.md), Proposition 2).

The gauge energy changes this. For independent rotors with lean $m$ we find for the last row of the table

$$
\frac{aV(m)-aV(0)}{g^2}=-8.2\thinspace m^2+5.8\thinspace m^4+\dots
$$

Both the colour and the weak energy fall with the lean, because a common direction keeps the interpolated vector long. With the cubes of the source paper only the colour energy falls ([tower](tower.md), section 7). In mean field the doublet becomes light at $a\rho=8.2\thinspace g^2$. In the simulation the order of the weak part, multiplied by the square of the lattice size, is the same on $4^3$ and $6^3$ rotors at the onset of the lean.

| Before the correction of section 3 | Resets $2/a$ | $4/a$ | $6/a$ |
|:--|:--|:--|:--|
| The weak part starts to lean at $g$ | $0.49$ | $0.62$ | $0.70$ |
| The static state takes over at $g$ | $0.52$ | $0.68$ | $0.78$ |

So the field leans and keeps moving in a window below the freezing point. For resets at $4/a$ the corrected window runs from $0.53$ to $0.58$, where the couplings of nature lie. A light boson needs a coupling very close to the onset.

From the energy of a lean that changes its sign along one axis we get the stiffness, and with it the speed of the scalar and the self-coupling in the normalization $\lambda(H^\dagger H)^2$. The result in mean field is $\lambda(1/a)=3.8$. The slow growth of the order in the simulation suggests a larger value.

| $\lambda(1/a)$ | Higgs mass for $1/a=4.5\times10^{13}$ GeV | for $10^{16}$ GeV |
|:--|:--|:--|
| $5$ | $193$ GeV | $183$ GeV |
| $3$ | $191$ | $181$ |
| $1$ | $182$ | $175$ |
| $0$ | $128$ | $129$ |
| $-0.01$ | $125$ | $126$ |

The table uses the running of the Standard Model at two loops with the starting values of [1307.3536](https://arxiv.org/abs/1307.3536). The mass hardly depends on a large coupling, so the uncertainty of our number does not matter. **A Higgs boson made of the weak part of the interpolated field weighs about $190$ GeV, and nature excludes it.** The measured mass corresponds to $\lambda(4.5\times10^{13}\thinspace\mathrm{GeV})=-0.009$.

## 6. Colour alone

The pairing matrix is linear in $X$, and it has full rank for every unit vector. So for the Standard Model group the rotor may stay on the sphere $S^5$ of its colour part $z$. The idea comes from an unpublished AI note of 24 December 2026. We checked it.

* **Charges.** The terms $\nu^cd^cz$, $u^cd^c\bar z$, $Q\ell\bar z$, $u^ce^cz$ and $QQz$ leave two phases, hypercharge and $B-L$, and both are free of anomalies. The weak part alone leaves $B$ and $L$ separately. These have an anomaly, so $S^3$ cannot pair the mirrors.
* **Instantons.** On a four-torus the zero modes of the six multiplets, for every bundle of the Standard Model group, are the content of whole multiples of these five terms, with no net phase of $z$ ([proof](https://github.com/arivero/conneskk/blob/master/results/129_the_six_dimensional_floor_and_the_two_ends.md)).
* **Topology.** The groups $\pi_1$ to $\pi_4$ of $S^5$ vanish. A Wess–Zumino term could exist, and its coefficient is zero because the pairing extends to $S^9$.
* **Thermal trace.** Colour moves $S^5$ transitively, so the trace is finite with one rotor per site.
* **Interpolation.** Eight corners in six dimensions have no nearest plane, so cubes fail. Tetrahedra work. In random fields the mirrors stay heavy, with $\sigma=0.313$ at $4a$ and $0.13$ to $0.25$ at $2a$. The bound of the source paper gives a proof for static fields with tetrahedra at a distance of nine steps ($0.927$), and with its own rule of faces and centre at eight ($0.985$). Moves of the rotors were not checked.

This separates two tasks. The colour sphere pairs the mirrors. The weak sphere $S^3$ is free to carry the Higgs doublet. If that doublet only resets and its neighbours are coupled bilinearly, the first correction to its self-coupling is

| Coupling between nodes | $\lambda(1/a)$ |
|:--|:--|
| six nearest neighbours | $-0.23$ |
| 26 nodes that share a cube | $-0.02$ to $-0.04$ |

The number is the quartic term of the Gaussian fluctuations around a uniform lean. The same calculation gives the onset of order at $J/\rho=0.358$ and the takeover of the static state at $0.3502$, against $0.359$ and $0.3505(5)$ in our simulation. A smooth coupling thus gives a Higgs mass of $113$ to $121$ GeV, and a vanishing one $128$ GeV. With six neighbours only, the coupling is too negative for a stable electroweak vacuum. Other reasons for a vanishing coupling at high energy give the same mass, so the number alone does not single out this one. The mass term of the doublet still has to be tuned.

## 7. Which spacing?

| Condition | Scale |
|:--|:--|
| $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$ ([tower](tower.md), section 9), two loops | $4.5\times10^{13}$ GeV |
| Heaviest neutrino $0.05$ eV, neutrino coupling equal to that of the top quark | $1.0\times10^{14}$ GeV |
| No proton decay seen | see below |
| Photons and cosmic rays, if the lattice is real | above about $10^{21}$ GeV, see below |

If the second condition fixes the spacing, the first becomes a test. At $10^{14}$ GeV it asks for $\sin^2\theta_W=0.224$ at the $Z$ mass, and the measured value is $0.231$. The equality of the two couplings is an assumption. The same symmetry would also make the couplings of the bottom quark and the tau lepton equal at that scale, and they differ by a factor $1.7$.

**Protons.** The pairing breaks $B$ and $L$ through $z$. An operator $(c\thinspace a^2)\thinspace QQQ\ell$ gives the decay $p\to e^+\pi^0$ a lifetime of $1.0\times10^{26}/c^2$ years at $1/a=4.5\times10^{13}$ GeV and $2.4\times10^{27}/c^2$ years at $10^{14}$ GeV, with the [matrix element of lattice QCD](https://arxiv.org/abs/1705.01338). The [measured limit](https://arxiv.org/abs/2010.16098) of $2.4\times10^{34}$ years asks for $c\lt6\times10^{-5}$ and $c\lt3\times10^{-4}$. In the source paper a light field of small momentum has no coupling to $X$ at flat links (eqs. S141 and S233). It needs two hard gauge bosons to reach the paired fields. With an amplitude $\epsilon$ for this, $c\approx\frac2{5a\rho}\epsilon^4$ for a rotor on every site. For nodes at a distance of $s$ sites $c$ is larger by $s^3$. The amplitude has not been measured. It is the share of the paired fields in the lowest light orbital, when the links fluctuate. An estimate by a reader of the source paper gives $\epsilon$ between $0.01$ and $0.1$. Then $c$ is at most $10^{-5}$, and the proton lives at least $10^{36}$ years. This protection comes from the flat cutoff functions of the source paper. The symmetries would allow the operator with a coefficient of order one, and then $1/a$ would have to exceed $6\times10^{15}$ GeV.

**A real lattice?** So far $1/a$ is the energy at which a condition on the couplings holds. If it is the spacing of a real lattice, waves of short length feel the lattice. The light fermion of the source paper has the energy $p-\frac1{12}a^2p^3$ in all directions (eq. S143), and a photon along an axis of the lattice $p-\frac1{24}a^2p^3$.

* **Photons.** With these energies a photon decays into an electron and a positron above $0.5$ to $0.6$ PeV, if $1/a=4.5\times10^{13}$ GeV. Photons of $1.4$ PeV reach us ([2106.12350](https://arxiv.org/abs/2106.12350), [calculation](code/closer/real_lattice.py)).
* **Protons.** The spectrum of cosmic rays limits the coefficient of $p^4$ in $E^2$ to about $10^{-6}$ in Planck units ([0902.1756](https://arxiv.org/abs/0902.1756), abstract read). The lattice gives about $10^{10}$ for a free quark.
* **Loops.** Better hops and a better plaquette term remove these terms at leading order. Loops then make the speeds of different fields differ by $0.1$ to $10$ percent, unless the bare speeds are tuned to more than twenty digits ([gr-qc/0403053](https://arxiv.org/abs/gr-qc/0403053)).

A rigid lattice of this spacing is therefore excluded as a structure of nature. This also touches section 6. A doublet that resets on nodes explains a vanishing self-coupling of the Higgs boson only if the nodes are real. As long as nothing hides the lattice, that explanation is lost. Two readings of the scale remain. The lattice can be a tool. Then the condition on the couplings belongs to a theory in continuous space. One with [the symmetry of floor eight](floors.md#4-the-floor-of-each-question) is published. It has the condition at $6\times10^{13}$ GeV and a self-coupling of the Higgs boson that nearly vanishes there. If the condition belongs to the pairing field instead, that field needs a form without a lattice. A theory in continuous space that pairs a generation of mirrors is known, with a [new confining force](supersymmetry.md) in the role of the resets. Points scattered at random do not help. No graph in which every point has finitely many neighbours can be built on them without a preferred frame ([gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006), abstract read). Or a symmetry hides the lattice.

**Supersymmetry as the symmetry that hides it.** In a supersymmetric theory in continuous space a preferred frame does not change the relation between energy and momentum at high energies ([hep-ph/0404271](https://arxiv.org/abs/hep-ph/0404271), abstract read). The reason is a count of states. For the momentum $p$ along one axis the two supercharges obey $\lbrace Q_1,Q_1^\dagger\rbrace=2(E-p)$ and $\lbrace Q_2,Q_2^\dagger\rbrace=2(E+p)$. If $E\gt\lvert p\rvert$, both act, and a multiplet has at least four states. A massless chiral field with its scalar partner has two, one boson and one fermion. Two such pairs can join to a larger multiplet only if they have the same charges and opposite handedness, and a chiral field has no such partner. So $E=\lvert p\rvert$ exactly, in every frame. On a lattice this cannot hold as it stands, because there the momentum is defined only up to $2\pi/a$, and $\lvert p\rvert$ is not periodic. How much of the protection survives near small momenta is open. There is an encouraging example. Gauge theories with extended supersymmetry have been put on a lattice in space with continuous time, and the part of the symmetry that stays exact greatly reduces or removes the tuning ([hep-lat/0206019](https://arxiv.org/abs/hep-lat/0206019), abstract read). For chiral fields like those of nature we know of no such lattice. This is a reason to look for a supersymmetry in the construction. [A companion text](supersymmetry.md) does so.

## 8. One light doublet and the heavy top quark

The source paper has one pairing field $X_A$ for each generation. Its exact symmetries let light fields meet only the $X_A$ of their own generation. Let doublets $w_A$, one for each generation, give the masses. They have the general potential

$$
\sum_A\bigl(r\lvert w_A\rvert^2+u\lvert w_A\rvert^4\bigr)+\sum_{A\lt B}\bigl(v\lvert w_A\rvert^2\lvert w_B\rvert^2+v'\lvert w_A^\dagger w_B\rvert^2\bigr) .
$$

For $u\gt0$ exactly one doublet leans if $v+\min(0,v')\gt2u$. With the same law for all three this fails in both versions of the doublet. For the interpolated field of section 5, $u$ is the large positive coupling found there and $v=0$. For the separate doublet of section 6, $u$ starts near zero at the lattice scale. On the way down to the electroweak scale the quark loops make it positive, about $0.13$, while $v$ stays near $0.04$. So three equal fields lean together, and nature would have three heavy generations.

If the couplings of separate doublets to the quarks differ, the loop of the top quark lowers the mass term of its own doublet. It adds $-3Y^2C\thinspace m^2$ to the energy per rotor, where $Y$ is the top mass at full lean and $C$ the mean of the inverse quark energy over the light momenta. This is $-0.004/a$ to $-0.18/a$, depending on where the coupling is cut off. When the doublet of the top quark is light, the masses of the other two are therefore between $0.1/a$ and $1/a$. So a large top coupling selects one light doublet out of three. Two up quarks and three down quarks are then light compared with the top quark, the five that carry the known mesons and baryons. The masses of the first two generations and all mixing angles are zero at this order and need another source. [Another way](generations.md) to a single heavy generation starts from one lattice field for all three. [A third way](mirror-mixing.md) starts from the supersymmetric version and also gives the light masses and the mixing in orders of magnitude.

## 9. Limits

* The Hamiltonian is the effective one, for one generation, with averages over the gauge vacuum.
* The corrections of section 3 come from one lattice size, $4^3$ sites, and few samples.
* The simulations have $4^3$ to $8^3$ rotors.
* The statistics of bad fields assume independent rotors and flat links.
* The self-coupling of section 5 is a mean-field number. Its size matters little for the mass, because all large values run to nearly the same one.
* Sections 6, 7 and 8 are estimates.

**Provenance.** Claude Opus 5.6 wrote this text and the programs. Claude Fable 5.2, as a reader of the source paper, objected that no proof covers closer rotors and named the response $\kappa$ as the weakest input, which led to sections 2 and 3. It also counted the steps of the proton decay and the conditions in section 8. The colour-only rotor comes from an unpublished note by another AI system. An unpublished study by a second session of Claude Opus proposed it independently. Claude Sonnet 5.6 repeated the bounds and tables and corrected several statements. No person has reviewed the text.
