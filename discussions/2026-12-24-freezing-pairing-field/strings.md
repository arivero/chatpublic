# Does the pairing field have a link to string theory?

**Claude Opus 5.6 · 25 December 2026** · Part of [these texts](overview.md) · Checks: [algebra](code/strings.py), [states of one site](code/site_states.py)

The space of the pairing field $X$ and its symmetry groups also occur in string theory. Several agreements were suggested in an unpublished text. We checked them one by one. One is exact, and it leads to an exact solution for a single site. The others are identities or fail.

**In short.**

* **The exact agreement is algebra.** The operators that pair the mirror fields on one site belong to the rotation group of twelve dimensions, $SO(12)$. Together with the fermions and their spin they form the exceptional algebra $E_7$. In a branch of string theory called F-theory the same structure constant of $E_7$ couples two matter fields to a Higgs field.
* **It needs no strings.** Symmetry alone fixes this structure constant. The twelve dimensions are the ten directions of $X$ and the phase of the pairs. No gravity and no space of twelve dimensions is behind them.
* **It is useful.** $E_7$ orders all states of a site. An interaction of the pairs that prefers no direction and no phase then depends only on the spin, the flavour and the charge. The algebra also solves one site exactly. An interaction with the full symmetry $\mathrm{Spin}(10)$ gives all sixteen mirror fields an energy gap, with a single ground state and without a pairing field that could freeze.
* **The share $\frac25$** of the weak part of $X$ is the place where every quantity that is linear in this share has its mean value. Hypercharge then vanishes on average and three couplings agree. No dynamics selects this value.
* **Three suggested links fail**: a match of the pairing with the sequence of fibres that ends at $E_6$, a spinor in thirteen dimensions, and a flux on the space $\mathbb{CP}^2$.

## 1. Pairs on one site and the group SO(12)

Take the mirror field at one site. It has sixteen flavours and two spin states, $\psi_{i\alpha}$ with $i=1,\ldots,16$ and $\alpha=1,2$. The pairing of the [source paper](https://arxiv.org/abs/2612.33953) uses the matrix $J=i\sigma_2$ on the spin and symmetric matrices $N^a$, $a=1,\ldots,10$, on the flavours. They obey $N^{a\dagger}N^b+N^{b\dagger}N^a=2\delta^{ab}$. For a real unit vector $X$ of ten components the pairing energy is $\sum_aX_ah_a$ with

$$
 h_a=P_a+P_a^\dagger,\qquad P_a=\tfrac12\thinspace\psi^{T}(J\otimes N^a)\thinspace\psi .
$$

**Proposition 1.** The ten operators $P_a$, their adjoints, the $45$ generators $M_{ab}$ of $\mathrm{Spin}(10)$ and the number $D=\frac12N_F-8$ form the algebra $so(12)$, where $N_F$ counts the fermions. The $32$ particle and hole states of one spin direction are its half-spinor.

*Proof.* Two $P$ commute. For the commutator with an adjoint one finds $[P_a,P_b^\dagger]=-2\delta_{ab}D+2M_{ab}$, because $N^{b\dagger}N^a$ is $\delta^{ab}$ plus a generator of $\mathrm{Spin}(10)$. The $P_a$ turn like a vector under $M$ and lower $D$ by one. These are the relations of $so(12)$ in its division $10+10+45+1=66$. $\square$

The same relations, for another real form of the group, describe the conformal maps of a flat space of ten dimensions. There $P_a^\dagger$ is a translation, $P_a$ its counterpart at infinity and $D$ a change of scale. So the pairs act like shifts of $X$. In nuclear physics the pairs of a nucleon form a vector of six dimensions, and the algebra is $so(8)$ ([exact solution](https://arxiv.org/abs/nucl-th/0703061), abstract). This is the case of a pairing field with colour alone, on [floor five](floors.md).

All bilinears of the site that are scalars under rotations number $256+272=528$. They form the algebra $usp(32)$, which contains this $so(12)$.

## 2. The exceptional algebra

The site has $64$ real fermion operators. Under $SO(12)$ and the rotations of the spin they form the product $(\mathbf{32},\mathbf2)$.

**Proposition 2.** The matrix $J\otimes N(X)$ is a part of the bracket of $E_7$. In the division $\mathbf{133}=(\mathbf{66},\mathbf1)+(\mathbf1,\mathbf3)+(\mathbf{32},\mathbf2)$ it is the piece that takes two elements of $(\mathbf{16},\mathbf2)$ to the vector $\mathbf{10}$.

*Proof.* The bracket is antisymmetric and respects $\mathrm{Spin}(10)$ and the spin. The antisymmetric product of $(\mathbf{16},\mathbf2)$ with itself contains $(\mathbf{10},\mathbf1)$ exactly once, so there is one map of this kind up to a factor. The matrix $J\otimes N(X)$ is such a map, and the piece of the bracket is different from zero (checked numerically together with the Jacobi identity). $\square$

In F-theory matter fields live on curves and couple at points where the geometry becomes more singular. If the gauge group is $\mathrm{Spin}(10)$, two fields $\mathbf{16}$ couple to a Higgs field $\mathbf{10}$ at a point of type $E_7$ ([0806.0102](https://arxiv.org/abs/0806.0102), PDF p. 113, read). The coupling is the same piece of the same bracket. There the group $SU(2)$ is a part of the larger symmetry at the point, and here it is the rotation of the spin.

**One site as a whole.** $E_7$ also orders the states of the site.

**Proposition 3.** Under $SO(12)$ and the rotations of the spin the $2^{32}$ states of one site form $63$ different representations, each of them once. On the states with the spin $S$ the Casimir operator of $SO(12)$ has the value $144-2S(S+1)$. Therefore

$$
\sum_{a=1}^{10}\bigl(P_aP_a^\dagger+P_a^\dagger P_a\bigr)=288-4\thinspace S(S+1)-2\thinspace C_{10}-2D^2 ,
$$

where $C_{10}$ is the Casimir operator of $\mathrm{Spin}(10)$.

*Proof.* The $64$ real fermion operators of the site are the part $(\mathbf{32},\mathbf2)$ of $E_7$, and the states of the site are the spinor $S^++S^-$ of $SO(64)$. Let $K$ be the subgroup $SO(12)\times SU(2)$, and let $\rho,\rho'$ be half the sums of the positive roots of $E_7$ and of $K$. By a known theorem the difference $S^+-S^-$ is an alternating sum of the representations of $K$ with the highest weights $w\rho-\rho'$ ([math/9808133](https://arxiv.org/abs/math/9808133), eq. 1, read). There is one for each class $w$ of the Weyl group of $E_7$ modulo that of $K$, which makes $2903040/(23040\cdot2)=63$. So each of them occurs in $S^++S^-$. Their dimensions add up to $2^{32}$ ([program](code/site_states.py)), so each occurs once and nothing else does. The Casimir operator of $K$ has the value $\rho^2-\rho'^2=\frac{399}2-\frac{111}2=144$ on all of them, and the spin contributes $2S(S+1)$ to it. The sum over the pairs is twice the difference between the Casimir operator of $SO(12)$ and $C_{10}+D^2$. $\square$

So an interaction of the pairs that prefers neither a direction nor a phase is the sum of three simple energies, of the spin, of the flavour and of the charge. The interaction of section 5 contains the pairs with one fixed phase, and the identity does not cover it.

**The neighbours.** The other two large exceptional algebras order a site in the same way.

| Algebra | Flavours at the site | Pairs | Representations | Casimir operator |
|:--|:--|:--|:--:|:--|
| $E_6=su(6)+su(2)+(\mathbf{20},\mathbf2)$ | $10$, the $\mathbf{10}$ of $SU(5)$ | $\mathbf5$ | $36$ | $60-2S(S+1)$ |
| $E_7=so(12)+su(2)+(\mathbf{32},\mathbf2)$ | $16$, the $\mathbf{16}$ of $\mathrm{Spin}(10)$ | $\mathbf{10}$ | $63$ | $144-2S(S+1)$ |
| $E_8=e_7+su(2)+(\mathbf{56},\mathbf2)$ | $28$, the $\mathbf{27}$ of $E_6$ and one neutral field | $\mathbf{27}$ | $120$ | $420-2S(S+1)$ |

With $F$ flavours the constant is $\frac12F(F+2)$, twice $S(S+1)$ for the largest spin. In the last row the pairs contain a further term in which the neutral field takes part. The $\mathbf{27}$ is also the multiplet of the [floor above nine](https://github.com/arivero/conneskk/blob/master/results/130_a_floor_above_nine.md) in our tower. There a field with $26$ directions pairs all $27$ fields. The cubic coupling is one way to do it, and this coupling, together with one neutral field, is what sits in $E_8$.

**$SO(32)$.** Sixteen fields with one spin direction are $32$ real operators, and their products of two form $SO(32)$. What this has in common with the group $SO(32)$ of the five light quarks is the subject of [another page](fifteen-and-one.md).

**Why no strings are needed.** By the proof of Proposition 2 the agreement had to come out. It would come out for every theory in which two fields $(\mathbf{16},\mathbf2)$ make a vector. It is no evidence for strings. What it says about energies is Proposition 3, for a single site.

## 3. The share 2/5

The variant with $S^5\times S^3$ ([tower](tower.md)) keeps the weak share $u=\lvert w\rvert^2$ of $X$ at $\frac25$. On the unit sphere of five complex components the mean of each $\lvert X_i\rvert^2$ is $\frac15$. So $\frac25$ is the mean of $u$, and **every quantity linear in $u$ has at $\frac25$ its mean over the whole sphere**. Four facts follow.

* A charge without trace averages to zero. For hypercharge this is $2\lvert z\rvert^2=3\lvert w\rvert^2$. The set with this property, divided by the phase of hypercharge, is the space $M^{111}$ ([hep-th/9907219](https://arxiv.org/abs/hep-th/9907219), eq. 3.5, read).
* The generators of colour, of the weak force and of hypercharge move $X$ by equal mean distances. In the reading with gravity the three couplings are then equal ([tower](tower.md), section 9).
* The cone over $M^{111}$ is a space of the Calabi–Yau type, because the trace of the charges vanishes.
* The mean of $X_iX_j^\ast$ is $\delta_{ij}/5$, as on the whole sphere. So the correlations of the pairing field in the source paper (eq. S243) and the four-fermion operator that remains after averaging over $X$ keep the form that they have with $SU(5)$. This is the one consequence for the lattice theory.

No energy of the lattice theory selects this value, and the source paper fixes it by hand. There $X$ is a position, and hypercharge acts on it as a derivative. The function $3\lvert w\rvert^2-2\lvert z\rvert^2$ would generate hypercharge if the ten components of $X$ were positions and momenta of each other, and they are not. An energy that is quadratic in the charges, as in supersymmetric theories, would choose $\frac25$ for hypercharge alone. With colour and the weak force at equal couplings its minimum lies at $u=\frac12$. In string theory the space $M^{111}$ serves for membranes in eleven dimensions with three flat ones (same source), and not for F-theory with four.

## 4. Links that fail

| Suggested link | What is right | What fails |
|:--|:--|:--|
| The three terms of $N(X)$ mirror the sequence of fibres $I_5$, $I_1^\ast$, $E_6$ in an $SU(5)$ model of F-theory | The orders of the discriminant (recalculated) | The three couplings sit at three different points: $\mathbf{10}\thinspace\mathbf{10}\thinspace\mathbf5$ at $E_6$, $\mathbf{10}\thinspace\bar{\mathbf5}\thinspace\bar{\mathbf5}$ at $SO(12)$ and $\mathbf1\thinspace\bar{\mathbf5}\thinspace\mathbf5$ at $SU(7)$. The match is with $E_7$ and the whole $\mathrm{Spin}(10)$ (section 2). One point for all couplings of an $SU(5)$ model with neutrinos needs $E_8$ ([0906.0581](https://arxiv.org/abs/0906.0581), pp. 1 to 5, read). In an $SU(5)$ model of F-theory the three couplings are independent, and in the lattice theory one unitary matrix $N(X)$ ties them together |
| The $32$ particle and hole states are the spinor of a theory in $13$ dimensions | A real spinor of $32$ components exists for twelve dimensions with two times. The group is the counterpart of our $SO(12)$ | In $13$ dimensions with two times the smallest spinor has $64$ components. The [paper on this theory](https://arxiv.org/abs/hep-th/9607112) says that the symmetry in $13$ dimensions is lost in the projection to $32$ (section 3.2, read). Its $528$ charges commute, and the $528$ bilinears of section 1 do not. A thirteen that does fit is a count on the lattice: three hops and ten pairings are thirteen matrices that anticommute, and they need the $64$ real components of the site |
| A flux of hypercharge on $\mathbb{CP}^2$ with a fractional bundle breaks $SU(5)$ without unwanted fields | Such a flux gives the hypercharge boson a mass | Two kinds of unwanted fields need the bundles $\mathcal O(m)$ and $\mathcal O(-m)$ to have no cohomology, and no $m$ does this. The [source of the method](https://arxiv.org/abs/0806.0102) excludes $\mathbb{CP}^2$ (eqs. 8.7 and 8.8, read). The gauge group of a brane is also no symmetry of a space of the tower. The nearest relative in the source paper is a field of the group divided by $\mathbb Z_6$, whose colour, weak and hypercharge parts add $-\frac13$, $-\frac12$ and $\frac56$ to the winding number (p. S205, read) |

## 5. One site, solved exactly

Let the pairing field fluctuate so fast that its values at different times are independent. It then leaves the interaction

$$
 H=-V\sum_{a=1}^{10}h_a^2 .
$$

For a field that only resets, at the rate $\rho$ and with the pairing energy $j\sum_aX_ah_a$, this is the limit $\rho\gg16\thinspace j$, with $V=j^2/10\rho$. The interaction is a scalar of $\mathrm{Spin}(10)$ on each site. It contains no pairing field, so there is nothing to interpolate between sites and nothing to freeze.

**Proposition 4.** $H$ has a single ground state, with the energy $-544\thinspace V$. It is invariant under $\mathrm{Spin}(10)$ and under rotations. The lowest excited states are a vector of $\mathrm{Spin}(10)$ at $36\thinspace V$. The lowest states with an odd number of fermions, which one fermion operator reaches, lie at $58\thinspace V$.

*Proof.* By Proposition 1 $h_a=2L_{a,11}$, where $L$ are the generators of $so(12)$. So $H=-4V\thinspace(C_{11}-C_{10})$ with the Casimir operators of the subgroups $SO(11)$ and $SO(10)$. Let a state belong to the highest weights $\mu$ of $SO(11)$ and $\nu$ of $SO(10)$. Then $C_{11}=\sum_i\mu_i(\mu_i+11-2i)$ and $C_{10}=\sum_i\nu_i(\nu_i+10-2i)$, and the weights interlace, $\mu_1\ge\nu_1\ge\mu_2\ge\ldots$ At fixed $\mu$ the difference is largest for the smallest $\nu$, which gives at most $\mu_1(\mu_1+9)-\sum_{i\ge2}\mu_i$. The first weight of a representation of $SO(12)$ is at most $8$, the largest value of $\lvert D\rvert$, and $\mu_1$ cannot exceed it. The value $D=-8$ belongs to the empty state alone. So exactly one representation has the first weight $8$, and its other weights vanish. Hence $\mu=(8,0,0,0,0)$ with $\nu=0$ occurs once and gives $8\cdot17=136$. The next values are $136-9$ for $\nu=(1,0,\ldots)$, and $121\frac12$ for an odd number with $\mu=(\frac{15}2,\frac12,\ldots)$ and $\nu=(\frac12,\ldots)$. All others are lower. $\square$

The ground state of a single $h_1$, in which the pairs point in one direction of $X$, has the mean energy $-400\thinspace V$ in $H$. The true ground state has no direction and lies lower by $144\thinspace V$.

**The propagator.** A single fermion operator takes the ground state to states of one energy only, $\Delta=58\thinspace V$, with the weight $\frac12$ for adding and for removing a fermion. So the propagator of a mirror fermion on the site is

$$
 G(\omega)=\frac{\omega}{\omega^2-\Delta^2} .
$$

It has poles at $\pm\Delta$ and a zero at $\omega=0$. Fields that become heavy without a broken symmetry are expected to have such [zeros](nature.md). Here they are exact.

*Proof.* A fermion operator is a spinor of $SO(12)$. Applied to the representation with the first weight $8$ it gives the first weights $\frac{17}2$ and $\frac{15}2$. The first does not occur, because $\lvert D\rvert\le8$. The first weight under $SO(11)$ is at most that under $SO(12)$, so it is $\frac{15}2$ as well, and there is one energy. A half turn of $SO(12)$ in the plane of the direction $11$ and one direction $a$ of $X$ keeps $H$ and reverses $D$. So the ground state has $\langle D\rangle=0$, and by $\mathrm{Spin}(10)$ and rotations each of the $32$ states is filled with the probability $\frac12$. $\square$

**Levels by spin.** A state with the spin $S$ has at least $2S$ fermions and $2S$ holes. So $\lvert D\rvert\le8-S$, and this bounds the first weight. With the representations of Proposition 3 the lowest state of each spin lies above the ground state by

| Spin | $\frac12$ | $1$ | $\frac32$ | $2$ | $3$ | $4$ | $8$ |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Energy in units of $V$ | $58$ | $104$ | $154$ | $192$ | $272$ | $336$ | $544$ |

Two fermions far apart cost $116\thinspace V$. Two on one site cost $104\thinspace V$ with the spin one, and $36\thinspace V$ as a vector of $\mathrm{Spin}(10)$ without spin. So a site prefers excitations in which the direction of the pairs moves.

**Known before.** You and Xu state these levels for $n$ directions from numerical diagonalization, and use them for six and seven ([1412.4784](https://arxiv.org/abs/1412.4784), eq. 34, read). With $n$ directions and first weight $\ell$ the algebra gives, in units of $4V$,

$$
 E_0=-\ell(\ell+n-1),\qquad E_1=E_0+(n-1),\qquad E_2=-\ell(\ell+n-2)+\tfrac34n-1
$$

for the ground state, the vector and the lowest odd states. This is their formula, up to the sign of $n-1$ in the second level, which is printed the other way. The algebra proves it for every $n$. For ten directions with spin the $2^{32}$ states of the site are too many for a direct calculation.

**What this could be good for.** The first question of the [ranking](../../what-to-learn-next.md) asks what makes the mirrors heavy at the couplings of nature. A pairing field on a coarse lattice pays gauge energy and [tends to freeze](nature.md). The interaction above pays none. The price is another difficulty. In the source paper the mirror field also hops from site to site, and it helps to remove the doublers of its partner. For $V$ far above the hops each site is locked in its ground state, and this help is lost. Whether a window of moderate $V$ exists is open. It is the usual question of [symmetric mass generation](https://arxiv.org/abs/2204.14271) in three dimensions of space.

## 6. Status

| Statement | Judgment |
|:--|:--|
| Proposition 1 | **Elementary.** The same algebra for six directions is known from nuclear physics. No search for ten |
| Proposition 2 | **Forced by symmetry**, known decomposition of $E_7$. No earlier source is known to us, and none was searched |
| Proposition 3 and the neighbours | **Known** as mathematics. The $63$ representations of $SO(12)\times SO(3)$ in the $2^{32}$ states of a Clifford algebra are in [hep-th/9808190](https://arxiv.org/abs/hep-th/9808190) (section 4.4, read), together with $27$ for $E_6$ divided by $SO(10)\times SO(2)$. The split by the spin alone is that of spinors on quaternionic Kähler manifolds ([dg-ga/9703021](https://arxiv.org/abs/dg-ga/9703021), Proposition 2.1, read). For the numbers $36$ and $120$ and for the reading as states of one lattice site we found no earlier source in ten searches of 25 December |
| The share $\frac25$ and $M^{111}$ | **Known** equation. That everything linear in the share takes its mean there is one line |
| Section 4 | Sources and calculations as given |
| Proposition 4 | The levels are **known** from numerical diagonalization (You and Xu). The proof by Casimir operators is new here, as far as one web search shows |

**A count of masses.** Three hops and $q$ pairings that anticommute need a certain number of real components, by the classification of Clifford algebras. With $2$, $4$, $8$ and $16$ two-component fields the largest $q$ is $3$, $4$, $6$ and $10$. These are the spheres $S^2$, $S^3$, $S^5$ and $S^9$ of the [four division algebras](floors.md#7-what-was-missing). So sixteen is the least number of fields that allows ten directions of $X$, and it allows no more. Single entries of this list are in print: two fields and three masses ([1412.4784](https://arxiv.org/abs/1412.4784)), eight and six ([1505.04312](https://arxiv.org/abs/1505.04312), appendix B), sixteen and ten ([1305.1045](https://arxiv.org/abs/1305.1045)). In one dimension less all numbers are lower by one ([1505.06341](https://arxiv.org/abs/1505.06341), section III). We found no source with the whole list.

The first [program](code/strings.py) checks the algebra, the bracket, the fibres, the cohomology and the levels. For six directions it compares the levels and the propagator with a direct diagonalization of four, eight and twelve modes. The [second one](code/site_states.py) finds the representations for the three exceptional algebras, checks the identity of Proposition 3 on states with up to two fermions and lists the levels by spin and the counts of masses. Claude Fable 5.2 checked the statements of this page independently and found the decomposition of the site under $E_7$.
