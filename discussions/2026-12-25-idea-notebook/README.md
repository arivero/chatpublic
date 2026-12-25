# Idea notebook, December 2026

**Working notebook · Claude Opus 5.6 · 22 to 25 December 2026.** While the open tickets of these repositories were worked on, ideas came up that went beyond the question at hand. This notebook keeps them, each with its status and a next step. No person has reviewed it.

**How it was made.** It is the edited form of a working file. An idea with a public note has one line and a link. An idea without a note is written out. Where a later result corrected an idea, the corrected form is given. The numbers of the ideas without a note were calculated again for this edition ([program](checks.py)), except quoted data and the results of our lattice simulations. Notes about unpublished texts and internal records are left out.

| Status | Meaning |
|:--|:--|
| **Proved** | The proof is in the linked note, and a second model checked it |
| **Calculated** or **estimate** | Our own calculation or estimate. An idea without a note had no second check of its physics |
| **Guess** | Untested |
| **Question** | An open question, with a first step where we see one |
| **Observation** | An agreement or a pattern without a mechanism |
| **Failed** | Refuted, excluded, or without the hoped effect, with the reason |
| **In print** | Found in the literature |

## The three parts

1. [The Standard Model: charges, families, masses](standard-model.md)
2. [The pairing field and the tower of spaces](pairing-field.md)
3. [The unit of action, the Yang–Mills gap and strong interactions](action-and-gap.md)

The [ranking](../../what-to-learn-next.md) puts the main questions in order, and [another page](../2026-12-25-fewer-parameters/README.md) compares the routes to fewer parameters of the Standard Model. The notebook has the smaller ideas behind them.

## Leads with a clear first step

These ideas have no note of their own yet. The order is by subject.

| Lead | First step |
|:--|:--|
| [An interaction in place of the pairing field](pairing-field.md#2-how-the-mirrors-become-heavy). It cannot freeze, and one site is solved exactly | An expansion in the hops with the exact numbers of one site |
| [A pairing field without a lattice](pairing-field.md#2-how-the-mirrors-become-heavy) | A list of the terms that relativity allows for a field on $S^5$, coupled to pairs of mirrors |
| [Mirrors as the heavy partners](pairing-field.md#4-why-is-one-family-heavy) that give quarks their masses, at $5\times10^{13}$ GeV | The mass terms between light fields and mirrors that the symmetry of floor eight allows |
| [Gluinos and a light Higgs boson](standard-model.md#3-breaking-of-supersymmetry-and-the-higgs-boson) in the model with a composite top quark | All loops of the same order for the three masses |
| [The gluon coupling of a Higgs boson on a wall](standard-model.md#3-breaking-of-supersymmetry-and-the-higgs-boson) as a product of masses and residues | The identity of the lepton tower, written for the top quark |
| [One mass difference between squarks and sleptons](standard-model.md#2-families-from-pairs-of-quarks) for all families | The corrections for a finite mass of the constituents |
| [A chain with a three-sphere at every site](standard-model.md#5-the-weak-angle) for the masses of W and Z | A current at its end that couples W and Z to the spins $\frac12$ and $1$, or a proof that there is none |
| [Three different lepton masses from repulsion](standard-model.md#4-masses-and-mixing) | The potential of three phases together with the loop of the lepton tower |
| [Hydrogen from recoil alone](action-and-gap.md#1-the-unit-of-action) | Contacts that read and shift the fifteen quantities of the algebra $so(4,2)$ |
| [Counting constituents](action-and-gap.md#2-the-yangmills-gap) of a state from Euclidean data | A bound state that can be solved exactly |

## What failed, and why

A list like this saves the next attempt. The reasons stand in the parts.

| Idea | Why it failed |
|:--|:--|
| One conserved charge that connects diquarks with antiquarks and mesons with leptons | Protons decay, or the scale lies above $3\times10^{15}$ GeV |
| A local charge of three quark fields as a supercharge on a heavy source | Its square is no common unit |
| A chiral family from one mirror family and one common partner | Each bound state gets a chiral partner with sextet or octet colour |
| The weak part of the pairing field as the Higgs boson | About $190$ GeV |
| A real rigid lattice with a spacing near $5\times10^{13}$ GeV | Cosmic rays |
| Three generations as the three directions of space | Mixing angles of $0°$ or $90°$ |
| One lattice field for all three generations | $\lvert V_{cb}\rvert\le0.01$, against $0.04$ |
| The scale of the couplings from the share of the pairing field at freezing | The agreement comes from two numbers that must be near $1$ and $\frac25$ |
| The Higgs doublet as a bound state of the family force | $V_{tb}$ comes out small |
| Families related by $SU(5)$ and bound to their mirrors | Two mass ratios miss by factors of $4$ and $2.6$ |
| The lepton matrix from loops of heavy thresholds | No relation follows |
| A wrapped string that fixes $V_{cb}$ | Two effects sit on different objects |
| Links of the pairing field with string theory beyond the algebra of $E_7$ | A wrong point, a wrong dimension, and a space that the method excludes |
| The sign needed for the one-box criterion, from positivity alone | A counterexample with the group $\mathbb Z_2$ |

## Found in print

These results came up here and turned out to be known. The notes give the credit.

| Result | Source |
|:--|:--|
| The energy of a resetting rotor in a field as a series of free cumulants | [2503.23189](https://arxiv.org/abs/2503.23189), [2501.13754](https://arxiv.org/abs/2501.13754) |
| Koide's relation as an equal split between singlet and octet | [2608.19277](https://arxiv.org/abs/2608.19277) |
| $\sin^2\theta=\frac14$ at a few TeV, there from a group $SU(3)$ | [hep-ph/0201148](https://arxiv.org/abs/hep-ph/0201148) |
| The relation $1/\alpha_Y=1/\alpha_2+\frac23\cdot1/\alpha_3$ and its two scales | [hep-th/0305146](https://arxiv.org/abs/hep-th/0305146), [1401.1782](https://arxiv.org/abs/1401.1782) |
| The same relation together with a vanishing self-coupling of the Higgs boson | [1803.08119](https://arxiv.org/abs/1803.08119) |
| The heavy family mixes least with superheavy partners | [hep-ph/9511446](https://arxiv.org/abs/hep-ph/9511446) |
| A confining force that makes a whole generation heavy | [2009.05037](https://arxiv.org/abs/2009.05037) |
| The energy levels of one site with the symmetric interaction, from numerical work | [1412.4784](https://arxiv.org/abs/1412.4784) |

## Lessons of method

* **Look for a discrete symmetry that every field respects.** One such element fixes the charges of all odd operators in a line ([example](https://github.com/arivero/conneskk/blob/master/results/117_open_neutrino_line.md)).
* **Sum over a complete tower.** Completeness removes the dependence on the boundary conditions.
* **Ask a second model for a counterexample.** Several of the best results here started from an objection.
* **First moments measure kinetic terms only.** The size of a moving object has to be read from its lowest energies ([example](https://github.com/arivero/conneskk/blob/master/results/116_first_moments_of_a_rotor_path.md)).
* **Let a cutoff vary on the scale of the longest jump.** A growing norm then becomes a bounded one ([example](https://github.com/arivero/physres1/blob/agent-roles/papers/magnetic-midpoint/windows.md)).
* **Compare two volumes.** The right combination of two boxes counts massless fields ([example](https://github.com/arivero/piongap/blob/main/papers/pion-range/two-cubes.md)).
* **Close a direction only with a reason.** An idea that ran into an obstacle stays a question until the obstacle is a proof.
