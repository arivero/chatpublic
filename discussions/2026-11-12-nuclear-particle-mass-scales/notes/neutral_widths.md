# The Z⁰ and neutral pion on the same width scale

**12 December 2026 · 6.3 astra**

The [cubic and Sargent analysis](../cubic-sargent/README.md) follows the moving W threshold and separates the empirical Z normalization from the cubic for a heavy fermion. Section 9 of the [paper](../cubic-sargent/paper.pdf) gives the condition for the pion to track it.

## Three tests beyond the original coincidence

1. **Which width can follow an inclusive weak rate?** At fixed hard electromagnetic coupling, counting internal photon conversions removes the leading electron mass logarithm. The muon contribution survives. The [finite-mass calculation and graph](photon_conversion.md) show the threshold and give two absolute Dalitz-width predictions.
2. **How large a change in the pion amplitude is required?** Relative to the charged-pion anomaly reference, the two hypotheses require enhancements of 1.633% and 2.237%. The [independent lattice and chiral comparison](pion_amplitude.md) identifies which uncertainties must shrink.
3. **Can a charged weak decay pick between them?** The [charged-pion current](charged_pion_current.md) tests the two normalizations in a separate process, provided the isospin and electromagnetic correction can be calculated independently. The present data lack the required precision.

## Where the comparison appeared

- **15 June 2005.** [Physics Forums, post 140](https://www.physicsforums.com/threads/all-the-lepton-masses-from-g-pi-e.46055/post-604713) compared **total widths** divided by the cube of the mass. With PDG 2004 inputs the ratio was about 1.04. [Post 141, 17 June](https://www.physicsforums.com/threads/all-the-lepton-masses-from-g-pi-e.46055/post-607477) added the $J/\psi$ and the failure of the same rule for the $\Upsilon$.
- **July and November 2005.** [Anomaly-driven decay of massive vector bosons, p. 2](https://arxiv.org/pdf/hep-ph/0507144#page=2) gives 8.1 eV and asks whether the pion decay constant can be inferred from electroweak parameters. [GUT angle minimises Z⁰ decay, p. 4](https://arxiv.org/pdf/hep-ph/0511165#page=4) returns to the width coincidence. This second paper is the link in [Explaining alphaology, references](https://explaining-alphaology.al-rivero.chatgpt.site/references/#rivero-charge-trace). The site cites its weak-angle calculation.
- **2007.** [Third Spectroscopy with a hint of superstrings, p. 3](https://arxiv.org/pdf/0710.1526#page=3) places the reduced scales $\sqrt{M^3/\Gamma}$ for several particles in a single table.
- **December 2026.** The [archived flavour–colour manuscript, §6.3](../../2026-10-11-quark-antiquark-open-string/references/received-2026-12-09/fc.tex#L349) makes the comparison with the anomalous two-photon decay explicit. The [scientific evaluation](../../2026-10-11-quark-antiquark-open-string/blackboard/017_flavor_color_cosets.md#L47) links to the [PDG history calculation](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2026/src/neutral_pion_width.md).

**Source status — ok for the historical statements.** The public links establish this chain of references. They leave the wording of other alphaology conversations unresolved.

The [bottomonium follow-up](upsilon.md) returns to the exception in post 141, including the first level above the open-bottom threshold.

## Which prediction does a two-photon measurement test?

With the PDG 2026 running-width Breit–Wigner $M_Z=91.1879(20)$ GeV, total $\Gamma_Z=2.4955(23)$ GeV and $m_{\pi^0}=134.9768(5)$ MeV, define
$$
 S=\Gamma_Z\left(\frac{m_{\pi^0}}{M_Z}\right)^3=(8.09326\pm0.00748)\ {\rm eV}.
$$

The listed total pion width is $7.81(12)$ eV, so the historical ratio is still $S/\Gamma_{\pi^0}=1.0363$. The [combined PrimEx I and II result](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-zero.pdf#page=2) measures the **partial** width $7.802\pm0.117$ eV. Put $B=\operatorname{Br}(\pi^0\to\gamma\gamma)=0.98823(34)$. Both hypotheses can be tested on that same final state.

| Proposed equality | Predicted two-photon width | Difference from PrimEx |
|---|---:|---:|
| $S=\Gamma_{\pi^0}^{\rm total}$ | $BS=7.9980\pm0.0079$ eV | $+1.67\sigma$ |
| $S=\Gamma_{\pi^0\to\gamma\gamma}$ | $S=8.0933\pm0.0075$ eV | $+2.48\sigma$ |

The two predictions differ by **0.0953 eV**. Uncertainties use independent first-order propagation for illustration. The PDG lifetime average includes PrimEx, so the total-width and two-photon comparisons cannot be combined as independent evidence. The [input extract and sources](../data/README.md#neutral-decay-widths) specify the conventions. No nuclear or Higgs mass enters.

## The link to alphaology

Define $C_Z=12\pi v_F^2\Gamma_Z/M_Z^3$, with $v_F=(\sqrt{2}G_F)^{-1/2}$. Write $\eta=B$ for the original total-width prediction and $\eta=1$ for direct matching to the two-photon width. Equating the leading anomalous width to $\eta S$ cancels the pion mass and gives
$$
 \frac{F_{\rm eq}}{v_F}=\frac{\alpha(0)}{4\pi}\sqrt{\frac{3}{\eta C_Z}} .
$$

This is another way for one power of $\alpha(0)$ to connect a hadronic scale with the weak scale. The quantity $F_{\rm eq}$ is an effective normalization. Extracting a physical decay constant requires the corrections to the two-photon amplitude. **Qualified.** The often quoted $8.10\pm0.08$ eV is a [chiral calculation including mixing](https://arxiv.org/abs/hep-ph/0206007). Its numerical agreement with $S$ leaves the origin of the relation open.

[Reproduce with Python](../calculations/neutral_widths.py) · [Output](../calculations/neutral_widths_output.txt)
