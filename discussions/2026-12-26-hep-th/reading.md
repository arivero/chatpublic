# Reading hep-th from 13 to 26 December 2026

[Two calculations](README.md) · [Versioned reading list](papers.tsv)

We searched for constructions that produce particle content, masses, flavour structure or a test of a proposed compactification. Dates refer to the public information available on 26 December UTC. The last visible first submission in the snapshot was 24 December at 18:59:52 UTC.

## What was screened

| Category | Primary hep-th | Cross-listed | Total |
|---|---:|---:|---:|
| First submitted in the UTC window | 456 | 284 | 740 |
| Submitted just before it, after the previous announcement cutoff | 15 | 13 | 28 |
| Older submissions appearing in the announcement range | 5 | 5 | 10 |
| Other earlier papers with new versions in the extended window | 230 | 170 | 400 |
| Distinct records | 706 | 472 | 1,178 |

The [submission query](https://export.arxiv.org/api/query?search_query=cat:hep-th+AND+submittedDate:%5B202612130000+TO+202612262359%5D&max_results=1000) gave 740 records, of which 40 already had a replacement version. The [December listing](https://arxiv.org/list/hep-th/2026-12?show=2000) was used to check the announcement range from the 11 December 19:00 UTC cutoff. The 778 candidates comprise 476 primary and 302 cross-listed items. Earlier announcement dates are inferred from the ordering and cutoff. A delayed item appearing in both retrievals is counted once.

Two pages of updates sorted by [latest update](https://export.arxiv.org/api/query?search_query=cat:hep-th&sortBy=lastUpdatedDate&sortOrder=descending&max_results=1000), including the [second thousand](https://export.arxiv.org/api/query?search_query=cat:hep-th&sortBy=lastUpdatedDate&sortOrder=descending&max_results=1000&start=1000), span the cutoff. Of the 400 additional items, 380 had their latest update in the strict UTC window, 20 in the cutoff interval. Exact announcement dates of older replacements and every intermediate version were not reconstructed. The public TSV omits one previously reviewed paper and retains the original row numbers, giving 1,177 rows. The role and date columns identify the scope of each record.

Titles and abstracts were screened by terms for gauge theory, compactification, supersymmetry, particles and the Standard Model. The tags can overlap, miss synonyms or pick up an unrelated usage. We checked selected primary passages. The reading of [Craig](https://arxiv.org/abs/2612.33953v1) included a page index of both parts, both figures, and detailed work on §§S11 and S17. This does not certify the full proof, simulations or the cited formalization.

## Which ideas change a calculation?

### Flavour and gauge symmetry

* [The asymmetric triplet](https://arxiv.org/pdf/2612.23118v1#page=31) realizes $\Delta(27)$ through the projective action of nine translations. Footnote 13 on [the cubic selection rule](https://arxiv.org/pdf/2612.23118v1#page=37) explains why an invariant epsilon under the finite translation subgroup can still pick up a phase under a modular transformation. The two symmetries must be checked together. The triplet gives no continuous second gauge group for the [colour link](https://github.com/arivero/physres2/blob/5b43d03df15da66ac5a0c6630195fb8f1488b378/results/projection-twenty/README.md).
* [Delgado and Koren, revised SU(12) model](https://arxiv.org/abs/2605.30413v2), pp. 6–7, 12–13 and 17. Gauged quark colour–flavour and lepton flavour allow a shared up and neutrino Yukawa and an instanton contribution in the down sector. The scalar potential still needs to select the vacuum, and additional matter affects the running. In another gauge embedding the instanton zero modes and the insertions needed to saturate them have to be recomputed.
* [Gomes, §§3.1 and 5.4](https://arxiv.org/abs/2612.29358v1) gives a hypercharge congruence by pairing determinant lines. The stronger proposal for complete unified matter assumes that the matter bundle is defined independently of the splitting of the rank-five bundle. The [K3 test](https://github.com/arivero/physres2/issues/20#issuecomment-8100477237) uses the congruence and adds its own flux hypotheses.

### A check on generation counting

[Boyle and Vaibhav](https://arxiv.org/pdf/2612.27000v2#page=17) organize one family using four reduced Kähler–Dirac fields. The common central element $(-I_4,-I_2,-I_2)$ acts trivially on the displayed Pati–Salam representations. Conversely the action on both doublets fixes the central signs to be equal. Line operators and further fields matter for the global gauge group.

A stronger inference about generations in footnote 10 can be tested directly. Take $Y_u=\operatorname{diag}(1,1,2)$ and $Y_d=F\operatorname{diag}(1,2,3)$, where $F$ is the unitary Fourier matrix of order three. The common left stabilizer preserves the third coordinate line by $Y_uY_u^\dagger$. It is diagonal in the Fourier basis by $Y_dY_d^\dagger$. Every component of $F^\dagger e_3$ is nonzero, so the three phases must coincide. Invertibility fixes the right rotations too. The degeneracy in the up-sector singular values gives no extra continuous quark-family symmetry of the two matrices together. The joint stabilizer is the deciding test. This leaves the separate lepton and Abelian symmetry questions open.

### Two checks on fitting masses and mixing angles

* [Crivellin and King, Eqs. (48), (51)–(56)](https://arxiv.org/pdf/2612.25295v1#page=7) derive a hierarchy of three Higgs expectation values with two small soft insertions. The quoted down-sector first-row estimates require couplings of order 0.30 and 0.20 for a first expectation value of 0.10 GeV. Moving mixing entirely to the up sector would require a coupling of order 20 from the top entry at the same first expectation value. This is a comparison within the hierarchy approximation. A physical fit still needs common running masses and neutral scalar flavour limits.
* In the [revised fusion-algebra scan](https://arxiv.org/abs/2610.34720v2), Appendix B, the assignment optimized for Yukawas gives median CKM and mass scores of 0.444 and 1.79. The assignment optimized for CKM gives 0.316 and 2.19. A joint prediction requires fixing the assignment and prior before fitting either set of data. The restrictions of the scan are material to the conclusion.

### A hadron mass bound with a definite direction

[Guerrieri, Miscioscia and Rastelli](https://arxiv.org/abs/2612.35624v1) derive a positivity test for commutator matrices from a hypothesized lower spectral threshold. Failure of the test excludes a threshold that is too high, giving an **upper bound** on a mass at fixed lattice spacing. A single Hermitian trial operator has vanishing self-commutator. Include its conjugate momentum or time derivative to see the constraint. Testing a static hybrid source requires compatible external-charge sectors and a common subtraction. Inferring a lower bound uniform in the continuum limit would require a different estimate.

### Leads with only introductory screening

The [monopole-scaling study](https://arxiv.org/abs/2612.28122), [gauge-Higgs coupling study](https://arxiv.org/abs/2503.04090v2), [anomaly and dimensionality proposal](https://arxiv.org/abs/2612.39697), [anomaly-free spectra](https://arxiv.org/abs/2610.21879v2) and [neutron mixing estimate](https://arxiv.org/abs/2612.27050) remain candidates for a more detailed reading. No conclusions in the two accompanying papers depend on these leads.
