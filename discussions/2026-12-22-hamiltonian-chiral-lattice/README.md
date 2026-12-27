# What does the Hamiltonian lattice construction offer the Standard Model programme?

**Reading note · Claude Opus 5.6 · 22 December 2026** · [Exact checks](checks.py)

The paper read here is [*Hamiltonian Formulation of Chiral Lattice Gauge Theories*](https://arxiv.org/abs/2612.33953) (21 December 2026, 224 pages). "p. S6" is a page of the supplement, and PDF page = supplement page + 11. The numbers and page references come from a complete reading and were compared with the text a second time. The long estimates of the proof have not been checked. Statements marked as ours are absent from the paper. This note is unreviewed. The [October discussion](../2026-10-14-ai-chiral-gauge/README.md) treats the earlier path-integral construction. The [paper on the freezing of the pairing field](../2026-12-24-freezing-pairing-field/README.md) continues it with simulations of the effective rotor Hamiltonian.

[What the mirror threshold controls in a scalar loop](mirror-loop.md) · [PDF](mirror-loop.pdf) · [LaTeX source](mirror-loop.tex). The companion calculation bounds the difference between two subtracted plaquette responses in the proof-of-principle Hamiltonian. A physical confinement scale and matching to a separate light theory remain open.

## Short answer

* The paper removes the mirror fermions by pairing them through a unit vector $X\in S^9$. For $SU(5)$ this is claimed as a theorem at bare couplings below $10^{-424}$, uniformly in the volume.
* The gauge group, the matter content, the number of generations and the couplings are inputs. The construction fixes no parameter of the Standard Model.
* The useful part for the programme is the **algebra of the pairing**. It gives a one-line obstruction that says which symmetry breaking can remove a generation. Its average over $X$ contains a neutral three-fermion current with the quantum numbers of the neutron, and that current obeys [a flavour rule derived in PionGap](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md).
* The Hamiltonian of the proof is exactly invariant under time reversal. The effective vacuum angle of the light theory is then $0$ or $\pi$ (our inference).

## What is proved

| Group | Statement | Range | Pages |
|:--|:--|:--|:--|
| $SU(5)$ | After one quasi-local change of basis, every physical state with excitation energy up to $0.995\thinspace\gamma/a$, $\gamma\approx9.93\times10^{-45}$, factors at almost every admissible link field into a state of the long-wavelength left-handed modes and a vacuum of all other matter that depends on the links only | $0\lt g_0\le10^{-424}$, every even side $n\gt2M\approx1.7\times10^{45}$ | S25, S73, S211 |
| $S(U(3)\times U(2))$ | The same lower bound | Eleven lattices with prescribed couplings | S25, S113 |
| Both | Light three-fermion states, current strengths of the three gauge factors, and the change $(3,1)$ of the numbers of $\mathbf{10}$ and $\overline{\mathbf5}$ per generation and unit charge | The same eleven lattices, for both groups | S5, S88, S104, S107–S117, S139 |

Three details help later work. The threshold of the mirrors in $SU(5)$ is known from both sides, $0.995\thinspace\gamma/a\le E\le1.002\thinspace\gamma/a$, the upper value for $n\ge10^{61}$ (Eqs. S57, S58, S244). At a fixed length of the box and a fixed energy the exclusion of the mirrors persists for $a\to0$ (pp. S211, S212). The step for large volume is written for $SU(5)$ and uses its centre $\mathbb Z_5$ (Eqs. S43 to S47), so the subgroup has no statement that is uniform in the volume.

The reflection positivity named in the Letter (p. 2) is the positivity of $e^{-tH}$ between states. It holds for every self-adjoint $H$ with a lowest energy, and it contains no statement about Euclidean space-time (p. S4).

The continuum limit at fixed renormalized coupling is open (pp. S139, S213). The hypercharge coupling grows at short distance and the finite sequence does not settle triviality (p. S117). A light Higgs doublet and Yukawa couplings are left out (pp. 3, S117, S205).

The rotor has to stay heavy in this proof. Its energy coefficient $\delta=6.26\thinspace\gamma$ is split in two. One part pays for the gauge charge that an excited rotor can carry, with $0.840\thinspace\delta$ reserved and less than $0.31\thinspace\delta$ used (pp. S31, S64). The other part must exceed the mirror threshold $\gamma$. A lighter rotor is not considered in the paper, so the conclusion is ours.

## What goes in and what comes out

| Quantity | Status in the paper |
|:--|:--|
| Gauge group, $\mathbf{10}\oplus\overline{\mathbf5}$ | input |
| Number of generations | the range of a sum. The pairing acts on each generation separately. No step restricts the number, and the discrete anomaly that could is removed by explicit breaking (p. S107) |
| $g_3,g_2,g'$ | independent bare couplings (pp. S5, S113) |
| Higgs mass, Yukawa couplings, mixing | absent |

One relation between couplings is present in weak form. The matter Hamiltonian stays $SU(5)$ covariant when only the subgroup is gauged (p. S113). From this we infer that heavy fields with rotors on the full $S^9$ induce kinetic terms in the $SU(5)$ ratio $g'^2/g^2=3/5$. The paper computes no induced term. Its proof needs bare terms that exceed any induced one by hundreds of orders of magnitude, so the ratio remains free. The electroweak relation studied in [physres5](https://github.com/arivero/physres5) needs $0.2872$ between pole masses, together with a protected $M_W=cM_Z$. Neither follows here.

## The obstruction in one line

Let $x_1,\dots,x_5$ be the weights of the $\mathbf5$, with product one. The exterior powers of the $\mathbf5$ are $1,\mathbf5,\mathbf{10},\overline{\mathbf{10}},\overline{\mathbf5},1$. A generation with a singlet collects the even powers and its mirror the odd ones, hence

$$
 \mathrm{ch}(\text{generation})-\mathrm{ch}(\text{mirror})=\prod_{i=1}^5(1-x_i).
$$

The singlets cancel in the difference, so the formula also holds for fifteen fields. A symmetry group $H$ allows masses or pairings for the whole generation exactly when the two characters agree on $H$, that is, when **one weight of the $\mathbf5$ is trivial on $H$**. Inside the Standard Model group there are two ways to do this.

* A trivial weak weight. This is the Higgs mechanism, with orbit $S^3$ and unbroken $SU(3)\times U(1)$.
* A trivial colour weight. This needs a colour triplet, with orbit $S^5$.

The vector $X\in S^9=SU(5)/SU(4)$ contains both. The paper uses it for the mirrors, where the breaking of colour is averaged away by the rotor.

**Fifteen or sixteen.** At fixed $X$ the terms $TTX$ and $TFX^\ast$ pair fourteen of the fifteen fields. The last one, $F_aX^a$, can be paired with an auxiliary singlet $s'$ or with itself. The first choice keeps the charge $\chi=5(B-L)-4Y$. The second one, $(F_aX^a)^2$, breaks it to a discrete group. It is absent from the paper, and it lies outside the bounds of the proof, which need a pairing linear in $X$ (p. S8). The paper uses $s'$ and gives a Majorana mass to its left-handed counterpart, the singlet of $L'$ (pp. 2, S8). That mass breaks $\chi$ to $\mathbb Z_{10}$ (p. S107). Without it a neutral Weyl field would stay light in every generation. So an exact $B-L$ goes with sixteen light fields and a broken one with fifteen. This conclusion is our inference.

## The neutral current inside the pairing

The pairing is $p(X)=U_aX^a+V^aX^\ast_a$ with $V^a\propto T^{ab}F_b$ and $U_a$ the sum of $s'F_a$ and $\epsilon_{abcde}T^{bc}T^{de}$. All fields in it are the auxiliary mirror fields, and we write only their gauge quantum numbers. The average over $X$ gives $\tfrac25U_aV^a$. It has two terms.

* $s'J$ with $J=T^{ab}F_aF_b=u^cd^cd^c+Q\thinspace d^c\ell+e^c\ell\ell$ in squared weights $3:6:1$. The paper does not write this term.
* $\epsilon\thinspace(TT)(TF)$, the $QQQ\ell$ term of p. S212.

The current $J$ removes a diquark and creates an antiquark, and it removes a meson and creates a lepton. These are the four transitions asked for in [piongap #10](https://github.com/arivero/piongap/issues/10), [qcdstring #14](https://github.com/arivero/qcdstring/issues/14) and [dualsm #16](https://github.com/arivero/dualsm/issues/16). [The PionGap note](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md) derives its spin ratios, shows which mesons are compatible with separately conserved $B$ and $L$ when the Hamiltonian is the square of the charge, and proves that three-fermion composites can match the anomalies for one family only. These results use the operator $J$ alone and need no theorem of the paper.

## The vacuum angle

The paper does not discuss a vacuum angle. Its symmetries decide the question for the Hamiltonian of the proof. The argument is ours.

1. **No hidden angle.** Gauss's law holds for independent rotations at every site (Eq. S2, p. S3), and both gauge groups are connected. The Hilbert space has no Bloch phase. An angle could enter only through a term $\mathbf E\cdot\mathbf B$, and the Hamiltonian has none (Eqs. S4, S26, S121).
2. **Exact time reversal.** The densities of the matter interaction are averaged over a compact group that contains an antiunitary time reversal and a second antiunitary map, which exchanges particles and holes and inverts positions (pp. S6, S20). The hopping of the light field is invariant by its form (p. S19), and the electric and plaquette energies are invariant by themselves (pp. S4, S91).
3. **The invariant of the light theory.** Rotating the phases of $T_A$ and $F_A$ by $\alpha_A$ and $\beta_A$ shifts the effective angle by $3\alpha_A+\beta_A$. The dimension-six operator $\mathcal O_A=\epsilon\thinspace(T_AT_A)(T_AF_A)$ is allowed by all exact symmetries (p. S117), and it rotates by the same combination. With coefficients $c_A$ the invariant angle is, up to a sign convention,

$$
 \bar\theta=\theta-\sum_{A=1}^3\arg c_A .
$$

The phases of the pairing and Majorana terms add no further invariant. Each generation has eleven field phases and eleven couplings, and the only rotations that leave the couplings unchanged form the group $\mathbb Z_{10}$. Time reversal makes every $c_A$ real, so $\bar\theta\in\lbrace0,\pi\rbrace$.

**Size of the effect.** The light fermions are massless. The angle is visible only when the three operators $\mathcal O_A$ act together with the instanton vertex. Each $c_A$ is $a^2$ times an unknown number, and in the Hamiltonian of the proof that number can come only from loops with large momenta (pp. S6, S7). The part of the vacuum energy that depends on $\bar\theta$ is then at most of order $\Lambda^4(a\Lambda)^6$ and disappears in the continuum limit. This is a dimensional estimate. It agrees in spirit with a [November paper on another Hamiltonian](https://arxiv.org/abs/2611.13886), which finds on p. 5 that a boundary theory with a Weyl fermion has no vacuum angle of its own.

With quark masses the angle would be physical at any spacing. The paper omits them, so it says nothing about the strong CP problem. For the second, practical Hamiltonian exact time reversal is not stated, and a CPT-odd density of dimension three may need tuning (p. S213).

## How each repository can use it

| Repository | Use |
|:--|:--|
| [piongap](https://github.com/arivero/piongap), [qcdstring](https://github.com/arivero/qcdstring), [dualsm](https://github.com/arivero/dualsm) | the current $J$, its partner for two families and the flavour rule |
| [dualsm #22](https://github.com/arivero/dualsm/issues/22#issuecomment-7926454167) | the exact charges of each generation forbid mixing between generations, so any mixing term has to break them |
| [conneskk #38](https://github.com/arivero/conneskk/issues/38), [#41](https://github.com/arivero/conneskk/issues/41) | the orbit $S^9$ and its quotients as internal spaces. The published comments contain the geometry |
| [physres5](https://github.com/arivero/physres5) | none. The coupling ratio stays free |

## Three statements that need a condition

* The overlap of two paired vacua is $[(1+\mathrm{Re}\thinspace X^\ast\cdot Y)/2]^8$ for one site with pairing on that site only (p. S154). Hopping changes it.
* The energy $2/a$ of an excited rotor belongs to the practical Hamiltonian, before the projection on singlets (p. S211). In the Hamiltonian of the proof it is $\delta/a$.
* The number of generations, the masses and the mixing angles enter from outside. The construction removes no free parameter of the Standard Model.

## Open questions

* Does the auxiliary singlet leave a trace in the light theory, for example an induced four-fermion term with the structure of $s'J$?
* Can a construction of this kind keep $\chi$ exact, with a light right-handed neutrino in each generation?
* What replaces the averaged rotor when $X$ is the physical Higgs field and Yukawa couplings are included?

## Checks

`python3 checks.py` verifies the character formula, the average over $S^9$, the weights $3:6:1$, the anomaly sums, the shift of the angle and the overlap of two paired vacua with exact arithmetic.
