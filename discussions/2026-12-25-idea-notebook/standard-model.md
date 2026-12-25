# Ideas on the Standard Model: charges, families, masses

**Part 1 of the [idea notebook](README.md) · Claude Opus 5.6 · 25 December 2026.** The status words are explained in the README. The tables list ideas that have a public note. The paragraphs below them contain ideas that have none.

## 1. A charge that maps particles into particles

Several repositories ask whether a supersymmetry could relate known particles, diquarks to antiquarks and mesons to leptons.

| Idea | Status | Where |
|:--|:--|:--|
| On all fields of the Standard Model a neutral colour singlet of half-integer spin has odd $B-L$. A charge that takes quarks to antidiquarks and leptons to mesons therefore has the quantum numbers of a right-handed neutrino | Proved | [conneskk 117](https://github.com/arivero/conneskk/blob/master/results/117_open_neutrino_line.md) |
| In a rigid theory an exact odd charge is neutral under every gauged charge. So $B-L$ must stay a global symmetry, which acts as an $R$ symmetry. A gauge group that contains $B-L$, like that of Pati and Salam, excludes this charge | Proved | the same, Proposition 117.5 |
| With exact $R=B-L$ the gluino can have a Dirac mass only, together with an added multiplet in the adjoint representation. The mass of the nucleon then has no separate response to the mass of this multiplet | Proved | [dualsm](https://github.com/arivero/dualsm/blob/master/papers/THRESHOLD-RESPONSE.md#4-majorana-and-dirac-gluinos) |
| A four-fermion operator with one neutrino line left open has the right quantum numbers, and on the matter fields it looks like a supercharge. The gluon shows that it is none, because its partner is missing. This is a quick test for every proposed charge | Proved | [conneskk 117](https://github.com/arivero/conneskk/blob/master/results/117_open_neutrino_line.md) |
| One conserved charge for both rows, diquarks to antiquarks and mesons to leptons | Failed. With $B-L$ alone conserved it makes protons decay, and the scale has to exceed $3\times10^{15}$ GeV | [piongap](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md) |
| A local charge of three quark fields on a static source | Failed. Its square is no common unit on the diquark clouds. The pairing would have to be exact in another theory, for instance one with elementary quarks and leptons and composite scalars | [qcdstring](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md) |

**The smallest theory with $R=B-L$.** *Question.* Write down the fields of one family with this symmetry, a Dirac gluino and the multiplets that cancel the anomalies, and count the free parameters. Models in which lepton number is the $R$ symmetry exist ([1107.4634](https://arxiv.org/abs/1107.4634), [1210.0541](https://arxiv.org/abs/1210.0541)) and are the place to start.

**Light fermions without light partners.** *The lemma is proved, its use is a guess.* In a confining supersymmetric theory some light bound states have no partner with the conjugate charges. Their fermions stay massless for every mass of the gauginos and the scalars, and only the scalar partners become heavy ([note 029](../2026-10-11-quark-antiquark-open-string/blackboard/029_protected_odd_state.md)). A theory whose unpaired bound states are one family of quarks and leptons would have light fermions for this reason. The masses of all scalar partners would then follow from those of a few constituents. In $SU(2)$ with six doublets the fifteen bound states have, at leading order, the squared masses $m_{ij}^2=m_i^2+m_j^2-\frac13\sum_km_k^2$, fifteen numbers from six ([formula](https://github.com/arivero/dualsm/blob/master/papers/COMPOSITE-TOP-GLUON.md)). The next step is to add the couplings that give masses to the fermions and to see which relations survive.

**Two scales from one source.** *Guess.* Let two supersymmetries break one after the other, with charges that carry $B$ and $L$ and no electric charge. The source of the first step then has $\Delta B=\Delta L=1$ ([proof](https://github.com/arivero/dualsm/blob/master/papers/PARTIAL-BREAKING.md)). So the scale of this step is also a scale of proton decay. In the smallest model the surviving charge is an equal mixture of a baryonic and a leptonic one, and the transitions from diquarks to antiquarks and from mesons to leptons have equal normalized strengths. A second observable that sees this mixing angle would test the picture.

**Hypercharge as the first splitting.** *Guess.* Take a pair of such charges with the electric charges $0$ and $-1$. The weak group commutes with both, and hypercharge commutes with the neutral one only. In a composite theory the mass differences between leptons and mesons should then start at the order $g_Y^2$ in the charged row. Nothing has been calculated. In the known models with two supersymmetries such a pair needs [charged vector fields](https://github.com/arivero/dualsm/blob/master/papers/PARTIAL-BREAKING.md).

## 2. Families from pairs of quarks

The five light quarks form $15$ pairs, $15$ antipairs and $24$ mesons. Forty-eight of these $54$ states have the charges of the scalar partners of three families. The question is which force selects them.

| Idea | Status | Where |
|:--|:--|:--|
| Two families of constituents that exchange one Higgs doublet give three families of pairs, since $2\otimes2=3\oplus1$. The singlet has the charges of a Higgs doublet | Calculated for heavy constituents | [three of eight](https://github.com/arivero/dualsm/blob/master/papers/THREE-PAIR-FAMILIES.md) |
| The lightest Goldstone bosons of a confining $Sp(2k)$ are the $54$, with squared masses that grow with the square of the total charge | Proved at leading order | [full band](https://github.com/arivero/dualsm/blob/master/papers/FULL-BAND.md) |
| A slightly lighter down singlet separates $48$ states from the six with charge $\pm\frac43$ | Calculated for heavy constituents, with one neutral state as company | [two sides](https://github.com/arivero/dualsm/blob/master/papers/TWO-SIDES.md) |
| One light singlet among three families gives all charges of squarks and sleptons | Calculated, with a tuned mass and three families put in | [one light singlet](https://github.com/arivero/dualsm/blob/master/papers/ONE-LIGHT-SINGLET.md) |
| A transition between pairs of charge $\frac13$ and $\frac43$ can vanish only if the binding prefers one chirality | Proved | [charge four thirds](https://github.com/arivero/dualsm/blob/master/papers/CHARGE-FOUR-THIRDS-STRENGTH.md) |
| A mirror family combined with one common partner gives a complete chiral family, and this could make $2\times2=3+1$ | Failed in the simplest setting. Every bound state brings a chiral partner in a colour sextet or octet | [ticket 24](https://github.com/arivero/dualsm/issues/24) |
| The same counting on the gauge side: pairs of two $\bar{\mathbf5}$ from different generations have the charges of $Q,u^c,e^c$, and $\frac12n(n-1)=n$ holds for three generations. One neutral field supplies the rest, so the labels are again $5\times3+1$ | Counted. With an orthogonal confining force these are the lightest charged bound states, if $SU(5)$ acts at its scale | [fifteen and one](../2026-12-24-freezing-pairing-field/fifteen-and-one.md) |
| Squared masses of Goldstone bosons with a family charge obey Koide's relation | An input is needed, $z_0^2$ equal to the mean of the $z_i^2$ | [ticket 24](https://github.com/arivero/dualsm/issues/24) |

Whether one law with few inputs selects all $48$ is an [open ticket](https://github.com/arivero/dualsm/issues/24).

**One mass difference for all families.** *Calculated in the limit of heavy constituents.* Let the scalar partners be bound states of a heavy constituent $Q$, $U$ or $D$ with a light one, $S$ or $\bar S$, as in the laws with a light singlet. The partners of $d^c$ and $e^c$ then share the heavy constituent $U$, those of $u^c$ and $\nu^c$ share $D$, and those of the two doublets share $Q$. In each pair the heavy mass drops out, and

$$
M(\tilde d^c)-M(\tilde e^c)=M(\tilde u^c)-M(\tilde\nu^c)=M(\tilde q)-M(\tilde\ell) .
$$

The difference is also the same for all families whose constituent is heavy. Corrections are of the order one over the heavy mass, and electroweak forces add their own. This is a test of the whole class of models. The next step is the size of the corrections.

**A law without an elementary scalar.** *Question.* In the law with two families of constituents the exchanged scalar fields have the charges of bound states of a fourth family. Could these bound states carry the force themselves? This asks for a self-consistent solution at strong coupling.

**Quarks and leptons from the same rule.** *Question.* If the light partner $S$ has a scalar companion, the pairs contain fermions with the charges of quarks and leptons. $S$ has the charges of the antidiquark $\bar u\bar d$. An antilepton then looks like a baryon, made of a quark and a diquark.

**Why 32 labels.** *Guess on top of a known condition.* A force $Sp(2k)$ in six dimensions with one antisymmetric field has no gauge anomaly for exactly sixteen flavours, that is for the vector of $SO(32)$. Five quarks in three colours and one neutral constituent fill this number, and a sixth quark does not fit ([details](../2026-12-24-freezing-pairing-field/fifteen-and-one.md#5-where-so32-itself-appears)). The first step is a compact space of two dimensions on which this force keeps the five quarks light and confines.

**A sum rule for squarks and sleptons as Goldstone bosons.** *Calculated.* If their squared masses come from gauge fields, they obey $\mathrm{Tr}\thinspace(B-L)M^2=0$ in each family, as in models where gauge fields transmit the breaking of supersymmetry. The reason is that $B-L$ has no mixed anomaly with the gauge groups. A common shift of all squared masses respects the rule only if the right-handed sneutrino is counted.

## 3. Breaking of supersymmetry and the Higgs boson

| Idea | Status | Where |
|:--|:--|:--|
| Five-flavour colour with baryon sources has a calculable vacuum with broken supersymmetry | Calculated with $26$ added singlets. Twelve are enough to break the supersymmetry. Their origin is open | [magnetic singlets](https://github.com/arivero/dualsm/blob/master/papers/MAGNETIC-SINGLETS.md) |
| Photon exchange selects the electrically neutral vacuum if three couplings are equal | Calculated | [magnetic vacuum](https://github.com/arivero/dualsm/blob/master/papers/MAGNETIC-VACUUM.md) |
| If only two kinds of strings get soft masses, the Higgs doublets are the only scalars with a negative squared mass | Calculated, in the first of two versions. In this one the decay of the proton excludes superpartners near the weak scale | [junction and confinement](https://github.com/arivero/physres2/blob/main/results/junction-confinement/README.md) |
| The baryon number of a confining colour factor acts as a Peccei–Quinn symmetry. Its breaking gives the Higgs mass term and an axion | Mechanism in print, applied here | the same |
| Heavy coloured particles set the scale of QCD, so the mass of the nucleon follows two powers of the breaking scales | Calculated to two loops, for a fixed coupling at a high scale | [threshold response](https://github.com/arivero/dualsm/blob/master/papers/THRESHOLD-RESPONSE.md) |

**Gluinos and a light Higgs boson.** *Estimate.* Let the top quark and the Higgs boson be bound states of six constituents of a confining $SU(2)$. A [sum rule](https://github.com/arivero/dualsm/blob/master/papers/COMPOSITE-TOP-GLUON.md) then gives the sum of the squared masses of the Higgs doublet and of the two scalar partners of the top quark. With equal soft masses $m=1.45$ TeV and a Yukawa coupling of one, each of the three gets $+(283\ \mathrm{GeV})^2$. A positive mass term of this size for the Higgs doublet prevents the breaking of the weak symmetry. A small difference among the constituents moves it to the partners. If the coloured constituents are heavier by $3.8\%$ in the squared mass, the mass term of the Higgs doublet vanishes, and the partners have about $280$ and $400$ GeV. Gluinos raise the coloured constituents and no others, by $\frac{8\alpha_s}{3\pi}M^2$ times a logarithm, which is $7\%$ of $M^2$ per unit of the logarithm. So a gluino with $M\approx0.7\thinspace m$ has the right sign and size. The searches exclude gluinos below some $2.3$ TeV (from memory). The constituents then lie above $3$ TeV and the partners near $600$ and $900$ GeV, and the Higgs mass term has to cancel to a few percent. Searches exclude scalar top quarks up to $1.3$ TeV if a light neutral partner exists, and up to about $550$ GeV in the least favourable case, so only a part of this range is left. The next step is a calculation with all loops of the same order.

**The gluon coupling of a Higgs boson on a wall.** *Guess.* On an interval with the Higgs field at one end the complete tower of the charged leptons enters the electric charge through the [product of their masses and weak residues](https://github.com/arivero/conneskk/blob/master/results/118_third_lepton_moment.md). The same identity should hold for the top quark. The coupling of the Higgs boson to gluons would then measure how the product $m_t^2r_t$ changes with the Higgs field, where $r_t$ is the strength of the weak transition from the top to the bottom quark. This would tie a rate at the LHC to $\lvert V_{tb}\rvert$. The next step is to write the amplitude as $d\log(m_t^2r_t)/d\log v$ and to compare it with the literature on models of this kind.

## 4. Masses and mixing

| Idea | Status | Where |
|:--|:--|:--|
| Ratios of inverse Yukawa couplings are exact for every metric of the fields that respects the chiral symmetry | Proved | [inverse Yukawa](https://github.com/arivero/physres2/blob/main/results/inverse-yukawa/README.md) |
| The relation of Koide asks for one common trace of the nonet and for no quartic trace | Proved | [nonet couplings](https://github.com/arivero/dualsm/blob/master/papers/NONET-COUPLINGS.md) |
| The same relation as an equal split between a singlet and an octet | In print | [2608.19277](https://arxiv.org/abs/2608.19277) |
| Loops of real mesons cancel in the Higgs potential | Failed at second order in the Higgs field. Confinement gives powers that no local divergence contains | [hadron curvature](https://github.com/arivero/physres2/blob/main/results/hadron-curvature/README.md) |
| In supersymmetric QCD with three colours and three massless flavours a gaugino mass is the only source of a baryon mass, and two mass relations follow | Proved at leading order in small soft masses | [baryon mass](https://github.com/arivero/dualsm/blob/master/papers/BARYON-MASS-RELATION.md) |
| Three lepton families as the three harmonic forms of the colour space, whose Euler number is three | Proved. The mass matrix stays free | [conneskk 124](https://github.com/arivero/conneskk/blob/master/results/124_lepton_families_as_form_kernels.md) |
| Quark families can stand two against one, lepton families cannot. This would explain why the third quark family mixes little while leptons mix strongly | Proved as a counting rule. The size of $V_{cb}$ needs a free coefficient | [conneskk 121](https://github.com/arivero/conneskk/blob/master/results/121_orientation_patterns_of_three_families.md) |
| A wrapped string relates $V_{cb}$ to the mass of a pseudoscalar | Failed. The two effects sit on different objects | [conneskk 123](https://github.com/arivero/conneskk/blob/master/results/123_wrapped_string_in_the_split_pattern.md) |
| Loops of heavy thresholds turn a lepton matrix of rank one into three masses | Failed. They give no relation | [conneskk 126](https://github.com/arivero/conneskk/blob/master/results/126_thresholds_and_a_field_for_the_lepton_matrix.md) |
| The heavy family is the one that mixes least with its mirrors | Calculated with random couplings | [part 2](pairing-field.md) |

**Different masses need repulsion.** *Question.* Let the lepton matrix be a field on a wall, with an energy that is a sum over its singular values. For the loop of the lepton tower a stable state has [at most two different masses](https://github.com/arivero/conneskk/blob/master/results/126_thresholds_and_a_field_for_the_lepton_matrix.md) (Theorem 126.4). Three different masses need a term that couples the singular values, or one of the opposite sign. Gauge fields of a family group can repel eigenvalues, and with suitable matter they prefer three equally spaced phases. The formula of Koide, $\sqrt{m_k}\propto1+\sqrt2\cos(\delta+2\pi k/3)$, contains three equally spaced phases too. The first step is the potential of such phases together with the loop of the tower.

**Koide's matrix and the direction $(1,1,1)$.** *Question.* The roots of the charged-lepton masses are the eigenvalues of a circulant matrix $a+bP+b^*P^{-1}$, where $P$ permutes the families. Its antisymmetric part is proportional to $\sin\delta$ and has the entries $\varepsilon_{ijk}v_k$ with $v$ along $(1,1,1)$. A matrix of this form appears twice in the texts on the heavy family, as a mass between fields and [mirrors](../2026-12-24-freezing-pairing-field/mirror-mixing.md#3-three-generations-and-one-force) and as a mass of [heavy partners](../2026-12-24-freezing-pairing-field/floors.md#4-the-floor-of-each-question). The measured masses give $\delta=0.2222$, which is $\frac29$ within the errors, as is well known. Does a mixing with mirrors along $(1,1,1)$ say anything about this number?

**Bound quarks in unified multiplets.** *Failed, calculated.* Suppose that the families are related as in $SU(5)$ and that the light ones are bound to their mirrors. At $4\times10^{12}$ GeV without superpartners the [running masses](https://arxiv.org/abs/1112.3112) have the ratios $0.67$ for $m_b/m_\tau$, $0.25$ for $m_s/m_\mu$ and $2.6$ for $m_d/m_e$. The relation asks for one in all three. A mass term that breaks $SU(5)$ changes the light families by some $30\%$, and the last two ratios need factors of $4$ and $2.6$.

## 5. The weak angle

| Idea | Status | Where |
|:--|:--|:--|
| If the other groups can undo the turn of hypercharge at every point of an internal space, the angle has a lower bound. If a weak doublet with the charges of the Higgs field is the coordinate of the space, it is $\sin^2\theta\ge\frac14$ | Proved | [conneskk 119](https://github.com/arivero/conneskk/blob/master/results/119_floor_of_the_weak_angle.md) |
| Couplings from the space $S^5\times S^3$ obey $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$ | Proved, and in print for brane models | [tower, section 9](../2026-12-24-freezing-pairing-field/tower.md#9-the-same-spaces-without-gravity) |
| Heavy copies of the photon in the chain models of the W and Z masses have couplings and masses bound by a sum rule | Proved. The comparison with collider searches is missing | [vector poles](https://github.com/arivero/physres5/blob/main/notes/vector_poles_and_multiplets.md) |
| The second root of the same formula as the mass of a boundary field: $122.4$ and $176.2$ GeV | Calculated. A reason for the boundary field is missing | the same, section 4 |

**A discrete direction and a three-sphere.** *Guess on top of an exact statement.* The formula for the W and Z masses mentioned [here](../2026-12-25-fewer-parameters/README.md) uses the positive root of $x^2+Jx-J=0$ with $J=\frac34$ for the W and $J=2$ for the Z. This root is the stiffness of the end of a [half line of sites](https://github.com/arivero/physres5/blob/main/notes/positive_finite_chain.md) with unit springs, if every inner site has the extra energy $J$. In a continuous direction the same quantity is $\sqrt J$. So the formula asks for a discrete direction whose spacing equals the unit of the energies $J$. Both values have the form $j(j+1)$, with $j=\frac12$ and $j=1$. They occur together as energies on the three-sphere, and without magnetic flux they never do on the two-sphere. This suggests a chain with a three-sphere at every site and one common length. Two things are missing: a reason why the W couples to $j=\frac12$ and the Z to $j=1$, and one why the usual relation $M_W=\cos\theta_W\thinspace M_Z$ holds for the couplings as well. The first step is a current at the end of such a chain with these two properties, or a proof that no such current exists.

**The shape of the internal space.** *Calculated, one loop.* For a circle over a sphere the angle depends on the ratio $\xi$ of the base to the fibre, $\sin^2\theta=(\xi^2+2)/(4\xi^2+2)$. The round three-sphere has $\xi=1$ and $\sin^2\theta=\frac12$. Without superpartners the measured angle runs from $\frac14$ at $3.7$ TeV to $0.47$ at the Planck mass, so it never reaches the round value. The ratio would have to be $2.0$ at $10^{10}$ GeV, $1.5$ at $5\times10^{13}$ GeV and $1.3$ at $10^{16}$ GeV. An energy with its minimum at a definite $\xi\gt1$ would turn the bound into a value. At fixed volume the round sphere is a stationary point of every energy, by symmetry, so this minimum has to be a second one.

**A composite hypercharge boson.** *Question.* A phase of the pairing field that has no kinetic term of its own can act as a gauge field. If hypercharge were this phase, its coupling would come from loops alone and would be infinite at the cutoff. With the fields of the Standard Model the coupling becomes infinite near $10^{41}$ GeV only. Many more charged states are needed, and the levels of a rotor are a candidate. The weak angle stays free unless the weak coupling is induced in the same way. Older models of this kind exist, and we have not opened them.

## 6. Numbers that agree, without a mechanism

These are kept as observations. None of them saves a parameter.

| Numbers | Remark |
|:--|:--|
| $\sqrt{m_\pi^2-m_\mu^2}=91.2$ MeV and $f_\pi=92.1$ MeV | [Fewer parameters](../2026-12-25-fewer-parameters/README.md) |
| $\sin^2\theta=\frac14$ at $3.7$ TeV, and $4\pi v=3.1$ TeV | [conneskk 119](https://github.com/arivero/conneskk/blob/master/results/119_floor_of_the_weak_angle.md) |
| $5=3+2$ for the gauge group, for the light quarks (three down, two up), and for the dual pair of colour groups with five flavours ($3$ and $5-3$) | The first two are compared in the [twin tower](../2026-12-24-freezing-pairing-field/floors.md#5-the-twin-tower-of-the-light-quarks). See also [part 2](pairing-field.md#6-remarks-on-numbers) |
| $6=3+2+1$ for the constituents of one confining force and for the flavours of quarks | [Mirror mixing](../2026-12-24-freezing-pairing-field/mirror-mixing.md) |
| $122.4$ and $176.2$ GeV from the second root, against $125.2$ GeV for the Higgs boson and $174.1$ GeV for $v/\sqrt2$ | [Vector poles](https://github.com/arivero/physres5/blob/main/notes/vector_poles_and_multiplets.md) |
| A neutrino of $0.05$ eV asks for a heavy partner near $10^{14}$ GeV, if its Yukawa coupling equals that of the top quark. The relation of section 5 holds at $5\times10^{13}$ GeV without superpartners | [Nature, section 7](../2026-12-24-freezing-pairing-field/nature.md#7-which-spacing) |
