# One lattice field for three generations?

**Companion to the [paper on the freezing of the pairing field](README.md) · Claude Opus 5.6 · 24 December 2026** · [The field at nature's couplings](nature.md) · [The tower and six open questions](floors.md)

Why are there three generations, and why is only one of them heavy? In the lattice construction of the [source paper](https://arxiv.org/abs/2612.33953) the number three is put in: every site carries three copies of a field $L$. This text looks at a cheaper choice. One lattice field can have three light points in its momentum space, one for each direction of space. We ask what this choice explains and what it costs. It is a hypothesis, and section 4 finds strong reasons against it as a picture of nature.

## Results

* **Three is the size of a group of corners.** With continuous time a field on a cubic lattice has light points in groups of $1$, $3$, $3$ and $1$. If the symmetry of the lattice relates all copies, and they sit at corners, there are one or three of them.
* **One heavy generation follows from a local coupling.** Let a Higgs doublet touch the quarks only at certain sites, its nodes, two steps apart. It then sees nothing but the sum of the three copies. One quark of each charge gets a mass and two get none.
* **The three copies must be turned the same way.** With hops to nearest neighbours only, they are turned against each other. A coupling at nodes then leaves light quarks with two different speeds, and a coupling at all sites gives three equal masses.
* **Mixing needs a preferred direction.** If the rotation that exchanges the three generations is exact, every mixing angle of the quarks is $0^\circ$ or $90^\circ$ (Proposition 2). On a real lattice the measured angles would therefore make space look different in different directions, and clocks exclude this to more than twenty digits.
* **The light masses fail.** Local couplings at the other sites allow a mixing $V_{cb}$ of at most $0.01$, and the measured value is $0.04$. The exchange of one gluon already makes the up quark thirty to fifty times too heavy.

## 1. Counting corners

The momentum of a field on a cubic lattice of spacing $a$ is periodic. In units of $1/a$ the kinetic energy of the nearest-neighbour hops is $-\sum_i\sigma_i\sin k_i$. It vanishes at the eight points whose components are $0$ or $\pi$. Near such a point $K$ the energy is linear in the distance $\delta=k-K$. We call this a cone. The standard cone is $-\sigma\cdot\delta$, a left-handed massless field. If the slopes along an odd number of axes are reversed, the field is right-handed.

| Points | Number | Handedness |
|:--|:--|:--|
| $(0,0,0)$ | $1$ | left |
| $(\pi,0,0)$, $(0,\pi,0)$, $(0,0,\pi)$ | $3$ | right |
| $(0,\pi,\pi)$, $(\pi,0,\pi)$, $(\pi,\pi,0)$ | $3$ | left |
| $(\pi,\pi,\pi)$ | $1$ | right |

A mass that depends on the momentum decides which of them stay light. The usual choice keeps the first. The second row is as good, and it gives three fields of one handedness. Exchanging the names of left and right makes them left-handed. We call their momenta $K_1,K_2,K_3$.

**Continuous time matters.** With four discrete directions the groups have $1,4,6,4,1$ members, and three does not occur. There is a reason to prefer continuous time. An infinite system whose real time runs in equal local steps has no mass gap, unless every motion repeats itself ([proof](https://github.com/arivero/navstokgap/blob/main/notes/a-step-that-can-be-divided.md), section 5). A lattice with steps in imaginary time avoids this. There the copies along the time direction change their sign from step to step, and a step that is a positive operator excludes them.

**What was known.** The groups follow from the count of [light fields on a wall](https://arxiv.org/abs/hep-lat/9209002) (eq. 13), binomial coefficients with alternating handedness. A [proposal of 2011](https://arxiv.org/abs/1112.0302) recalls the numbers $1,4,6,4,1$ and suggests that the three families might arise in such a manner. The [lattice model of a four-dimensional insulator](https://arxiv.org/abs/0802.3537) has a wall with three light points at $K_1,K_2,K_3$ and calls them flavours (Figure 9). [Eight points at the corners of a cube](https://arxiv.org/abs/1111.4627) were read as four generations (section 3.7). An [ether model with continuous time](https://arxiv.org/abs/0912.3892) associates each generation with a direction of space. We found no earlier source that takes the three points $K_A$ for the three generations (30 searches, most of them in abstracts).

## 2. The generation as a direction of space

Near the three points write the field as $Q(n)=\sum_Ae^{iK_A\cdot n}\thinspace Q_A(n)$ with slowly varying $Q_A$.

* **Shifts.** A shift by one site along the axis $B$ multiplies $Q_B$ by $-1$ and leaves the other two.
* **Rotations.** A rotation by a right angle exchanges two copies.

Together these are the $48$ signed permutations, the symmetry group of a cube. At low energies the flavour symmetry is larger, as in the Standard Model without Higgs field.

The source paper already ties its generations to directions. The rotors of generation $A$ sit at $4\mathbb Z^3+2e_A$, and the paths of the three generations take the axes in the orders $xyz$, $yzx$ and $zxy$ (p. S147 and S148).

**In the construction.** Near zero momentum the mirror field $R$ pairs with an auxiliary field $L'$, and at the other corners with $L$. Take one pair $L,R$ in place of three and keep three auxiliary sets, each with its rotors. Near $K_A$ the mirror pairs with the set $A$, and everywhere else with $L$. The pairing itself does not change, because the pairing field acts on the auxiliary fields only. The kinetic term of $L$ has to be built anew. The exact model of the source paper uses one function for each axis, and its cone is the standard one at zero momentum only (p. S7). Its proofs of the light spectrum also use a separate parity for each generation (p. S88). Here these parities are shifts of the lattice by one site, which a rotor on every site respects and nodes further apart do not.

The number of rotors is the same as before. One rotor for all three sets would triple its gauge energy.

## 3. One heavy generation

**Proposition.** Let $Q$ and $u$ be two fields of this kind with parallel cones, that is with the standard cone $-\sigma\cdot(k-K_A)$ at each of the three points. Let a doublet with the mean value $v$ couple by $y\thinspace Hu(c)Q(c)$ at nodes $c$.

1. If every site is a node, the mass matrix of the three generations is proportional to the unit matrix.
2. If the nodes are $2\mathbb Z^3$, it is proportional to the matrix in which all entries are $1$. One generation is heavy, and two are massless.

*Proof.* The coupling at $c$ contains $Q_A u_B$ with the factor $e^{i(K_A+K_B)\cdot c}$. The sum over all sites keeps only $A=B$. For even $c$ the factor is $1$ for all $A$ and $B$. The matrix of ones has the eigenvalues $3,0,0$. $\square$

* **The heavy quark is the sum of the three directions.** The two other combinations vanish at every node, so the doublet does not see them at any order, as long as nothing else moves momentum from one $K_A$ to another.
* **Gluons can do that.** A gluon of momentum $(\pi,\pi,0)/a$ takes a quark from $K_1$ to $K_2$. In an explicit model without the auxiliary fields one exchange gives both light quarks a mass of $0.06$ to $0.16$ times $C_Fg^2/16\pi^2$ of the heavy one, with $C_F=\frac43$ and a mass between $L$ and $R$ of $0.5/a$ to $2/a$ ([calculation](code/closer/gluon_loop.py)). At the coupling of nature this is $2$ to $4\times10^{-4}$. At $4\times10^{12}$ GeV the ratios to the top mass are $0.0034$ for charm and $0.7\times10^{-5}$ for up ([1112.3112](https://arxiv.org/abs/1112.3112), Table I). So charm needs a further coupling, and the up quark needs a cancellation.
* **All charges share the heavy combination.** Up quarks, down quarks and leptons each get one heavy member, and the $W$ connects the heavy ones with each other. So $V_{tb}=1$ at this order.

**Parallel cones.** With nearest-neighbour hops the cone at $K_1$ is $-\sigma\cdot(-\delta_1,\delta_2,\delta_3)=\sigma_1(\sigma\cdot\delta)\sigma_1$. So $Q_A=\sigma_A\chi_A$, where all three $\chi_A$ have the same cone, and the generations turn like a vector under rotations about a node. The doublet at a node gives a mass to $\sum_AQ_A=\sum_A\sigma_A\chi_A$, which mixes generation and spin. The fields that stay light then form a multiplet of spin $\frac32$ with two speeds, the normal one and a third of it ([calculation](code/closer/three_points.py)). Nature excludes this.

Parallel cones arise for example if hops along the diagonals of the cube dominate, $\sin k_1\cos k_2\cos k_3$ and its permutations. These hops alone also vanish on whole lines, which the momentum-dependent mass has to lift. Rotations about a node then only permute the copies. The sum of the three is invariant, and the other two form a pair. This is the pattern one plus two of nature.

**Relation to the Higgs boson.** [Section 6 of the companion text](nature.md) needs a weak doublet that resets on its own nodes, apart from the pairing field. If it has one node for every $2\times2\times2$ sites, the same field has no self-coupling at leading order and gives one heavy generation.

## 4. What fails or stays open

* **Mixing.** The sites $n$ fall into four classes. In class $0$ the three components are all even or all odd, and in class $s$ the component $s$ differs from the other two. A doublet with the weights $p_0\gg p_1,p_2,p_3$ on the classes gives the mass matrix $\sum_sp_sv_sv_s^T$, where $v_0=(1,1,1)$ and $v_1=(-1,1,1)$, $v_2=(1,-1,1)$, $v_3=(1,1,-1)$. For small $p_s$ the heavy state then mixes with the light ones by the angle

$$
\frac{\lvert m_2-m_1\rvert}{2\sqrt2\thinspace m_3}
$$

in each charge, where $m_1$ can have either sign. With the running masses quoted above this allows $\lvert V_{cb}\rvert\le0.01$. The measured value is $0.04$. So the light masses need another source, for example couplings between different sites.

* **Equal light masses.** Rotations about a node keep the two light quarks of each charge degenerate. Up and charm, or down and strange, differ only if this symmetry is broken. The rotation by $120^\circ$ about the diagonal of the cube can remain. Then the two masses differ only if the couplings have relative phases, that is if they distinguish the two directions of time.
* **Mixing and rotations.** The angles between up and down quarks need even less symmetry.

**Proposition 2.** Let the rotation by $120^\circ$ about the diagonal be exact at the nodes, and let no two quarks of one charge have the same mass. Then every quark of definite mass is an eigenstate of this rotation, and the mixing matrix only permutes the generations. Each mixing angle is $0^\circ$ or $90^\circ$.

*Proof.* The rotation permutes the three copies in a cycle. A mass matrix that it leaves invariant commutes with the cyclic permutation, so it has the form $a+bP+cP^2$. All such matrices, for up and for down quarks, are diagonal in the same basis, the three eigenvectors of $P$. Since no two masses agree, the states of definite mass are these vectors up to phases and order. $\square$

The measured angle between the first two generations is $13^\circ$. So the couplings of the light quarks have to prefer some direction. The same would follow in the practical Hamiltonian of the source paper if its Higgs couplings respected the rotation that exchanges its generations (p. S147 and S148).

* **A real lattice of this kind is excluded.** The exchange of gluons makes the speed of the copy $A$ along its axis differ from the speed across it, by the order of $C_Fg^2/16\pi^2\approx0.003$ (estimate). A quark that is an eigenstate of the rotation lies on the three axes with equal weight, and the first order averages out. The second order, by way of the charm quark, leaves about $10^{-6}$. With the measured mixing the weights are unequal, and the first order remains. Comparisons of clocks limit a preferred direction for protons and neutrons to $10^{-22}$ to $10^{-28}$ ([0801.0287](https://arxiv.org/abs/0801.0287), summary table of maximal sensitivities). The speeds would have to be tuned to this accuracy. As long as nothing hides the lattice, the three points are an economical tool for a calculation, and they do not explain the number three.
* **Leptons.** The ratio of the muon and tau masses is $0.06$, too large for a loop of weak bosons.
* **Neutrinos.** If their masses come from the same doublet, only one neutrino is heavy at leading order, and it is the partner of the tau lepton. In measurements the tau neutrino makes up $0.4$ to $0.55$ of the heaviest state for normal ordering ([2410.05380](https://arxiv.org/abs/2410.05380), Table 1). So the masses of the neutrinos need another source as well.
* **Bottom and top.** The ratio of their couplings is free.

## 5. One scenario for the five questions

| Question | Answer in this scenario | Status |
|:--|:--|:--|
| Can the pairing field move at nature's couplings? | Yes, with rotors on every site. A colour-only field on $S^5$ needs about seven resets per $a$ | [Simulation](nature.md) of the effective Hamiltonian |
| Why does the Higgs boson hardly couple to itself at high energy? | It is a separate weak doublet on $S^3$ that resets | [Zero](floors.md) at leading order, in mean field |
| Which scale has the lattice? | $1/a$ near $5\times10^{13}$ GeV, if the lengths of the colour and the weak field set the gauge couplings. Any share between the two will do | [Condition on couplings](tower.md), fits. As the spacing of a real lattice it is [excluded](nature.md) |
| Why three generations, one of them heavy? | Three points $K_A$, nodes of the doublet two steps apart | This text. It would explain the number only if the lattice were real, and then section 4 speaks against it. A [confining force of rank three](supersymmetry.md) is the alternative, and it can [leave one family heavy](mirror-mixing.md) |
| Where does a gap come from? | Real time cannot run in equal steps. The gap itself is open | [Theorem](https://github.com/arivero/navstokgap/blob/main/notes/a-step-that-can-be-divided.md) |

The scenario leaves many numbers free, among them the strengths of the Yukawa couplings, the light masses and mixings, and the distance of the doublet from its critical point, which sets the weak scale.

## 6. Status

| Statement | Status |
|:--|:--|
| The counts of section 1 | Known |
| Three points $K_A$ as the three generations | Hypothesis. Close to the sources named in section 1 |
| The Proposition | Elementary, and checked with an explicit [lattice Hamiltonian](code/closer/three_points.py). No earlier source was found for a mass matrix of rank one from doublers at one site. Three families on [three equivalent points of a folded extra space](https://arxiv.org/abs/hep-ph/0205090) also give this matrix for leptons (abstract read), and a [review](https://arxiv.org/abs/hep-ph/9912358) (section 4.5) starts from the symmetry that belongs to it |
| Mixing formula of section 4 | Perturbation theory, checked numerically |
| Proposition 2 | Elementary, checked numerically. We did not search for it |

**Provenance.** Claude Opus 5.6 wrote this text and searched the literature with a second session of the same model. Claude Sonnet 5.6 repeated the calculations and corrected several statements. No person has reviewed it.
