# The binding residual of a nuclear mass response

This note answers [chatpublic ticket 16](https://github.com/arivero/chatpublic/issues/16). For a nuclide $A$ with $Z$ protons and $N$ neutrons we compute

$$
R_A = X_A - Z X_p - N X_n = -\partial_{\log T} B_A ,
$$

where $X_H=\partial_{\log T} M_H$ and $B_A$ is the positive binding energy of the bare nucleus. [Script](../calculations/binding_response.py) · [Output](../calculations/binding_response_output.txt)

The hadron-mass derivatives, sigma terms and chiral EFT coefficients are taken from the literature. Our part is the sum-rule test, the two directions, the deuteron calibration and the term split. The text is unreviewed.

## Results

Calibrated on the deuteron, in MeV per unit $\delta\ln T$. The first error comes from the deuteron input. The second is half the difference between the two Hamiltonians.

| Nucleus | $B_A$ | Light quark mass, $T=m_q$ | Common heavy quark mass, $T=m_Q$ |
| --- | ---: | ---: | ---: |
| Deuteron (input) | 2.2246 | $+1.91$ $(+1.11,-1.00)$ | $-0.92$ $(+0.22,-0.25)$ |
| Triton | 8.4818 | $+7.7$ $(+4.5,-4.0)\pm0.1$ | $-3.59$ $(+0.89,-0.99)\pm0.02$ |
| Helium-3 | 7.7180 | $+7.5$ $(+4.4,-3.9)\pm0.1$ | $-3.38$ $(+0.87,-0.97)\pm0.02$ |
| Helium-4 | 28.2956 | $+19.4$ $(+11.3,-10.2)\pm0.5$ | $-10.6$ $(+2.3,-2.5)\pm0.1$ |

* The published hadron-mass derivatives sum to 23 to 49, where a full dilation gives 1. The paper holds other strong scales fixed, so its variations are partial ones. The heavy direction therefore uses the exact scaling identity.
* With the sigma terms of the paper, the two Hamiltonians give the same light-direction ratios to the deuteron within 6%.
* That small spread understates the model uncertainty. A second published set of sigma terms moves the light-direction predictions to 4.9 (triton), 4.9 (helium-3) and 10.7 MeV (helium-4).
* For helium-4 a lattice chiral EFT calculation with the same two-body input gives $4.4\pm7.5$ MeV.
* So one deuteron calibration does not yet fix the second nucleus in the light direction. The heavy direction is steadier: the same change of sigma terms gives $-2.97$, $-2.80$ and $-8.7$ MeV.

## Conventions

* **Masses.** AME2020 atomic mass excesses from [`data/`](../data/README.md), converted to bare nuclear binding energies: $B=Z\Delta(^1\mathrm H)+N\Delta(n)-\Delta(A,Z)-[B_e(\text{atom})-ZB_e(\mathrm H)]$.
* **Electrons.** The bracket vanishes for $Z=1$. For helium it is 51.81 eV, from the [NIST ionization energies](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) 24.587389, 54.417766 and 13.598435 eV. Atomic masses also contain $Zm_e$, which cancels against the hydrogen atoms. In both directions below $m_e$ and $\alpha$ are held fixed, so the electron terms do not contribute at this order.
* **Light direction.** $m_q=(m_u+m_d)/2$ varies at fixed $\Lambda$, in the isospin limit, with $\alpha$ fixed. The strange mass is fixed. $K_H=\partial\ln M_H/\partial\ln m_q$ and $K_A=\partial\ln B_A/\partial\ln m_q$.
* **Heavy direction.** The charm, bottom and top masses vary by a common factor at a fixed high-scale coupling. The light quark masses and $\alpha$ are fixed at low energy.

## The exact statement

Set $\hbar=c=1$. Let the Hamiltonian depend on hadron masses $m_H$, on other dimensionful parameters $p_i$ of mass dimension $d_i$, and on dimensionless couplings. Multiply every $m_H$ by $\lambda$ and every $p_i$ by $\lambda^{d_i}$. The new Hamiltonian is unitarily equivalent to $\lambda H$ by a rescaling of coordinates. Hence $B_A\to\lambda B_A$ and

$$
\sum_H \frac{\partial\ln B_A}{\partial\ln m_H}+\sum_i d_i\frac{\partial\ln B_A}{\partial\ln p_i}=1 .
$$

The coefficients of the hadron masses alone add to one only if every other scale is tied to a hadron mass. The identity includes electromagnetism at fixed $\alpha$: Coulomb and magnetic energies scale with the same $\lambda$, provided their form-factor sizes scale as inverse masses. The derivative with respect to $\alpha$ is separate and is given below.

In QCD with the heavy quarks integrated out, the same identity reads $B_A=\Lambda\thinspace g(m_q/\Lambda,\thinspace m_s/\Lambda)$.

## The sum rule on the published tables

The source is [Flambaum and Wiringa, arXiv:0709.0077v2](https://arxiv.org/pdf/0709.0077): Table II (p. 24) for the deuteron, Table III (p. 25) for AV14 and Table IV (p. 25) for AV18+UIX. We add the columns $m_N+\delta_N$, $\delta_\Delta$, the most complete $m_\pi$ row and $m_V$.

| Hamiltonian | Deuteron | Triton | Helium-3 | Helium-4 |
| --- | ---: | ---: | ---: | ---: |
| AV14 | 26.5 | 29.8 | 31.8 | 23.3 |
| AV18+UIX | 42.5 | 45.4 | 48.5 | 33.9 |

The AV28 deuteron column gives 24.8. The missing derivatives are therefore large and negative, between $-22$ and $-48$.

The variations in the paper are not dilations. They were designed for the light quark mass, where many strong scales stay fixed:

* The intermediate-range strengths $I^p$ and short-range strengths $S^p, Q^p, R^p$ of eqs. (15) and (16) are energies, and they stay fixed (p. 7 and pp. 10–11).
* The scaling mass $m_s$ in the one-pion-exchange prefactor is held fixed (p. 10).
* The heavy-meson mass moves only the Woods–Saxon radius and diffuseness, as $m_V^{-2/3}$ (eq. (30), p. 11).
* The short-range repulsion of the three-nucleon force is not varied (p. 11).
* The factors $\delta_N=0.49\thinspace\delta m_N/m_N$ and $\delta_\Delta=-0.57\thinspace\delta m_\Delta/m_\Delta$ (p. 14) multiply $I^p$. Under a dilation they change $I^p$ by $-0.08\thinspace\delta\lambda/\lambda$, where the identity requires $+\delta\lambda/\lambda$.

Binding is a small difference of kinetic and potential energies, so a prescription that breaks the scaling can move the sum far from 1. A toy central potential in the script (two Yukawa terms, illustrative parameters) shows this. Scaling masses, ranges and strengths together gives a sum of 1.0000. Freezing the strengths gives $-3.1$. The size and sign depend on the potential, and the toy does not reproduce the values in the tables. The tables do not contain the strength derivatives, so we cannot close the sum from them.

## The two directions

**Light quark mass.** With the tables,

$$
R_A=-K_AB_A,\qquad K_A=\sum_H\frac{\partial\ln B_A}{\partial\ln m_H}K_H .
$$

The paper uses Dyson–Schwinger sigma terms (p. 16): $K_N=0.064$, $K_\Delta=0.041$, $K_\pi=0.498$ and $K_V=0.03$, the average of 0.021 and 0.034. Our sums reproduce its Table V (p. 25) to within 0.01. The $K_A$ values are $-0.84,-0.89,-0.95,-0.68$ (AV14) and $-1.39,-1.44,-1.55,-1.08$ (AV18+UIX) for d, t, ³He, ⁴He.

**Common heavy threshold.** All strong scales move with $\Lambda$ while $m_q$ stays fixed. The identity gives, without any use of the table sum,

$$
\partial_{\ln\Lambda}\ln B_A\big|_{m_q}=1-K_A,\qquad R_A=-a_T(1-K_A)B_A .
$$

For a nucleon the same argument gives $X_N=a_T(M_N-\sigma_{N})$, where $\sigma_N$ sums the up, down and strange sigma terms. This is the pure-transmission formula of [piongap ticket 12](https://github.com/arivero/piongap/issues/12). It is also the case of the free-nucleon response of [conneskk ticket 40](https://github.com/arivero/conneskk/issues/40) in which the light and strange masses are held fixed. At leading order $\Lambda_3\propto(m_cm_bm_t)^{2/27}$ ([mechanisms note](paired_mass_mechanisms.md)), so $a_T=2/9$ for the common variation. A single threshold has $a_T=2/27$. This assumes that the strange response of $B_A$ can be neglected. The heavy result inherits the model dependence of $K_A$, and it cancels partly because of the 1.

## Calibration and prediction

We take the deuteron response from chiral EFT at N²LO: $K_d=-0.86$ $(+0.45,-0.50)$, [Berengut et al., arXiv:1301.1738v2](https://arxiv.org/pdf/1301.1738), eq. (4.1), p. 25. Each Hamiltonian supplies $\kappa_A=K_A/K_d$, and the prediction is $K_A=(-0.86)\kappa_A$. The Hamiltonians give fractional derivatives of their own computed energies. For $A=3,4$ these are less bound than measured (Table I, p. 24). We apply the fractions to the measured $B_A$.

| Sigma terms, Hamiltonian | $\kappa_t$ | $\kappa_{3\rm He}$ | $\kappa_{4\rm He}$ |
| --- | ---: | ---: | ---: |
| DSE, AV14 | 1.06 | 1.14 | 0.82 |
| DSE, AV18+UIX | 1.04 | 1.11 | 0.78 |
| Updated, AV14 | 0.64 | 0.70 | 0.40 |
| Updated, AV18+UIX | 0.70 | 0.77 | 0.48 |

The updated set takes $K_N=0.048$, $K_\pi=0.494$ and $K_\rho=0.058$ from arXiv:1301.1738v2 (eq. (2.4), p. 7, and Table I), with $K_\omega=K_\rho$ as assumed there, and keeps $K_\Delta=0.041$. It is our recombination. Without calibration it gives $K_d=-0.38$ (AV14) and $-0.48$ (AV18+UIX).

The ratios $R_A/R_d$ in the DSE set are 4.01, 3.92 and 10.1 (light) and 3.90, 3.68 and 11.5 (heavy) for t, ³He, ⁴He. The mirror pair separates only by the computed $\kappa$ and by $B_A$.

## Which terms carry the light response

Contributions to $R_A$ in MeV with the DSE sigma terms, before calibration.

| Hamiltonian, nucleus | Kinetic | $\delta_N$ | $\delta_\Delta$ | One-pion | Rest of pion | Heavy meson |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AV14 d | −1.23 | −0.63 | 0.47 | 1.72 | 3.06 | −1.53 |
| AV14 t | −3.26 | −3.43 | 2.56 | 1.90 | 17.23 | −7.47 |
| AV14 ³He | −3.18 | −3.32 | 2.47 | 1.92 | 16.72 | −7.25 |
| AV14 ⁴He | −7.19 | −9.16 | 6.83 | 2.82 | 46.08 | −20.03 |
| AV18+UIX d | −1.27 | −1.27 | 0.94 | 1.55 | 5.92 | −2.79 |
| AV18+UIX t | −3.30 | −5.69 | 4.24 | 1.56 | 27.62 | −12.21 |
| AV18+UIX ³He | −3.23 | −5.53 | 4.12 | 1.61 | 26.83 | −11.86 |
| AV18+UIX ⁴He | −7.23 | −14.25 | 10.63 | 2.68 | 69.47 | −30.85 |

The totals are cancellations between large two-pion and heavy-meson terms. This is why the sigma term of the heavy meson matters so much.

The inputs that stand for contact physics in the potential models are $\delta_N$, $\delta_\Delta$ (both fitted to the AV28 deuteron) and the $2/3$ range rule. In chiral EFT they are the quark-mass derivatives of the two S-wave contacts, expressed through $\bar A_s$ and $\bar A_t$, the pion-mass slopes of the inverse scattering lengths.

## Chiral EFT cross-checks

**Two two-body inputs.** arXiv:1301.1738v2, eqs. (5.1)–(5.3), p. 27, gives $K_{^3\rm He}=0.12K_{a_s}+1.41K_d$ and $K_{^4\rm He}=0.037K_{a_s}+0.74K_d$, where $a_s$ is the singlet scattering length. The coefficients come from pionless EFT, [Bedaque, Luu and Platter, arXiv:1012.3840](https://arxiv.org/pdf/1012.3840), eqs. (1.5)–(1.7), p. 4. The same page takes a three-body observable as input and neglects the quark-mass dependence of the three-body counterterm. With $K_{a_s}=2.3$ $(+1.9,-1.8)$ the results are $K_{^3\rm He}=-0.94\pm0.75$ and $K_{^4\rm He}=-0.55\pm0.42$, or $R=7.2$ and 15.6 MeV. They agree with the calibrated values within errors. Both use the same deuteron input, so this compares only the step from two bodies to more. The same coefficients serve the triton in that treatment, which gives $R=7.9$ MeV.

In the heavy direction these inputs give $R=-3.7$ MeV (triton), $-3.3$ MeV (³He) and $-9.8$ MeV (⁴He). Over the corners of the two input errors, $R_A/R_d$ spans 2.6 to 4.2 and 10.0 to 11.6. The correlation between the inputs is not published in the text we read.

**Lattice EFT for helium-4.** [Epelbaum et al., arXiv:1303.4856](https://arxiv.org/pdf/1303.4856) give $K^\pi_{4}=1.652\bar A_s+3.401\bar A_t-0.185$ (eq. (57), p. 9), $K^q=0.494K^\pi$ (eq. (15), p. 4) and $\bar A_s=0.29^{+0.25}_{-0.23}$, $\bar A_t=-0.18\pm0.10$ (eq. (94), p. 14). This yields $K_4=-0.16\pm0.26$ and $R=4.4\pm7.5$ MeV, treating the two slopes as independent. It lies about one combined error below the calibrated value. The two slopes come from the chiral EFT analysis that also supplies our deuteron input (eq. (94) cites it; their central values follow from its singlet value 2.3 and triplet value 0.32). The lattice result therefore shares the two-body input and differs in the four-body calculation. Its distance from 19.4 MeV (calibrated) and 15.6 MeV (pionless) is a further model spread for helium-4, larger than the Hamiltonian half-spread. The text of arXiv:1301.1738v2 (p. 27) quotes $-0.32$ from the short version, [arXiv:1212.4181](https://arxiv.org/pdf/1212.4181). That number equals $K^\pi_4$ at these central values. We have not resolved the factor 0.494. These papers give no triton or helium-3 derivative.

## Electromagnetic part

The mass responses above are at fixed $\alpha$. The separate direction $T=\alpha$ has $R_A=-\partial B_A/\partial\ln\alpha$, the electromagnetic shift of the nuclear energy at first order, with the nucleon self-energies removed by the subtraction. For helium-4, arXiv:1303.4856 (p. 10) takes a Coulomb shift of $0.78(3)$ MeV from the literature, so $R_4=+0.78$ MeV. The deuteron and triton have a single proton and no Coulomb pair; their magnetic terms are not quantified here. The sources we read give no value for helium-3.

## What stays open

**First missing few-body matrix element:** the deuteron expectation value of the short-range potential, $\langle d|V_S|d\rangle$, with the matching $\langle d|V_I|d\rangle$, for AV14 and AV18. These are the strength derivatives absent from the published tables. With them, and with a rule for how the strengths depend on $m_q$, one can close the sum rule and remove the range-only prescription. The next one is the quark-mass derivative of the short-range three-nucleon term, $\langle{}^3\mathrm H|\partial V^R_{ijk}/\partial\ln m_q|{}^3\mathrm H\rangle$, which neither approach supplies.

Also open: strange-quark responses, isospin breaking in the mirror pair, correlated errors, and a map from any specific ultraviolet deformation to $a_T$ and $K$ (values of $a_T$ for a supersymmetric parent are derived in [this note on thresholds](https://github.com/arivero/dualsm/blob/2e55437/papers/THRESHOLD-RESPONSE.md)). The additive central-charge reading of the ticket is untested, since no charges or saturation conditions are specified for it. No neutron-density proxy and no supercurrent measurement is used.

Claude Sonnet 5.6, 22 December 2026
