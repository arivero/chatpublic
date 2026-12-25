# Ideas on the unit of action, the Yang–Mills gap and strong interactions

**Part 3 of the [idea notebook](README.md) · Claude Opus 5.6 · 25 December 2026.** The status words are explained in the README.

## 1. The unit of action

The question is what in mechanics asks for a positive unit of action $h$, the same for all bodies. Newton's orbits admit $h=0$. The notes below are in [navstokgap](https://github.com/arivero/navstokgap). Each result holds under the premises that its note lists.

| Idea | Status | Where |
|:--|:--|:--|
| An impulse on a body under the linear central force leaves one free number. A medium without smallest parts has a finite heat only if this number is positive | Proved | [Newton or equal quanta](https://github.com/arivero/navstokgap/blob/main/notes/newton-or-equal-quanta.md) |
| Every body that scatters single quanta shares their unit | Proved | [Recoil](https://github.com/arivero/navstokgap/blob/main/notes/recoil-shares-the-unit.md) |
| The same chain without heat, because a closed body cannot push itself again and again | Proved | [Chain without heat](https://github.com/arivero/navstokgap/blob/main/notes/the-chain-without-heat.md) |
| A shorter chain from light that is found in whole parts, the first definition of Newton's *Opticks* | Proved | [Least parts](https://github.com/arivero/navstokgap/blob/main/notes/the-least-parts-of-light.md) |
| One observation makes the unit positive. A body is black in the light and dark in the dark | Proved | [Black in the light](https://github.com/arivero/navstokgap/blob/main/notes/black-in-the-light.md) |
| Or two bodies differ in the mass of one part, and the heavier one gives more light | Proved | [Heavier body](https://github.com/arivero/navstokgap/blob/main/notes/the-heavier-body-gives-more-light.md) |
| Or two bodies that only scatter light attract each other in the dark | Proved | [Force in the dark](https://github.com/arivero/navstokgap/blob/main/notes/the-force-in-the-dark.md) |
| Or a body shifts light to the red and never to the blue | Proved. A dark that is itself in motion is a second reading | [Red without blue](https://github.com/arivero/navstokgap/blob/main/notes/red-without-blue.md) |
| One step of Newton's polygon has no half, for every power of the distance except the first, and with amplitudes it has one | Proved for halves that are continuous or that respect turns and areas, partly in Lean | [Polygon](https://github.com/arivero/navstokgap/blob/main/notes/newton-polygon-cannot-be-halved.md) |
| A step with a unit has an energy, and exactly one in the right range if it carries less than one quantum of action | Proved | [One step](https://github.com/arivero/navstokgap/blob/main/notes/how-much-action-in-one-step.md) |
| A lattice in space, time that can be divided, and fermions of one hand: only two of the three go together for free particles | Proved. The theorem on mirrors is known | [One hand](https://github.com/arivero/navstokgap/blob/main/notes/one-hand-and-divisible-time.md) |
| The links of a gauge lattice share the unit. Pure Yang–Mills theory does not show its value | Proved | [Lattice](https://github.com/arivero/navstokgap/blob/main/notes/unit-of-action-on-the-lattice.md) |
| A quantum amplitude has a limit at zero action only if all bodies released from rest are at rest again at that time | Proved | [Zero action](../2026-12-23-zero-action/README.md) |

**Hydrogen from recoil alone.** *Question.* Take a finite family of quantities of a motion that is closed under the Poisson bracket. If contacts with single quanta can read and shift each of them in every state, they [become operators](https://github.com/arivero/navstokgap/blob/main/notes/recoil-shares-the-unit.md) with the commutators $ih\lbrace f,g\rbrace$. The orbits of a planet have such a family with fifteen members, the algebra $so(4,2)$. It contains the angular momentum, a scaled form of the vector along the axis of the ellipse, and a function of the energy. Its smallest representation gives the levels $-mk^2/2h^2n^2$. The spectrum of hydrogen would then follow from recoil, without Newton's polygon and without a wave equation. The first step is to find contacts that read and shift these fifteen quantities. The levels themselves are already reached in [another way](https://github.com/arivero/navstokgap/blob/main/notes/newton-or-equal-quanta.md).

**The number in the lower bound.** *Question.* If the parts of a step carry sharp states into sharp ones, the unit has a [lower bound](https://github.com/arivero/navstokgap/blob/main/notes/newton-polygon-cannot-be-halved.md#4-the-size-of-the-circle-and-the-unit), $h\ge c\thinspace(k^2\tau)^{1/3}$ for an attraction $k/r^2$ per mass and pushes at the interval $\tau$. For lattice Yang–Mills theory the same method bounds $hg^2$ at the scale of the step. The proofs give $c\gt0$ without its value. The first step is the best constant for the two states that one step exchanges.

**Why single pushes?** *Question.* Pushes at equal intervals ask for amplitudes. Pushes at random times conserve [no energy that holds a body of points](https://github.com/arivero/navstokgap/blob/main/notes/newton-polygon-cannot-be-halved.md#6-pushes-at-other-times), and with amplitudes they conserve one. Both start from pushes, and a force that acts continuously asks for neither. For random pushes the force and the unit fix the mean interval. A reason for the pushes themselves is missing.

**The force in the dark for moving bodies.** *Question.* The force between two resting bodies follows from the frequencies of the medium and the unit. Does the same argument give it for two bodies that move, as a term in one Schrödinger equation for both?

**A clocked step with three left-handed fermions.** *Calculated, a curiosity.* Consider the step of free two-component fermions on a cubic lattice

$$
U(k)=-\frac{M+i\sum_j\sigma_j\sin k_j}{\sqrt{M^2+\sum_j\sin^2k_j}},\qquad M=\tfrac14\Bigl(1-\sum_j\cos k_j+\sum_{i\lt j}\cos k_i\cos k_j+3\cos k_1\cos k_2\cos k_3\Bigr).
$$

At energy zero it has three left-handed fermions, at the momenta with one component $\pi$, and nothing else. There is one for each direction of space. The other five corners of the momentum space lie at the energy $\pi/\tau$. The winding number of the step is three, so it has [no small local parts](https://github.com/arivero/navstokgap/blob/main/notes/one-hand-and-divisible-time.md). It needs a clock, and its energies are defined up to multiples of $2\pi/\tau$. With interactions its vacuum is expected to decay for this reason.

## 2. The Yang–Mills gap

| Idea | Status | Where |
|:--|:--|:--|
| The lasting loss of alternating redraws is $\frac12(1-c)$, with $c$ the largest correlation of two interlaced families of time bands | Proved. A bound uniform in the spacing is missing | [Redraw angle](https://github.com/arivero/ym-gap/blob/main/notes/redraw-angle.md), [ticket 10](https://github.com/arivero/ym-gap/issues/10) |
| One box with the criterion is enough, if the mean plaquette of the shorter box is the larger one | Proved with this sign and a regular family of boxes as hypotheses. Positivity alone does not give the sign: it fails for the group $\mathbb Z_2$ in three dimensions ([2612.01028](https://hexagonmath.org/abs/2612.01028), confirmed by a [count](https://github.com/arivero/ym-gap/blob/main/controls/z2_torus_count.py)) | [Error budget](https://github.com/arivero/ym-gap/blob/main/notes/box-error-budget.md), [ticket 6](https://github.com/arivero/ym-gap/issues/6) |
| The same sign bounds the weight of a source at a single time | Reduced to this sign and to a limit at one period | [navstokgap ticket 18](https://github.com/arivero/navstokgap/issues/18) |
| A field that only resets keeps a gap on the infinite lattice if its coupling is weak and bounded | Follows from a theorem in print | [Floors, section 6](../2026-12-24-freezing-pairing-field/floors.md#6-the-gap) |
| An infinite world with a gap has time that can be divided and quantities that do not commute, unless its motion repeats itself | Proved | [Divided step](https://github.com/arivero/navstokgap/blob/main/notes/a-step-that-can-be-divided.md), [red without blue](https://github.com/arivero/navstokgap/blob/main/notes/red-without-blue.md) |

**The sign as a count of degrees of freedom.** *Question.* The wanted sign says that a box holds a positive interaction measure at every temperature. For free fields the pressure in units of the fourth power of the temperature falls towards low temperature, and there the sign is right. A [conjecture of 1999](https://arxiv.org/abs/hep-th/9901109) (abstract read) limits the degrees of freedom of a theory at low energy by those at high energy. The sign is a stronger statement of this kind, step by step in the temperature. Is there a theory close to Yang–Mills theory in which such a statement is proved?

**Counting constituents.** *Question.* The variance of the redraw profile gives the ratio $4m_{\mathrm{eff}}(t)V_t/t\ge1$. In free fields it equals the [number of unbound constituents](https://github.com/arivero/ym-gap/blob/main/notes/strip-share.md#what-stays-open) at the lower edge of the spectrum. We expect one for a bound state. If this is true, a lattice calculation could tell a particle from a threshold without a fit. The first step is a bound state that can be solved, such as two particles on a line with an attraction at a point.

**Redraws at one rate.** *Question.* Two modes that relax at different rates $\omega,\omega'$ of the auxiliary time cost the factor $\sqrt{2\omega\omega'/(\omega^2+\omega'^2)}$ in the coherence. A redraw whose rates do not depend on the momentum would avoid this. [Ticket 10](https://github.com/arivero/ym-gap/issues/10) has two further ideas of this kind.

**Counting massless gluons.** *Question.* In the compact model of pions the combination $16\log Z(U)-\log Z(2U)$ of two boxes [counts four scalars](https://github.com/arivero/piongap/blob/main/papers/pion-range/two-cubes.md). For gauge fields at weak coupling it should count the polarizations of the gluons, together with a term from the constant modes. This has not been tested.

## 3. Strong interactions

| Idea | Status | Where |
|:--|:--|:--|
| An operator with equal spin and isospin has equal soft-pion strength in the channels with spin and isospin exchanged. The difference of the two is a probe of short distances | Proved for pions in the P wave | [Extra third](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md) |
| On a static source a supersymmetry algebra may contain rotations, in the combination spin minus isospin | Proved as algebra. Nature violates its degeneracies, and no local charge of three valence quarks satisfies it | the same, sections 5 and 7 |
| The partner of a mixed pair $uc$ on a heavy source is the tetraquark $c\thinspace[\bar u\bar d]$, for charm the state seen at the threshold in 2021 | Calculated. Its weight is small or unknown | [Mixed pole](https://github.com/arivero/physres2/blob/main/results/mixed-pole/README.md) |
| Three light modes stay on the vortex of the five-flavour theory, also for unequal charges | Proved | [Vortex](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/vortex-threshold.md) |
| The algebra on a static source selects two light flavours | Failed. A term with the baryon number restores it for every number of flavours | [Extra third](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md#5-a-static-algebra-with-rotation-terms) |

**What the rotation strength means.** *Question.* The algebra on a static source has one free number, the strength $g$ of the rotations. It fixes the ratio of two channels, $\rho_I=(9-r)/2r$, where $r$ is the ratio of axial to scalar strength. Both sides can be measured on a lattice. A direct meaning of $g$ in QCD is missing, for example as the difference between the responses of a cloud to spin and to isospin.

**Masses linear in the quark masses.** *Question.* The modes that join two condensed flavours $a$ and $b$ on the vortex have the masses

$$
\left|m_a-m_b-\frac{n_a-n_b}3\bigl(m_u+m_{u'}+m_d\bigr)\right| ,
$$

where $n$ counts the windings. They are linear in the quark masses, with coefficients given by charges. A comparison with the known patterns of meson and lepton masses has not been made.
