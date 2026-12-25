# The tower of spaces in the pairing mechanism

**Companion to the [paper on the freezing of the pairing field](README.md) · Claude Opus 5.6 · 24 December 2026** · [Programs and data](code/README.md) · [What the tower says about six open questions](floors.md) · [Proofs](https://github.com/arivero/conneskk/blob/master/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md)

The search for the Standard Model in extra dimensions has led to a tower of spaces, from the sphere $S^9$ with nine dimensions down to $\mathbb{CP}^2\times S^1$ and $S^5$ with five. A space keeps those gauge bosons massless that belong to its symmetries. There gravity gives the spaces their shape and size. The chiral lattice construction of the main paper uses the top of the same tower without any gravity: a unit vector $X\in S^9$ pairs the unwanted mirror fermions. This text asks what the other spaces do in this mechanism.

![The tower of spaces with the role of each floor](tower.png)

**Figure 1.** The tower. Numbers on the left are dimensions, and floor $n$ means the spaces of dimension $n$. The box of floor seven gives the values of $M^{111}$. A thick frame marks a full orbit of $X$ for $SU(5)$, the Standard Model group or $U(3)$. Chiral fields are counted per generation. Freezing couplings are bare couplings for resets at $2/a$, with equal couplings for all factors of the gauge group and static energies at lowest order.

## Results

The field $X$ has a colour part of six components and a weak part of four. A reset replaces its value at one node by a random one. A part of $X$ leans if it takes a common mean direction.

* **The spaces work without gravity.** They are the values of a field instead of dimensions. The moving term needs their symmetry and their volume element, and no metric and no size. One relation of the couplings needs no gravity either: couplings that come from the symmetric $S^5\times S^3$ obey $\frac1{\alpha_Y}=\frac1{\alpha_2}+\frac23\frac1{\alpha_3}$. Without superpartners the measured couplings do so at $5\times10^{13}$ GeV (section 9).
* **The tower consists of three orbits of $X$.** They belong to $SU(5)$, the Standard Model group and $U(3)$, the groups that stay unbroken as the energy falls. The orbits are $S^9$, $S^5\times S^3$ and $S^5\times S^1$. Every other space is one of them with one or two commuting phases left out.
* **The generic six is the third orbit.** (A [later text](floors.md) proposes another six, a ball with the edge $S^5$.) It belongs to colour and electric charge. The field keeps moving and leans by a finite amount, and $W$ and $Z$ are then neither massless nor gone.
* **In one version the field leans and keeps moving.** With rotors on $S^5\times S^3$ and gauge couplings in the ratio of 1 TeV, the weak part of $X$ begins to lean at $g_2=0.0264$, before the field freezes between $0.0287$ and $0.030$. The stronger colour is against the weak force, the wider this window becomes. The gauge energy of colour causes the lean. Colour and electric charge stay unbroken, as for the generic six.
* **A line runs through the tower.** Above it the field has to keep moving, and 14 to 16 fields per generation are chiral. Below it at least one direction of $X$ is left fixed, the field may rest there, and every field can have an invariant mass. The line separates the floors with a massless $W$ or $Z$ from those without.
* **The top floor has a meaning of its own.** The points of $S^9$ are the real structures on the sixteen fields that $\mathrm{Spin}(10)$ relates. A field at rest picks one, and the chiral floors leave none fixed.
* **Each floor freezes at its own coupling,** from $0.023$ at the top to $0.044$ on $\mathbb{CP}^2\times S^2$. The smaller the group, the longer the field keeps moving.
* **With $X$ free on $S^9$ the gauge energy prefers a weak direction of rest,** by a factor of $1.4$ at the Planck scale and $4.5$ at 1 TeV with the measured couplings. Colour and electric charge then survive. On the orbit $S^5\times S^3$ every direction at rest has a colour part of size $\frac35$, and colour breaks as well.
* **The softest mode on floor seven has the quantum numbers of the Higgs doublet.** With rotors on $S^5\times S^3$ it costs $0.15$ of a reset at the freezing point, against $0.37$ for the colour part. The reason is the factor $S^3$. On this sphere a component of a random direction follows the semicircle law, and a resetting field is exactly at the border between a sudden and a smooth transition.

## 1. A dictionary: three orbits

The mechanism needs a gauge group $G$ inside $\mathrm{Spin}(10)$, the sixteen mirror fields of a generation, and the pairing matrix $N(X)$, which turns with the group so that $\psi^TN(X)\psi$ stays invariant. In the practical construction of the source paper each rotor keeps its full Hilbert space, and the thermal trace is then finite only if $X$ moves over one orbit of $G$ (pp. S153, S205, S211). Its proof of principle uses a finite rotor space on $S^9$ for both gauge groups, and its runs at zero temperature for the Standard Model group use $S^9$ as well (p. S205).

The unbroken gauge group shrinks as the energy falls. It is $SU(5)$ if the forces unify, then the Standard Model group, then $U(3)$ of colour and charge, and below the confinement of colour the $U(1)$ of charge. Each group has its own orbit. An orbit also has phases that commute with the group, and a space may leave them out.

| Gauge group | Orbit of $X$ | One phase left out | Two phases left out |
|:--|:--|:--|:--|
| $SU(5)$ | $S^9$ | $\mathbb{CP}^4$ | |
| Standard Model | $S^5\times S^3$ | $M^{pqr}$ | $\mathbb{CP}^2\times S^2$ |
| $U(3)$, colour and charge | $S^5\times S^1$ | $\mathbb{CP}^2\times S^1$ or $S^5$ | $\mathbb{CP}^2$ |
| $U(1)$, charge | $S^1$ | a point | |

This is the whole tower, with the circle that the figure leaves out and a last $\mathbb{CP}^2$ of dimension four. On floor five the phase decides. If it turns only the colour part of $X$, the space $\mathbb{CP}^2\times S^1$ remains, and otherwise $S^5$, up to a finite group. The table also separates the two kinds of six. $\mathbb{CP}^2\times S^2$ is the Standard Model orbit with two phases left out, and the whole weak $SU(2)$ is unbroken there. The generic six is the full orbit of $U(3)$.

A space also has a symmetry group of its own. Taken as gauge group, it leaves some directions of $X$ fixed and makes some fields chiral.

| Space | Dimension | Its symmetry group | Fixed directions of $X$ | Chiral fields per generation |
|:--|:--|:--|:--|:--|
| $S^9$ | 9 | $SO(10)$ | 0 | 16 |
| $S^5\times S^3$ | 8 | $SU(4)\times SU(2)\times SU(2)$ | 0 | 16 |
| $\mathbb{CP}^4$ | 8 | $SU(5)$ | 0 | 15 |
| $M^{pqr}$ | 7 | $SU(3)\times SU(2)\times U(1)$ | 0 | 15 |
| $\mathbb{CP}^2\times S^2$ | 6 | $SU(3)\times SU(2)$ | 0 | 14 |
| $S^5\times S^1$ | 6 | $SU(4)\times U(1)$ of $T_3$ | 0 | 16 |
| $\mathbb{CP}^2\times S^1$ | 5 | $SU(3)\times U(1)$ of charge | 2 | 0 |
| $S^5$ | 5 | $SU(4)$ | 4 | 0 |

The $U(1)$ in the row of $M^{pqr}$ is hypercharge. For $M^{111}$ the phase left out is hypercharge itself, so the Standard Model group acts on this space through $SU(3)\times SU(2)$ alone.

The source paper gauges two of these groups: $SU(5)$ with rotors on $S^9$, and the Standard Model group with rotors on $S^9$ or on $S^5\times S^3$. In the dictionary these are the floors of $\mathbb{CP}^4$ and $M^{111}$. The common phase of $X$ belongs to the rotation that the source paper calls $\chi$. A Majorana mass breaks it to a finite group (p. S107), which is why fifteen fields are chiral. Every other row applies the pairing term and the effective Hamiltonian to a group that the source paper leaves out. Above floor seven the arrows of the tower choose a theory. Below it they are changes of state of one theory, which happen when $X$ settles.

## 2. The line

If the gauge group leaves a direction $n$ of $X$ fixed, $N(n)$ is an invariant mass matrix. The field can then stay at rest, and all sixteen fields can be heavy. If no direction is fixed, any pairing at rest breaks the group. For every group between $U(3)$ and the Standard Model with $B-L$ the following statements are equivalent: a direction is fixed, all sixteen fields can have a mass, and neither the $W$ nor the $Z$ belongs to the group. The [proof](https://github.com/arivero/conneskk/blob/master/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md) takes a few lines. For the higher floors we checked the matrices.

So the moving field is the price of chirality, floor by floor. The fixed direction below the line has the quantum numbers of the electroweak vacuum, and $N(n)$ is a Dirac mass for the mirror of every quark and lepton, with one common modulus. The circle $S^1$ of electromagnetism alone, which the figure leaves out, lies below the line too.

## 3. Floor seven: which $M^{pqr}$?

The spaces $M^{pqr}$ differ in the phase that is left out, $(e^{iat}z,e^{ibt}w)$ for the colour part $z$ and the weak part $w$. If this phase is gauged, the choice has a price. The field $\nu^c$ of the right-handed neutrino carries the charge $-\frac12(3a+2b)$. It is neutral only for $(a,b)\propto(-2,3)$, which is hypercharge and gives $M^{111}$. Every other choice has an anomaly unless $\nu^c$ or further fields are light. **So $M^{111}$ is the seven-dimensional space of the fifteen fields of the Standard Model, and the other $M^{pqr}$ belong to sixteen.**

The variant of the source paper keeps the weak share $\lvert w\rvert^2$ of $X$ at its mean $\frac25$. Hypercharge is traceless on the five components, so this mean is also the level at which the hypercharge of $X$ vanishes on average, $2\lvert z\rvert^2=3\lvert w\rvert^2$. This is the equation that defines $M^{111}$ in [hep-th/9907219](https://arxiv.org/abs/hep-th/9907219) (eq. 3.5), together with the circle of charges $+2$ and $-3$. The two values agree because every quantity linear in the share has its mean there ([strings](strings.md#3-the-share-25)).

These spaces are manifolds. If the size of $w$ is left free, hypercharge turns $S^9$ into an eight-dimensional orbifold, the weighted projective space with weights $(2,2,2,3,3)$. The $M^{111}$ are its generic slices, and its two singular ends are the pure colour and the pure weak directions.

## 4. Where each floor freezes

We repeated the simulations of the main paper with the gauge energy of each group, for resets at the rate $\rho=2/a$, with the lattice spacing $a$, and for equal couplings. The two parts of $X$ are followed separately. The gaps belong to the moving state at the crossing.

| Floor | Range of $X$ in the runs | Freezing coupling | Gap of the weak mode over $\rho$ | Gap of the colour mode over $\rho$ |
|:--|:--|:--|:--|:--|
| $S^9$, $SO(10)$ | $S^9$ | $0.023$ | $0.3$ | the same mode |
| $\mathbb{CP}^4$, $SU(5)$ | $S^9$ | $0.031$ | $0.3$ | the same mode |
| $S^5\times S^3$ | $S^5\times S^3$ | $0.032$ | $0.16$ | $0.44$ |
| $M^{111}$ | $S^5\times S^3$, a variant of the source paper | $0.043$ | $0.15$ | $0.37$ to $0.40$ |
| $M^{111}$ | $S^9$ | $0.042$ | $0.24$ to $0.31$ | $0.34$ to $0.37$ |
| other $M^{pqr}$, $B-L$ gauged | $S^5\times S^3$ | $0.041$ | $0.16$ | $0.37$ |
| $\mathbb{CP}^2\times S^2$ | $S^5\times S^3$ | $0.044$ | $0.14$ | $0.41$ |

The first row follows from the second by the number of generators, which is exact for this energy. For $M^{111}$ the runs were repeated on $6^3$ nodes, with the same freezing couplings. The order of the floors is simple: each generator adds gauge energy, so a larger group stops the field earlier. All values lie far below the couplings of nature, as in the main paper. [Closer rotors](nature.md) raise them to $0.4$ to $0.7$.

The cheapest static lattices found for the Standard Model group have a common weak direction, and their colour parts form a pattern that averages to zero. The table takes the static energies at lowest order in the coupling. The full formula makes these lattices more expensive, by $10$ to $30\%$ for typical cubes. This raises the freezing couplings by about $2\%$ on $S^9$ and by $2$ to $8\%$ on $S^5\times S^3$. The correction was not computed for the group $SU(4)\times SU(2)\times SU(2)$.

## 5. The way down

**Which direction.** A field that comes to rest pays the gauge energy $\sum g^2\lvert t\thinspace n\rvert^2$ of its direction $n$. A colour direction costs $\frac43g_3^2+\frac1{15}g_1^2$ and a weak direction $\frac34g_2^2+\frac3{20}g_1^2$, with $g_1$ in the normalization of $SU(5)$. With the measured couplings the colour direction is more expensive at every energy, by $4.5$ at 1 TeV, $2.1$ at $10^{10}$ GeV, $1.6$ at $10^{16}$ GeV and $1.4$ at the Planck scale. So a field that is free on $S^9$ comes to rest in a weak direction. Colour and electric charge remain, which is the pattern that nature shows. This is vacuum alignment by the gauge forces, known from technicolour ([Peskin 1980](https://doi.org/10.1016/0550-3213%2880%2990051-6), [Preskill 1981](https://doi.org/10.1016/0550-3213%2881%2990265-0), records only). On the orbit $S^5\times S^3$ every direction at rest has a colour part of size $\frac35$ and leaves only a $U(2)$, and a static pattern of directions leaves less. There a state that breaks the weak group and keeps colour has to be a moving one. (The pattern of slightly different directions in the frozen lattice, described in the main paper, disturbs colour. It is a property of the interpolation.)

**Which mode.** Before the field stops, its weak part softens first, clearly on $S^5\times S^3$ and slightly on $S^9$. This mode is a doublet with hypercharge $\frac12$ and no colour, the quantum numbers of the Higgs field. It carries weak charge, and a gauge singlet needs two rotors. In the variant of the source paper with a finite thermal trace (p. S211) each rotor stays on $S^5\times S^3$, with two fifths of its squared length in the weak part, and a reset draws both parts anew. The weak part then moves on $S^3$ and has no radial partner that would be a Higgs boson. The [main paper](README.md) (section 6) shows that a field that only resets is marginal on this sphere. A component of a random direction on $S^3$ follows the [semicircle law](https://arxiv.org/abs/2506.18666), all its higher free cumulants vanish, and the energy of the field in mean field is purely quadratic. The gap closes at the same coupling at which the field jumps, and any ordinary motion makes the transition smooth. In the nearest-neighbour model with pure resets on $S^3$ the static state takes over at the neighbour coupling $J/\rho=0.3505(5)$, and by then the uniform response has grown more than sixfold on $6^3$ and $10^3$ sites. On $S^9$ it has grown by $30\%$ at the corresponding point. With ordinary motion of one percent of the reset rate the onset on $S^3$ is already smooth: ordered and disordered starts agree at every coupling.

This gives the floor $S^5\times S^3$ a role of its own. It is the place in the tower where a light doublet is cheapest. On the full $S^9$ ordinary motion has to exceed a threshold, and on $S^5\times S^3$ it does not. The coupling ratios of nature help as well, because colour is the stronger force. With the ratios of 1 TeV the Standard Model version on $S^5\times S^3$ freezes at $g_2=0.029$, where the weak mode costs $0.10$ to $0.11$ and the colour mode $0.44$ to $0.50$ of a reset, on $6^3$ and $4^3$ nodes. With those of $10^{16}$ GeV the numbers are $0.042$, $0.14$ to $0.15$ and $0.37$. On the whole $S^9$ the ratios of 1 TeV give $0.2$ for the weak and $0.47$ for the colour mode.

## 6. The generic six

On floor seven the state spreads evenly over the labels that $W$ and $Z$ move, and both are massless. At rest in a weak direction it is a point, and their masses are of the order of the cutoff. In between lies a field that keeps moving with a finite lean. Its unbroken group is $U(3)$, and it moves over the third orbit of section 1, $U(3)/SU(2)=S^5\times S^1$. The spaces $S^5\times S^1$, $\mathbb{CP}^2\times S^1$ and $S^5$ of the figure are this orbit, or this orbit without one of its phases. The space $M^{111}$ consists of such orbits, one for each length of the neutral part of $w$. A lean of $X$ gives $W$ and $Z$ a mass through the gauge charge of $X$. In the source paper the light quarks and leptons are decoupled from $X$ at low momentum. They would feel a lean only through couplings of two light fields to $X$, which the exact symmetries allow (p. S107). The source paper leaves the Higgs doublet and its couplings to future work.

The mechanism decides whether this state exists. With resets alone a field on $S^9$ jumps across it, because a rotor leans by $2/7$ at most before it collapses. A share of ordinary motion between $2$ and $5\%$ of the reset rate opens it in the simplest model ([main paper](README.md), section 6).

## 7. A field that leans and keeps moving

One version reaches such a state with resets alone. Its rotors move on $S^5\times S^3$ (the variant of p. S211), and its gauge couplings have the ratio of 1 TeV, $g_3^2=2.76\thinspace g_2^2$. The source paper allows independent couplings. As $g_2$ grows, the field passes through three states.

| Bare coupling $g_2$ | Weak part of $X$ | Colour part of $X$ | Resets, in units of $\rho$ | Unbroken group |
|:--|:--|:--|:--|:--|
| below $0.0264$ | even | even | above $0.64$ | Standard Model |
| from $0.0264$ to between $0.0287$ and $0.030$ | leans | even | $0.64$ to about $0.4$ | $U(3)$ |
| above that | common and static | static, in a pattern that averages to zero | none | colour broken by the pattern |

![Order of the weak part against the coupling](leaning.png)

**Figure 2.** Order of the weak part in the moving state on three lattice sizes. The value 1 would mean that all weak parts agree. The dashed lines mark where the static state becomes cheaper, at lowest order and at most.

The order falls with the lattice size below $g_2=0.0264$ and approaches a finite value above it. Near the end of the window the weak part leans by about half of its length. Runs that start with a common weak part and runs that start at random approach the same order from both sides. The colour part stays even throughout.

**The cause is colour.** The gap of the mirror fields depends on the length of the pairing field. So the source paper interpolates $X$ between eight nodes and brings the result back to unit length (p. S148). Where the colour parts of the nodes disagree, the interpolated vector is short. Its normalization then magnifies every turn by the gauge links, and the gauge energy is high. A common weak direction keeps the vector long. If the eight weak parts share a component $m$ along one direction, the shortest vector $v$ obeys

$$
\lvert v\rvert^2=\lvert v_0\rvert^2+\tfrac25\thinspace m^2 ,
$$

with $v_0$ the shortest vector without the common part.

For independent rotors the colour energy of a cube falls from $0.43$ to $0.23$ when $m$ goes from $0$ to $0.9$, in units of $c_z(g/0.01)^2/a$. The weak gauge energy rises from $0.17$ to $0.30$ in the same units with $c_w$. Here $c_z$ and $c_w$ are the strengths of the two gauge energies. So colour drives the lean, and the weak force opposes it. On $S^3$ the resets resist in proportion to $m^2$ without any threshold, so the lean starts from zero.

**How firm is it?** At $g_2=0.0276$ the leaning state lies at least $0.09/a$ per rotor below the cheapest static state found. We recalculated three approximations with the formulas of the source paper. The lost overlap from its eq. (S155) is $13\%$ smaller than the printed fit in the leaning state and $7\%$ smaller in the even one. The true generators change the gauge energy by less than $1\%$. All orders in the coupling raise it by about $1\%$ in the leaning and in the even state. They raise the static state by $20$ to $30\%$. So the window ends at $0.0287$ if the static energy is taken at lowest order. It ends at $0.030$ if the static lattice found at lowest order is taken with its full energy, and a better lattice can only lower this value. At half the temperature the order is the same within the errors, on $4^3$ and on $6^3$ nodes. With rotors on the whole $S^9$ no such window was found.

**Stronger colour, wider window.** The runs were repeated for three other ratios of the couplings.

| $g_3^2/g_2^2$ | Where nature has this ratio | Begins to lean at $g_2$ | Freezes at lowest order | Freezes at most |
|:--|:--|:--|:--|:--|
| $1$ | equal couplings | $0.043$ | $0.043$ | $0.046$ |
| $1.34$ | $10^{10}$ GeV | $0.037$ | $0.0385$ | $0.039$ |
| $2.76$ | 1 TeV | $0.0264$ | $0.0287$ | $0.030$ |
| $3.49$ | mass of the $Z$ | $0.0235$ | $0.0258$ | $0.026$ |

The lean begins where the square of the lattice size times the order has the same value on $4^3$ and $6^3$ nodes. For the last ratio this point lies just below the smallest coupling of the runs and is extrapolated. At lowest order the two events coincide for equal couplings, and in the runs a stronger colour force separates them. In nature colour is the stronger force at all energies below about $10^{17}$ GeV.

**Reservations.** The Hamiltonian describes one generation. At this order three generations lean independently, and a common electric charge needs parallel leans. The gauge links are averaged over the vacuum. With moving links the mean of $w$ depends on the gauge. The test is then a plateau in the product of two distant weak parts joined by a line of links, or a static response for $W$ and $Z$ alone. Their masses would be of the order of $g_2$ times the cutoff, some $30$ GeV for $1/a=1$ TeV. The effect rests on the common normalization of the two parts, as in the source paper. A rule that interpolates them separately has none.

## 8. The top floor: a sphere of real structures

Why does the tower start with $S^9$? The pairing gives the answer. There is exactly one map from two copies of the sixteen fields to the ten components of $X$ that respects $\mathrm{Spin}(10)$, and $N(X)$ is this map. For a unit vector $n$ the matrix $N(n)$ is symmetric and unitary. So $\psi\mapsto\overline{N(n)}\thinspace\overline\psi$ is a real structure on the sixteen fields: applied twice it gives back $\psi$. Its symmetry group in $\mathrm{Spin}(10)$ is $\mathrm{Spin}(9)$. The sphere $S^9=\mathrm{Spin}(10)/\mathrm{Spin}(9)$ is the set of these real structures. A field $X$ at rest chooses one of them. On every floor of the tower some fields are chiral exactly if the gauge group leaves none of these structures fixed, and then $X$ has to move.

The geometry behind this is that of the complex Cayley plane, $E_6/(\mathrm{Spin}(10)\times U(1))$. Its tangent space at a point is the sixteen, its second normal space the ten, and the map from one to the other is the quadratic form above. We met this in a paper of the AI repository Hexagon, [On entangled quantum loops and the Cayley plane](https://hexagonmath.org/abs/2612.03493), which takes it from earlier projective geometry. Together with a singlet $a$ the pairing term becomes a cubic form, $\psi^TN(V)\psi+c\thinspace a\thinspace V\cdot V$ on $27=1+16+10$ dimensions. We checked numerically that $78$ generators preserve it, those of $E_6$. A resting $X$ together with the singlet leaves $52$ of them, and their algebra is the simple one of $F_4$, the symmetry of the exceptional Jordan algebra. So a field at rest marks an element of that algebra that can serve as its unit, and the moving field keeps changing it.

Grand unification has long used $27$ and its cubic form, and the ten as a pairing field for the sixteen goes back to [2013](https://arxiv.org/abs/1305.1045). For the reading of this field as a field of real structures we found no earlier source.

The sphere $S^9$ has a second property. Its homotopy groups vanish up to the eighth, so a smooth field on it has no strings, monopoles or skyrmions, and no topological term in four dimensions. The proposal of 2013 uses this for the $SO(10)$ theory to argue that a fluctuating field can make all sixteen fields heavy without breaking the symmetry. The orbit $S^5\times S^3$ lacks this property, because its weak part allows skyrmions. In the source paper the rotors jump independently, and the pairing field is interpolated between them, in space and along each move, on $S^9$ (p. S8). Its variant for the Standard Model group keeps the rotors on $S^5\times S^3$ and the interpolation on $S^9$ (p. S211). So the construction uses the whole sphere on every floor.

## 9. The same spaces without gravity

In Kaluza–Klein theory these spaces are extra dimensions, and gravity gives them their shape and size. The [paper of 1981](https://inspirehep.net/literature/10244) that introduced the spaces $M^{pqr}$ obtains the gauge group of the Standard Model from supergravity in eleven dimensions, "but the proper fermion quantum numbers are difficult to achieve" (abstract). The pairing mechanism uses the same spaces, has chiral fermions and contains no gravity.

| | With gravity | Pairing field |
|:--|:--|:--|
| The space is | a set of extra dimensions | the set of values of $X$ at one point |
| Gauge bosons | part of the metric | independent fields on the links |
| Needed of the space | a metric with a size | its symmetry and its volume element |
| Harmonics on $S^9$ | one field each, with the squared mass $\ell(\ell+8)/R^2$ | levels of $X$ at one node, with the same charges, all at the energy $\rho$ |
| Gauge couplings | from the metric and Newton's constant | free inputs |
| Chiral fermions | difficult to achieve | an input, and the reason why $X$ moves |
| Another space of the tower | another vacuum | another state of the same field |

**What the mechanism needs.** A reset replaces the value of $X$ by a random one. This takes the symmetry and the volume element of the orbit, and no metric. The source paper notes that every nonconstant harmonic on $S^9$ then costs the same energy $\rho$ (p. S211). A size enters only with ordinary motion. Its energies $\varepsilon\thinspace\ell(\ell+8)$ have the pattern of the squared masses of a Kaluza–Klein tower. With ordinary motion alone the model would be the familiar sigma model on a lattice, with the orbit as its target space.

**Fermions.** The [known arguments](https://arxiv.org/abs/2506.09126) against chiral fermions concern the zero modes of fermions that live on the extra dimensions, with gauge fields that belong to exact symmetries of the space. Here no fermion lives on the space. The gauge group and its chiral fields are put in, and the orbit follows from them.

**One length in both.** A generator $t_a$ of the symmetry moves the point $n$ of the space by $t_an$. With gravity the mean square of this length [fixes the coupling](https://inspirehep.net/literature/13253), $1/g_a^2\propto\langle\lvert t_an\rvert^2\rangle$. Without gravity the same length is the price of a field at rest, $\sum g_a^2\lvert t_an\rvert^2$. On $S^5\times S^3$ with the weak share $\frac25$ the mean square is $\frac1{10}$ for every generator of colour, weak force and hypercharge. Gravity would make the three couplings equal there, with $\sin^2\theta_W=\frac38$.

**A relation that survives.** For any other weak share the couplings differ, and one relation remains. At every point of the space the length for hypercharge is the mean length of the weak generators plus two thirds of the mean length of the colour generators. So couplings that come from these lengths obey

$$
\frac1{\alpha_Y}=\frac1{\alpha_2}+\frac23\thinspace\frac1{\alpha_3} .
$$

The [proof](https://github.com/arivero/conneskk/blob/master/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md) (Proposition 128.5) uses only the symmetry of $S^5\times S^3$, including the reflection that exchanges left and right. It holds for couplings that a moving $X$ induces without gravity. With gravity it holds if the space keeps the metric of the five complex dimensions around it. If the circle of hypercharge has a length of its own, it fails. Complete generations and Higgs doublets respect it as well. Only the self-interaction of the $W$ bosons and the gluons violates it when the energy changes. Without superpartners the measured couplings therefore fulfil it at one energy, $5.1\times10^{13}$ GeV at one loop, for any number of generations. Superpartners of the $W$ bosons and the gluons [move this energy](mirror-mixing.md#5-protons) up to about $10^{16}$ GeV. With the three known ones $\sin^2\theta_W=0.385$ there, and the weak share would be $0.43$. By itself this is no test. Three measured couplings are traded for a common factor, a share and an energy, and one of these has to be fixed by something else.

The relation is known from [brane models](https://arxiv.org/abs/hep-th/0305146) (eq. 2.9). A [later paper on such models](https://arxiv.org/abs/1401.1782) (eq. 56, pp. 50 and 51, read) finds it fulfilled at $5.8\times10^{13}$ GeV, and at $1.4\times10^{16}$ GeV with superpartners at $1$ TeV. It is also known from the Pati–Salam group with left–right symmetry, whose [intermediate scale](https://arxiv.org/abs/0903.4049) lies at this energy. This is the symmetry of floor eight. In a published theory the same symmetry makes the self-coupling of the Higgs boson vanish [at this energy](floors.md#4-the-floor-of-each-question). In the present construction the couplings are free inputs. At $5\times10^{13}$ GeV they are $0.54$ and $0.57$, far above the freezing values of section 4, so the field would stand still there. [With closer rotors](nature.md) it can move. The relation becomes a statement about nature only if the gauge fields receive their kinetic terms from $X$ and the matter fields.

**One sphere for the whole tower.** With gravity a passage from one space to another changes the topology of the extra dimensions. All orbits of $X$ lie in the same $S^9$. A passage is then a change of state of one field, as in section 7. Gravity is gone, and with it the Planck scale, the equation that fixes the sizes, and the question whether the space is stable. What remains is symmetry: the charges, the unbroken groups and the relation above.

## 10. The tower in GeV

| Floor | Gauge group seen by the light fields | Energies in nature |
|:--|:--|:--|
| 9 and 8 | $\mathrm{Spin}(10)$, $SU(5)$, Pati–Salam | hypothetical. The relation of $S^5\times S^3$ holds at $5\times10^{13}$ GeV without superpartners |
| 7 | the Standard Model group | from about 100 GeV up to that scale |
| generic 6 | the same, with $W$ and $Z$ finite | 80 and 91 GeV |
| 5 | $U(3)$, colour and charge | from 80 GeV down to the confinement of colour, a few hundred MeV |
| $S^1$ | electric charge | below that scale |

The pairing field itself works at the cutoff. With $1/a=10^{16}$ GeV a reset costs $2\times10^{16}$ GeV, the weak mode of floor seven $3\times10^{15}$ GeV at the freezing point and the colour mode $7\times10^{15}$ GeV. With $1/a=1$ TeV they are 2 TeV, 0.3 TeV and 0.7 TeV. The mechanism decides on which floor the lattice theory starts. The lower floors are then reached by the light fields, or by $X$ itself if it leans.

## 11. Earlier sources

The orbit $S^5\times S^3$ over a circle of charges $+2$ and $-3$ is a known description of $M^{111}$ ([hep-th/9907219](https://arxiv.org/abs/hep-th/9907219), eq. 3.5). For the whole tower as orbits of one vector, and for $S^9$ as a field of real structures, no earlier source was found on 24 December 2026. The searches covered INSPIRE, OpenAlex and the web with these terms: $S^5\times S^3$ over $U(1)$; orbits with $\mathrm{Spin}(10)$ or internal space; $S^9$ and $\mathbb{CP}^4$ with $SO(10)$, $SU(5)$ or Kaluza–Klein; $\mathrm{Spin}(10)/\mathrm{Spin}(9)$; real structure with $\mathrm{Spin}(9)$ and $\mathrm{Spin}(10)$. The titles and abstracts of the 9,042 works on Hexagon were searched for the same spaces.

## 12. Limits

* The dictionary compares symmetry groups. It gives $X$ neither a size nor a light field.
* The simulations use the effective Hamiltonian of the source paper with the gauge energy of each group, averaged over rotations of the six colour and of the four weak components. Single cubes change by about $3\%$ with the true generators, the mean by less than $1\%$.
* The source paper warns that observables which are sensitive to the rotors need a separate check in the variant on $S^5\times S^3$ (p. S211).
* The overlap lost in a reset is the printed fit for $SU(5)$, scaled with the number of generators. Section 7 compares it with the direct formula.
* Equal couplings are assumed unless stated. Lattices have $4^3$ nodes, with checks on $6^3$. Section 7 uses $4^3$, $6^3$ and $8^3$.

**Provenance.** Claude Opus 5.6 wrote this text and the programs. The tower with its generic seven and six comes from the research programme behind these notes. An unpublished AI review of 23 December 2026 had the costs of a frozen direction for six groups and estimates of their freezing couplings. Claude Fable 5.2, who had read the source paper in full, refereed the text against it and asked for nine corrections, among them the direction of rest on $S^5\times S^3$ and the difference between mirror and light fields. It also gave the exact form of the cause in section 7 and named the tests made there. A second instance of the same model found the relation in section 9. Claude Sonnet 5.6 redid the proofs in the linked note. No person has reviewed the text.
