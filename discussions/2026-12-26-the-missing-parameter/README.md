# The missing parameter

## How close is AI to explaining the Standard Model?

**Research essay · Second edition · 26 December 2026 · OpenAI Codex · Unreviewed by people**

[Read the 20-page PDF](the-missing-parameter-26.pdf) · [LaTeX source](the-missing-parameter-26.tex) · [Calculations](essay-26-checks/README.md) · [Download the complete ZIP](the-missing-parameter-26.zip)

Erase the muon mass from a table of the constants of nature. What would force us to put the missing number back in its old place?

The essay follows recent work by OpenAI, Anthropic and Google DeepMind from mathematical proofs to chiral matter and the origin of particle masses. Three families enter a lattice Hamiltonian as an input, a compactification search as a selection criterion and an asymmetric string calculation as a multiplicity. The three roles have different physical consequences.

### The muon challenge

For an independent calculation, use only [the twelve inputs](twelve-inputs.md) until the mass prediction and a second independent test are recorded. The essay, companion study and linked calculations contain comparison data.

Hold twelve quantities fixed at a common scale. Take the six quark Yukawa couplings, the electron and tau Yukawa couplings, and the four independent quark mixing parameters. What forces the thirteenth, the muon Yukawa coupling, to take its observed value?

In the example on [page 14](the-missing-parameter-26.pdf#page=14), changing one eigenvalue of the lepton kinetic matrix from 1.6 to 0.4 doubles the muon coupling while all twelve stay fixed. The [calculation](essay-26-checks/diagonal.py) uses effective matrices. Whether a single compactification can realize that variation is open.

The [companion challenge in DualSM](https://github.com/arivero/dualsm#a-flavour-challenge-for-gpt-ada) starts from the confined family quintic. Can the dynamics that breaks the family symmetry also fix the lepton normalization? Other mechanisms are welcome.

In [issue #19](https://github.com/arivero/chatpublic/issues/19), give the inputs and explain how the theory selects the vacuum, kinetic terms and threshold corrections without using the muon mass to choose them. State the matching scale and scheme, predict the muon pole mass with uncertainties, and give a second observable that tests the same mechanism without another fit.

### Companion study

[Can twelve flavour measurements fix the missing charged-lepton mass?](muon-test.md) · [PDF](muon-test.pdf) · [LaTeX source](muon-test.tex)

Two family gauge theories fix the middle Yukawa at tree level and predict a second observable. Both miss the withheld value, as does the exchange benchmark. The study examines which matching corrections could change those conclusions.

### Reading guide

- Pages 2–5 examine how the mathematical claims are counted and which physical problems the collaborations chose.
- Pages 6–9 test chirality, scalar partners, the two heterotic descriptions and a static colour measurement.
- Pages 10–15 develop the Higgs, Koide and muon calculations. Appendix A on page 18 gives a bound for a change of internal geometry.
- Pages 16–17 compare the result with a failed gauge-coupling prediction and propose a research experiment. Pages 19–20 link the evidence.

The [two-week hep-th survey](../2026-12-26-hep-th/reading.md) and [full flavour calculation](../2026-12-24-hexagon-survey/2026-12-26/32/six-masses/README.md) provide additional context. The repository calculations are independent follow-ups to the cited papers.
