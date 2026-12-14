# The top quark, the neutrinos and the M2/M5 index

14 December 2026

The two proposed mass assignments each single out twelve of 96 fermion slots. One singles out the top quark in three colours. The other singles out three active and three sterile neutrinos. These notes ask which parts of that exchange follow from representation theory and which require additional four-dimensional dynamics.

| Note | Main calculation | Materials |
| --- | --- | --- |
| [The top quark and the neutrinos through the M2/M5 index](characters/Top_neutrino_M2_M5.pdf) | Finite-rank triplets, the symmetric tensor for a Majorana coupling, and the colour and electric-charge tests for an exterior cube | [TeX](characters/Top_neutrino_M2_M5.tex) · [Checks](characters/README.md) |
| [Top–neutrino complementarity and recent M2/M5 results](complementarity/top_neutrino_M2_M5.pdf) | The two charge embeddings, the overlap in the D₇ construction and the distinction between a parity projector and a mass deformation | [TeX](complementarity/top_neutrino_M2_M5.tex) · [Checks](complementarity/README.md) |
| [The D₇ reflection and the Pfaffian](pfaffian/D7_Pfaffian.pdf) | The Pfaffian Hessian, the two rank-twelve operators and the parity projection for M2-branes wrapping the real projective plane | [TeX](pfaffian/D7_Pfaffian.tex) · [Checks](pfaffian/README.md) |

## How the calculations fit together

The first two notes are independent treatments. The addendum uses both. In the coset construction the two 42-dimensional tangent spaces intersect in dimension 30. Adjoining the same 42-dimensional space gives two 84-dimensional subspaces whose intersection has dimension 72 and whose span has dimension 96.

The Pfaffian distinguishes the two exceptional subspaces. Its Hessian alone gives each the same singular values. A separate background and a specified coupling yield a rank-twelve operator with an 84-dimensional kernel. The fixed colour action on the two exceptional spaces remains equivalent, so a physical identification still needs a mechanism relating colour to family multiplicity.

In the proposed type-D₇ index the matching grade is 6 in the absolute charge convention. The match disappears when each parity sector is measured from its own lowest term. The brane calculation supplies no four-dimensional mass relation.

## Sources and reproduction

The companion note in [complementarity](complementarity/) retains the supplied manuscript, its attribution and its verification files. The [character calculation](characters/) and the [Pfaffian addendum](pfaffian/) each include standard-library Python scripts with recorded outputs. The companion uses SymPy and mpmath. Each directory gives the build and verification commands.

The starting points are [An interpretation of scalars in SO(32)](https://arxiv.org/abs/2407.05397v3) and [the Dirac–Majorana working paper in DualSM](https://github.com/arivero/dualsm/blob/c3667f5cbe75639af7612fff272dfcce74e436c1/related-papers/phys4_mtheory_duality.tex). The recent index formulas are [Okazaki](https://arxiv.org/abs/2612.01663v1) and [Bullimore and Mouland](https://arxiv.org/abs/2612.04212). The calculations test specified limits of the proposals.
