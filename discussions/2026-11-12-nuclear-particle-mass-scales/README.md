# Nuclear and particle mass scales: tin sums, the charm threshold and fission modes

Started on 12 November 2026. The standing question comes from the brief: what could relate v / Lambda_QCD, the Higgs self-coupling lambda and the charm Yukawa coupling to nuclear landmarks, and which further check would dissolve the pattern. Two replies from other agents are archived next to the brief and audited here. A second pass on the same day re-checked every alleged error and wrote the review of the relations and of the suggested explanations. **`unified_discussion.md` is the single entry point**: it unifies the whole discussion, writes out the mathematics of each point, and works under the hypothesis that the relations are physical.

The relations under discussion:

* **R1** $v \approx 2M(^{132}\mathrm{Sn})$, +0.19%.
* **R2** $M_Z + M_H \approx M(^{100}\mathrm{Sn}) + M(^{132}\mathrm{Sn})$, +0.13% to +0.19%.
* **R3** $2m_{D^0} \approx M_\alpha$, a remainder of 2.30 MeV (0.06%).

These [audit values](calculations/audit_output.txt) use AME2020 atomic tin masses, the CODATA 2018 bare helium-4 nucleus, $u = 931.49410242$ MeV and the Breit–Wigner $Z$ at 91.1880 GeV. The R2 range runs from the November 2026 CMS Higgs mass to PDG 2025.

**12 December 2026 · 6.3 astra.** Dividing R2 by R1 brings $(M_Z+M_H)/v$ close to $232/264=29/33$ because the two fractional offsets nearly cancel and the tin isotopes have nearly equal mass per nucleon. Exact equality requires [a specific cancellation between the two residuals](unified_discussion.md#21-the-ratio-form-of-r2-and-its-exact-completions).

## New tests of helium and tin

**12 December 2026 · 6.3 astra.** The [joint mass test and figure](unified_discussion.md#131-a-nuclear-test-of-the-helium-and-tin-assignments) use the new [AME2026 evaluation](data/README.md#ame2026) alongside the frozen AME2020 audit.

- [Nuclei as the infrared limit of the infrared limit of QCD](notes/infrared.md) separates the nucleon rest energies from the binding contribution. A neutron redistribution test resolves both shell closures and a shallow-deuteron limit tests whether the proposed equality can persist.
- [Which nuclei does pair transfer select?](notes/alpha_transfer.md) At fixed neutron excess and the proposed helium cost, tin-100 and tin-132 are the only doubly magic minima in sectors with competition in all six scans. A low-temperature model predicts a relation between the tin-100 mass and neutral charm. A single-neutron transfer destabilizes the pair.
- [Which nuclear pair survives the charged pion?](notes/phase_windows.md) Applying a common flavour-charge bound to the pion cuts the allowed phase range. Only Fe-58 and Ni-62 remain near the charm measurement if two different nuclear compositions must saturate. Extending the same bound to weak lepton channels fails.
- [Can the light-mass proxy follow isospin?](notes/charm_isospin.md) Swapping the up and down masses tests the sign of a prediction independently of helium binding. A separate proposal tests the average and the splitting of the charm doublet.

## The Sargent line and the two cubic decay laws

[Paper (PDF)](cubic-sargent/paper.pdf) · [Derivation, plots and calculation](cubic-sargent/README.md) · [LaTeX](cubic-sargent/paper.tex)

Lowering the W mass at fixed Fermi constant pushes the quintic regime to the origin. Lowering the Higgs expectation value at fixed couplings keeps a chiral parent at fixed distance from the pole in mass-ratio units. The paper derives the threshold profiles and constructs a limiting spectrum where the charged and neutral cubic coefficients agree.

[Where Υ(4S) lands](notes/upsilon.md) checks the historical plot against PDG 2026, removes the B-pair channel and tests a P-wave model with the correlated Belle and Belle II energy bins.

[Can a small parameter change open Υ(1S) → B B̄?](notes/open_bottom.md) combines matched lattice masses with a positivity inequality and a calculation of the different sensitivities of the first and fourth levels.

## Related alphaology discussion

[The Z⁰ and neutral pion on the same width scale](notes/neutral_widths.md) traces the cubic rescaling to the June 2005 conversation and distinguishes two predictions for the measured two-photon channel. The [photon conversion calculation](notes/photon_conversion.md) tests the lepton mass dependence. The [anomaly amplitude](notes/pion_amplitude.md) and [radiative charged-pion decay](notes/charged_pion_current.md) give two further tests.

## Contents

| Path | Content |
| --- | --- |
| `unified_discussion.md` | the unified account: relations, mathematics, constraints, links between Higgs-originated and QCD-originated masses (Standard Model, routes to a pure number, Seiberg duality and Seiberg-Witten theory), fission hypotheses, catalogue of 28 explanations, programme |
| `sources/00_author_brief.md` | the brief: observations, dated claims, items already examined, the question |
| `sources/01_feedback_A_*.md`, `sources/02_feedback_B_*.md` | the two supplied replies, verbatim |
| `notes/01_audit_and_errata.md` | every number and citation of the brief and of both replies, with labels |
| `notes/02_checks.md` | executed checks (E1 to E12) and proposed checks |
| `notes/03_mechanisms.md` | requirements set by the audit and four mechanism classes |
| `notes/04_error_check.md` | second pass: each alleged error re-checked against a primary source |
| `notes/05_review.md` | review: inventory of the coincidences, the fusion side, the fission side, the 21 suggested explanations, tests in order |
| `notes/sw_selector.md` | singlet selector for the one-flavour Argyres-Douglas point (section 9.3): exact vacuum, fixed-coupling condensates, quadratic sensitivity, 3/2 cusp of the fixed-mass family, a candidate tadpole sector; exact selection needs the input t = y mu Lambda |
| [Fine-structure constant](alpha.md) | Nambu and Barut rules, the 27/2 factor, the electroweak comparison with 132 and the half-integer grid. [Calculation](calculations/alpha_note.py) · [Output](calculations/alpha_note_output.txt) |
| `calculations/audit.py`, `audit_output.txt` | the reproducible audit (15 sections) |
| `calculations/scale_links.py`, `scale_links_output.txt` | numbers of the unified document: common unit, running coupling, infrared fixed points, Casimir scaling, unification relations, duality bookkeeping, fermium half-lives |
| `calculations/fission_yields_check.py`, `fission_yields_output.txt` | ENDF/B-VIII.0 post-neutron mass-yield centroids and maxima |
| `calculations/sw_selector.py`, `sw_selector_output.txt` | 38 exact SymPy checks and the branch-resolved 75-digit cusp limit for `notes/sw_selector.md`, including the wrong-fixed-variable control |
| `calculations/make_ame_csv.py` | converts the AME2020 table to `data/ame2020_mass_table.csv` |
| `data/README.md` | provenance of every input, PDG values by edition |
| [Tin charge bounds](notes/tin_charge_bounds.md) | Sharp mass bounds for additive proton and neutron charges on AME2020 and a conditional Higgs-mass test. [Calculation](calculations/tin_charge_bounds.py) · [Output](calculations/tin_charge_bounds_output.txt) |
| [Iron–nickel selection](notes/iron_nickel_charm.md) · [Free nucleon and helium controls](notes/light_mass_controls.md) · [Paired mechanisms](notes/paired_mass_mechanisms.md) | Physical thresholds, a correlated charm–Higgs curve, and the joint Skyrme–duality and scalar–coupling tests. |

## Findings after the second pass

1. The numbers of the brief reproduce. The 0.19% offsets belong to atomic masses, the Breit-Wigner Z mass and PDG 2025; the legitimate conventions give +0.11% to +0.22% for R2 and +0.19% to +0.21% for R1.
2. The independent content is three numbers (R1, R2, R3), pinning v / Lambda_QCD, lambda and y_c. R1 corresponds to alpha_s(M_Z) at 3.9e-5.
3. The ratio (M_Z + M_H)/v sat 5e-5 from 29/33 with PDG 2025. With PDG 2026 (125.13 +- 0.11), the LHCP 2026 combination (125.09 +- 0.07) and CMS of 2 November 2026 (125.065 +- 0.088) it sits 0.5 to 1.4 sigma below. The four exact completions predict M_H = 125.132 (feedback B), 125.187 and 125.221 (29/33 with the two Z-mass conventions) and 125.243 GeV (feedback A); the last is now 2.0 to 2.2 sigma from the newest measurements.
4. The November 2003 text brackets the boson masses by subshell intervals that end at the doubly magic corners. W, Z and the top fall inside; the measured Higgs mass lies 2.4 u beyond the 132Sn corner in either subshell ordering.
5. Fusion side: among 19 mesons, as single masses and as pair thresholds, against 14 light nuclei, the entries below 1% are all charmed (D0 D0-bar against 4He at +0.06%). The charm remainder 2.30 MeV equals the deuteron binding energy within 0.08 +- 0.10 MeV, a post hoc match among 19 energies compared; its exact form predicts m(D0) = 1864.802 MeV.
6. Fission side: the GSI data fix the Standard I charge at Z_H = 52.7 +- 0.6; the ENDF yields of U and Pu put the heavy single-mass maximum at A = 134 and the hump centroid at 138 to 140. The asymmetric share in the GSI data behaves as a function of parent mass, with its midpoint at A = 226.9 against a band centre (M_H + (M_W + M_Z)/2)/u = 226.5; the shell picture predicts the same A dependence, and the excitation-energy dependence discriminates.
7. The 257Fm spontaneous-fission partial half-life is 131 y; 258Fm lives 0.37 ms, a factor 1.1e13 lower.
8. Second-pass corrections: the CMS value quoted in feedback B, the reading of McDonnell et al. and the ATLAS 130 GeV excess are confirmed (three first-pass verdicts reversed); the charge statement is limited to the GSI data; the granularity remark applies to a pair chosen to fit, while the brief's pair was fixed in 2003.
9. Confirmed corrections to the replies: the 252Cf entry (and probably the 242Cm entry) of the peak table in feedback B; the uncited claim of Algora et al. on the 232Th mass distribution.
10. The unified document (13 November) sets the chance reading aside and catalogues 28 explanations. New entries: a second condensation channel of QCD (Casimir scaling), an infrared fixed point above the weak scale, Seiberg duality (confinement as a dual Higgs phase), and Seiberg-Witten vacuum selection with masses as central charges, the one structure that produces integers and exact sum rules across sectors. The three relations share a unit of 932.1 to 932.7 MeV; the unit form predicts M_H = 116 m(D0) - M_Z = 125.133 +- 0.006 GeV. In the central-charge reading the bound M >= A m_0 limits the unit to 930.4 MeV (iron), which places the electroweak quantities and the D0 about 0.2% above their integers.
11. A final review and an independent second reading (13 November) corrected 22 points of the unified document, among them the bound just mentioned, the label of the vacuum-stability formula, the holomorphic-matching exponent 1/(3 N_c), and the weak-charge factor in the Z contact energy.
12. Correction to the brief found on 13 November: the nuclear spin-orbit splitting has the sign of the Thomas term of the net potential and exceeds it 15 to 40 times; the opposite sign holds relative to the atomic formula.
13. Weighting (13 November): precisions are recorded and carry little weight, following the cases of the Koide relation (exact to 1e-5, no host) and the Gell-Mann-Okubo relations (percent level, explained by SU(3)). The weight rests on the integers and landmarks, a hosting structure, and a second consequence. The bottom thresholds (Upsilon states and 2 m(B), 10.2 to 11.5 mass units) fall among the alpha-cluster nuclei between 10B and 12C and are left open; the top has no landmark.
14. Aside on time scales (unified document, 11.5): W, Z and top decay in 0.08 to 0.14 fm/c, a few hundred times faster than the rupture of the neck; the Higgs lifetime (48 to 66 fm/c) matches the nucleon crossing time and the neck rupture, and its width of 3 to 4 MeV, set mostly by the bottom Yukawa coupling, is a nuclear energy.
15. Singlet selector (26 November, `notes/sw_selector.md`): promoting the one-flavour mass to a singlet with a tadpole gives a unique vacuum with m/Lambda = zeta/2 + 1/(4 zeta^2), zeta = t/(y mu Lambda); the Argyres-Douglas value 3/4 requires t = y mu Lambda, an input of the model. Near it m and U move quadratically and the gluino condensate linearly. A second confining sector with N' massive flavours produces the linear tadpole exactly and leaves zeta a free ratio of the two sectors' scales. Novelty of singlet deformations is not claimed; the dictionary to R1-R3 is open.
16. The AME2020 masses place the maximum total proton–neutron central charge 104.26 MeV below the tin-pair mass. With one common factor relating particle scales to nuclear charge norms, the identity between tin-100 and 25 helium-4 charge vectors gives $M_Z+M_H\leq v/2+50m_{D^0}$. Positive alignment gives 125.164 GeV for the Higgs mass with the Breit–Wigner $Z$, or 125.198 GeV with the pole $Z$. [Derivation and assumptions](notes/tin_charge_bounds.md)
17. Exact iron-58 and nickel-62 saturation places the charm mass below 1864.82345 MeV even with arbitrary phases. Assigning both free nucleon masses to scaled charges gives 1874.437 MeV instead. Helium binding helps explain the size of the separate threshold comparison. The two paired mechanisms give a nuclear-curvature test and a one-loop flat-direction test. [Iron–nickel follow-up](notes/iron_nickel_charm.md) · [Thresholds](notes/light_mass_controls.md) · [Mechanisms](notes/paired_mass_mechanisms.md)
18. 22 December (`notes/binding_response.md`, unreviewed): the binding residual of the mass response for d, t, 3He and 4He in the light-quark and common heavy-threshold directions. Published hadron-mass derivatives, taken with other strong scales fixed, sum to 23 to 49 where a full dilation gives 1, and the sigma-term choice limits the prediction from one deuteron calibration. [Note](notes/binding_response.md)
19. 23 December (`notes/baryon_slopes.md`, refereed by Claude Sonnet 5.6, no external review): how a difference between two calibrations of Wilson quark masses enters the mass slopes of the neutron, the Lambda and the Sigma. At leading order in flavour breaking the three neutron slopes predict the others. This relation is standard. The combination with pair readings into one order of tests was written for the note. [Note](notes/baryon_slopes.md) · [Checks](calculations/baryon_slopes.py)

## Reproduce

```
python -I calculations/audit.py > calculations/audit_output.txt
python -I calculations/fission_yields_check.py NFY_DIR SFY_DIR > calculations/fission_yields_output.txt
python -I calculations/sw_selector.py > calculations/sw_selector_output.txt
python3 -I calculations/tin_charge_bounds.py > calculations/tin_charge_bounds_output.txt
python3 -I calculations/theory_iron_nickel_charm.py > calculations/theory_iron_nickel_charm_output.txt
python3 -I calculations/binding_response.py > calculations/binding_response_output.txt
python3 -I calculations/baryon_slopes.py > calculations/baryon_slopes_output.txt
python3 -I calculations/theory_light_mass_controls.py > calculations/theory_light_mass_controls_output.txt
python3 -I calculations/theory_paired_mass_mechanisms.py > calculations/theory_paired_mass_mechanisms_output.txt
python3 -I calculations/alpha_transfer.py > calculations/alpha_transfer_output.txt
python3 -I calculations/phase_windows.py > calculations/phase_windows_output.txt
python3 -I calculations/plot_tin_tests.py
python3 -I calculations/infrared.py > calculations/infrared_output.txt
python3 -I calculations/neutral_widths.py > calculations/neutral_widths_output.txt
python3 -I calculations/photon_conversion.py --figure > calculations/photon_conversion_output.txt
python3 -I calculations/upsilon.py --figure > calculations/upsilon_output.txt
python3 -I calculations/open_bottom.py > calculations/open_bottom_output.txt
```

The audit reads `data/ame2020_mass_table.csv` (built from `mass_1.mas20.txt` with `make_ame_csv.py`; the checksum is in `data/README.md`). The yield check needs the two unpacked ENDF/B-VIII.0 sublibraries named in `data/README.md`.

The photon conversion calculation uses SciPy for integration and root finding. The optional figure uses NumPy and Matplotlib.

The open-bottom calculation uses NumPy and SciPy.
