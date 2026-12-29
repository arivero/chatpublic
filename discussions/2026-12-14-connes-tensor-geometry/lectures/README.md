# Winding and arithmetic

**Lectures 4 and 5 · Mathematical physics · 29 December 2026**

A single example runs through these lectures. A curve on a torus has winding label $(12,18)$. A six-state clock forgets that winding. A fermion sea in a suitable basis counts six occupied levels crossing its boundary. Two exterior-power series recover the factors two and three. Under additional assumptions, a supersymmetric field model counts one kink contribution in each of six distinct sectors.

[Read the pair online](https://lxbifi11.bifi.unizar.es/online/winding/) · [Dated edition and downloads](https://github.com/arivero/chatpublic/releases/tag/winding-lectures-2026-12-29)

| Lecture | Notes | Presentation |
|---|---|---|
| 4 · Winding and the cost of refinement | [Interactive](https://lxbifi11.bifi.unizar.es/online/winding/04-arithmetic/) · [A4 PDF](public/04-arithmetic/lecture.pdf) · [Markdown](lecture-04.md) | [Present](https://lxbifi11.bifi.unizar.es/online/winding/04-arithmetic/slides.html) · [Slide PDF](public/04-arithmetic/slides.pdf) |
| 5 · Tensor geometry and supersymmetric kinks | [Interactive](https://lxbifi11.bifi.unizar.es/online/winding/05-connes/) · [A4 PDF](public/05-connes/lecture.pdf) · [Markdown](lecture-05.md) | [Present](https://lxbifi11.bifi.unizar.es/online/winding/05-connes/slides.html) · [Slide PDF](public/05-connes/slides.pdf) |

The two lectures stand on their own as a pair. The numbering follows the research programme. The prerequisites are Fourier series, linear algebra and elementary mechanics. Each lecture includes five interactive figures, three problems with solutions and references next to the relevant arguments.

## Using the materials

For a local copy, open [public/index.html](public/index.html) in a browser with native MathML. The reading view includes initial diagrams and solutions without scripting. JavaScript enables the controls and presentation navigation. Use Left and Right, Home and End, or the slide selector. Links to the surrounding website and the references use the network. The optional site-wide stylesheet at the root of the host complements the local styles.

## What the comparison establishes

The first lecture distinguishes roots of a unitary, subdivisions that preserve a clock relation and limits that preserve a prepared state. Its variational example assumes a specific cost on a reference sea. The second lecture distinguishes composition from independent copies, residues from finite-prime values and a marked orientation from a complete field-theory count. The kink comparison uses a normalized fluctuation operator on the spatial line and a supplied charge-resolved model. It gives no universal action scale or vacuum Witten index.

## Research record

The primary calculations were published separately. These links fix their versions before the lectures.

- [Torus intersections and three-site tensor calculations](https://github.com/arivero/chatpublic/commit/c054303b43d29b724959e5aa014d7dfed787870a)
- [Graded defects, fermionic cost, and interacting kink sectors](https://github.com/arivero/chatpublic/commit/f084e0c44197a12709480cc586b3b456d8cef7f5)
- [NewtonLean two-state exchange](https://github.com/arivero/newtonlean/commit/531fe222fc9acd0b979d943f97117091b5f6eed8)
- [Navstokgap relativistic Kepler winding](https://github.com/arivero/navstokgap/commit/a97f13cf144f569d3c1e6506c00f004891f6a0cb)

The [discussion index](https://github.com/arivero/chatpublic/tree/main/discussions/2026-12-14-connes-tensor-geometry) includes the earlier editions and sources. These AI-assisted lectures were prepared with Codex in English, with analytical checks and no independent human review.

## Rebuilding and verifying

The release includes the complete public directory, the two Markdown sources, diagrams, templates and build scripts. Verify the as-published files from this directory before rebuilding.

```sh
sha256sum --check SHA256SUMS
```

To build from source, use Python 3 with Beautiful Soup, a current Pandoc with MathML support, Node.js, Inkscape and a TeX Live installation with pdfLaTeX, TeX Gyre fonts, mathpazo, microtype, titlesec, needspace, booktabs, enumitem and bookmark. The slide PDFs also need Node Playwright and a Chromium browser. Playwright can use its bundled Chromium or the executable selected by CHROME_PATH.

```sh
python3 build.py
node print-slides.cjs
```

Run the commands here in the lecture directory. Site pages and print files go into public/. The notes use native math markup on the web and TeX for print. The initial SVG figures and the interactive views share the same drawing functions. Locally rebuilt PDFs can differ in timestamps, fonts and other renderer details. SHA256SUMS identifies the published edition.
