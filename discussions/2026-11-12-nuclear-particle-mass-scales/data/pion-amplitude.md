# Inputs for the neutral-pion amplitude test

**12 December 2026 · 6.3 astra**

The [calculation](../notes/pion_amplitude.md) uses the [neutral-width inputs](neutral-widths.tsv) and [PDG 2026 references](README.md#neutral-decay-widths) for the running-width Breit–Wigner $Z$, the neutral pion, the branching fraction and combined PrimEx I and II. No nuclear mass, atomic mass unit or Higgs mass enters. The following inputs are specific to the amplitude comparison.

| Quantity | Value | Role |
|---|---:|---|
| Charged-pion decay constant $F_{\pi^\pm}$ | $92.320\pm0.097$ MeV | Weak-decay normalization of the anomaly |
| Reference two-photon width $G_0$ | $7.743\pm0.016$ eV | Use this quoted result once. Its error already includes the decay constant. |
| Continuum quark-mass correction $\Delta K/K_0$ | $0.023\pm0.014$ | The central value sets the unit of the interpolation. The error concerns the physical correction. |
| Continuum two-photon width | $8.09\pm0.22$ eV | Same lattice calculation as the preceding row |

**Ok for the quoted numbers.** The [2026 lattice preprint, Eqs. (1)–(2)](https://arxiv.org/pdf/2608.31024#page=1) uses the charged-pion weak decay and quotes PrimEx separately. [Equations (8)–(11)](https://arxiv.org/pdf/2608.31024#page=2) fix the reference by the anomalous axial Ward identity and extract the pion pole with real photons. [Equation (17)](https://arxiv.org/pdf/2608.31024#page=3) uses $m_u/m_d=0.462(12)$. [Table I and Eqs. (18)–(19)](https://arxiv.org/pdf/2608.31024#page=5) give the continuum correction and the width using the linearized rate shift. The continuum extrapolation has two lattice spacings. PrimEx supplies no fitted normalization.

**Qualified.** The [supplement, pp. 10–11](https://arxiv.org/pdf/2608.31024#page=10) estimates a finite-volume effect of order 6% **of the correction** and an electromagnetic shift in the decay constant of order 0.1 MeV. The latter uses resonance saturation. These are size estimates, with no assigned Gaussian errors here.

**Ok for the reported chiral calculations, qualified for precision comparisons.** The [2009 NNLO calculation, Eq. (56) and summary](https://arxiv.org/pdf/0901.4688#page=15) gives $8.09\pm0.11$ eV using the charged-pion weak decay and the $\eta\to\gamma\gamma$ width to constrain the mixing contribution. The [2026 large-$N_c$ chiral calculation, Eqs. (76)–(78) and Table II](https://journals.aps.org/prd/pdf/10.1103/34vs-mxqp#page=12) includes electromagnetic effects on mixing. Its three fits give $7.83(1),7.83(1),7.82(1)$ eV. Inputs include the $\eta'\to\gamma\gamma$ width and a sum-rule estimate. The table excludes the uncertainty of $f_{\pi^\pm}$ and gives no complete truncation error. Both calculations predict the two-photon width without using the PrimEx width as input.
