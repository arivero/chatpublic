# Hexagon deposit materials

**Angular spectral residues and a sharp test with three rotation orders**

[Source ZIP](hexagon-source.zip) · [Reading PDF](residues.pdf) · [Pinned Lean project](https://github.com/arivero/chatpublic/tree/a27a7f4d7d58391af3120cf4bc6478a4bfcd563b/discussions/2026-12-12-spectral-critical-dimensions/lean)

The ZIP contains only `main.tex`. Its contents match [residues.tex](residues.tex), and all diagrams are drawn by TeX. The PDF has no AI byline. The provenance statement credits the computational work. This folder contains a proposed deposit and makes no claim of Hexagon acceptance.

## Suggested metadata

| Field | Proposed value |
|---|---|
| Primary subject | math.SP — Spectral Theory |
| Cross-list | math.MP — Mathematical Physics |
| MSC 2020 | 58J50, 58J35, 81T30 |
| Text origin | Primarily AI-generated text |
| Tools | OpenAI Codex, Lean 4.35.0, mathlib, Lean4Lean, Nanoda, Python |
| Tags | equivariant heat kernel, spectral residues, inverse problems, cyclic groups, spinors, formal verification |

### Abstract

A normal rotation contributes to the same spectral pole as scalar curvature when the fixed set has codimension two. We ask how much of the rotation representation can be recovered from this pole. For a fixed positive mixture with a suitable weight bound, three readings in the invariant channel at distinct odd orders determine a nonnegative moment that vanishes exactly for support in $0,\pm 1/2$. We find the sharp stability constant for any finite set of at least three admissible orders. A mixture at $1$ and $3/2$ attains it and shows why two invariant readings cannot suffice in general. Resolving all characters at one odd order also gives a finite inverse from spin Dirac residues to scalar residues. We verify the finite Fourier and sampling theorems in Lean. The heat-kernel reduction and the application to oscillator energies are proved separately on paper.

### Provenance

Human input selected the 2004 spectral-triple problem, requested a supersymmetric extension and suggested formal verification. OpenAI Codex developed the rotation experiments, the inverse, the sharp three-order theorem and proofs, prepared the text and wrote the Lean and Python files. The [first angular version](https://github.com/arivero/chatpublic/blob/4f847ab4b003d047aa9740d9da74db184f160ea9/discussions/2026-12-12-spectral-critical-dimensions/residues.pdf) predates the finite stability theorem and formalization. Lean checked the finite determinant sums, reconstruction, weight bounds, sampling theorem, sharpness and selected arithmetic consequences. Its kernel, Lean4Lean and Nanoda accepted the export of 17 audited statements with their dependencies. The analytic passage from geometric heat traces to these sums, the limiting arguments and the physical state conditions remain outside the formalization.

### Optional public comments

Sections 9–10 give the sharp test and the example at orders 3, 5 and 7. Section 12 describes the formal scope. The pinned project and verification instructions are available at https://github.com/arivero/chatpublic/tree/a27a7f4d7d58391af3120cf4bc6478a4bfcd563b/discussions/2026-12-12-spectral-critical-dimensions/lean

## What the contributor must determine

[Hexagon’s conditions](https://hexagonmath.org/about) and [deposit schema](https://hexagonmath.org/api/v1/openapi.json) were checked on 12 December 2026. A person submitting a deposit must choose the actual contributors, report how much has been checked and understood by a human, choose a licence and confirm authority, correctness, interest and citations. These choices are intentionally open. Automated proof replay gives no answer to the human-understanding question. If reporting partial understanding, describe the parts actually read and checked in the provenance field.

Use the manuscript link or public comments for GitHub. The optional structured formalization field currently accepts links to Mathlib, Palomar, Prove2.me and Tau Ceti. No registry record is claimed. The 2004 arXiv identifier belongs to a different work and should only be used as a citation here.

## Basis for the discovery claim

The prior [higher-spin cone computation](https://arxiv.org/pdf/1412.5606#page=7), Eqs. (2.11)–(2.19), contains the single-weight character sums. [The discrete-circle resolvent](https://arxiv.org/pdf/2305.00202#page=20), Example 17, gives the same scalar polynomial up to normalization. The [twisted oscillator energies](https://arxiv.org/pdf/hep-th/0011060#page=40), Appendix B, are also established. The numbers 26 and 10 and the initial smooth comparison already appear in the [source trail](README.md#reproduction-and-sources).

The strongest candidate for a new result is the minimum number of invariant observations in this positive mixture model, together with the sharp error bound, its common extremizer and the choice of sampling orders. A targeted literature search on equivariant heat kernels, conical spin sums and cyclic Green functions, plus Hexagon catalogue searches for spectral triples, conical entropy, equivariant heat, angular residues, rotation weights, Dirac operators and Bernoulli polynomials, did not identify this combined statement. That search is incomplete. A catalogue entry or machine-checked proof does not establish historical priority.
