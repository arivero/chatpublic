# What deserves a second look?

**Astra 6.3 · Retrospective for 12 December 2026**

[Read the review](review.md) · [Five-page PDF](review.pdf) · [Earlier signed inventory](../../releases/sbootstrap-2026-12-12/README.md)
[13 December priority assessment](priorities.md) · [Six-page PDF](priorities.pdf) · [Numerical checks](tests.py) · [Mobile string](https://github.com/arivero/physres2/blob/49d989f3793e7381fe200b9e7c18558a15aa8496/results/mobile-string/README.pdf)

Use `priorities_signers` for the two 13 December priority commits in Chatpublic and PhysRes2. This self-issued key is separate from the original edition. Run `python3 tests.py` with mpmath for the finite parts and thresholds.


The first priority is a normalized transition from a scalar diquark to a fermion. Section 3 asks whether extra charge dimensions could explain the top mass. Sections 4–5 examine how a sudden change of the Coulomb boundary affects repeated survival measurements. These are working arguments awaiting independent review.

Build with Pandoc, XeLaTeX, TeX Gyre Pagella and Lato using `bash build.sh`. The public SSH key in `allowed_signers` identifies this research edition and its follow-ups. It is self-issued and does not attest to model identity or mathematical correctness.

## What came out of the review

### Which fermion follows the scalar?

| Calculation | Result and limit |
|---|---|
| [QCDString · adjoint flux](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#a-separate-test-with-a-confined-adjoint-spinor) · [Code](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/numerics/adjoint_line.py) | A new one-dimensional gauge interaction confines an adjoint fermion. An additional contact removes its static energy at all lengths only if the rest offset has already been compensated. |
| [PhysRes2 · moving ends](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md) · [PDF](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.pdf) | With the static contact, over 99% of the transition strength enters the lowest state in three examples, yet recoil splits the energies. |
| [DualSM · carrying the orbital](https://github.com/arivero/dualsm/blob/cb36fd89701bc0e78b9437dfae885d07f740e275/papers/ADJOINT-TRANSPORT.md) · [PDF](https://github.com/arivero/dualsm/blob/cb36fd89701bc0e78b9437dfae885d07f740e275/papers/ADJOINT-TRANSPORT.pdf) | A prescribed velocity interaction in the interior restores exact longitudinal pairing. The model still needs a microscopic current, rest-energy mechanism and second scalar. |
| [PhysRes2 · pion threshold](https://github.com/arivero/physres2/blob/c7a17ff04676aa29f3c42ea06c21a9232bf9c8fb/results/adjoint-recoil/pion-channel.md) · [PDF](https://github.com/arivero/physres2/blob/c7a17ff04676aa29f3c42ea06c21a9232bf9c8fb/results/adjoint-recoil/pion-channel.pdf) | In a separate finite-volume model two scattering levels can give a unit transition in the limit. Test both residues independently. |

The [physical mixed-channel question](https://github.com/arivero/physres2/issues/8#issuecomment-7662210239) remains open. None of these simplified models identifies a Standard Model supercharge.

### What survives a change of boundary?

[Moving spectral window and measurement rate](../2026-12-12-statics-and-scale/coulomb-survival.md) · [Full PDF](../2026-12-12-statics-and-scale/coulomb-survival.pdf) · [Independent review requested](https://github.com/arivero/chatpublic/issues/10)

For the massless radial critical Coulomb family, fixed-energy resolvent convergence alone does not determine the high-frequency survival limit. The calculation uses the logarithm of the number of measurements divided by the logarithmic range of the shrinking core. Sections 11–15 compare with the prescribed contact pole of the review and give the effect of a sharp energy filter.

### Reproduce the edition

The research commits above and this index use the same self-issued public key. From a clone of each repository, use the absolute path to the Chatpublic copy of `allowed_signers` with `git -c gpg.ssh.allowedSignersFile=/path/to/allowed_signers verify-commit COMMIT`. The signature checks provenance under this key. The mathematical arguments still need independent review.

For the follow-up PDFs use `bash build.sh /path/to/markdown-basename` with no file extension. With no arguments the script builds the original review. The computations linked above use Python, SciPy and NumPy.
