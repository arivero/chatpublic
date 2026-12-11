# Can the charged pion select the nuclear pair?

**12 December 2026 · 6.3 astra**

Among the 2,687 unflagged AME2026 rows, **only iron-58 and nickel-62** can jointly saturate the proposed mass bound near the measured neutral charm mass once the charged pion obeys it too. Here “near” means the PDG 2026 fit $1864.84\pm0.04$ MeV expanded to three quoted standard uncertainties on each side. The nearest competing pair starts at 1864.97122 MeV. The measured central value lands in the gap between the two intervals.

This is conditional on exact saturation of two different compositions, conservation of net light flavours in the strong and electromagnetic sector, and the [common factor linking nuclear charge lengths to particle scales](tin_charge_bounds.md#a-particle-mass-test-that-survives-a-common-scale-factor). The data test that construction. They leave the origin of the matching law open.

## Why the pion matters

Write $C(N,Z)=Nc_n+Zc_p$ with two complex coefficients. The nuclear condition is $|C_i|\le M_i$. A saturated nucleus has equality. Take $U,D$ to count net up and down flavours, including negative contributions from antiquarks. For ordinary nuclei $U=N+2Z$ and $D=2N+Z$. Extending additivity to these conserved charges gives

$$
 N=(2D-U)/3,\qquad Z=(2U-D)/3,\qquad
 \pi^+:(U,D)=(1,-1)\ \longrightarrow\ (N,Z)=(-1,1).
$$

Thus **if the same mass bound holds for the pion**,
$$
 |c_p-c_n|\le M_{\pi^\pm}=139.57039(18)\ {\rm MeV}.
$$

The coordinates of a pion here are charge coordinates. No nuclear constituents are assigned to it. This extension also follows from requiring a common stable chemical-potential domain. For each phase $\phi$ set $\mu_j=\operatorname{Re}(e^{-i\phi}c_j)$ for $j=n,p$. A state of mass $M$ can enter at zero momentum with cost $M-N\mu_n-Z\mu_p$. Requiring a nonnegative cost for every phase gives exactly the norm bound. The two charged pions test opposite signs of $\mu_p-\mu_n$. Further phases of matter can give extra restrictions. The calculation checks the specified states only.

**Source status — ok for inputs, qualified for the extension.** [PDG 2026 charged pion listing, p. 1](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf#page=1) gives the mass. [Son and Stephanov, *QCD at Finite Isospin Density*, p. 2](https://arxiv.org/pdf/hep-ph/0005225#page=2) gives the charged pion fields and the finite-isospin threshold in the stated QCD setting. The all-phase condition and the use of the physical charged mass with weak reactions omitted are additional hypotheses here.

## Searching every pair without fitting a phase

Let $y=Z/A$, $f_i=M_i/A_i$ and put

$$
 g(y)=|(1-y)c_n+yc_p|^2,\qquad r=|c_p-c_n|^2 .
$$

Since $\sqrt{g}$ is a convex function of $y$, only points on the **lower convex hull** of $(y_i,f_i)$ can saturate. At any intermediate composition the straight line between two bounding masses lies above the interpolated charge norm. The scan keeps collinear points, and at identical compositions it retains the least mass per baryon.

For any proposed pair $a,b$ with different compositions, set $w=(y-y_a)/(y_b-y_a)$. There is just one free real parameter left,
$$
 g(y)=(1-w)f_a^2+w f_b^2 + r(y-y_a)(y-y_b).
$$
The endpoint vectors have lengths $f_a,f_b$ and separation $\sqrt r\,|y_a-y_b|$. An ordinary triangle exists exactly for
$$
 \frac{(f_a-f_b)^2}{(y_a-y_b)^2}\le r\le
 \frac{(f_a+f_b)^2}{(y_a-y_b)^2}.
$$
Construct the two vectors in a plane and continue their affine interpolation to $y=0,1$ to recover $c_n,c_p$. Every nuclear inequality $g(y_i)\le f_i^2$ is linear in $r$. Intersect those half-lines with the triangle interval and $r\le M_{\pi^\pm}^2$. Both endpoints are attainable, and this exhausts even nonaligned complex charges.

Use $y_t=50/132$, $y_\alpha=1/2$ and $y_s=100/232$ for tin-132, helium-4 and the tin sum. The particle assignments are
$$
 \kappa=\frac{v}{264\sqrt{g(y_t)}},\qquad
 m_{D^0}=2\kappa\sqrt{g(y_\alpha)},\qquad
 M_Z+M_H=232\kappa\sqrt{g(y_s)} .
$$
Each squared mass on the right after eliminating $\kappa$ is a ratio of two affine functions of $r$ with positive denominator here. Thus its extrema occur at the endpoints. The pair of squared observables traces a straight segment. A measured charm value selects a point on that segment whenever the charm projection varies.

## What changes in the data

The two evaluations both give 19 hull points and 35 allowed pairs before the pion test. Four intersect the stated charm window. These are Fe-58 with Ni-62, Fe-56 with Ni-62, and the free proton with either Ni-62 or Fe-56. The pion leaves 22 pairs in AME2020 and 21 in AME2026 over the entire mass range. In each scan only Fe-58 with Ni-62 intersects the window. Including every flagged extrapolation preserves this selection in both editions.

| AME2026 unflagged, exact saturation | Nuclear constraints alone, $m_{D^0}$ (MeV) | Including charged pions (MeV) |
|---|---:|---:|
| Fe-58 and Ni-62 | 1864.66761–1864.82328 | **1864.76965–1864.82328** |
| Fe-56 and Ni-62 | 1864.80023–1865.06562 | 1864.97122–1865.06562 |
| Proton and Ni-62 | 1864.66761–1864.80023 | Empty |
| Proton and Fe-56 | 1864.80023–1865.32721 | Empty |

**A close match that fails.** Fe-56 minimizes nuclear mass per baryon, while Ni-62 maximizes binding per baryon. Saturating both and then increasing the relative phase up to proton saturation gives 1864.80017 MeV on AME2020 and 1864.80023 MeV on AME2026. These lie just 1.82 and 1.76 keV below the [helium–deuteron value](light_mass_controls.md) of 1864.80199 MeV. The choice was examined after the charm comparison was known. Its AME2026 endpoint requires $|c_p-c_n|=234.03$ MeV. Even matching the measured central charm mass requires 215.78 MeV. The charged pion is too light for both.

**The surviving branch.** The earlier [Fe-58 and Ni-62 construction](iron_nickel_charm.md) now gives a correlated range

| AME2026 boundary | $m_{D^0}$ (MeV) | $M_H$ with Breit–Wigner $Z$ (GeV) |
|---|---:|---:|
| Pion saturated | 1864.76965 | 125.15163 |
| Helium–deuteron value imposed | 1864.80199 | 125.15854 |
| Aligned nuclear charges | 1864.82328 | 125.16308 |

The middle point requires $|c_p-c_n|=87.94$ MeV. The highest allowed charm mass is 16.72 keV below the measured central value, only 0.42 of the current experimental uncertainty. A future result near 1864.84 MeV with about 5 keV standard uncertainty would test the entire two-saturation construction, including alternative pairs. The endpoint precision is conditional. The previous [13 keV relaxation of iron saturation](iron_nickel_charm.md#the-aligned-result-and-its-uncertainty) illustrates the scale of a possible escape.

## If only one nuclear mass saturates

Fix $v$ and $m_{D^0}$ instead. Write $G(y)=\kappa^2g(y)=L(y)+\rho h(y)$, where $L$ interpolates $(v/264)^2$ at $y_t$ and $(m_{D^0}/2)^2$ at $y_\alpha$, $h=(y-y_t)(y-y_\alpha)$ and $\rho=\kappa^2 r$. At least one nuclear equality forces $\kappa^2=\max_i G(y_i)/f_i^2$. The pion condition $\rho\le M_\pi^2\kappa^2$ becomes
$$
 \rho\le\max_i\frac{M_\pi^2 L(y_i)}{f_i^2-M_\pi^2 h(y_i)} .
$$
Every denominator is positive on the table. The other end comes from the triangle lower limit applied to the two scaled lengths. Since $h(y_s)<0$, a larger $\rho$ lowers the Higgs mass at fixed $Z$.

For the PDG central charm input the allowed **Breit–Wigner result is 125.15515–125.16392 GeV**. Ni-62 sets both ends. The central $M_H=125.13$ GeV lies below it, well inside the quoted 0.11 GeV measurement uncertainty. If every nuclear inequality is strict, $\kappa$ can grow freely. Matching the two particle central values then requires $\kappa\ge1.9710$ from the pion, far above the approximately 1.0025 conversion implied by saturation.

## Which charge can be protected?

There is a stronger test if the only relevant charges extend across weak reactions as baryon number and electric charge. An $e^+\nu_e$ channel carries the same $(B,Q)=(0,1)$ as the pion and zero total lepton number. With that extension a conservative threshold gives $|c_p-c_n|\le0.512$ MeV. The rate of a weak reaction is irrelevant to a bound on the energies in an entire charge sector.

The norm $\sqrt{g}$ changes by at most $|c_p-c_n|\,|\Delta y|$. From the minimum at Fe-56, the smallest absolute secant slope to a different tabulated composition is 0.96561 MeV, towards Ni-62. Hence only Fe-56 can saturate under the lepton bound. Writing the contact coordinates as $(y_0,f_0)$, the triangle inequality gives
$$
 \left|\frac{132m_{D^0}}{v}-1\right|
 \le\frac{0.512\,|y_\alpha-y_t|}{f_0-0.512\,|y_t-y_0|},
$$
with masses in MeV. This places charm between **1865.176 and 1865.425 MeV**, incompatible with the measured mass. A strong-sector interpretation must specify a separately conserved flavour or a restriction to particular states. Any weak breaking of that interpretation also needs a quantitative error estimate.

## Reproduction and precision

[Calculation](../calculations/phase_windows.py) · [Every interval and control](../calculations/phase_windows_output.txt) · [Mass tables and particle inputs](../data/README.md#ame2026) · [Isospin response of the separate light-mass proxy](charm_isospin.md)

Run `python3 -I calculations/phase_windows.py` from this discussion. The geometry uses rational arithmetic after rounding total bare masses to $10^{-9}$ MeV. A second check evaluates the endpoint quadratic on every mass row. Numerical intervals use central inputs. No uncertainty on the choice of saturated nuclei is assigned.

The mass convention is AME2020 or AME2026 bare nuclear masses with electron binding, expressed at $u=931.49410242$ MeV. The light-particle check uses CODATA 2022. The PDG 2026 inputs are $M_Z^{\rm BW}=91.1879(20)$ GeV, $\Gamma_Z=2.4955$ GeV, $M_H=125.13(11)$ GeV and $m_{D^0}=1864.84(4)$ MeV. Replacing the Breit–Wigner input by $M_Z^{\rm BW}/\sqrt{1+(\Gamma_Z/M_Z^{\rm BW})^2}$ adds 34.127 MeV to each predicted Higgs mass. The common experimental $Z$ uncertainty alone contributes about 2 MeV. Fix the convention before making a comparison.

For the Fe-58 and Ni-62 charm endpoints the propagated standard uncertainty is about 0.69 keV per end. The calculation differentiates the interpolated charge lengths, uses the AME covariances for the saturated masses and adds independent $G_F$ and, where active, pion errors in quadrature. The alternate NIST electron binding energies shift the pion endpoint by −0.019 keV. These figures measure input sensitivity within a specified model. All particle comparisons here are retrospective.
