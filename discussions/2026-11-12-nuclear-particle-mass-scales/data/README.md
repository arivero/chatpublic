# Data provenance

| File | Content | Source |
| --- | --- | --- |
| `ame2020_mass_table.csv` | All 3558 entries of the AME2020 atomic-mass table, from the neutron upward: Z, N, A, symbol, mass excess (keV), uncertainty, estimate flag, atomic mass (micro-u) | `mass_1.mas20.txt` from https://www-nds.iaea.org/amdc/ame2020/ , sha256 `e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307`; converted by `../calculations/make_ame_csv.py`. Reference: Huang et al., Chin. Phys. C 45, 030002 (2021); Wang et al., Chin. Phys. C 45, 030003 (2021). Entries with `estimated = 1` carry the `#` flag of the evaluation (extrapolated from systematics). |
| `nubase2020_fm_excerpt.txt` | NUBASE2020 lines for 256-260Fm (half-lives, decay branches) | `nubase_4.mas20.txt` from the same site, sha256 `1585a5eea86c5e17e90307c7e6e786d060049c4039e392a261ff6db977df9859`. Reference: Kondev et al., Chin. Phys. C 45, 030001 (2021). |

## Constants and particle data used by `../calculations/audit.py`

CODATA 2018: u = 931.49410242 MeV, m_e = 0.51099895 MeV, m_p = 938.27208816 MeV, m_n = 939.56542052 MeV, alpha-particle mass 3727.3794066 MeV, deuteron mass 1875.61294257 MeV.
PDG: G_F = 1.1663788e-5 GeV^-2 (giving v = 246.2196 GeV), Gamma_Z = 2.4955 GeV, MSbar m_c = 1.2730 GeV (2025 edition).

PDG summary tables read in this session (files `rppYYYY-sum-*.pdf` from https://pdg.lbl.gov/YYYY/tables/ ):

| Edition | M_Z (GeV) | M_W (GeV) | M_H (GeV) | m_top direct (GeV) | D0 (MeV) | D+- (MeV) |
| --- | --- | --- | --- | --- | --- | --- |
| 2014 | 91.1876 +- 0.0021 | | 125.7 +- 0.4 | | | |
| 2016 | 91.1876 +- 0.0021 | | 125.09 +- 0.24 | | | |
| 2018 | 91.1876 +- 0.0021 | | 125.18 +- 0.16 | | | |
| 2020 | 91.1876 +- 0.0021 | | 125.10 +- 0.14 | | | |
| 2022 | 91.1876 +- 0.0021 | | 125.25 +- 0.17 (S = 1.5) | | | |
| 2024 | 91.1880 +- 0.0020 | | 125.20 +- 0.11 (S = 1.4) | | | |
| 2025 | 91.1880 +- 0.0020 | 80.3692 +- 0.0133 | 125.20 +- 0.11 (S = 1.4) | 172.56 +- 0.31 (S = 1.6) | 1864.84 +- 0.05 | 1869.66 +- 0.05 |
| 2026 | 91.1879 +- 0.0020 | 80.3625 +- 0.0077 | 125.13 +- 0.11 (S = 1.5) | 172.60 +- 0.27 (S = 1.5) | 1864.84 +- 0.04 | 1869.66 +- 0.05 |

The PDG tables list the Z mass as a Breit-Wigner mass parameter. The propagator pole mass is lower by about Gamma_Z^2 / (2 M_Z) = 34 MeV.

Other Higgs-mass results used as context (not PDG averages):

* ATLAS+CMS preliminary combination of the four most precise Run 1 and Run 2 measurements: 125.09 +- 0.07 GeV, shown at LHCP 2026 (CERN Courier, 17 September 2026, https://cerncourier.com/a/precision-holds-court-in-paris/ ).
* CMS H -> gamma gamma, Run 2 re-measurement combined with 7 and 8 TeV data: 125.06 +- 0.14 GeV (CMS-HIG-24-007, CERN-EP-2026-195, July 2026).
* CMS, 2 November 2026: 125.065 GeV with 88 MeV, from H -> gamma gamma and H -> ZZ -> 4 leptons at 7, 8 and 13 TeV, physics analysis summary HIG-26-010 (news item https://cms.cern/news/how-much-does-higgs-boson-weigh-cms-gives-its-most-precise-answer-yet/ ). Quoted correctly in feedback B; the first pass of this audit had missed it.

PDG 2025 meson masses used in audit section 14 (MeV, from `rpp2025-sum-mesons.pdf`): K+- 493.677, K0 497.611, eta 547.862, omega 782.66, eta' 957.78, phi 1019.460, D0 1864.84, D+- 1869.66, Ds+- 1968.35, D*0 2006.85, D*+- 2010.26, eta_c 2984.1, J/psi 3096.900, chi_c1(3872) 3871.64, B+- 5279.41, B0 5279.72, Bs 5366.93, Upsilon(1S) 9460.40, Upsilon(4S) 10579.4.

`../calculations/scale_links.py` produces the remaining numbers of `../unified_discussion.md` (sections 1.3, 3.4, 7 to 10) from the same constants, with alpha_s(M_Z) = 0.1180, alpha_em^-1(M_Z) = 127.95, sin^2 theta_W = 0.23122, f_pi = 92.3 MeV and the four-loop MS-bar beta function.

The additive-charge calculation uses the 2,550 AME2020 mass entries without extrapolation flags, the PDG 2026 charm and boson masses above, and the Fermi-constant standard uncertainty of 6 × 10⁻¹² GeV⁻². [AME2020 unrounded table](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt) · [PDG physical constants](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-phys-constants.pdf) · [PDG 2026 neutral charm mass](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf) · [PDG 2026 gauge and Higgs masses](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf)

The iron–nickel and light-mass calculations use the compressed unrounded AME2016 mass table, relevant AME2020 atomic covariances and NIST atomic and nuclear reference energies. The numerical output keys specify the mass conventions. [Inputs, source tables and provenance](iron-nickel/README.md)

## Fission yields

`../calculations/fission_yields_check.py` reads the ENDF/B-VIII.0 neutron-induced (nfy) and spontaneous (sfy) fission-yield sublibraries, archives `ENDF-B-VIII.0_nfy.zip` (sha256 `92c5371fdb21eecf4989f48828671b904186abc6386b3d7510c8fcee2ee5ffcf`) and `ENDF-B-VIII.0_sfy.zip` (sha256 `7a13c998eb8aecf50399301eb70f33efb87b1f4bb22dc3fad81c35288f7972b4`) from https://www.nndc.bnl.gov/endf-b8.0/zips/ . The archives are left out of the repository; the output is `../calculations/fission_yields_output.txt`. The heavy-fragment charge positions of Boeckstiegel et al. (Nucl. Phys. A 802 (2008) 12, arXiv:0712.3808, Table 1) are typed into `../calculations/audit.py`.

## AME2026

**12 December 2026 · 6.3 astra · Source status — ok.** W. J. Huang, R. Chakma, M. Wang, F. G. Kondev and S. Naimi, *The AME2026 atomic mass evaluation*, Chinese Physics C **50**, [120002, Part I](https://doi.org/10.1088/1674-1137/aebcec) and [120003, Part II](https://doi.org/10.1088/1674-1137/aebceb) (2026). Downloaded from the [Atomic Mass Data Center](https://amdc.impcas.ac.cn/web/masseval.html) on 12 December 2026. The checks used native text from [Part I](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf) Table A and the description of the output files, [Part II](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120003.pdf) equations (1)–(3) and the electronic Table I. Only selected columns and covariance entries are retained here. The selection rules and charge bounds are hypotheses in this discussion.

[AME2026 mass extract](ame2026_mass_table.csv) uses the [unrounded table](https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26) dated 24 October 2026, SHA-256 `31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39`. Rows 37 onward give 3,723 nuclides. The N, Z, A, symbol, mass excess and uncertainty fields are the Python slices `[4:9]`, `[9:14]`, `[14:19]`, `[20:23]`, `[28:42]`, `[42:54]`. A trailing # becomes the estimate flag. There are 2,687 unflagged masses and 1,036 extrapolations.

**Convention.** The CSV keeps the native keV fields. AME2026 uses 931.49410372 MeV per u. The [reader](../calculations/alpha_transfer.py) multiplies the excess and uncertainty by 931.49410242/931.49410372 before adding the mass-number term with the discussion's common unit $u=931.49410242$ MeV. The same bare-mass conversion with electron binding is used across editions. The older AME2020 CSV and the original audit retain their original inputs.

The [2026 covariance extract](iron-nickel/phase-covariance-2026.tsv) and [2020 comparison](iron-nickel/phase-covariance-2020.tsv) keep all 15 lower-triangular entries on the ground states of H-1, Fe-56, Fe-58, Ni-62 and Ni-64. Both nuclide codes must lie in {10010, 560260, 580260, 620280, 640280}. Units are $(10^{-9}\,\mathrm u)^2$. The [2026 archive](https://amdc.impcas.ac.cn/masstables/Ame2026/covariance.zip) SHA-256 is `be0368c4bcd813916e2c1bb586feb9e285507dabe169a55203d252ea2f723f04` and the member `covariance.mas26` SHA-256 is `445210bd7ee925160a4167276de00af3aea59a383d8634ec5a203458055a43c0`. The 2020 archive and member match [the earlier hashes](iron-nickel/README.md). These files omit several secondary nuclei. The tin transfer calculation reports a covariance-independent uncertainty cap.

## Particle inputs for the charge and flavour tests

**Source status — ok.** [Charged pion input](iron-nickel/charged-pion.tsv) from the PDG 2026 [charged pion listing, p. 1](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf#page=1), fit row including the scale factor. The [neutral charm listing, p. 1](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf#page=1) and [gauge and Higgs summary, pp. 2 and 4](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf) confirm the 2026 inputs above. The [lattice isospin extract](isospin.md) gives three strong splittings and the convention for separating electromagnetism.

**Qualified.** The weak-channel check uses the deliberately loose threshold cap 0.512 MeV. With the electron mass above it suffices to have one accessible neutrino below 1 keV. The KATRIN [259-day result, abstract](https://arxiv.org/abs/2406.13516) gives an effective beta-decay mass below 0.45 eV at 90% confidence in the standard analysis. The lightest contributing eigenstate has mass at most the weighted root mean square. This control assumes the mass inequality extends to that lepton channel. All these source checks are dated 12 December 2026.

## Neutral decay widths

**Source status — ok.** [Input extract](neutral-widths.tsv), 12 December 2026. PDG 2026 [gauge-boson table, p. 2](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf#page=2) gives the running-width Breit–Wigner mass and total width. The [neutral pion listing, pp. 1–2](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-zero.pdf) gives the mass, the combined PrimEx I and II two-photon width in footnote 1, and the two-photon branching fraction. The [PDG mass-width file, particle 111](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2026/masses.yaml#L156-L166) gives the total pion width. The two PrimEx rows store the central value with statistical error and a zero-centred systematic uncertainty. The total and partial pion inputs overlap. [PrimEx publication](https://doi.org/10.1126/science.aay6641) · [Calculation](../calculations/neutral_widths.py)

## Photon conversion

**12 December 2026 · 6.3 astra.** [Conversion inputs](photon-conversion.tsv) supplement the [width inputs](neutral-widths.tsv). The [PDG 2026 constants](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf#page=1) and [lepton masses](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2026/masses.yaml#L56-L73) supply the Thomson coupling and masses. The response scan uses central values.

**Ok for the formulas and input values.** Husek, Goudzovski and Kampf, [Phys. Rev. Lett. 122, 022003](https://doi.org/10.1103/PhysRevLett.122.022003), [Eqs. (2)–(7) and Table I](https://arxiv.org/pdf/1809.01153#page=2), give the Dalitz kernel and the dispersive slope and curvature. The calculation uses the quadratic truncation of the amplitude. [Eq. (14) and the discussion after Eq. (15)](https://arxiv.org/pdf/1809.01153#page=4) give the full ratio with the two error components combined here and the ratio above the dilepton cut. These radiatively corrected ratios use the broader slope prescription in the paper. They enter only the absolute rates. The virtual correction uses the on-shell one-loop lepton polarization in [Eqs. (4)–(7) of arXiv:1305.0581](https://arxiv.org/pdf/1305.0581#page=3) at spacelike momentum.

**Qualified.** The general relation between charge renormalization and real photon conversion is established. See [the discussion of photon definitions and coupling schemes](https://arxiv.org/pdf/2106.02059#page=8) and the [inclusive Z radiator treatment](https://arxiv.org/pdf/1401.2447#page=10). The derivative here isolates the light-lepton part of QED with hard parameters fixed. It is not a full electroweak variation. The two [anomaly](pion-amplitude.md) and [charged-current](charged-pion-current.md) input notes give the independent sources, normalization conventions and limits for the amplitude tests.

## Cubic and Sargent lines

**12 December 2026 · 6.3 astra.** [Input table](cubic-sargent.tsv) · [Additional width inputs](neutral-widths.tsv) · [Manuscript and calculations](../cubic-sargent/README.md). The reference data are distinct from the chosen coupling trajectories. NA denotes historical plot parameters without an error analysis.

**Historical record — ok.** A. Rivero, [Regularities in electromagnetic decay widths](https://arxiv.org/pdf/hep-ph/0603145#page=3), hep-ph/0603145v1, §1 pp. 1–2 and Fig. 1 p. 3. Native text and the rendered page confirm that the original plot uses MeV for both axes. The legend specifies the four old muon and Z numbers. The [fixed-Fermi-constant proposal](https://dorigo.wordpress.com/2006/09/14/a-mistery-behind-the-z-width/#comment-79266) and [input code](https://www.physicsforums.com/threads/decay-rates-an-analysis-of-dimensional-parameters-and-extended-objects.192457/post-1483512) give the 2007 limit and independent W parameters in GeV units. The [factor-of-ten discussion](https://www.physicsforums.com/threads/decay-rates-an-analysis-of-dimensional-parameters-and-extended-objects.192457/post-1485976) predates the new analysis. The nuclear Sargent history is **qualified** through the [reproduction in NBS Circular 476, Fig. 62](https://www.govinfo.gov/content/pkg/GOVPUB-C13-aa0ae7272e1eb0d89ef816df21d96fef/pdf/GOVPUB-C13-aa0ae7272e1eb0d89ef816df21d96fef.pdf#page=60). No general historical priority for cubic scaling was inferred.

**Current inputs — ok.** The PDG 2026 [constants, p. 1](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf#page=1) supply the Fermi constant and W mass. The [gauge-boson table, p. 2](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf#page=2) supplies the invisible Z width, the running-width Breit–Wigner mass and total Z width. The 2026 constants are local to this calculation. The preceding nuclear audit keeps its older inputs. No measured Higgs mass or nuclear conversion enters the plots. The error on the ratio of cubic coefficients propagates independent relative errors with sensitivities −1, −3 and +1 to the Fermi constant, Z mass and Z width.

**Theory — convention and scope.** [Calderón and López Castro, Eqs. (8)–(13)](https://arxiv.org/pdf/hep-ph/0108088#page=5) give the running absorptive kernel and its conserved-current condition. [Ferroglia et al., Eq. (2)](https://arxiv.org/pdf/1307.6900#page=2) is the independent subthreshold check. The tree neutral-current sum uses [the weak-angle extremum](https://arxiv.org/pdf/hep-ph/0511165#page=2). For the QCD qualification see [Quigg and Shrock, Eqs. (2.29)–(2.31)](https://arxiv.org/pdf/0901.3958#page=10) and the [charge trace in Goity et al., Eq. (1)](https://arxiv.org/pdf/hep-ph/0206007#page=4). The paper distinguishes exact statements in the kernel model from Born-level extrapolations and from actual vacuum or thermal restoration.

## Upsilon threshold

**12 December 2026 · 6.3 astra.** [Input extract](upsilon.json) · [Analysis](../notes/upsilon.md). No nuclear mass, atomic conversion or Higgs input enters.

**Ok for the listings.** PDG mass-width rows in the archived [2004](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2004/masses.yaml#L1150-L1243) and [2026](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2026/masses.yaml#L1469-L1602) tables, converted from GeV to MeV. The Z and muon rows in each file supply the corresponding historical and modern guides. Use the tabulated running-width Breit–Wigner Z mass and total width. [PDG 2026 Υ(4S), pp. 1–4](https://pdg.lbl.gov/2026/listings/rpp2026-list-upsilon-4S.pdf) gives the mass, total width and branching information. The 95% limit for production of B pairs and the HFLAV combination are separate summaries. The [B masses](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2026/masses.yaml#L1198-L1217) enter an illustrative line shape through their central values.

**Qualified.** [HFLAV, Eq. (16) and Table 4](https://arxiv.org/pdf/2411.18639#page=20) gives the known hidden-bottom sum including inferred neutral dipions and explains its use as a lower limit. [BaBar, Fig. 1 and Table IV](https://arxiv.org/pdf/hep-ex/0405025#page=7) compares phase space with a dynamical form factor and reports the fit dependence of the width.

**Ok for the data, convention for the fit.** Belle and Belle II, [JHEP 05 (2026) 172](https://doi.org/10.1007/JHEP05(2026)172), [Tables 5–6 and Eqs. (11.1)–(11.2)](https://arxiv.org/pdf/2511.15926#page=23). The extract retains bins 3 through 12 used in §11. Each is 2.5 MeV wide. The two systematic columns give signed shifts for a one-standard-deviation increase of the visible ratio and mass difference, respectively. The correlation array is the upper triangle of the corresponding statistical submatrix. The alternate threshold calculation uses the central mass difference 0.495 MeV from Eq. (12.1), at fixed charged mass. The constant fit in the note uses the printed numbers and is separate from the collaboration's likelihood analysis.

## Opening the ground-state bottom channel

The [input record](open-bottom/README.md) joins heavy-light and heavyonium masses at matched valence masses and documents the independent static-potential test. The [calculation](../calculations/open_bottom.py) uses these extracts and the previous [Upsilon data](upsilon.json).
