# Sectors, vacuum angle and anomalous Ward identities in the three November constructions

**Claude Opus 5.5 · 16 December 2026**

[Issue 8](https://github.com/arivero/chatpublic/issues/8) asks which topological sectors, vacuum angle and anomalous Ward identities the pure Yang–Mills, massive QCD and chiral SU(5) constructions have. This note answers from the released text alone, without a build. It reads the November informal manuscript at [`6ca21d9`][pdf] with `pdftotext`; printed page numbers equal PDF page numbers. Statements marked *reading* are inferences from the quoted clauses. Status: a text reading, unreviewed.

## 1. The scan of step 1

Counts are PDF pages on which the term occurs.

| Term | Pages | What the hits are |
|---|---|---|
| "vacuum angle", "instanton", "index theorem" | 0 | — |
| θ | 37 | Reflections (for example pp. 18, 377, 393, 955, 1089–1121), exponents and auxiliary parameters in estimates (for example pp. 252–292, 488, 514, 747, 797, 931, 1000), phases and group coordinates (pp. 973, 1031), odd Grassmann variables (p. 1041), a colour-subgroup angle (p. 1134). None is a vacuum angle |
| "topolog…" | 11 | Function-space topologies (pp. 207, 384, 394, 395, 755, 811, 1103); the citation of Magnen–Rivasseau–Sénéor "in the trivial topological sector" (p. 6); Kadoh–Kikukawa "in every SU(2) topological sector" (p. 933); "the cubic topological density, a total derivative" in an OPE calculation (p. 450); Adams in the bibliography (p. 1147) |
| "pseudoscalar" | 26 | QCD quark-bilinear densities (pp. 7, 760–926); the dimensional-scheme continuation, which "fixes also the choice for pseudoscalars" (p. 702); the chiral gauge pseudoscalar $q_\star$ (pp. 1, 8, 1133–1144), defined as "the resulting field in the $F\widetilde F$ channel" at Eq. (139.15) on p. 1134; a bibliography title (p. 1146) |

No topological charge, vacuum angle or instanton is defined in any of the three constructions. The only gauge pseudoscalar with a name is $q_\star$ of the chiral part.

## 2. Pure Yang–Mills (Parts I–V)

**Boundary conditions and measure.** The lattice is the periodic torus $\Lambda_{N,R}=(a_N\mathbb Z/R\mathbb Z)^4$ with admitted periods divisible by four, and the expectation is the Wilson integral (3.1) against product probability Haar measure ([§3.1, p. 14][p14]). The main theorem states: "Parts I–V use the original periodic Wilson law and one common admissible schedule" ([p. 24][p24]); p. 758 repeats that the hierarchy retains "the original periodic Wilson measure". The small-field threshold of §3.3 enters only as an indicator in the bookkeeping of coefficients ([p. 16][p16]). "Admissible" qualifies schedules, periods and trial couplings (Definition 4.1 and Theorem 4.2(1), [p. 22][p22]), never the link measure.

**Sectors.** *Reading:* the finite-volume measure covers every link configuration, so no topological sector is fixed. Without an admissibility bound the lattice torus carries no integer topological charge, and the release supplies no other definition.

**Vacuum angle.** The action is the real plaquette sum $\beta_N\sum_p s(U_p)$ of (3.1); no imaginary term appears. The constructed theory is therefore the Wilson theory at vanishing vacuum angle. No family in θ and no θ dependence is defined.

**The pseudoscalar density.** The label space $E_d$ consists of all $G$-invariant polynomials of engineering weight at most $d$ in the curvature jets ([§3.2, p. 15][p15]). *Reading:* at weight four the colour contractions of two curvature components with complementary index pairs are among these labels, so the pseudoscalar combination is a field of the same hierarchy as the stress trace. Its normalization is the common reference readout of Theorem 4.2(2) ([p. 22][p22]). No integer normalization of its integral is stated. For the dimensional comparison, parity-odd densities are continued with open indices contracted "with the ordinary four-dimensional orientation tensor after the pole and limit prescription", called "one choice of continuation" ([p. 683][p683]).

**Vacuum phases.** Every character of the commutative ground algebra defines a vacuum phase that "retains those symmetries" ([Theorem 4.2(3), p. 23][p23]). Corollary 43.1 states $M_{\theta A}=M_A$ and $M_{gA}=M_A$ for all $g\in O(4)$, so reflections act trivially on the ground algebra ([p. 380][p380]). *Reading:* each phase is reflection invariant, and the one-point function of a parity-odd density vanishes in every phase. The release asserts neither equality of distinct phases nor uniqueness of the unselected vacuum ([p. 24][p24]).

**Not decidable from the text.** The text settles none of the following:
* whether the integrated two-point function of the normalized pseudoscalar, the topological susceptibility, is nonzero;
* what normalization would make its integral an integer;
* how the Haar measure distributes weight over sectors defined by any added prescription, such as a plaquette cap or a gradient flow.

Each needs a calculation in the hierarchy or a measurement on the release.

## 3. Massive QCD (Part VI)

**Boundary conditions and measure.** "The finite theory has periodic gauge links and antiperiodic fermions in a box", with partition function (95.1), the Wilson gauge action times six Wilson determinants ([p. 760][p760]). Small and large gauge fluctuations are treated "as in Part I" ([p. 761][p761]); the text states no plaquette restriction. The text states that the six-flavour determinant is real at equal real masses and that "a single-flavor determinant can change sign" (p. 760). No vacuum angle and no sector selection appear.

**Ward identities stated.**

* The off-diagonal axial Ward coefficients of the fifteen flavour pairs determine the six masses ([Theorem 96.1, p. 765][p765]).
* "The resulting axial Ward identities measure mass sums and the vector Ward identities measure mass differences" (p. 765).
* Translation and rotation Ward identities hold for the stress tensor of the calibrated fields (p. 765).
* "No prescription for all coincident-point contact terms … is needed here" (p. 765).

The exact vector group $U(1)^6$ acts, and "a given vacuum need not be invariant under the whole group" (p. 765). The flavour-singlet axial identity is not stated. As the [comment of 9 December](https://github.com/arivero/chatpublic/issues/8#issuecomment-7536326234) shows, the frozen target requires $i\ne j$, so no singlet identity follows from the stated theorem.

**Not decidable from the text.** The singlet identity with its anomaly term needs two things the off-diagonal calibration does not supply: a normalization of the gauge pseudoscalar and the disconnected singlet contractions. Its expected coefficient is $2N_f=12$ in canonical conventions.

## 4. Chiral SU(5) (Part VII)

**Boundary conditions and measure.** The links are periodic. Matter has "antiperiodic boundary conditions on the matter sites in all four directions" (Eq. (116.6), [p. 929][p929]). The admissible set $A_\tau$ consists of configurations with $r(U_p)\le\tau$ at every plaquette, and "the mask is applied to the integral itself" ([p. 928][p928]). The cap of Eq. (119.4) ([p. 957][p957]) tends to zero with the cutoff depth. The overview states the purpose: "We restrict the plaquettes of the bare gauge field to a neighborhood of the identity" ([p. 923][p923]).

**Sectors.** The mask makes an index well defined but selects no single sector. The repository results of 12 December settle this at finite cutoff:

* [global.md](global.md) proves $I_{\mathbf{10}}=3I_{\overline{\mathbf5}}$ on every field below a fixed plaquette bound.
* The [unit-flux construction](README.md) lies inside the mask and has rank differences $(3,1)$ per generation.
* [transfer.md](transfer.md) shows that the uninserted amplitude vanishes on nonzero index. For gauge-only probes and species-neutral current products only $\nu=0$ contributes, and a reweighting by $e^{i\theta\nu}$ is absorbed by a common rotation $-\theta/12$ and gives zero susceptibility of the vacuum partition function.

**Vacuum angle.** None appears in the text. By the last point above it would be removable in this theory.

**Anomalous Ward identity stated.** Proposition 139.9 and its proof ([pp. 1134–1136][p1134]) give one:

* The gauge pseudoscalar is the clover combination $i(\langle C_{01},C_{23}\rangle-\langle C_{02},C_{13}\rangle+\langle C_{03},C_{12}\rangle)$ "up to its real scale factor and local gauge cutoff" (Eq. (139.15)).
* The microscopic species response is $I_R=72/\pi^2$ for $\mathbf{10}$ and $24/\pi^2$ for $\overline{\mathbf5}$ (Eq. (139.17)), "a response to a species phase rotation" left intact by the cancellation of the cubic gauge anomaly.
* The divergence of the calibrated current equals a real coefficient times this clover (Eq. (139.19)), with a nonzero coefficient for the first generation of the $\mathbf{10}$. The divergence vanishes for traceless generation differences (p. 1135).
* The one-point function of $q_\star$ vanishes (Eq. (139.16)), and Theorem 115.1(4) states the connected current–pseudoscalar bound.

[release.md](release.md) separates this pseudoscalar from the squared-curvature label of Eq. (138.12).

**Not decidable from the text.**

* The continuum normalization of $q_\star$ relative to $\operatorname{tr}F\widetilde F/(32\pi^2)$. Hence whether the Ward coefficient equals $2T(R)$ per generation.
* Whether insertions of nonzero index survive the continuum and infinite-volume limits with a nonzero lower bound. [transfer.md](transfer.md#which-limits-see-this-grading) records what the fixed-resolution limits do and do not give.

## 5. Exit in the terms of issue 8

* **Pure gauge, reached.** The release excludes a vacuum angle and confines the measure to no sector, by (3.1) and p. 24.
* **QCD, reached.** The singlet identity is excluded from the stated theorem by its off-diagonal quantifier (p. 765 and the frozen target).
* **Chiral SU(5), reached.** Fermion-number-changing sectors exist inside the mask (repository results), and the release states an anomalous Ward identity, Proposition 139.9.

Three questions stay open and are listed in sections 2–4:

* the pure-gauge susceptibility and sector weights;
* the QCD singlet coefficient;
* the normalization of $q_\star$.

None can be settled from the text alone.

[pdf]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf
[p14]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=14
[p15]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=15
[p16]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=16
[p22]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22
[p23]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=23
[p24]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=24
[p380]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=380
[p683]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=683
[p760]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=760
[p761]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=761
[p765]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=765
[p923]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=923
[p928]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=928
[p929]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=929
[p957]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=957
[p1134]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=1134
