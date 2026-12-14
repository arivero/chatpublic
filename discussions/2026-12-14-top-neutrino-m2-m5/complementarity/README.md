# Top–neutrino complementarity and recent M2/M5 results

Technical note prepared for Alejandro Rivero, 14 December 2026.
Prepared by ChatGPT, GPT-6 Astra Pro.

## Files

- top_neutrino_M2_M5.tex: complete editable scientific note.
- top_neutrino_M2_M5.pdf: compiled note.
- verify_note.py: symbolic and high-precision verification.
- verification_results.json: recorded results of the verification run.
- requirements.txt: versions of the Python packages used.

## Build

With Tectonic:

~~~sh
tectonic top_neutrino_M2_M5.tex
~~~

With a complete TeX Live installation:

~~~sh
pdflatex top_neutrino_M2_M5.tex
pdflatex top_neutrino_M2_M5.tex
~~~

All bibliography entries are embedded in the LaTeX source.
No separate BibTeX step is required.

## Reproduce the algebra

~~~sh
python3 -m pip install -r requirements.txt
python3 verify_note.py
~~~

The script writes verification_results.json beside itself and stops
with an assertion error if a check fails. The reference run completed
58 checks with no failures. These include the rational 91 by 91 coset
projectors, exact dimensions of Lie-bracket spans, refined character
identities and grade-one charge projectors. The high-precision checks
concern only the elementary half-BPS product example.

The general claims are supported by the proofs in the note; the script
provides independent finite checks and reproducible examples.

## Scientific scope

The note uses the proposed 2026 brane-index formulas conditionally.
It does not prove an all-rank M2/M5 identity, construct a Standard Model
compactification, identify a physical 96-state BPS sector, or predict
neutrino masses from the top mass.

The D7 incidence construction and the D10/SO17 current construction
are distinct. They have not been combined into one physical model.
Parity-sector transport is distinguished from a full particle-number
fugacity and from transport of a mass deformation.

The previously developed SU7 embeddings and neutral-rank caveats are
credited to the October working note cited in the bibliography.
The finite constructions and proofs developed here are not attributed
to the authors of the primary M2/M5 papers.
