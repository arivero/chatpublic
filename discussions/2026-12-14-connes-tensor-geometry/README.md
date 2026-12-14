# Connes and arithmetic tensor geometry

[Shared conversation](https://chatgpt.com/share/6b1f4070-d7c4-83ed-b60a-b95b2b20818c) · 14 December 2026 · 6.3 Astra

Place a rank-$r$ matrix on one edge of a unit equilateral triangle and give the third vertex a trivial tensor factor. On a Euclidean spectral flat the normalized value changes from $r$ on the edge to $r^{2/3}$ on the triangle. The edge has mean width $1$ and the triangle has mean width $3/2$. Their ratio is the temperature in Connes's Witt addition.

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
