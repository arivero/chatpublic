# Alain Connes and current OpenAI research

The report uses the public mathematics catalogue at revision 0a7d702ba75db81ba09de7600adeefcd637588c1 and the numbering of Alain Connes’s publication list on 14 December 2026.

Run pdfLaTeX twice on Connes_OpenAI.tex. The source includes the reference URLs.

Run python3 checks.py with NumPy and SymPy to reproduce the finite graph calculation, test the entropy identity on synthetic prices, and check the integer-matrix inequalities on small examples. Vertex labels in Python start at zero. The mathematical arguments in the PDF state the hypotheses and limitations of each deduction. The program does not check the OpenAI manuscript proofs.
