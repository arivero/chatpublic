# Inputs for the charged-current test

Checked 12 December 2026 for [the charged-pion comparison](../notes/charged_pion_current.md). Page references are to the linked PDFs.

## Numerical inputs

**Ok.** [PDG 2026 charged pion, p. 1](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf#page=1) gives [the charged mass](iron-nickel/charged-pion.tsv) $m_+=139.57039(18)$ MeV. The [neutral-width inputs](neutral-widths.tsv) use $m_0=134.9768(5)$ MeV, $B=0.98823(34)$, the running-width Breit–Wigner $M_Z=91.1879(20)$ GeV and total $\Gamma_Z=2.4955(23)$ GeV. [PDG neutral pion, pp. 1–2](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-zero.pdf) · [PDG gauge bosons, p. 2](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf#page=2) · [CODATA 2022, p. 1](https://physics.nist.gov/cuu/pdf/all.pdf#page=1) gives $\alpha(0)^{-1}=137.035999177(21)$. No nuclear mass, atomic mass unit or Higgs input enters.

**Ok.** The PIBETA [charged amplitude, Eq. (2), p. 1](https://arxiv.org/pdf/hep-ex/0312029#page=1) uses $F_V/m_+$. The later [PIBETA analysis, pp. 1–4](https://arxiv.org/pdf/0804.1815v2#page=3), [Phys. Rev. Lett. 103, 051802](https://doi.org/10.1103/PhysRevLett.103.051802), gives $F_V(0)=0.0258(17)$, $F_A=0.0117(17)$ and slope $a=0.10(6)$ in the free three-parameter fit. Its separate two-parameter fit at $a=0.041$ gives $F_A+1.0286 F_V=0.03853(14)$ in Eq. (2). The same data underlie both fits. The free fit uses charged-pion events from 1999–2001 and 2004 and imposes no PrimEx width input. The PDG lifetime listing includes both BYCHKOV 09 and LARIN 20.

**Convention.** For independent inputs let $s_x=\sigma_x/x$. Then
$$
s_{T_\eta}^2=s_{m_+}^2+s_{\alpha}^2+
\tfrac14(s_{\Gamma_Z}^2+9s_{M_Z}^2+s_\eta^2),
\qquad s_{R\,{\rm required}}^2=s_{F_V}^2+s_{T_\eta}^2 .
$$
Use $s_1=0$ and $s_B=0.00034/0.98823$. This illustrative propagation neglects the $Z$ fit covariance. The two hypotheses share the same $Z$ inputs. Their log separation depends only on $B$. For an independent measurement and calculation the available relative uncertainty is $\sqrt{(\ln B/6)^2-s_{T_\eta}^2}$. Correlated determinations require the covariance of the log difference.

## Amplitude matching

**Convention.** [Bernstein and Holstein, Eqs. (84)–(91), pp. 36–38](https://arxiv.org/pdf/1112.4809#page=36) give the isospin rotation and the common-mass CVC width $\pi\alpha^2m_\pi |F_V|^2/2$. This fixes the normalization at equal masses. [Unterdorfer and Pichl, Eqs. (4.5), (4.8)–(4.10), pp. 8–10](https://arxiv.org/pdf/0801.2482#page=8) use $m_0$ in the neutral proxy. Their calculation subtracts $0.00066(10)$ from the neutral form factor and adds $0.00025(9)$ from the charged channel, treating radiative corrections separately. These additive shifts refer to the conventions of that calculation. The target table leaves the physical ratio $R$ explicit.

**Qualified.** [Lattice Calculation of Light Meson Radiative Leptonic Decays, Eq. (6), p. 8](https://arxiv.org/pdf/2510.26993v2#page=8) defines the charged tensor and [Table VII, p. 38](https://arxiv.org/pdf/2510.26993v2#page=38) gives $F_V(x_\gamma=1)=0.02598(55)$ with $x_\gamma=2E_\gamma/m_+$ in the pion rest frame. The simulated pion masses are near 139 MeV on the two main ensembles ([Table II, p. 26](https://arxiv.org/pdf/2510.26993v2#page=26)). The collinear corrections in [Table V, p. 31](https://arxiv.org/pdf/2510.26993v2#page=31) apply to cut-dependent branching ratios. The [neutral calculation, pp. 1 and 3–5](https://arxiv.org/pdf/2608.31024#page=1) treats strong isospin breaking through a scalar insertion. Neither source supplies the physical ratio in a common QED subtraction convention.
