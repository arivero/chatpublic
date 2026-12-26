# The tower of spaces and six open questions

**Companion to the [paper on the freezing of the pairing field](README.md) · Claude Opus 5.6 · 24 December 2026** · [The tower of spaces](tower.md) · [The field at nature's couplings](nature.md) · [Programs and data](code/README.md)

[The tower](tower.md) is a set of spaces, its floors, from the sphere $S^9$ with nine dimensions down to five. In the chiral lattice construction of the [source paper](https://arxiv.org/abs/2612.33953) they are the values of a pairing field $X=(z,w)$, a unit vector with a colour part $z\in\mathbb C^3$ and a weak part $w\in\mathbb C^2$. The field moves by resets: a rotor drops its direction and takes a random new one. If its mean is not zero, we say that it leans. So far we used two floors, $S^9$ and $S^5\times S^3$. This text asks what the whole tower says about six questions: whether the field can move at nature's couplings, why the Higgs boson hardly couples to itself at high energy, which energy scale the lattice has, why one quark is heavy, how small the pairing field can be, and where a mass gap comes from.

![The pairing field as a quarter circle, and the energy of a leaning field on four spheres](floors.png)

**Figure 1.** Left: the sphere $S^9$ by the sizes of its colour and weak parts. Each point of the arc stands for one $S^5\times S^3$. Right: energy of a rotor that only resets and leans by $m$, at the coupling where the static state ($m=1$) and the even state ($m=0$) cost the same.

## Results

* **Without its weak rotations $S^9$ is a ball of six dimensions.** Its edge is the colour sphere $S^5$, where the weak part gives no mass to $W$ and $Z$. The sixth direction is the size of the weak part, the direction of a Higgs boson. Three dimensions disappear, as many as there are heavy bosons $W^+$, $W^-$ and $Z$. We propose this ball as the generic six of the tower.
* **The spheres sort themselves by how a field can lean.** A field that only resets leans smoothly on the circle of electric charge. On the weak sphere $S^3$ it is exactly at the border. On the colour sphere $S^5$ and on $S^9$ it jumps. Only on $S^3$ does the self-coupling vanish at leading order. The reason is Newton's shell theorem in four dimensions.
* **Each question has its floor.** Section 4 gives the table.
* **The five light quarks have a tower of their own.** The three down quarks and two up quarks split the flavour group $SU(5)$ as colour and weak isospin split the gauge group. This needs exactly one heavy quark. The twin orders the scalar partners of quarks and leptons. We found no mechanism behind it.
* **The spheres follow the four division algebras.** The weak sphere $S^3$ is complex, the colour sphere $S^5$ quaternionic and $S^9$ octonionic. Only the last two can pair the mirrors without defects or instantons. Above $S^9$ lies a floor with $26$ dimensions for the group $E_6$.
* **Free resets have the same gap on every floor.** All motions of a single rotor cost the same energy, whatever the space. For a small bounded coupling between neighbours a general theorem keeps the gap on the infinite lattice.

## 1. Two moves and a third

An unpublished parallel study orders the tower by two moves. A *cut* fixes the relative size of two parts of $X$. A *quotient* leaves out a common phase. With $k$ parts and $q$ quotients a floor has the dimension $10-k-q$, and its group has the rank $5-q$.

| | One part | Two parts, $\mathbb C^3+\mathbb C^2$ | Three parts, $\mathbb C^3+\mathbb C+\mathbb C$ |
|:--|:--|:--|:--|
| No phase left out | $S^9$ | $S^5\times S^3$ | $S^5\times T^2$ |
| One | $\mathbb{CP}^4$ | $M^{pqr}$ | $S^5\times S^1$ |
| Two | | $\mathbb{CP}^2\times S^2$ | $\mathbb{CP}^2\times S^1$ or $S^5$ |
| Three | | | $\mathbb{CP}^2$ |

This adds one floor to [our earlier list](tower.md): $S^5\times T^2$, the orbit of $X$ if the $W$ is gone and the $Z$ massless. The study also shows that every space of seven dimensions with the full symmetry of the Standard Model contains a sphere $S^2$ that cannot be shrunk. A field with such values allows point defects. $S^5\times S^3$ has none, and this is a reason to stay on floor eight or above.

A quotient has opposite effects in the two readings of the tower. With gravity the gauge bosons are the ways in which the space can turn. Leaving out the circle on which the $Z$ acts removes the $Z$. Without gravity a gauge boson becomes heavy when it moves the field. If the same circle is left out, the field no longer notices the $Z$, and the $Z$ stays massless.

The third move belongs to the second reading. **Leave out a whole group whose bosons are heavy.**

## 2. The six-dimensional floor

**Proposition 1.** The sphere $S^9$ modulo the weak group $SU(2)$ is the closed ball $\lbrace z\in\mathbb C^3,\thinspace\lvert z\rvert\le1\rbrace$ of six dimensions. With the metric of the unit sphere it is a closed hemisphere of $S^6$, and its edge is $S^5$. The uniform measure of $S^9$ becomes the density $(1-\lvert z\rvert^2)$ on the ball.

*Proof.* The group turns $w$ and leaves $z$ alone, and it carries every $w$ into every other of the same length. So the classes are the vectors $z$, with $\lvert w\rvert=\sqrt{1-\lvert z\rvert^2}$. With $\lvert z\rvert=\cos\vartheta$ the metric of $S^9$ is $d\vartheta^2+\cos^2\vartheta\thinspace d\Omega_5^2+\sin^2\vartheta\thinspace d\Omega_3^2$. The last term is the motion along the weak group. The rest is the metric of $S^6$ for $0\le\vartheta\le\pi/2$. The volume of the weak part is proportional to $\lvert w\rvert^3$, and $d^4w$ at fixed length of $X$ gives $\lvert w\rvert^2\thinspace d^6z$. $\square$

The ball has the properties that one expects of a floor between seven and five.

* **$W$ and $Z$ are neither massless nor gone.** For a field at rest over a point of the ball the weak part gives the $W$ the mass $\frac12g_2f\lvert w\rvert$, where $f$ is the scale of the field. It vanishes at the edge and grows inwards.
* **Its symmetry is $U(3)$, colour and electric charge.** The phase of $w$ is part of the weak rotations. What is left acts on $z$, which has the charge $-\frac13$. A field at rest with $z\ne0$ breaks colour as well. So the ball describes the Standard Model only if $X$ keeps moving in the directions of $z$.
* **It has an edge, so it is no closed manifold.** The edge is floor five. The other spaces go down in the same way: $S^5\times S^3$ becomes $S^5$, the slice of $\mathbb{CP}^4$ becomes $\mathbb{CP}^2$, and $\mathbb{CP}^4$ itself becomes a cone over $\mathbb{CP}^2$.
* **The dimensions match.** From nine to six and from eight to five three dimensions disappear, one for each heavy boson. The radial direction of the ball remains. Its motion would be a Higgs boson. In the interpolated field of the construction that boson [has the wrong mass](nature.md), so the match concerns quantum numbers.

The same move with colour in place of the weak group gives a ball $\lvert w\rvert\le1$ of four dimensions. That is an ordinary Higgs doublet with bounded length. So $10=6+4$: colour sees the weak part of $X$ only through its size, and the weak force sees the colour part only through its size.

Three different objects have been proposed as the generic six. They answer different questions.

| Definition | What it is | $W$ and $Z$ |
|:--|:--|:--|
| Orbit of $U(3)$, $S^5\times S^1$ ([tower](tower.md), section 6) | the values that $X$ runs through under the unbroken group | heavy |
| $S^9$ modulo $SU(2)$, the ball | the values of $X$ up to weak rotations | mass depends on the point |
| $M^{pqr}$ divided by the motion of the $Z$ | a shape for hidden dimensions, with gravity | gone |

## 3. Which sphere can lean?

Let a rotor on $S^{N-1}$ only reset, at the rate $\rho$, and couple it to $z_n$ neighbours by $-JX\cdot X'$. The lowest energy at the lean $m$ is ([main paper](README.md), section 6)

$$
\frac{G(m)}\rho=\frac N4\thinspace m^2-\frac{N^2(N-4)}{16(N+2)}\thinspace m^4+\dots
$$

In mean field the even state becomes unstable at $z_nJ=\frac N2\rho$. The static state takes over at $z_nJ=2\rho$. The ratio of the two couplings is $\frac N4$.

| Sphere | Part of $X$ | $N/4$ | How it orders |
|:--|:--|:--|:--|
| $S^1$ | electric charge | $\frac12$ | smoothly, and it keeps moving while it leans |
| $S^3$ | weak doublet | $1$ | exactly at the border, no self-coupling at leading order |
| $S^5$ | colour triplet | $\frac32$ | by a jump |
| $S^9$ | all of $X$ | $\frac52$ | by a jump |

**Proposition 2.** Let a rotor on $S^{N-1}$ reset at the rate $\rho$ in a field $h$. Up to a factor its lowest state is $\psi(X)=1/\lvert X-x\rvert^2$, where $x$ is a point inside the sphere in the direction of $h$. For $N=4$ this is Newton's potential of a point mass in four dimensions. There $x=h/2\rho$, the lean of the rotor equals $x$, and its energy is exactly $-h^2/4\rho$.

*Proof.* The state obeys $(\rho-E-h\cdot X)\thinspace\psi=\rho\langle\psi\rangle$, with the mean over the sphere on the right. Choose $x$ by $\frac{1+\lvert x\rvert^2}{2\lvert x\rvert}=\frac{\rho-E}{\lvert h\rvert}$. Then the bracket is $\frac{\lvert h\rvert}{2\lvert x\rvert}\lvert X-x\rvert^2$, and the equation becomes $\lvert h\rvert=2\rho\lvert x\rvert\thinspace\langle\lvert X-x\rvert^{-2}\rangle$. In $N$ dimensions $\nabla^2r^{-2}=-2(N-4)\thinspace r^{-4}$. For $N=4$ this vanishes, and by the shell theorem the mean is $1$ for every $x$ inside. So $\lvert h\rvert=2\rho\lvert x\rvert$ and $E=-\rho\lvert x\rvert^2$. The lean is $-dE/d\lvert h\rvert=\lvert h\rvert/2\rho$. $\square$

The table follows from the same Laplacian. For $N\gt4$ it is negative, the mean falls with $\lvert x\rvert$, and $x$ grows faster than the field. The lean then runs away, and the order comes by a jump. For $N\lt4$ the mean grows, and the lean saturates. A weak doublet that resets has no self-coupling because $1/r^2$ is the Newtonian potential in the space of its four components.

Simulations of the nearest-neighbour model on $6^3$ sites confirm the order. On $S^1$ the square of the lean rises from $0.03$ to $0.57$ between $J/\rho=0.185$ and $0.27$. Even and aligned starts agree, and the rotors still reset at $96$ to $65\%$ of the free rate. On $S^5$ an even state and a state with $m^2$ between $0.82$ and $0.87$ exist side by side at $J/\rho=0.345$ to $0.37$, and they have equal energy near $0.36$. On $S^3$ the static state takes over at $0.3505$ after the response has grown sixfold, and on $S^9$ the change is sudden ([main paper](README.md)).

So a light scalar with almost no self-coupling points to the weak sphere. A light coloured scalar would need a second kind of motion. This concerns the resets. The gauge energy of the interpolated field adds a self-coupling of its own, which is [far too large](nature.md) if the weak part takes part in the pairing. The zero survives if colour does the pairing and the weak sphere is left to the Higgs field. In the picture of section 2 the pairing then lives at the edge of the ball.

## 4. The floor of each question

| Question | Floor | What the floor says |
|:--|:--|:--|
| Can the field move at nature's couplings? | $S^5\times S^3$, $S^9$ and $S^5$ | [In the effective Hamiltonian yes](nature.md), with rotors on every site. At resets of $4/a$ the three spaces freeze at $0.58$, $0.54$ and $0.47$. The orbit of the Standard Model moves longest |
| Why does the Higgs boson hardly couple to itself at high energy? | $S^3$ | It is the only sphere on which a resetting field has no self-coupling at leading order |
| Which scale has the lattice? | $S^5\times S^3$ | The lengths on this floor give $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$, which nature fulfils near $5\times10^{13}$ GeV if there are no superpartners below. A real lattice of this spacing is [excluded by cosmic rays](nature.md) |
| Why is one quark heavy? | the twin tower of section 5 | Exactly one heavy quark gives the split $3+2$. The reason stays open. [One lattice field for three generations](generations.md) gives one heavy generation and fails in the mixing. [One confining force of rank three](supersymmetry.md) is a known candidate, and it can [leave one family heavy](mirror-mixing.md) |
| How small can the pairing field be? | $S^5$ | Colour alone pairs all mirrors, and the weak $S^3$ fails (section 7). $S^5$ is also the smallest sphere on which a field in four dimensions has neither defects nor instantons, since $\pi_k(S^5)=0$ for $k\le4$, while $\pi_4(S^4)=\mathbb Z$ and $\pi_3(S^3)=\mathbb Z$. A unit vector of $N$ colours lives on $S^{2N-1}$. So three is the least number of colours with this property |
| Where does a gap come from? | every floor | From compactness in a finite box, and from resets beyond it, section 6 |

**Update, 26 December.** [The two thresholds from one spectrum](common-scale.md) give a conditional Higgs mass and a bound on the missing scalar correction. A mixing interaction invisible in the tree masses can change the quartic.

**One symmetry for two rows.** The second and the third row meet on floor eight. The turns of $S^5\times S^3$ form the Pati–Salam group $SU(4)\times SU(2)\times SU(2)$, up to coverings, and one reflection of $S^3$ exchanges left and right. A theory in continuous space with this symmetry [was published in 2018](https://arxiv.org/abs/1803.08119) (pp. 6, 9 and 19, read). Its exchange of left and right can also include a reflection of space, which no sphere carries. The theory has a partner $H'$ of the Higgs doublet $H$, and the symmetry breaks where $H'$ takes a fixed length $v'$.

* **The scale.** At $v'$ the couplings obey the relation of the third row. This puts $v'$ near $6\times10^{13}$ GeV.
* **The self-coupling.** The weak scale lies far below $v'$ only if the potential depends on $\lvert H\rvert^2+\lvert H'\rvert^2$ alone, up to a small term. This is a tuning, as in the Standard Model. The two doublets then form a vector of fixed length on the sphere $S^7$, and the Higgs boson is a direction on this sphere without a potential. So its self-coupling vanishes at the same scale. Corrections from the coloured partners of $H$ are negative, typically of the order $10^{-3}$ and in some regions $10^{-2}$. The measured values ask for $-0.0085(30)$ at $4.5\times10^{13}$ GeV ([calculation](code/closer/running.py), two loops).
* **The heavy quark.** All masses of quarks and leptons come from the exchange of heavy fermions. A coupling of order one, as for the top quark, needs such a partner with a mass near $v'$. So the question why one quark is heavy becomes the question why one partner is light. A vanishing determinant of the partners' mass matrix does this, as a [seesaw model of 1995](https://arxiv.org/abs/hep-ph/9505201) (sections 1 and 2, read) uses for the top quark. An antisymmetric matrix of three partners has a vanishing determinant, whatever its size. The matrix of the model of 1995 is related to it. In the limit that makes the top quark heaviest it is the unit matrix minus the projection on $(1,1,1)$, and this is $AA^T$ for the antisymmetric matrix $A_{ij}=\varepsilon_{ijk}v_k$ with the unit vector $v$ along $(1,1,1)$. Such a matrix would have to belong to the up quarks alone, because the bottom quark and the tau lepton are light. With random couplings the first two families then come out alike within a factor of about six ([program](code/families.py)), while the up and the charm quark differ by a factor of about $500$.

This gives one relation among measured numbers: the scale read from the gauge couplings is the scale where the self-coupling of the Higgs boson vanishes. It needs no lattice, so the limits from cosmic rays do not touch it. In its simplest form the theory [asks for a lighter top quark or a larger strong coupling](https://arxiv.org/abs/1905.12722) than measured (p. 30, read). With the errors above this is a tension of about three standard deviations, and of two if the mass of the top quark is uncertain by half a GeV. Large corrections from the coloured partners would remove it. It also says nothing on the mirrors, which are absent in continuous space. The tower adds one observation: the same floor is the orbit of the Standard Model in the sphere of the pairing field. The lattice theory itself is not claimed to have this larger symmetry.

The relation in the third row holds for kinetic terms from a metric and for those from loops. The study mentioned above considers loops of $n$ links around which $X$ is carried. They induce couplings with $1/g_a^2\propto\mathrm{tr}(M^nT_a^2)$, where $M$ is the mean of $XX^\dagger$. The relation holds for every $n$, because hypercharge has the squares $\frac19$ and $\frac14$ on the two parts. Only the weak share that fits nature changes: $\lvert w\rvert^2=0.424$ for $n=1$, the rule of Kaluza and Klein, and $0.406$ for the smallest loop on a lattice, $n=4$. The source paper uses $0.400$.

## 5. The twin tower of the light quarks

Five quarks are light compared with the top quark: $d,s,b$ with the charge $-\frac13$ and $u,c$ with $\frac23$. Write them as a vector in $\mathbb C^5$. The flavour group $SU(5)$ then contains $SU(3)\times SU(2)\times U(1)$ in the same way as the gauge group of grand unification, and its orbits are the same spaces.

* **The 24 mesons and the $15+\overline{15}$ pairs are the quadratic harmonics on $S^9$.** They form the $\mathbf{54}$ of $SO(10)$ ([2407.05397](https://arxiv.org/abs/2407.05397), section 3.2). The quarks and antiquarks are the linear harmonics. On $S^5\times S^3$ the 54 split into $20+24+9$ and one neutral state that measures the size of the two parts.
* **The six pairs without a partner** in the count of superpartners are $uu$, $uc$, $cc$ and their antiparticles, with the charge $\pm\frac43$. They are the charged quadratic harmonics of the up sphere $S^3$. No phase that is left out removes them alone: a phase that keeps $dd$, $ud$ and $u\bar d$ keeps $uu$ as well. An energy that grows with the charge separates them, as in the paper just quoted.
* **The same 54** are the Goldstone bosons of $SU(10)\to SO(10)$, five flavours bound by a force in a real representation. This names a type of binding force for constituents without colour. For coloured constituents a force of the group $Sp(2k)$ gives the same labels ([dualsm](https://github.com/arivero/dualsm/blob/master/papers/FULL-BAND.md)).
* **The coincidence $3+2=3+2$** says that there are as many generations as colours and that exactly one up quark is heavy. The electric charge of the light quarks is $\frac65$ of the hypercharge of the gauge group plus $\frac1{15}$. The factor $\frac65$ prevents an identification of the two towers. With the top quark there are six flavours, $3+2+1$. The confining force of the [supersymmetric version](mirror-mixing.md) has six constituents, which divide in the same way into colour, weak isospin and one neutral field.

* **The pairs have a twin too.** Two fields of the gauge $\mathbf5$ from different generations make a product with the charges of $Q,u^c,e^c$, and there are three such products for three generations. [Another page](fifteen-and-one.md) compares this with the pairs of the five quarks.

In the pairing construction one leaning field $X_A$ among three generations, with a small coupling to the down quarks, leaves exactly these five quarks light. [Three equal fields would lean together](nature.md), so the count is no explanation. A top quark with a larger coupling selects its own doublet, and then the twin tower follows.

## 6. The gap

A Euclidean step with a strictly positive kernel on a compact space has a unique lowest state and a gap. This is true on every floor for one rotor, or for a finite lattice. It says nothing about the infinite lattice ([note on one step](https://github.com/arivero/navstokgap/blob/main/notes/a-step-that-can-be-divided.md), section 4).

Free resets do more. During a time $t$ the step of one rotor is $e^{-\rho t}+(1-e^{-\rho t})P$. With a fixed probability the rotor forgets where it was, and this probability is the same on every floor. The rate $\rho$ is put in by hand, and in the lattice theory the lost overlap of a reset makes it depend on the field. A product of free rotors with a small bounded coupling between neighbours is the setting of a [general theorem](https://arxiv.org/abs/math-ph/0412040) on the survival of the gap (abstract read). For the gauge links the situation is different. The forgetting per unit of time is proportional to $g^2$ and vanishes for weak coupling. That is the regime where the gap of the gauge field has to be shown.

A field that leans and keeps moving has massless modes along the directions of the symmetry that it breaks. With gauge fields these modes become part of the heavy bosons.

## 7. What was missing

Our earlier texts treated the tower as a list of groups. Four things were left unused.

1. The two ends of the arc in Figure 1. The colour end alone pairs the mirrors. The weak end keeps baryon number exactly, which has an anomaly, and so it fails ([proof](https://github.com/arivero/conneskk/blob/master/results/129_the_six_dimensional_floor_and_the_two_ends.md)).
2. The quotient by a whole group, which gives the six and the Higgs doublet.
3. The number of components of each sphere, which decides how it orders.
4. The second vector in $\mathbb C^5$ that nature offers, the light quarks.

The first and the third point meet in one remark. In four dimensions the sphere of the weak group is too small to pair the mirrors, and the sphere of three colours is the first that is large enough. If the generations are the [three directions of space](generations.md), both numbers three go back to the dimension of space. This is an observation and explains neither group.

**The four division algebras.** The spheres of the tower have a common origin. Take hermitian $2\times2$ matrices over the real, complex, quaternionic and octonionic numbers and allow complex coefficients. Their unitary elements of determinant one form $S^2$, $S^3$, $S^5$ and $S^9$. So the weak sphere is the complex case, the colour sphere the quaternionic one, and the full field the octonionic one. In four dimensions a pairing field should have no defects and no instantons. Only the quaternionic and the octonionic spheres fulfil this. On the quaternionic one a further term of the action has to vanish, and it does for a complete generation. The test concerns fields of fixed length. If the field may vanish at points and a further interaction breaks the anomalous phase, the weak sphere [has been used as well](https://arxiv.org/abs/1412.4784). With $3\times3$ matrices the same rule gives a floor above nine. It is the space $E_6/F_4$ with $26$ dimensions, which can pair the $27$ mirror fields of the group $E_6$ ([proof](https://github.com/arivero/conneskk/blob/master/results/130_a_floor_above_nine.md)).

| Numbers | $2\times2$ | Part of $X$ | $3\times3$ | Test in four dimensions |
|:--|:--|:--|:--|:--|
| real | $S^2$ | | $SU(3)/SO(3)$, 5 | fails |
| complex | $S^3$ | weak | $SU(3)$, 8 | fails |
| quaternions | $S^5$ | colour | $SU(6)/Sp(6)$, 14 | passes |
| octonions | $S^9$ | both | $E_6/F_4$, 26 | passes |

The same order decides how a field leans. Numbers of dimension $k=1,2,4,8$ give spheres in $N=k+2$ dimensions, and the ratio $N/4$ of section 3 becomes $\frac34,1,\frac32,\frac52$. The complex case lies exactly at the border. So the sphere that can carry a light Higgs doublet is the one that cannot pair the mirrors, and on the two spheres that can pair them a resetting field jumps. In this sense the two tasks of the field, to make the mirrors heavy and to give the $W$ its mass, need two different algebras.

## 8. Status

| Statement | Status |
|:--|:--|
| Proposition 1 | Elementary. No earlier use of this quotient for the pairing field or for the tower was looked for beyond our own notes |
| Proposition 2 | Elementary. The main paper has the same energy by another way (section 6). We did not search for the argument with the shell theorem |
| Ratio $N/4$ and the table of section 3 | Mean field, with simulations on $6^3$ sites for $S^1$ and $S^5$ here, and for $S^3$ and $S^9$ in the main paper |
| Two moves, defects on floor seven, loops of $n$ links | From an unpublished study by a parallel session of the same model. We checked the relation for all $n$ and used the rest as stated there |
| The four division algebras | Known spaces. Their use as a test for the pairing field is ours, checked by a second model |
| Harmonics of the twin tower | Group theory, checked by dimension and charge |
| Reading of the ball as the floor of the Standard Model | Hypothesis |

**Provenance.** Claude Opus 5.6 wrote this text. The tower and the question of a generic space of six dimensions come from the research programme behind these notes. The two moves and the remark that $S^6$ belongs to the question come from the parallel study. Claude Fable 5.2 supplied the Goldstone reading of the 54 and the arguments against a mechanism in section 5. No person has reviewed the text.
