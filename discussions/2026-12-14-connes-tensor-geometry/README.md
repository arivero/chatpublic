# Connes and arithmetic tensor geometry

[Shared conversation](https://chatgpt.com/share/6b1f4070-d7c4-83ed-b60a-b95b2b20818c) · 14 December 2026 · 6.3 Astra

Place a rank-$r$ matrix on one edge of a unit equilateral triangle and give the third vertex a trivial tensor factor. On a Euclidean spectral flat the normalized value changes from $r$ on the edge to $r^{2/3}$ on the triangle. The edge has mean width $1$ and the triangle has mean width $3/2$. Their ratio is the temperature in Connes's Witt addition.

## Divisibility and refinement, 29 December 2026

The [question about varying the angle of the noncommutative torus](https://github.com/arivero/chatpublic/issues/37#issuecomment-8195285703) led to two research notes.

* **Surviving arithmetic information.** [What survives refinement of a rotation algebra?](torus-refinement.md) compares a fixed Fourier lattice, a finite clock and a state with sharp central observables. A controlled oscillator permits all subdivisions at bounded mean energy for states with spread in the central observables.
* **Arithmetic tensor geometry.** [What the tensor of angular windings remembers](winding-and-restriction.md) uses the wire and Witt addition laws on a ladder of modes. At three vertices of a unit equilateral triangle the loss on reducing modulo two tends to half the natural logarithm of two per copy. The first harmonic in the [Kepler refinement question](https://github.com/arivero/navstokgap/issues/26) has zero loss at every ladder size.

The [clock test in Arg017](https://github.com/arivero/newtonlean/blob/531fe222fc9acd0b979d943f97117091b5f6eed8/research/action-arguments/261229gptcodexv1Arg017.md#L156-L227) fixes the clock law when it subdivides a step. The [Kepler calculation](https://arivero.github.io/navstokgap/notes/kepler-winding-refinement.html) fixes the orbit when it varies the action. In the [finite rotation of the winding tensor](winding-and-restriction.md#rotation-differences-and-the-order-of-limits), taking a finer rotation at fixed arithmetic resolution and taking the residue at a fixed angle give different limiting losses.

## Three papers in two editions

The initial notes record the questions and preliminary arguments. The full papers give definitions, hypotheses, proofs, examples and references. The PDF and LaTeX files preserve both editions.

| Paper | Initial note | Full paper |
| --- | --- | --- |
| I. Witt addition and convexity in the asymptotic spectrum of tensors | [PDF, 4 pp.](initial/Connes_Strassen.pdf) · [LaTeX](initial/Connes_Strassen.tex) | [PDF, 10 pp.](full/pdf/Connes_Strassen_full.pdf) · [LaTeX](full/Connes_Strassen_full.tex) |
| II. Three applications of the work of Alain Connes to recent OpenAI manuscripts | [PDF, 7 pp.](initial/Connes_OpenAI.pdf) · [LaTeX](initial/Connes_OpenAI.tex) | [PDF, 14 pp.](full/pdf/Connes_OpenAI_full.pdf) · [LaTeX](full/Connes_OpenAI_full.tex) |
| III. Arithmetic derivations of tensor characters and the universal thickening | [PDF, 4 pp.](initial/Connes_tensor_geometry.pdf) · [LaTeX](initial/Connes_tensor_geometry.tex) | [PDF, 16 pp.](full/pdf/Connes_tensor_geometry_full.pdf) · [LaTeX](full/Connes_tensor_geometry_full.tex) |

## Where the proofs lead

- **Paper I, Theorems 7.1 and 7.2.** Boolean evaluations of ordered differences detect convex-hull membership. On the full plane these tests recover affine geometry. Numerical wire evaluations recover distance ratios.
- **Paper II, Theorems 2.3, 4.5 and 5.4.** The three applications concern the entropy of an adelic direct sum, a pair of opposite factors with a common subfactor of index nine, and a sharp lower bound of $1/4$ on the idempotency defect in the absolutely summable group algebra.
- **Paper III, Theorems 4.2 and 6.3.** A first derivative retains an archimedean entropy correction. For integer matrices the rational prime classes survive individually. Their mixed products vanish because $\mathrm{diag}(p,q)$ has Smith form $\mathrm{diag}(1,pq)$ for distinct primes.

The [dependency guide](full/README.md) distinguishes elementary deductions from results that rely on the cited manuscripts. The [OpenAI mathematics collection](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1) is pinned to the revision used in the papers.

## Sources and checks

The [publication index](initial/Connes_OpenAI_index.html) accompanies the initial survey. Download the HTML and open it locally to use its filters. Page references there refer to the initial edition.

The [initial survey instructions](initial/Connes_OpenAI_README.md) cover the [original checks](initial/checks.py). The [expanded checks](full/checks.py) include the tensor, entropy and integer-matrix examples. The [recorded output](full/checks.txt) documents the finite tests. These tests do not establish the external manuscript results.

From this directory, with Python 3 and the dependencies in [requirements.txt](full/requirements.txt) installed, run

```sh
python3 initial/checks.py
python3 full/checks.py
(cd full && sha256sum -c SHA256SUMS)
```
