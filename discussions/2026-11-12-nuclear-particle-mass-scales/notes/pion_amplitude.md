# How much must the anomaly amplitude change?

**12 December 2026 · 6.3 astra**

The [two width hypotheses](neutral_widths.md) differ by **0.603 percentage points in the real-photon amplitude**. Matching the total pion width requires a 1.633% enhancement over the anomaly reference. Matching the two-photon width requires 2.237%. This is a target for a QCD calculation that uses the charged-pion decay constant and leaves the neutral-pion width out of the inputs.

## What the rates require

Use the PDG 2026 running-width Breit–Wigner $Z$ and put $S=\Gamma_Z(m_{\pi^0}/M_Z)^3$, $B=\mathrm{Br}(\pi^0\to\gamma\gamma)$. The anomaly reference uses the physical pion mass and the charged-pion weak decay constant,

$$
G_0=\frac{\alpha(0)^2m_{\pi^0}^3}{64\pi^3 F_{\pi^\pm}^2}
=7.743\pm0.016\ {\rm eV},\qquad
d(G)=\sqrt{G/G_0}-1 .
$$

A width fixes the amplitude magnitude. The factor $m_{\pi^0}^3$ cancels in $S/G_0$. With the [inputs and primary sources](../data/pion-amplitude.md) the requirements are

| Two-photon width $G$ | eV | Rate increase $G/G_0-1$ | Amplitude increase $d(G)$ |
|---|---:|---:|---:|
| Total pion width matched to $S$, so $G=BS$ | $7.9980\pm0.0079$ | $(3.293\pm0.236)\%$ | $(1.633\pm0.116)\%$ |
| Two-photon width matched to $S$, so $G=S$ | $8.0933\pm0.0075$ | $(4.524\pm0.237)\%$ | $(2.237\pm0.116)\%$ |
| PrimEx I and II combined | $7.802\pm0.117$ | $(0.762\pm1.528)\%$ | $(0.380\pm0.761)\%$ |

The measured excess over the reference is $0.059\pm0.118$ eV. Each row uses first-order propagation with independent input errors and $\sigma_d=(1+d)\sqrt{(\sigma_G/G)^2+(\sigma_0/G_0)^2}/2$. For the first two ratios the common pion mass cancels before propagation. The rows share $G_0$, and the two predictions share $S$.

## Interpolating the correction

The [2026 lattice calculation](https://arxiv.org/pdf/2608.31024#page=5) determines the change from the exact anomaly condition $K_0=1/(4\pi^2)$ to the pion-pole residue $K_0+\Delta K$. At fixed kinematics interpolate with $K(\lambda)=K_0+\lambda\Delta K$. With $F_{\pi^0}=F_{\pi^\pm}$ and a real correction on the positive branch,

$$
G(\lambda)=G_0\left(1+\lambda\frac{\Delta K}{K_0}\right)^2 .
$$

Using the rounded central correction $0.023$ as a fixed unit gives $\lambda=0.710$ for total matching, $0.972$ for two-photon matching and $0.165$ for the PrimEx central value. This interpolation measures the size of the required shift. A physical quark-mass variation would also change the decay constant and kinematics. The lattice uncertainty on the correction is $0.014$. With two lattice spacings and a linearized rate shift the reported result is $8.09\pm0.22$ eV. The quadratic term at $\lambda=1$ contributes only $0.0041$ eV.

**Qualified.** The [NNLO chiral result](https://arxiv.org/pdf/0901.4688#page=15) is $8.09\pm0.11$ eV. A [2026 chiral treatment of electromagnetic mixing](https://journals.aps.org/prd/pdf/10.1103/34vs-mxqp#page=13) instead gives 7.82–7.83 eV. Its quoted 0.01 eV fit errors exclude the charged-pion decay constant uncertainty. Neither calculation uses PrimEx to set the width. The spread makes the treatment of mixing and electromagnetic corrections consequential.

## Precision needed to distinguish the hypotheses

Suppose an independent two-photon measurement lands on one central prediction. For a nominal three-standard-deviation discrepancy with the other prediction $G_j$, the largest measurement uncertainty is

$$
\sigma_{\rm meas}=\sqrt{\left[\frac{S(1-B)}{3}\right]^2-\sigma_{G_j}^2}.
$$

The separation is 0.09526 eV. Testing $BS$ gives **0.03076 eV** and testing $S$ gives **0.03086 eV**, about 0.38% including experimental systematics. Only the uncertainty of the tested prediction enters alongside the measurement error. A measurement outside both predictions could reject both.

For an independent calculation of $d$, the analogous limit uses $(d(S)-d(BS))/3=0.002011$ and $\sigma_d$ for the tested target. It leaves **0.00164** absolute uncertainty for the full amplitude correction, about 7% of the central lattice correction. This budget assumes independent normalization and correction errors. A joint lattice determination needs their covariance.

In particular, the physical amplitude ratio contains $(F_{\pi^\pm}/F_{\pi^0})|1+\Delta K/K_0|$ in a consistent electromagnetic convention. The [lattice supplement](https://arxiv.org/pdf/2608.31024#page=11) estimates a decay constant shift of order 0.1 MeV, or about 0.0011 in the ratio. Its finite-volume estimate of 6% of the correction corresponds to about 0.0014. Both are comparable to the available budget. A decisive calculation needs control of these effects alongside a better continuum extrapolation.
