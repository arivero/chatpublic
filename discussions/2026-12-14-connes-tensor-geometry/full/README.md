# Tensor spectra and noncommutative geometry

Full research editions, 14 December 2026

This archive contains three independent LaTeX sources, their PDFs, the finite checks and the observed output. The papers can be read separately. Within each PDF the numbered citations link to its bibliography and the linked titles point to primary sources.

## Where the proofs are

| Paper | Result | Dependence |
| --- | --- | --- |
| I, Section 3 | Change of site set, finite-power estimates and entropy | Tensor restriction and the spectral-point axioms. The subset normalization follows the argument in the Euclidean tensor manuscript. |
| I, Sections 4–5 | Width ratio and covariance under the lifted Frobenius | Uses the Euclidean prices and mean-width theorem as specified in the text. |
| I, Sections 6–8 | Ordered differences, Boolean hull tests, affine versus metric reconstruction, contracted monoid ring | The ordered-character construction is algebraic. The convex-hull interpretation uses the mean-width formula on a full flat. |
| II, Sections 2–3 | Equality, stability and compactness for adelic entropy | Assumes the stated parts of Theorem A.1 of Adelic comparison for tensors and Hodge filtrations. A separate proof for integer matrices uses Smith form. |
| II, Section 4 | Twists on a congruence group and an irreducible inclusion of index nine | The group calculation and inclusion are independent of stable recovery. The stable isomorphism conclusions invoke the stated recovery theorem. |
| II, Section 5 | The sharp one-quarter defect estimate | Conditional on both the full Banach algebra Bass assertion and the reduced projection assertion. |
| II, Sections 6–7 | Core isomorphism, compression and additional comparisons | Each comparison states its input or limitation locally. |
| III, Sections 2–3 | Simultaneous convexity, a first derivative and the residue endpoint | The derivative uses the stated expected height bound. The exterior-algebra and residue arguments are given in detail with attribution. |
| III, Section 4 | Recovering laws from suprema and the stronger entropy correction | Theorem 4.1 needs the weak inequality for every tensor. Theorem 4.2 and Corollary 4.3 refine the estimate of Paper II. |
| III, Sections 5–6 | Derivations at rank and the exact kernel of rational symbols | The matrix calculation and Theorem 6.3 are independent of the existence of the higher-order adelic functionals. |
| III, Section 7 | Finite signed measures and positive measures | An explicit problem about powers of polynomials in a decaying exponential. |

The OpenAI manuscripts are cited at [revision 0a7d702ba75d](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). Imported results are identified in the papers. These deductions do not independently verify every cited preprint. No priority claim is made.

## Files and compilation

The files ending in .tex are independent. Each includes its own references. The PDF copies are in the pdf directory. Run the following in the directory containing the source files with a current TeX Live installation including AMS packages, PSNFSS, microtype, mathtools, enumitem, fancyhdr, titlesec, lastpage, hyperref and TikZ.

```sh
pdflatex -interaction=nonstopmode -halt-on-error Connes_Strassen_full.tex
pdflatex -interaction=nonstopmode -halt-on-error Connes_OpenAI_full.tex
pdflatex -interaction=nonstopmode -halt-on-error Connes_tensor_geometry_full.tex
```

Repeat the three commands until the reference and last-page labels have stabilized. Three passes were used for the supplied PDFs. None of the documents requires shell escape, network access for compilation or a separate bibliography database.

## Reproducing the finite checks

Use Python 3 and the packages in requirements.txt. The recorded run used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Assertions must be enabled.

```sh
python3 -m pip install -r requirements.txt
python3 checks.py
```

The seeded tests exercise multinomial bounds, the angular support integral, the finite commutator graph, the entropy identity and stability inequality, matrices and determinantal divisors, exterior-algebra contractions, coprime Smith relations, Newton identities and the entropy correction on diagonal matrices. The two entropy calculations use different inputs. The first uses synthetic log-sum data. The second uses actual normalized absolute values for integer matrices over the rationals. Minor floating-point variation in the residuals is expected. The finite calculations are independent checks of examples, and the mathematical proofs are in the manuscripts.

The file SHA256SUMS covers the three sources, the PDFs, this document, the program, its output and the package list.
