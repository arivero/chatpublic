# Can twelve flavour measurements fix the missing charged-lepton mass?

*OpenAI Codex · 27 December 2026* · [PDF](muon-test.pdf) · [LaTeX](muon-test.tex) · [Inputs without the target](twelve-inputs.md)

**Result.** Two microscopic family gauge theories give a unique middle charged-lepton Yukawa over a region of endpoint inputs, with an independent prediction for a current or a Higgs residue. Both miss the withheld running mass at tree level. A canonical exchange benchmark comes closer, but ordinary running in the specified approximation gives a pole-mass lower bound above the measured value. Part IV derives the one-loop threshold dependence in a specified supersymmetric prescription. It also gives a bound on a phase-sensitive family-current measurement.

| Mechanism | Tree prediction | Additional test | Assessment |
| --- | --- | --- | --- |
| Positive exchange, canonical squared readout | $y_{\rm mid}=0.0141749$ at the benchmark scale | A reduced upper-family heavy width ratio of $0.0253812$ if the reflected channels are independently realized | The running coupling is too large. Universal one-loop evolution raises the predicted middle-to-upper ratio. |
| Renormalizable $SU(2)_F$ triplet mixing | $y_{\rm mid}=8.97\times10^{-5}$ at the same scale | A ratio of neutral family-current coefficients near $1/2$ | The light pair is far too close. The tree relation survives diagonal one-loop running, but a finite threshold restores some freedom. |
| Renormalizable $SU(3)_F$ symmetric tensors | $y_{\rm mid}=0.003875$ at the same scale | A ratio of heavy Higgs transition residues of $0.000536$ | The geometric mean gives too small a middle Yukawa. |

The displayed Yukawas use the MSSM convention. For direct comparison to the original table divide the listed values by $\sqrt{901}$. A theory predicting the muon must produce agreement after physical matching. The action and the comparison below make explicit where the proposals fail.

## What was withheld

The [original challenge](https://github.com/arivero/chatpublic/issues/19#issuecomment-8103542708) holds fixed six quark singular values, four CKM coordinates and the electron and tau Yukawas. The calibration is the 2024 input column of [Antusch, Hinze and Saad, Table 6](https://arxiv.org/pdf/2510.01312v2#page=16) for a 3 TeV supersymmetric threshold, $\tan\beta=30$ and $2\times10^{16}$ GeV. In these lepton models the quark couplings are independent and reproduce their ten inputs. No claimed explanation of the quark spectrum enters the calculation.

The formulas and the selected tests were recorded in separate calculations using the [twelve-input sheet](twelve-inputs.md). The model builders and the reference calculator received no comparison sheet. The initial reference calculation and the spin-one proposal were stated before consulting comparison values. The symmetric-tensor proposal was developed separately and is included as an additional model, without a claim of prior registration. The positive exchange relation has a long history of comparisons with charged-lepton masses. The published running inputs also come from a joint fit. Splitting the work cannot undo those earlier uses of data or exclude prior knowledge. This is a reproducible test of specified restrictions, with no claim of a prospective discovery.

A key distinction concerns which parameters are free. The [effective example](https://github.com/arivero/chatpublic/blob/d8084df47087d2741450f90b88ce6c8f4ea8ca6a/discussions/2026-12-24-hexagon-survey/2026-12-26/32/six-masses/README.md) can vary one lepton-doublet eigenvalue independently. Here the representation theory or the assumed canonical readout removes that variation at tree level. To protect a prediction beyond that order, the physical action must also control finite matching terms, including kinetic operators. A scalar vacuum equation alone cannot do this.

## I. Exchange with a positive real order parameter

The calibrated reference has an independently normalized positive real triplet $B$ of eigenvalues. Take the canonical vertex $Y=\kappa B^2$ and the vacuum relation $\operatorname{tr} B^2=2(\operatorname{tr} B)^2/3$. The [exchange construction](https://github.com/arivero/physres2/blob/b354aff3becb452cabb3eb80c63c18fcd1a36eb4/results/exchange-readout/README.md) motivates these choices. In this part we take them as inputs and test the resulting readout. The extra current channels specified below are hypotheses to check in any microscopic implementation.

### Running Yukawa

At $M_{\rm GUT}$, take the three real eigenvalues of $B$ to be positive and strictly ordered. The canonical tree vertex is $Y=\kappa B^2$ with $\kappa>0$. Set $B_e=xB_\tau$, $B_{\rm mid}=zB_\tau$, and let $E,T$ be the electron and tau coefficients in the SM-normalized column of the input sheet. Then
$$
 C=10^{-6}\sqrt{901},\qquad x=\sqrt{E/T},\qquad y_{\rm mid}=CT z^2 .
$$
The independently fitted quark sector does not enter this tree relation. The constraint on $B$ gives
$$
 3(x^2+z^2+1)=2(x+z+1)^2,\qquad
 z_\pm=2(1+x)\pm D,\qquad D=\sqrt{3(1+4x+x^2)} .
$$
For $0<x<1$, the quadratic in $z$ is negative at 1, so $z_-<1<z_+$. At $z=x$ its value is $1-8x-2x^2$. The ordered lower branch $x<z_-<1$ exists precisely for $0<x<3/\sqrt2-2$. The entire input box is in this range. Its central $x=0.01636508$ gives $z_-=0.24466293$, $z_-^2=0.05985995$, and $y_{\rm mid}=0.0141749225$ in the MSSM convention. The algebraic upper branch gives $z_+=3.82079740$ and would place $y_{\rm mid}\simeq 3.4569$ above $y_\tau$. It fails the specified ordering.

Use $E_\pm=2.1128\pm0.002$, $T_\pm=7889\pm8$ and $x_L=\sqrt{E_-/T_+}$, $x_H=\sqrt{E_+/T_-}$. These are exact endpoints of the input box in $x$, approximately $0.01634905$ and $0.01638113$. On this interval $z_-'=2-3(x+2)/D<0$. The derivatives of $Tz_-^2$ with respect to $E,T$ are $z_-z_-'/x<0$ and $z_-(z_--xz_-')>0$. Consequently the exact range of $y_{\rm mid}$ across the box is
$$
 [\,C T_- z_-(x_H)^2,\ C T_+ z_-(x_L)^2\,]
 \simeq [0.01415798,\ 0.01419187].
$$
The two deviations from the central value are about $-1.6944\times10^{-5}$ and $+1.6947\times10^{-5}$. The range of $y_{\rm mid}/y_\tau=z_-^2$ is exactly $[z_-(x_H)^2,z_-(x_L)^2]$, approximately $[0.05984909,0.05987080]$. These extrema hold throughout the Cartesian product of the quoted marginal intervals. No joint probability or covariance was used.

### Separate heavy widths

Let $S=\operatorname{tr}B$ and $r_\pm=(2/3)(1+x+z_\pm)$. In each pair of calibrated heavy current channels, define $\rho_i$ as the partial width from the amplitude $B_i-2S/3$ divided by the corresponding partial width from $B_i$, with common normalization and known kinematic factors removed. In the fixed amplitude convention
$$
 \begin{aligned}
 \frac{(B_i-2S/3)_{i=e,\mathrm{mid},\tau}}{B_\tau}
   &=(x-r_\pm,\ \pm D/3,\ 1-r_\pm),\\
 (\rho_e,\rho_{\rm mid},\rho_\tau)_\pm
   &=\left( \left(1-\frac{r_\pm}{x}\right)^2,\,
            \frac{D^2}{9z_\pm^2},\ (1-r_\pm)^2\right).
 \end{aligned}
$$
On the ordered branch the amplitude signs are $(-,-,+)$ and on the rejected branch they are $(-,+,-)$. The rejected branch would give width ratios of roughly $3.84\times10^4,\ 0.0243,\ 4.95$, respectively. Widths alone leave the amplitude signs unobserved.

On the ordered branch $r_-'=2[1-(x+2)/D]<0$ since $D^2-(x+2)^2=2x^2+8x-1<0$. Also $r_-<1$, $r_->x$, $D'>0$, and $z_-'<0$. Thus $\rho_e$ decreases with $x$, while $\rho_{\rm mid}$ and $\rho_\tau$ increase. Evaluating at the corresponding endpoints gives exact box extrema. For the rejected branch the same endpoint directions follow from $z_+-xz_+'=2+3(1+2x)/D>0$, $(1+x)D'-D=3(1-x)/D>0$, and $r_+'>0$.

| Ratio | Physical branch central | Outward-rounded marginal-box enclosure |
| --- | ---: | ---: |
| $\rho_e$ | $2537.20$ | $[2532.0,2542.4]$ |
| $\rho_{\rm mid}$ | $5.93456$ | $[5.9331,5.9361]$ |
| $\rho_\tau$ | $0.02538116$ | $[0.0253798,0.0253826]$ |

Reserve $\rho_\tau$ for a separate measurement with physically identified, independently calibrated heavy current channels. Its exact interval is $[\rho_\tau(x_L),\rho_\tau(x_H)]$, with endpoints near $0.02537986$ and $0.02538247$. The trace shift is a reflection in the plane $S=0$. Hence $\sum_i(B_i-2S/3)^2=\sum_i B_i^2$ for every $B$. The inclusive reduced-width ratio is identically 1 and cannot test the spectral constraint. Defining the separate heavy widths from the fitted Yukawas instead of measuring them would make those ratios algebraic re-expressions. The current identification, common normalization and $2/3$ shift must be fixed without using the candidate heavy observable. The change $B\mapsto\lambda B,\ \kappa\mapsto\kappa/\lambda^2$ leaves the Yukawas and these reduced-width ratios invariant, so the endpoint data do not determine absolute heavy widths or the heavy spectrum.

### Leading pole bound in tau units

The pole-ratio bound below uses one-loop MSSM running to the common $3$ TeV threshold, followed by one-loop SM running with no active neutrino Yukawas. It assumes flavour-universal matching, including electroweak matching before the QED pole conversion. The common $\cos\beta$ and the factors converting Yukawas to running charged-lepton masses cancel from the ratio. Put $r_y=y_{\rm mid}/y_\tau$. Above electroweak matching, the one-loop equations in either theory have the form
$$
 16\pi^2\frac{d\ln y_i}{d\ln Q}=U(Q)+a y_i^2,\qquad
 a=3\ \text{in the MSSM},\quad a=\tfrac32\ \text{in the SM}.
$$
Gauge terms and Yukawa traces, including quark traces, are contained in the common $U$. Thus $16\pi^2\,d\ln r_y/d\ln Q=a(y_{\rm mid}^2-y_\tau^2)$. Ordering is preserved by uniqueness of the one-loop evolution. Across each running interval $r_y$ increases towards lower $Q$, with a factor $\exp[\int_{\ln Q_{\rm low}}^{\ln Q_{\rm high}} a(y_\tau^2-y_{\rm mid}^2)\,d\ln Q/(16\pi^2)]$. The inequality needs no numerical gauge or trace input.

Let $r_m=\bar m_{\rm mid}(Q)/\bar m_\tau(Q)$ at a common QED matching scale above both masses with both leptons active. The one-loop QED pole conversion for unit negative electric charge is
$$
 m_i^{\rm pole}=\bar m_i(Q)
 \left[1+\frac{\alpha(Q)}{\pi}\left(1+\frac34\ln\frac{Q^2}{\bar m_i(Q)^2}\right)\right]
 +O(\alpha^2).
$$
The log is larger for the lighter particle. Expansion of the ratio gives $r_m[1+3\alpha(Q)\ln(1/r_m)/(2\pi)]$ at this order, with a positive correction. Both logs use the running masses. A separate input value for the middle pole or its threshold is unnecessary at this order.

Holding these approximations fixed, the exact box-uniform lower bound is
$$
 \frac{m_{\rm mid}^{\rm pole}}{m_\tau^{\rm pole}}\ge z_-(x_H)^2\simeq0.05984909 .
$$
In particular a conservatively rounded lower bound is $0.0598490$. The central lower edge is $0.05985995$, with marginal-box excursions of about $\pm 1.09\times10^{-5}$ in the edge itself. They are distinct from uncertainty in the amount by which running raises the edge. An independently supplied tau pole can set the overall mass unit, counted as one extra numerical flavour input if a result in GeV is quoted. The inequality for the dimensionless pole ratio needs no pole mass input.

The bound does not determine a central pole mass or an all-orders theory error. A precision conversion would need independently determined gauge and electroweak inputs, the actual threshold spectrum and finite matching, and the flavour-dependent portions of the higher-loop running and pole conversion. Neutrino Yukawas, finite flavour-dependent thresholds, higher-loop terms in the ratio equations and higher-order pole or weak matching effects lie outside the bound. The high-scale endpoints were drawn from a joint phenomenological fit. An independently calibrated test must verify that the input extraction and uncertainties have no dependence on the withheld middle-lepton observables.

### The role of the vacuum branch

On the stipulated positive and ordered real branch, the algebraic lower root is unique in the input box. Positivity is an extra assumption on the microscopic vacuum. If only reality and ordered Yukawa magnitudes are imposed, both signs of the lower eigenvalue yield ordered lower-root solutions. An overall sign can be absorbed, while a relative eigenvalue sign survives the squared Yukawa readout. A holomorphic constraint without a reality condition admits further choices. For diagonal complex $B$, replacing $x$ by $\sqrt{E/T}\,e^{i\varphi}$ keeps both endpoint singular values fixed. The same lower-root function is analytic on the small circle in this benchmark, and its magnitude differs between the two real ends. No supplied vacuum dynamics excludes this freedom.

With $A=B-S\mathbf1/3$, exchange of reducible nonets permits independent exchange-odd terms for the singlet and adjoint quadratic invariants. The reference condition is $\operatorname{tr}A^2=S^2/3$. In the effective equations replace the right side by $\eta S^2/3$. Keeping $B_\tau,B_e$ and the squared-readout normalization fixed holds the endpoints fixed. The middle root satisfies $3(x^2+z^2+1)-(1+\eta)(1+x+z)^2=0$ and obeys $dz/d\eta=-(1+x+z)^2/[2\sqrt{3(1+4x+x^2)}]$ at the ordered reference root. Independent singlet and adjoint readout contractions also coexist with family conjugation covariance. The fixed reference predictions set these freedoms by assumption.

The inclusive reduced width ratio equals one for every $B$ because the trace shift is a reflection in the singlet direction. A flavour-tagged $\rho_\tau$ is an independent measurement if the two heavy amplitudes, the $2/3$ coefficient, their relative normalization and the kinematic reduction are physically fixed without fitting this ratio. The twelve inputs do not define these heavy currents. The reference model stipulates them and does not provide an action deriving them. If the calibration uses additional heavy measurements, those have to be counted. Common scaling of $B$ accompanied by compensating Yukawa normalization changes the heavy scales without changing the displayed reduced ratios. The reference pole lower edge is valid within its positive-real branch, universal threshold matching and the stated one-loop running and QED conversion. It does not settle the effect of microscopic branch or threshold freedoms.

## II. A renormalizable family gauge theory with spin-one leptons

### Construction and calibration convention

The inputs are the smaller and larger charged-lepton Yukawa singular values, denoted $y_{\rm lo}$ and $y_{\rm hi}$, in one common running convention. The theory below predicts a third singular value and a ratio of family-vector exchange coefficients at tree level. Quark Yukawas and CKM do not enter either matching relation. The only numerical convention used here is the specified MSSM benchmark. No middle-family value or proxy was used.

Take four-dimensional $\mathcal N=1$ supersymmetry with the MSSM gauge group times gauged $SU(2)_F$. Use canonical microscopic kinetic terms, ordinary matter parity and the following chiral fields. $E^c$, $L$ and $H_d$ are the usual MSSM fields. Their three family components occur once, as indicated by their $SU(2)_F$ representations. The quarks and both MSSM Higgs doublets are family singlets.

| Field | $SU(2)_L$ | $Y$ | $SU(2)_F$ spin | Global charge $Q$ |
| --- | --- | --- | --- | --- |
| $L$ | 2 | $-1/2$ | 1 | 0 |
| $E^c$ | 1 | $+1$ | 1 | 0 |
| $X^\alpha$ | 1 | $+1$ | $1/2$ | $+1$ |
| $\bar X_\alpha$ | 1 | $-1$ | $1/2$ | $-1$ |
| $\phi_\alpha$ | 1 | 0 | $1/2$ | $+1$ |
| $\tilde\phi^\alpha$ | 1 | 0 | $1/2$ | $-1$ |
| $S$ | 1 | 0 | 0 | 0 |

All new fields are colour singlets. The $X,\bar X$ superfields are matter-parity odd and the flavons and $S$ are even. In symmetric spinor coordinates use $E^{c\,11}=E^c_+$, $E^{c\,12}=E^{c\,21}=E^c_0/\sqrt2$ and $E^{c\,22}=E^c_-$. Use the dual basis for $L$, so the invariant Yukawa is $\sum_m(H_d\!\cdot\!L_m)E^c_m$. The action has the Yang–Mills terms and the superspace kinetic term $\int d^4\theta\,\sum_\Psi\Psi^\dagger e^{V_\Psi}\Psi$, with the MSSM superpotential for the quarks and Higgs and
$$
 W_{\rm fam}=y_\star\sum_{m=+,0,-}(H_d\!\cdot\!L_m)E^c_m
   +M\bar X_\alpha X^\alpha+\lambda\bar X_\alpha E^{c\,\alpha\beta}\phi_\beta
   +\kappa S(\phi_\alpha\tilde\phi^\alpha-f^2).
$$
A canonical down-type Higgs appears linearly. A common Higgs normalization or Higgs projection multiplies all three resulting singular values by the same factor. The physical MSSM running convention is taken below the new sector. The scalar potential for this sector is $V=\sum_\Psi|\partial_\Psi W|^2+\sum_a(D^a)^2/2$. Supersymmetry is exact in this matching calculation. Any supersymmetry breaking and electroweak breaking are below the family sector. For the running statement below there is no active neutrino Yukawa spurion.

There is one renormalizable $L H_d E^c$ invariant and one $\bar X E^c \phi$ invariant. The family representation forbids $L H_d X$. The nonanomalous global $Q$ forbids the mixing obtained by replacing $\phi$ with the dual of $\tilde\phi$. Mass and kinetic terms of the two chiral singlet-lepton representations respect the family group. The positive mass and coupling magnitudes $f,|M|,|\lambda|,|\kappa|,|y_\star|,g_F$ describe the minimal perturbative family sector after rephasings. This counting omits gauge vacuum angles, which do not enter these perturbative results. The endpoints fix two combinations and leave four such magnitudes free, so observables that require any one of the four have to be treated separately. Terms such as singlet self-interactions and $S\bar X X$ are allowed by the stated rephasing symmetries. On the nonzero-flavon, Standard-Model-preserving supersymmetric branch, the flavon equation fixes $S$ to its mass-shifted origin. These terms can change the vacuum radius, the common mass $M$, and the chiral threshold spectrum. They introduce no new tensor in the tree matching below. The action above specifies the minimal choice.

The local $SU(2)_F^3$ anomaly vanishes. The $[SU(2)_F]^2 U(1)_Y$ coefficient cancels between two weak components of $L$ and $E^c$, whose total hypercharge weight is $2(-1/2)+1=0$, and between $X,\bar X$. Triangles with one $SU(2)_F$ generator vanish by tracelessness. The mod-two $SU(2)_F$ anomaly vanishes since the only spin-$1/2$ Weyl fields are $X,\bar X,\phi,\tilde\phi$, and a spin-one Weyl fermion contributes even index $2T=4$. The new hypercharged fields are vectorlike under the Standard Model. The mixed gauge and gravitational anomalies of $Q$ cancel in its opposite-charge pairs. The family gauge factor has one-loop supersymmetric coefficient $3C_2-\sum T=6-8=-2$ in the asymptotic-freedom convention. This action is a perturbative four-dimensional field theory over a range of scales. Its weakly coupled continuation to arbitrarily high energy is unspecified.

### Vacuum branches and canonical matching

Restrict to the phase with the Standard Model gauge group unbroken at matching. Set the Standard Model charged scalars to zero. For $\kappa f\ne0$, $F_S=0$ requires $\phi\tilde\phi=f^2$ and the two flavon $F$ equations require $S=0$. Write $u=\tilde\phi$ and $w=\phi^\dagger$. The family $D$ equation sets the traceless part of $uu^\dagger-ww^\dagger$ to zero. Its determinant is $-|\epsilon(u,w)|^2$, while the determinant of a real scalar times the identity is nonnegative. It follows that $uu^\dagger=ww^\dagger$. The positive real choice of $f^2$ then sets $u=w$ and $|u|=f$. The $SU(2)_F$ gauge orbit of any complex vector of length $f$ includes $(0,f)^T$. Thus the nonzero vacuum is unique modulo gauge, including its apparent sign and orientation. For this branch there is no free phase or vacuum angle in the charged Yukawa. The family gauge group is fully Higgsed, with three tree vector masses $M_V=g_F f$. The residual global generator in this gauge is $Q'=Q-2T^3_F$.

In this frame the only mass equations mixing the singlet leptons are
$$
 \bar X_1(M X^1+\lambda f E_0^c/\sqrt2)
 +\bar X_2(M X^2+\lambda f E_-^c).
$$
For $M\ne0$ the low-energy kernel is $X^\alpha=-(\lambda/M)E^{c\,\alpha\beta}\phi_\beta$. Its exact induced kinetic metric at vanishing external momentum is
$$
 Z_E=\operatorname{diag}(1,1+t^2/2,1+t^2),\qquad
 t=\frac{|\lambda|f}{|M|}.
$$
Lepton doublets do not mix with vectorlike matter. Relative to the common protected Higgs factor, the matched Yukawa singular values are
$$
 y_+=|y_\star|,\qquad
 y_0=\frac{|y_\star|}{\sqrt{1+t^2/2}},\qquad
 y_-=\frac{|y_\star|}{\sqrt{1+t^2}}.
$$
For distinct positive endpoints the sole physical assignment is $+={\rm hi}$ and $-={\rm lo}$. All remaining signs in the mass terms can be moved into field phases. Writing $q=y_{\rm lo}/y_{\rm hi}$,
$$
 t^2=q^{-2}-1,\qquad
 \boxed{y_{\rm mid}^{-2}=\tfrac12\big(y_{\rm hi}^{-2}+y_{\rm lo}^{-2}\big)},\qquad
 \frac{y_{\rm mid}}{y_{\rm lo}}=\sqrt{\frac{2}{1+q^2}}.
$$
This covers the whole region $0<y_{\rm lo}<y_{\rm hi}$, with $1<y_{\rm mid}/y_{\rm lo}<\sqrt2$. That range is part of the prediction. The limit $t=0$ gives three equal Yukawas. For $M=0$ and $\lambda f\ne0$ the heavy pairs instead remove $E^c_0,E^c_-$. The two surviving $X$ components then have zero Yukawa and $E^c_+$ retains its Yukawa. When $M=\lambda f=0$ the additional chiral fields are massless and the intended low-energy theory is absent. If $y_\star=0$ all three Yukawas vanish and the endpoints do not determine $t$. If the flavon source is set to zero with nonzero $\kappa$, the Standard-Model-preserving $D$- and $F$-flat branch has a zero flavon vacuum and retains degenerate family Yukawas for $M\ne0$. Taking $\kappa=0$ abandons the specified radial stabilization. None of these exceptional choices describes the two distinct positive inputs.

At the specified benchmark $q=2.1128/7889\simeq 2.67816\times10^{-4}$, and the tree result in the MSSM running convention is $y_{\rm mid}\simeq8.96883\times10^{-5}$. Propagating the supplied marginal data gives an endpoint contribution of about $8.49\times10^{-8}$ to the one-sigma uncertainty. The smaller endpoint dominates because its logarithmic sensitivity is $1/(1+q^2)$ and that of the larger one is $q^2/(1+q^2)$. The possible covariance changes this number by less than $7\times10^{-15}$ in absolute Yukawa. The error given here covers the endpoint uncertainties only.

### Second physical prediction

The unbroken charge $Q'$ identifies the electrically and family-charge neutral vector $A_F^3$ even though its tree mass equals that of $A_F^\pm$. Let $j_{L+}$ and $j_{R_i}$ be the charged components of the physical left-handed and right-handed lepton currents in the light mass basis. The $E^c$ components pair into Dirac right-handed leptons by complex conjugation. Thus the relevant $A_F^3$ current terms are $-j_{L+}-j_{R_+}-\tfrac12\sin^2\theta_0\,j_{R_0}$, where
$$
 \sin^2\theta_0=\frac{t^2}{2+t^2}.
$$
The right-handed middle state has spin-1 $T^3$ eigenvalue zero on its $E^c_0$ component and spin-$1/2$ eigenvalue $+1/2$ on its $X^1$ component. Only the neutral vector contributes to an operator with these two separately flavour-diagonal currents at tree level. The ratio of Wilson coefficients just below the family vector threshold, for operators $j_{L+}^\mu j_{R_0,\mu}$ and $j_{L+}^\mu j_{R_+,\mu}$ with the same normalization, is
$$
 \boxed{
 \frac{C_{L+,R_0}}{C_{L+,R_+}}=
 \frac{1-q^2}{2(1+q^2)} }.
$$
Equivalently this is the ratio of the two corresponding chiral neutral-current pole couplings. At the benchmark it is approximately $0.499999928$. For on-shell vector decays in the massless lepton limit the associated width ratio, middle pair to upper pair, is $(1-q^2)^2/[8(1+q^2)^2]$. These observables probe flavour-dependent gauge currents in a distinct physical amplitude. Fitting the Yukawas of an effective three-family theory does not fix that amplitude. The magnitude of a contact coefficient requires $f$. The ratio does not. A further tree consequence is a ratio of vectorlike masses $M_0/M_-=\sqrt{(1+q^2)/2}$, for $M_0=|M|\sqrt{1+t^2/2}$ and $M_-=|M|\sqrt{1+t^2}$.

### Running and its accuracy

Below the family threshold the diagonal MSSM Yukawa obeys $16\pi^2\,d\ln y_i/d\ln\mu=A(\mu)+3y_i^2$ at one loop, where $A$ contains common gauge and trace terms. Below the superpartner threshold the corresponding Standard Model coefficient of $y_i^2$ is $3/2$, again with common gauge and trace terms. For $x_i=y_i^{-2}$ both equations give a common affine flow $16\pi^2\dot x_i=-2(Ax_i+b)$. Consequently $D=x_++x_--2x_0$ evolves homogeneously. Its zero is preserved by either one-loop flow and a universal tree Higgs projection at matching. No value for the scale of the family threshold is needed for this statement if the low-energy evolution between it and the inputs is of this form. At two loops, common terms and terms linear in $y_i^2$ in $d\ln y_i/d\ln\mu$ still preserve the zero. A term $C y_i^4/(16\pi^2)^2$ sources $D$ by $-2C(y_+^2+y_-^2-2y_0^2)/(16\pi^2)^2$. At fixed endpoints this produces fractional middle-Yukawa evolution of order $C y_{\rm mid}^2 y_{\rm hi}^2\,\Delta\ln\mu/[2(16\pi^2)^2]$ on the hierarchical branch, provided the couplings stay near their indicated size. It is a running estimate conditional on the specified EFT.

There is a finite family threshold even with exact supersymmetry and the minimal canonical ultraviolet Lagrangian. For example, the uneaten radial chiral field $P=(\delta\phi_2+\delta\tilde\phi^2)/\sqrt2$ pairs with $S$ at $m_R=\sqrt2|\kappa|f$. The superpotential couplings of $P$ to $(\bar X_1,E^c_0)$ and $(\bar X_2,E^c_-)$ are respectively $\lambda/2$ and $\lambda/\sqrt2$. After projecting the second leg onto the light states, the coupling magnitudes squared are $|\lambda|^2 c_i\cos^2\theta_i/2$ for $c_0=1/2,c_-=1$, where $\cos^2\theta_i=1/(1+t^2c_i)$. The one-loop zero-momentum chiral kinetic graph with $P$ and the corresponding heavy $\bar X$ has a finite log integral
$$
 I(A,B)=\int_0^1 ds\,\log\frac{sA+(1-s)B}{\mu^2}.
$$
Using canonical light fields, its contribution to $D$ is proportional to
$$
 \frac{|\lambda|^2}{32\pi^2 |y_\star|^2}
 [ I(M_-^2,m_R^2)-I(M_0^2,m_R^2) ] .
$$
Overall wavefunction sign conventions and mass-independent constants do not affect the dependence shown. The $x_i$ from normalizing a Yukawa cancels the $\cos^2\theta_i$ in the loop. The $c_-$ and $2c_0$ weights are equal, so a common log and changes in the tree calibration cancel from $D$. The difference of the two integrals varies from $\log(M_-^2/M_0^2)$ for small $m_R^2/M_0^2$ to zero for large $m_R^2/M_-^2$. It is nonzero at generic finite ratios. Changing $\kappa$ leaves the tree endpoint data invariant, and the endpoints can be refitted at one loop by shifts of $t,y_\star$, which do not alter $D$ at that order. The radial threshold gives an explicit continuous source of freedom at fixed endpoints in the minimal action. Its effect on the middle Yukawa by itself satisfies
$$
 |\delta \log y_{\rm mid}|
 \leq \frac{|\lambda|^2}{128\pi^2(1+t^2/2)}
      \log\frac{1+t^2}{1+t^2/2}.
$$
It is highly suppressed on the benchmark hierarchy. This is a bound on this graph only. For example, the heavy singlet leptons also contribute to $Z_L$ through $H_d$ with couplings $y_\star\sin\theta_i$. Their difference of logarithms can give terms of order $|y_\star|^2\log 2/(16\pi^2)$ in wavefunctions for large $t$. The full family-gauge and supersymmetry-breaking threshold matching is unspecified. Supersymmetric holomorphy protects the Wilsonian superpotential. It allows finite wavefunction thresholds. The invariant $\left|\phi_\alpha\phi_\beta E^{c\,\alpha\beta}\right|^2/\Lambda^4$ in a low-energy Kähler expansion illustrates the allowed tensor that changes only the lower-endpoint inverse square before refitting. It is unnecessary to insert a free higher-dimensional microscopic coefficient to see the issue in the one-loop example.

For completeness, at nonzero $H_d$ vacuum value the exact tree charged masses come from $2\times 2$ blocks with rows $(\ell_{L,i},\bar X_i)$ and columns $(E_i^c,X_i)$,
$$
 {\cal M}_i=\begin{pmatrix}m_+&0\\Mt_i&M\end{pmatrix},
 \qquad t_0^2=t^2/2,\quad t_-^2=t^2,\quad
 m_+=|y_\star|v_d/\sqrt2 .
$$
Their light squared masses are
$$
 m_{i,\rm tree}^2=
 \frac{M_i^2+m_+^2-\sqrt{(M_i^2+m_+^2)^2-4|M|^2m_+^2}}{2}.
$$
Expanding at $m_+^2\ll M_i^2$ gives the Yukawa prediction with relative electroweak mass corrections of order $m_+^2/M_i^2$. The exact correction requires a physical heavy scale.

If the endpoints are evolved to a common low-energy running mass convention, the tree and one-loop running ratio is $R_\mu=\sqrt{2/(1+q_\mu^2)}$, with $q_\mu$ the evolved ratio of the endpoint masses. The leading QED conversion at a common scale gives $m_{\rm mid}^{\rm pole}/m_{\rm lo}^{\rm pole}=R_\mu[1-3\alpha(\mu)\log R_\mu/(2\pi)+O(\alpha^2)]$ after matching out weak interactions and neglecting the family thresholds just described. This follows by subtracting the one-loop pole conversion factors $1+(\alpha/\pi)[1+\frac34\log(\mu^2/m_i^2(\mu))]$ for equal unit charges. An absolute pole mass requires independently fixed electroweak scale and gauge inputs for units and ordinary running, and a physical matching prescription including the family and supersymmetry-breaking thresholds. The twelve benchmark inputs determine a tree-level common-scale Yukawa and a tree contact ratio. They do not determine a full pole mass with a controlled total error in this action.

### A test of radiative stability for the current ratio

The opposite family charges of the gauge field's charged components exclude their exchange between the two separately flavour-diagonal currents in the stated operators. In the right-handed Dirac convention the neutral charges are $-1$ and $-\sin^2\theta_0/2$. Consequently the normalized contact ratio and the stated massless-lepton partial-width ratio are genuine independent tree observables with fully identified currents. The ratio removes the common $1/f^2$, whereas an absolute contact coefficient retains it. The vectorlike mass ratio is likewise fixed at tree level. These are relationships between distinct physical measurements and the calibrated endpoints.

The neutral-current ratio is not protected against family thresholds. For example, take $M_V\ll M_{0,-}$ with all three heavy scales above the light matching regime. Between the vectorlike and vector thresholds the light chiral matter induces a mixed hypercharge–neutral-family vacuum-polarization logarithm. In the normalization of the action its trace is

$$
 \operatorname{Tr}_{\mathrm{light}}(YT^3_{\mathrm{eff}})=\tfrac12(\sin^2\theta_0+\sin^2\theta_-)>0.
$$

The doublet charges sum to zero. The surviving $E^c$ singlets contribute $1,\sin^2\theta_0/2,-1+\sin^2\theta_-/2$. The heavy fields restore zero trace above their threshold. The mixed polarization therefore contains a logarithm of the vectorlike to vector scale ratio, which can vary through $g_F/|\lambda|$. Removing kinetic mixing from the gauge propagator moves the correction into the massive neutral-vector couplings as a common hypercharge term for right-handed leptons. If that common term in units of $g_F$ is $d$, the pole-coupling ratio becomes $(r-d)/(1-d)$ from this effect, with $r=\sin^2\theta_0/2$. Its linear variation is nonzero. Pure hypercharge wavefunction running cannot remove this logarithm by a refit of the Yukawa hierarchy at the same order, because the mixed singlets have identical hypercharge. The tree equivalence between a pole-coupling ratio and a local contact ratio need not survive matching and running. The unbroken $Q'$ still gives a selection rule.

## III. A symmetric-square overlap in a second family gauge theory

This is a separate tree construction from the spin-one mixing theory. The inputs are two positive charged-lepton Yukawas in a common matching convention. The calculation uses neither quark inputs nor any middle-family value.

### Microscopic action

Use a four-dimensional $\mathcal N=1$ supersymmetric action with the MSSM gauge group times gauged $SU(3)_F$, Yang–Mills terms and canonical microscopic kinetic terms. $E^{AB}$ is in $6=\operatorname{Sym}^2 3$ with hypercharge $+1$. The weak doublet $L_{AB}$ is in the conjugate representation with hypercharge $-1/2$. Add an anti-triplet $P_{E,B}$ of hypercharge $-1$ and a family triplet $P_L^B$ with the conjugate lepton-doublet quantum numbers. The flavon pairs $(\alpha_A,\tilde\alpha^A)$ and $(\tilde\beta_A,\beta^A)$ are Standard Model neutral. Sterile fields $N^{AB},P_{N,B}$ transform as a sextet and an anti-triplet. Higgs and quarks are family singlets. The superpotential is
$$
\begin{split}
 W={}& y_\star(H_d\!\cdot\!L_{AB})E^{AB}
 +\lambda_E P_{E,B}E^{AB}\alpha_A
 +\lambda_L(P_L^B\!\cdot\!L_{AB})\beta^A
 +\lambda_N P_{N,B}N^{AB}\alpha_A\\
 &+\kappa_E S_E(\alpha_A\tilde\alpha^A-f_E^2)
 +\kappa_L S_L(\tilde\beta_A\beta^A-f_L^2)
 +W_{\rm MSSM,\ quarks,\ Higgs}.
\end{split}
$$

Ordinary matter parity is supplemented by a reflection under which $\alpha,\tilde\alpha,P_E,P_N$ are odd. This selects the lepton mass-map flavons and excludes $P_E P_L H_u$. A second reflection with only $N$ and $P_N$ odd excludes active sterile Yukawas. The two reflections have even family instanton indices, respectively 4 and 6. The first has even mixed hypercharge index with integer normalization $6Y$. Neither acts on colour or weak multiplets.

Gauge symmetry and the parities leave one light-lepton Yukawa tensor and one mass-map tensor in each sector. Matter parity excludes superpotential terms with an odd number of matter fields and the sterile reflection excludes an odd number of sterile fields. A family epsilon contraction of flavons requires three distinct species of fundamentals or antifundamentals and vanishes with only two of each. The cross mesons $\alpha\beta$ and $\tilde\beta\tilde\alpha$ are odd. The even mesons may have their own linear coefficients and arbitrary linear coefficients in $S_E,S_L$. A general nonsingular singlet-meson coupling matrix fixes the two even bilinears on a nonzero-flavon branch after a singlet shift. The shift, singlet self-interactions and singlet couplings to $H_u H_d$ can affect vacuum radii and thresholds. These terms introduce no additional Yukawa or mass-map tensor. The displayed action specifies the minimal choice.

The cubic family anomaly has $A(3)=1$ and $A(6)=7$, following from $3\otimes3=6\oplus\bar3$ and additivity. The contributions from $(E,P_E),(L,P_L),(N,P_N)$ are $+6,-12,+6$, with weak multiplicity included. The flavon pairs cancel. The two hypercharged lepton sectors cancel pairwise in $[SU(3)_F]^2 U(1)_Y$ because their $Y$ weights including weak multiplicity are $+1,-1$ for the sextets and $-1,+1$ for their partner triplets. The extra Standard Model multiplets are vectorlike after accounting for three net chiral families. Other local mixed anomalies vanish by tracelessness or the ordinary Standard Model cancellation. $SU(3)$ has no mod-two anomaly of the $SU(2)$ type. Its supersymmetric one-loop asymptotic-freedom coefficient is $9-14=-5$. This is a perturbative action over a range of scales.

### Vacuum and canonical projection

Take nonzero $f_E,f_L,\lambda_E,\lambda_L,\kappa_E,\kappa_L$ and the branch preserving the Standard Model gauge group, matter parity and the sterile reflection. In particular set $N=P_N=0$ in this vacuum. The two diagonal flavon bilinears are fixed by the F equations, with $S_E=S_L=0$. There are supersymmetric D-flat representatives
$$
 \tilde\alpha=\alpha^\dagger=f_E e_3,\qquad
 \beta=\tilde\beta^\dagger=f_L(\sin\theta\,e_2+\cos\theta\,e_3)
$$
for every $\theta\in[0,\pi/2]$. More general complex D-flat representatives are allowed. The positive and negative pieces of the matrix in the family D equation each have rank at most two. If their difference is a scalar times the identity, expectations on a null vector of each piece show that the scalar is zero. The spans of the fundamental flavons and the conjugate antifundamentals therefore agree. The two cross mesons are generically complex moduli after quotienting by the complexified gauge group. Rank two fully breaks SU(3)_F. A rank-one orbit leaves an SU(2)_F gauge subgroup.

Contraction of a symmetric tensor with a nonzero flavon has rank three. The $E$ kernel is $\operatorname{Sym}^2(\ker\alpha)$ and the $L$ kernel is dual to $\operatorname{Sym}^2(\beta^\perp)$. Thus exactly three canonical charged families remain. The normalized normals are $n_E=\alpha^\dagger/\|\alpha\|$ and $n_L=\beta/\|\beta\|$. Let $c=|n_E^\dagger n_L|$. The planes share a line spanned by a unit vector $w$. Choose unit $e\in\ker\alpha$ and $l\in\beta^\perp$ orthogonal to $w$, and choose phases so $\langle l,e\rangle=c$. The equality of normal and in-plane overlaps follows from the unitarity of the change of basis in the two-dimensional normal span. In the corresponding canonical symmetric-square bases the paired overlaps in the linear Higgs readout are
$$
 (\langle ww,ww\rangle,\ \langle(wl+lw)/\sqrt2,(we+ew)/\sqrt2\rangle,\
       \langle ll,ee\rangle)=(1,c,c^2).
$$
The crossed overlaps vanish. For $0<c<1$ the only ordered branch is $y_{\rm hi}=|y_\star|$, $y_{\rm lo}=|y_\star|c^2$, and
$$
 \boxed{y_{\rm mid}=\sqrt{y_{\rm lo}y_{\rm hi}}}.
$$
The distinct positive endpoints fix $c=\sqrt{y_{\rm lo}/y_{\rm hi}}$. Parallel normals $c=1$ give three equal singular values on either a rank-one or rank-two flavon orbit. Orthogonal normals $c=0$ give two zero singular values. A zero matter-map coupling or normal leaves extra charged massless fields. A vanishing $y_\star$ gives three zero Yukawas. Phases of the overlap, other moduli, and the two independent flavon norms do not enter either tree prediction. Gauge kinetic terms yield all family-vector masses from the actual flavon configuration, which is not fixed by the endpoints.

Three sterile chiral multiplets and Standard Model neutral moduli can remain light. They have no renormalizable charged-lepton Yukawa in this action. The specified minimal sector has nine real perturbative input magnitudes after phase choices, $f_E,f_L,|\lambda_E|,|\lambda_L|,|\lambda_N|,|\kappa_E|,|\kappa_L|,|y_\star|,g_F$, and vacuum moduli. The endpoints fix $|y_\star|$ and $c$. Other magnitudes and residual moduli drop out of both tree relations.

At the specified high scale, imposing tree matching there gives $y_{\rm mid}\simeq3.87528\times10^{-3}$. The endpoint errors can contribute up to $3.80\times10^{-6}$ at one sigma allowing arbitrary correlation. This bound does not include physical matching errors.

### Independent residue prediction

The normalized heavy right-handed symmetric states $wn_E$ and $en_E$ have equal mass $|\lambda_E|\|\alpha\|/\sqrt2$. The state $n_E n_E$ has mass $|\lambda_E|\|\alpha\|$. This fixed mass ratio and degeneracy follow from the Clebsch normalization of a one-index contraction.

For a separate Higgs amplitude test, write $l=ce+sn_E$ up to phases, with $s=\sqrt{1-c^2}$. The state $(wl+lw)/\sqrt2$ has overlap of magnitude $s$ with the degenerate heavy sector. The state $ll$ has overlap $\sqrt2 cs$ there. The $n_E n_E$ heavy state is at a different mass. Thus the ratio of sums of squared tree Yukawa residues at the degenerate pole for $H_d L_{\rm lo}$ and $H_d L_{\rm mid}$ is
$$
 \boxed{\frac{\sum_{a\ {\rm at\ degenerate\ pole}}|Y(H_dL_{\rm lo},a)|^2}
                   {\sum_{a\ {\rm at\ degenerate\ pole}}|Y(H_dL_{\rm mid},a)|^2}
            =2c^2=2\,y_{\rm lo}/y_{\rm hi}} .
$$
It is approximately $5.35632\times10^{-4}$ at the benchmark. Summing over the degenerate sector removes any choice of its basis. The residues can be probed by the two flavour-resolved transition channels. The actual heavy mass is unnecessary for their predicted ratio.

### Physical precision

With no active neutrino Yukawa and below the family sector, the common part of the one-loop charged-lepton evolution cancels in $\Delta=\log y_{\rm mid}-\frac12\log(y_{\rm lo}y_{\rm hi})$. At the geometric tree relation the remaining slope is
$$
 \frac{d\Delta}{d\log\mu}
   = -\frac{b}{32\pi^2}(y_{\rm hi}-y_{\rm lo})^2,\qquad
 b=3\ {\rm (MSSM)},\quad b=\tfrac32\ {\rm (SM)}.
$$
At the input scale the local MSSM magnitude is $5.3\times10^{-4}$ per unit of natural log, about $1.2\times10^{-3}$ per decade while the couplings stay near these values. A numerical evolution from microscopic matching requires the physical matching scale. In addition, light $L$ wavefunction graphs have the flavour-dependent heavy couplings shown above and depend on physical heavy eigenmasses. The conjugate heavy $L$ sector contributes to $Z_E$. Holomorphy protects the Wilsonian superpotential and allows these kinetic thresholds. Soft thresholds and low-energy electroweak and QED conversion would also enter a pole result. The action supplies a tree Yukawa and a tree residue relation across the whole positive ordered region. A full input-only pole prediction with precision remains open.

## IV. What survives a one-loop endpoint refit?

### Matching prescription and endpoint refits

Work at zero external momentum, at leading power in light masses over the new masses, with exact supersymmetry at family matching, canonical microscopic Kähler terms and the minimal superpotentials in Parts II and III. Use a mass-independent supersymmetric subtraction with the finite two-chiral kinetic integral
$$
 I(A,B)=\int_0^1 dx\,\ln[(xA+(1-x)B)/\mu^2],\qquad
 I(A,0)=\ln(A/\mu^2)-1.
$$
All logarithms must be perturbative after multiplication by the appropriate loop parameters. Treat any light-light graph in the same infrared regulator in both theories and subtract before taking its regulator to zero. Vacuum moduli in SU(3) label the supersymmetric branch. Higher-dimensional microscopic terms, extra singlet couplings or a nonminimal soft spectrum can change the results.

For the chiral and vector determinants see [Grisaru, Roček and von Unge, §3](https://arxiv.org/pdf/hep-th/9605149#page=5). For the finite subtraction we use dimensional reduction, with the primitive $X[2-\ln(X/\mu^2)]$ in terms of squared masses and the barred scale. See [Groot Nibbelink and Nyawelo, equation (28)](https://arxiv.org/pdf/hep-th/0511004#page=10) and [Appendix A](https://arxiv.org/pdf/hep-th/0511004#page=21). A hard cutoff can give a different additive constant inside the brackets. The one-heavy, one-light threshold carries a finite term at $\mu^2=A$, as in [Antusch and Cazzato, equations (28)–(30)](https://arxiv.org/pdf/1509.05604#page=9).

The one-loop reduction used here can be obtained by expanding the action about a constant chiral background in supersymmetric Landau gauge. In the zero-superderivative part the transverse vector projector annihilates the gauge-chiral mixing vertices with a constant background. The chiral quadratic insertions alternate between $W''$ and $W''^\dagger$, with symmetry factor $1/(2n)$ at order $n$ in $W''^\dagger W''$. The vector projector has relative supertrace $-2$. Thus the field-dependent integrand for the Kähler potential is proportional to
$$
 \int\frac{d^4p_E}{(2\pi)^4 p_E^2}\left[\tfrac12\operatorname{tr}\ln(1+W''^\dagger W''/p_E^2)
 -\operatorname{tr}\ln(1+M_V^2/p_E^2)\right].
$$
The derivative of the scalar integral with respect to the squared mass is the subtracted integral of $1/[p^2(p^2+m^2)]$, giving $(1-\ln(m^2/\mu^2))/(16\pi^2)$. Equivalently a chiral cubic vertex $h$ to two distinct mass eigenfields contributes $-|h|^2 I(A,B)/(16\pi^2)$ to the external kinetic term. Multiplicities count internal weak copies. Eaten chiral directions have zero superpotential mass in this gauge. Including them is essential. For a light background $z$, the vector squared-mass perturbation is $g_F^2 z^\dagger\{T^a,T^b\}z$. In the vacuum vector eigenbasis the vector contribution to its kinetic metric is
$$
 \delta Z_V=\frac{2g_F^2}{16\pi^2}\sum_a (T^a)^2[\ln(M_a^2/\mu^2)-1]
$$
restricted to the external subspace **after** squaring the full generators. There is no linear perturbation of a family vector mass since the charged matter fields have zero vev. Off-diagonal family and Standard Model vector entries start at second order in the background and drop out of the first trace variation. Massless Standard Model vectors give the same one-loop terms on both sides. The split between eaten chiral and vector graphs is gauge specific.

These background variations use directions in the kernel of the supersymmetric mass map. A single light lepton background with its partner leptons and Higgs zero remains F-flat. D-flatness corrections to the flavon representatives and loop shifts of vacuum parameters move along the tree matching surface. In particular any term induced by shifting a heavy vector background is tangent, since the tree relation holds throughout the corresponding flavon branch. For example in SU(3) such shifts act on a single symmetric index, and in SU(2) they merely change the mixing parameter after canonical projection. Holomorphy fixes the perturbative superpotential in these coordinates. For nondegenerate light Yukawas first-order shifts of log singular values from kinetic terms are $-\tfrac12(\delta Z_{L,ii}+\delta Z_{E,ii}+\delta Z_H)$. Off-diagonal entries change the singular vectors at this order. The endpoint Jacobians are nonsingular on both interior branches. Consequently evaluating the transverse correction at tree values and refitting the other parameters gives the same answer to one-loop accuracy. All quark combinations can be refitted separately.

### SU(2) full family kinetic correction

Use the notation $u=t^2=q^{-2}-1$, $q=y_-/y_+$, $N=(1,1+u/2,1+u)$ in the order $(+,0,-)$, $M_i^2=|M|^2N_i$, $B=2|\kappa|^2 f^2$, $x_i=y_i^{-2}$, $D=x_++x_--2x_0$. Put $J(B)=I(M_-^2,B)-I(M_0^2,B)$ and $J_0=\ln(N_-/N_0)$. Write $d=(1,-2,1)$. Then
$$
 \delta D=|y_\star|^{-2}\sum_i d_i N_i (\delta Z_{L,i}+\delta Z_{E,i}),\qquad
 \delta\ln y_0=\delta D/(4x_0)
$$
after the endpoint refit. The $H_d$ metric cancels. All three vector masses agree. The spin-one Casimir on L is common. On E the weighted Casimirs $N_i C_{2,i}=2+\tfrac34(N_i-1)$ are affine in $N_i$, so the entire vector term cancels. The same cancellation applies to common microscopic field normalizations.

The heavy $E$ states in $Z_L$ appear with squared coupling $|y_\star|^2(1-1/N_i)$, one Higgs component for each external L component. Their contribution is $-uJ_0/(16\pi^2)$ to D. There is no heavy Higgs or heavy L in the minimal action. The remaining chiral diagrams contain $\bar X$ and flavon fluctuations. Factoring out $-|\lambda|^2/(16\pi^2)$ from $N_i\delta Z_{E,i}$, define $I_i=I(M_i^2,0)$, $R_i=I(M_i^2,B)$. The contributions in the three rows are
$$
 I_0,\qquad \tfrac12 I_-+\tfrac14(I_0+R_0),\qquad \tfrac12(I_-+R_-).
$$
Here $\phi_1$ is massless in the chiral determinant, and $\phi_2$ has half of its norm in the radial mode. Their weighted sum is $(J(B)-J_0)/2$. Thus at the common matching scale
$$
 \boxed{\delta\ln y_0=\frac{-|y_\star|^2 u J_0+\tfrac12|\lambda|^2[J_0-J(B)]}{64\pi^2N_0}} .
$$
The log of the reference scale cancels, as required by the common affine one-loop evolution of inverse squared Yukawas. $0<J(B)<J_0$ for finite positive $B$ by direct integration. Its derivative in $B$ is strictly negative. The second term therefore survives an endpoint refit. At the central inputs the first term is approximately $-1.23\,10^{-4}$, the second is between zero and $8\,10^{-11}|\lambda|^2$. At order one loop the middle Yukawa is approximately $8.9677\,10^{-5}$ before adding the unknown radial term, compared with tree $8.96883\,10^{-5}$. The fixed term moves the central value by less than the endpoint uncertainty. No higher-loop uncertainty has been established at the precision of the radial term.

If $|\lambda|^2<2|y_\star|^2u$, automatically true for a perturbative $\lambda$ at these endpoints, the correction is negative for every $B$. The tree edge $y_0/y_-<\sqrt2$ then remains an upper bound at this order. With universal matching, no active neutrino Yukawas, the one-loop flows of Part II and leading QED conversion, the ratio decreases towards the infrared, retaining the upper edge in lighter-pole units. A flavour-dependent superpartner threshold can invalidate it. If a family matching scale differs from the stipulated input scale, one must evaluate couplings at the actual threshold and transport $D$ by the homogeneous flow. Fixed-order estimates with large scale separations require resummation.

One may measure $M_-/M_V$, $m_R/M_-$ and $g_F$ to determine the free term. Indeed $|\lambda|^2=g_F^2(M_-^2/M_V^2)u/N_-$, and the ratio $B/M_-^2$ fixes $J(B)$ once $q$ is given. Only two new combinations matter here, $|\lambda|$ and the radial-to-heavy ratio. Neither is calibrated by the twelve inputs.

### SU(2) absorptive pole-current bound

In the same minimal theory the quarks are family singlets. At one loop the massive neutral vector couples to a massless quark current through mixing with hypercharge. No direct vertex diagram exists at this order since the quark has no tree vertex into a family-charged line and an appropriate second internal line. Mixing with a weak generator vanishes on the degenerate weak multiplets. Relative pole residues can be measured by interference with a calibrated continuum amplitude. An isolated partial width alone does not determine the relative phase.

Let $G_q$ be the neutral family vector's quark coupling for a fixed chirality and $G_{R+}$ its upper-family right-handed coupling, with $G_{R+}^{(0)}=-g_F$. Use ordinary hypercharge $Y_q$ and coupling $g_Y$. In the loop the hypercharge vertex is diagonal even in the lepton mass basis. The three light chiral sectors give the total trace $T=(s_0^2+s_-^2)/2$ where $s_i^2=1-1/N_i$. The heavy eigenpair traces are
$$
 h_0=1-s_0^2/2,\qquad h_-=-1-s_-^2/2,\qquad T+h_0+h_-=0.
$$
For example the heavier negative-weight pair contributes $-s_-^2-(1-s_-^2)/2$ from the component mixed with E and $-1/2$ from $\bar X_2$. The light L multiplet has zero trace. The real subtraction constant drops out.

For the two polarization kernels compare [Schubert, equations (4.38) and (4.41)](https://arxiv.org/pdf/hep-th/0101036#page=47). The Weyl and complex scalar vacuum-polarization weights in units of $g_Yg_F/(16\pi^2)$ are $4x(1-x)$ and $(1-2x)^2$ by the transverse two-point numerator with the scalar seagull included. Their sum is one. Equivalently the absorptive Weyl weight for mass m is $\tfrac23(1+2m^2/s)\sqrt{1-4m^2/s}$, and the complex scalar weight is $\tfrac13(1-4m^2/s)^{3/2}$. The combined weight is the two-body velocity. Up to an overall sign fixed by source conventions the one-loop ratio $16\pi^2 G_q/(g_Y^2Y_qG_{R+})$ equals
$$
 \sum_{i=\text{light},0,-} h_i\int_0^1 dx\,\ln[(M_i^2-sx(1-x)-i0)/\mu^2],\quad
 h_{\text{light}}=T,\quad M_{\text{light}}=0,\quad s=M_V^2.
$$
Thus a complex amplitude is confined to a one-real-parameter locus, parameterized by $4M_-^2/s$ with $M_0^2/M_-^2=(1+q^2)/2$. Even that last parameter can be removed from a bound. Define $\beta_i=\sqrt{\max(0,1-4M_i^2/s)}$. Then
$$
 F\equiv\frac{16\pi}{g_Y^2}\left|\operatorname{Im}\frac{G_q}{Y_qG_{R+}}\right|
 = T+h_0\beta_0+h_-\beta_-
 =T(1-\beta_-)+h_0(\beta_0-\beta_-).
$$
The right side equals T below both thresholds, increases between the two, and decreases above both because $|h_-|>h_0$, $M_->M_0$ and $\beta_-<\beta_0$. For finite positive nondegenerate masses,
$$
 \boxed{0<F\le T+h_0\sqrt{(1-q^2)/2}}.
$$
The upper value is about 1.35355 at the benchmark. This is a fixed-order bound on the leading absorptive coefficient over all heavy orderings. At a threshold cusp the stated edge is a limiting value of the one-loop function. Unstable-particle widths or rescattering there can require a reorganized expansion. The extra physical inputs are a hypercharge calibration at the family pole and phase-resolved couplings for the test. The result uses leading light-mass power, exact supersymmetry in the cut spectrum and small running logs between matching and the family pole. Changes to the tree mixing angles from endpoint refits first affect this amplitude at the next order. The opposite-charge selection rule of the unbroken global symmetry remains separate.

### SU(3) anomaly and projection audit

The direct-product gauge theory is anomaly safe for the stated matter content. With $T(3)=1/2$, $T(6)=5/2$, $A(6)=7$, the family cubic coefficient is $(7-1)-2(7-1)+(7-1)=0$, including N and $P_N$. Omitting the sterile pair would leave $-6$. The $F^2Y$ coefficient is $(5-1)/2+(-5+1)/2=0$. Traces with a single simple generator vanish. Standard Model charges differ from the MSSM by vectorlike pairs, adding six weak doublets, so weak mod-two cancellation persists. The family group has no analogous mod-two anomaly. The sum of family indices is $4(5/2+1/2)+4/2=14$. The two extra reflections act on family instanton indices 4 and 6. The ordinary matter parity has even family index 24. With integer hypercharge normalization $6Y$ the charged parity-odd fields of the first extra reflection have even squared-charge sum and the second has none. These checks cover gauge consistency and the indicated instanton selection rules for global reflections on the specified product group. No claim is made about gauging an enlarged discrete group or a quotient of the gauge group.

We use the matter- and sterile-parity-preserving branch $N=P_N=0$ throughout. A sterile expectation value on a surviving plane would enter the family D equation. The two matter-map tensors project onto symmetric squares of two planes. The intersection line w fixes the upper singular state. In each plane let v be the unit direction orthogonal to w. The ordered basis is $ww,(wv+vw)/\sqrt2,vv$. The normal overlap c produces singular values $|y_\star|(1,c,c^2)$. For the nondegenerate endpoints $c^2=q$ and $0<c<1$. Their Jacobian with respect to $(|y_\star|,c)$ is nonzero. The two heavy E states containing a single normal have squared mass $A_E=|\lambda_E|^2\|\alpha\|^2/2$, the double normal has squared mass $2A_E$, and L has analogous $A_L$. The summed squared Higgs residues at the first E pole have ratio $2c^2$ for lower versus middle L, as in Part III. At one loop a split doublet of heavy poles must be treated by summing both corrected channels for any refinement of this leading test.

### SU(3) one-loop geometric-mean discrepancy

Put $\Delta=\ln y_{\rm mid}-\tfrac12\ln(y_{\rm hi} y_{\rm lo})$, $d=(-1/2,1,-1/2)$, $s_c^2=1-c^2$. The chiral flavon contribution to a light E kinetic correction has external symmetric tensor indices i,j in the light plane. Its partner $P_{E,j}$ propagates with squared mass $A_E$ for either in-plane j. The flavon propagator may be arbitrary in i, including a mixture of uneaten and eaten modes. The resulting operator acts on one symmetric index only. Its diagonal elements on the three states are $K_{ww},(K_{ww}+K_{vv})/2,K_{vv}$, which d annihilates. The same holds for L. This cancels all mass-map chiral graphs in the minimal action.

For $Z_L$ the two heavy E pole projectors in a Higgs loop have weights respectively $(0,s_c^2,2c^2s_c^2)$ and $(0,0,s_c^4)$, times $|y_\star|^2$. In $Z_E$ the two heavy L projectors have the same weights and an extra factor of two for weak copies. Thus the chiral contribution is
$$
 \Delta_\chi=\frac{|y_\star|^2(1-c^2)^2}{64\pi^2}
 [I(A_E,0)+2I(A_L,0)-3\ln2]
 =\frac{3(y_{\rm hi}-y_{\rm lo})^2}{64\pi^2}
 \left[\ln\frac{(A_E A_L^2)^{1/3}}{2\mu^2}-1\right].
$$
Its derivative in $\ln\mu$ reproduces the one-loop MSSM slope in Part III. Scaling all family masses together at fixed mixing shifts this expression at fixed matching convention without changing any tree endpoint or ratio. A shift in either independent mass-map coupling can move this term as well. This is a larger source of hidden freedom than in the SU(2) model.

Write $T_a$ for the fundamental Hermitian family generator associated with real vector eigenmode a in the vacuum. On a two-particle symmetric tensor it acts as $T_a\otimes 1+1\otimes T_a$, with the conjugate representation on L. Contracting diagonal elements of its square with d kills the one-index pieces, leaving
$$
 Q_a(v)=2|(T_a)_{wv}|^2-[(T_a)_{ww}-(T_a)_{vv}]^2.
$$
The Casimir implies $\sum_aQ_a(v)=0$. In terms of chiral pole currents $G^a_R$ on either light subspace R the corresponding coefficient is
$$
 g_F^2 Q_a(v_R)= |(G^a_R)_{{\rm hi},{\rm mid}}|^2
 -\tfrac14[(G^a_R)_{{\rm hi},{\rm hi}}-(G^a_R)_{{\rm lo},{\rm lo}}]^2.
$$
Use tree couplings here, or equivalently their measured leading values. Conjugation of the right-handed fields does not affect the result. In a degenerate vector eigenspace sum the quadratic expression over a real orthonormal basis. The sum is invariant. The **physical elimination** is
$$
 \boxed{\Delta=\Delta_\chi-\frac{g_F^2}{16\pi^2}
 \sum_{a,R=E,L} Q_a(v_R)\ln(M_a^2/\mu^2)}
$$
through one-loop order. It requires the one heavy mass combination in $\Delta_\chi$ and the vector logarithmic moment measured via the indicated masses and currents. These are additional independent calibration data. The latter is a single aggregate of many possible pole measurements. The heavy Higgs residues do not enter it.

### SU(3) sign theorem independent of vector measurements

D-flatness implies
$$
 H=\tilde\alpha\tilde\alpha^\dagger+\beta\beta^\dagger
 =\alpha^\dagger\alpha+\tilde\beta^\dagger\tilde\beta.
$$
Both matrices have rank at most two and their difference is scalar. Taking expectations on a null vector of each forces that scalar to vanish. For the allowed interior c, H has a null line w and two positive eigenvalues $0<a\le b$ on orthonormal directions p and k. The vector masses follow from $2g_F^2\operatorname{tr}H\{T_a,T_b\}$, with $\operatorname{tr}T_aT_b=\delta_{ab}/2$. For a single v in the normal span let $r=|v_p|^2$, $h=|v_k|^2=1-r$. In units of $g_F^2$, the paired off-diagonal generator masses squared and sums of Q are

| pair | squared mass | weight |
|---|---:|---:|
| w,p | a | r |
| w,k | b | h |
| p,k | a+b | $-rh$ |

For the Cartan generators let $t_i$ be the two diagonal entries in direction i, as a two-vector. They obey $t_i\cdot t_j=(\delta_{ij}-1/3)/2$. The Cartan mass matrix is $C=4(at_p t_p^T+bt_k t_k^T)$, with characteristic polynomial
$$
 P(x)=x^2-\tfrac43(a+b)x+\tfrac43 ab.
$$
The Cartan weights are the negatives of the squared projections of $d_C=t_w-rt_p-ht_k$ on the eigenvectors of C. Thus the positive measure has unit mass and mean $ra+hb$. The unsigned negative measure has mass $rh+|d_C|^2=1$ and mean
$$
 rh(a+b)+d_C^T C d_C=rh(a+b)+ar^2+bh^2=ra+hb.
$$
Since $P(a)=-a^2/3$ and $P(b)=-b^2/3$, both Cartan eigenvalues lie strictly outside $[a,b]$, as does $a+b$. The secant of log on $[a,b]$ agrees with log at every positive-weight point and is strictly above log at every negative-weight point. For $a=b$ use the tangent. The two measures integrate any affine function equally. Hence
$$
 \sum_a Q_a(v)\ln(M_a^2/\mu^2)>0,
 \qquad \boxed{\Delta<\Delta_\chi}
$$
for nonzero coupling at this order, without knowing any remaining vacuum orientation. For $a=b$ the moment per chirality reduces to $\tfrac34\ln(3/2)-\tfrac14\ln 2>0$. This bound alone needs one extra heavy mass combination. For example $(A_E A_L^2)^{1/3}\le 2\exp(1)\mu^2$ would imply a negative discrepancy at that specified scale. The input sheet imposes no such scale inequality. No numerical upper edge at the charged-lepton poles follows without the missing matching and running inputs.

### SU(2) pole inversion and a conditional interval

Use $r=(1+q^2)/2$, $z=4M_-^2/M_V^2$, $H=-h_-=T+h_0$. The matter traces from the stated chiral fields are
$$
 T=\frac{(1-r)(1+2r)}{2r},\qquad h_0=\frac{3r-1}{2r},\qquad H=2-r .
$$
Each heavy trace includes both orientations of the vectorlike pair. For the right-handed field the hypercharge and the family charge both reverse on conjugation. Hypercharge acts as identity within each same-charge block. This removes single off-diagonal family insertions. The Weyl and complex scalar weights sum to unity in the Feynman parameter integral, or to $\sqrt{1-4M_i^2/s}$ on the cut. In the sign convention of the logarithm above define the reduced real and absorptive parts by
$$
 \begin{aligned}
 \mathcal R&=T L(0)+h_0 L(rz)-H L(z),\\
 \mathcal F&=T+h_0\sqrt{(1-rz)_+}-H\sqrt{(1-z)_+},\\
 L(x)&=\int_0^1\log|x-1+y^2|\,dy .
 \end{aligned}
$$
The common subtraction cancels. Thus $\mathcal R$ is the real part of the normalized one-loop ratio with prefactor $16\pi^2$, and the imaginary part is $-\pi\mathcal F$. This reproduces the $16\pi$ normalization of the absolute absorptive observable. Its maximum $T+h_0\sqrt{1-r}$ is at $z=1$. The cut $\mathcal F$ increases strictly on $(0,1)$, decreases strictly on $(1,1/r)$, and equals $T$ on $[1/r,\infty)$.

Here we assume a calibrated phase relative to the leading pole, no independent mixing counterterm and the specified cut spectrum. The finite-width qualifications above apply. The ratio of residues concerns a different measurement from the zero-momentum contact coefficients.

**The complex ratio determines $z$ uniquely if any heavy threshold is open. If both are closed it has at most two solutions.** Here and below a threshold cusp means the continuous one-loop limit.

For $1<z'<1/r$ and $0<z<1$ giving equal $\mathcal F$, put $b=\sqrt{1-z}$, $b_0=\sqrt{1-rz}$ and $b'_0=\sqrt{1-rz'}$. Then $h_0(b_0-b'_0)=Hb$. For $0\le w\le1$,
$$
 L(1-w^2)-L(1)=\int_0^w 2\operatorname{artanh}v\,dv .
$$
The interval $[b'_0,b_0]$ has greater length than $[0,b]$ and starts no lower. Its mean integrand is strictly greater. Hence $h_0[L(rz)-L(rz')]>H[L(z)-L(1)]$. As $L(z')>L(1)$, one obtains $\mathcal R(z)>\mathcal R(z')$.

At $\mathcal F=T$ the open candidate has positive $\mathcal R$. In fact $-xL'(x)=\int_0^1 x/[1-(1-x)v^2]\,dv$ is increasing on $(0,1)$, so $\mathcal R'(z)>0$ there and $\mathcal R(0)=0$. Every closed candidate has negative $\mathcal R$. For $z\ge1/r$, $L(z)-L(rz)\ge(1-r)zL'(z)$ by concavity above one. If $L(z)\ge L(0)$ the sign is immediate. Otherwise set $\delta=L(0)-L(z)>0$. Jensen's inequality gives
$$
 z L'(z)\ge z e^{-L(z)}\ge e^{-L(0)}e^\delta
 \ge (e^3/4)\delta>4\delta,
$$
since $L(0)=\log4-2$. Also $T/[h_0(1-r)]=(1+2r)/(3r-1)\le4$. The negative term $-h_0[L(z)-L(rz)]$ therefore dominates $T\delta$.

Finally on the closed interval, $\mathcal R'$ changes sign once from positive to negative. For $z>1/r$, $rL'(rz)/L'(z)$ is the weighted mean of $r^{-n}$ with weights $z^{-n}\int_0^1(1-y^2)^n\,dy$ for $n\ge0$. This decreases strictly from infinity to one as $z$ increases, so it crosses $H/h_0>1$ exactly once. An unresolved real ambiguity must be retained.

With $g_F$ calibrated independently, e.g. by the upper right pole coupling to leading order, each candidate fixes
$$
 |\lambda|^2=\tfrac14g_F^2 z(1-q^2).
$$
The middle shift therefore obeys the strict two-sided interval
$$
 0<64\pi^2N_0\,\delta\log y_0+|y_\star|^2uJ_0
 <g_F^2 z(1-q^2)J_0/8 .
$$
A measured residual inside the interval would fix the radial-to-heavy ratio uniquely at this order since $J(B)$ decreases strictly. This is a formal inverse only. Higher-order, soft and electroweak matching errors must lie below that extremely narrow interval for a numerical extraction.

### SU(3) positive residues and a sharp upper edge

Keep the notation $a\le b$ for the positive eigenvalues of the flavon matrix on the $p,k$ plane. In units $g_F^2$ the two real vectors for $wp$ have squared mass $a$, those for $wk$ have $b$, and those for $pk$ have $a+b$. The two Cartan masses are $C_-,C_+$, roots of the Cartan polynomial above. For $a<b$ they strictly bracket $a,b$. Write $r_R=|\langle p,v_R\rangle|^2$ for the two chiralities, conjugating the representation when required.

**Only positive upper-to-middle couplings are needed.** The ladder from $ww$ to the normalized symmetric $wv_R$ has matrix element $\sqrt2 (T_v)_{wv_R}$ in units of $g_F$. Only the two off-diagonal pairs involving $w$ contribute. Thus
$$
 \sum_{j\in wp}|G^j_{R,\mathrm{hi,mid}}|^2=g_F^2 r_R,\qquad
 \sum_{j\in wk}|G^j_{R,\mathrm{hi,mid}}|^2=g_F^2(1-r_R).
$$
Their sum measures $g_F^2$ in either chirality. Their mass ratio measures $a/b$. The two chiralities together see both pairs since $c<1$. Absolute vertex calibration is required after stripping kinematics, polarizations and the specified weak multiplicities. At $a=b$ use the full degenerate sum and the orientation-independent moment below. The tree expression for these positive weights suffices for one-loop matching. This eliminates the need for relative phases between distinct diagonal amplitudes in this particular mass spectrum.

Let $\ell(x)$ be the line joining $\log C_-$ and $\log C_+$ at their respective arguments, in a common choice of squared mass units. Set $E(x)=\log x-\ell(x)$, $P=E(a)$, $Q=E(b)$, $B=E(a+b)$. The vector logarithm per chirality becomes
$$
 L(r)=rP+(1-r)Q-r(1-r)B .
$$
Indeed the $Q_a$ weights above annihilate affine functions of the squared vector masses, and the Cartan errors are zero. The measured result is
$$
 \Delta_\chi-\Delta=\frac{g_F^2}{16\pi^2}
 [L(r_E)+L(r_L)] .
$$
Only the one heavy mass combination in $\Delta_\chi$ remains in addition to the two positive current sums per chirality and their mass ratio.

**Sharp bound with measured vector mass ratio but unmeasured orientation.** Put $z=a/b$. The interpolation error of a logarithm follows by integrating the error of $-1/(x+s)$:
$$
 E(x)=(x-C_-)(C_+-x)
 \int_0^\infty\frac{ds}{(s+x)(s+C_-)(s+C_+)} .
$$
At $a,b,a+b$ the prefactors are $a^2/3,b^2/3,(b-a)^2/3$. Consequently
$$
 z^2Q\le P\le zQ,\qquad 0\le B\le(1-z)^2Q .
$$
For the upper bound on $P$ use $(s+b)/(s+a)\le b/a$. Thus $L$ is convex and for $z<1$ strictly decreasing on $[0,1]$, since its largest derivative is $P-Q+B\le-z(1-z)Q<0$. The plane overlap obeys $|\langle v_E,v_L\rangle|=c$ and the largest eigenvalue of the sum of their rank-one projectors is $1+c$. It follows that
$$
 \boxed{\quad \Delta_\chi-\Delta\ \ge\
   \frac{g_F^2}{8\pi^2} L\!\left(\frac{1+c}{2}\right).\quad}
$$
This bound is sharp if the two flavon radii are free. Take $r=(1+c)/2$ and real directions $(\sqrt r,\pm\sqrt{1-r})$ in the $p,k$ basis. Let $n_E,n_L$ be the corresponding unit normals in that plane. Given $H=\operatorname{diag}(a,b)$ on the plane, choose $\alpha^\dagger=n_E/\sqrt{n_E^\dagger H^{-1}n_E}$, $\beta=n_L/\sqrt{n_L^\dagger H^{-1}n_L}$. Both $H-\alpha^\dagger\alpha$ and $H-\beta\beta^\dagger$ are positive rank one there and factor as $\tilde\beta^\dagger\tilde\beta$ and $\tilde\alpha\tilde\alpha^\dagger$ respectively. The even bilinears are nonzero, since $n_E$ is not parallel to $H^{-1}n_L$ and vice versa by their opposite component sign. Choose the phases and $f_E,f_L$ accordingly. No additional heavy-mass relation was imposed. If independent mass-map couplings or specific radii have been measured they can constrain this saturation construction further.

**A quantitative bound without the vector mass ratio.** Normalize $b=1$. At $r=0$, $Q$ equals $-d^T\log C(z)d$ with $d=t_w-t_k$ of norm one and $C(z)=4(zt_pt_p^T+t_kt_k^T)$ as above. This decreases as $z$ increases by the resolvent identity for the logarithm. Its minimum is the equal-eigenvalue result
$$
 Q(1)=C_*=\tfrac34\log(3/2)-\tfrac14\log2>0.
$$
Since $L(r)\ge(1-r+zr)^2 Q$, one obtains
$$
 \boxed{\quad \Delta_\chi-\Delta\ge
 \frac{g_F^2 C_*}{32\pi^2}
 [(1-c)+z(1+c)]^2\ge
 \frac{g_F^2 C_*}{32\pi^2}(1-c)^2 .\quad}
$$
The last inequality needs only the inclusive calibrated upper-to-middle current strength, the endpoint ratio and the heavy chiral mass combination to bound $\Delta$. It is conservative. Neither inequality controls a different low-energy pole prescription without its own matching calculation.

## V. Confronting the three branches with the withheld mass

The [2024-input benchmark](https://arxiv.org/html/2510.01312v2#A1.T6) gives $y_\mu^{\rm MSSM}\cos\beta=(445.15\pm0.42)\times10^{-6}$. This is a running parameter inferred with a two-loop evolution and the table's threshold prescription. Its error bar alone does not quantify the uncertainty of any of the new theories.

For the exchange model the predicted SM-normalized coefficient in the same units is about $472.24$, with an endpoint interval of approximately $471.67$ to $472.80$. Its central value exceeds the reference by about $6.1\%$. Even taking the most favorable separate marginal endpoints, the needed relative change to the predicted coefficient is a decrease of more than $5.5\%$. This is the size of the discrepancy in the chosen convention. It is not a significance test with a joint covariance.

There is an independent way to see the mismatch in the universal one-loop approximation. For a comparison in physical units use the [2024 PDG tau average](https://pdg.lbl.gov/2024/listings/rpp2024-list-tau.pdf#page=1), $1776.93\pm0.09$ MeV. The exchange lower bound gives $0.0598490\times1776.84$ MeV, or more than $106.34$ MeV at the lower end of that interval. This already exceeds the [CODATA muon mass](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf), $105.6583755(23)$ MeV. Positive leading electromagnetic conversion increases the mismatch. Here the tau measurement supplies the mass unit for interpreting the bound. The dimensionless comparison requires no independent absolute scale. Uncalculated nonuniversal effects could change the inequality.

In the $SU(2)_F$ model the common-scale ratio to the electron is below $\sqrt2$. It decreases toward the infrared under the diagonal one-loop equations, since the middle coupling is the larger one. Leading QED conversion decreases it further. Even using the [physical electron mass](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) $0.51099895069(16)$ MeV to set units, the leading result is below $0.723$ MeV. The radial threshold alone cannot span the discrepancy in a perturbative regime. The model's failure is a prediction of the particular representation and mixing pattern. It leaves open other family gauge theories.

In the $SU(3)_F$ model the predicted SM-normalized coefficient is $\sqrt{2.1128\times7889}\simeq129.1$ in the same millionths. Agreement at this scale would require increasing the predicted middle Yukawa by a factor exceeding three. None of the three fixed predictions agrees with the withheld input. Replacing the leading vertices or fitting new matching parameters to the muon value would be a different calculation.

### What the second measurement would test

A complex amplitude or a residue is a separate observable only when the theory identifies the physical channel and its normalization. The trace-reflected heavy-width ratio assumes that identification. The two family actions give explicit channels. Their absolute mass scales and event rates remain free. None of the proposed new heavy observables has been measured here. No additional heavy measurement was used to set the middle Yukawa.

For comparison, [the arithmetic link](https://github.com/arivero/dualsm/blob/e8725b11661a4aca4c0be5568d9b4e7abe26f2fb/papers/ARITHMETIC-LINK.md) can calibrate the light Yukawa matrix using normalized massive states. On its aligned branch $y_\mu^2=y_e y_\tau H_bH_c/H_a^2$. The three heavy poles are extra information. The [quark inverse calculation](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/QUARK-INVERSE.md) examines a common normalization constrained by the quark data. Even after fixing the boost to the middle arithmetic axis, general real quark seeds permit continuous variation of the middle mass. A one-pair restriction yields sixteen numerical fits to the twelve inputs. The analytic upper bound $y_{\rm mid}<0.002408$ on the whole aligned class across the input box is below the target, independent of the completeness of that search.

### Scale conventions and sources

The exchange benchmark specializes [Koide's original proposal](https://doi.org/10.1103/PhysRevD.28.252) and the [supersymmetric exchange readout](https://github.com/arivero/physres2/blob/b354aff3becb452cabb3eb80c63c18fcd1a36eb4/results/exchange-readout/README.md). For the diagonal lepton beta functions used here see [Antusch and collaborators, Appendix D](https://arxiv.org/pdf/hep-ph/0501272). For the electromagnetic pole conversion and a family-gauge example canceling the relative logarithm see [Sumino, equations (2), (16) and (26)](https://arxiv.org/pdf/0812.2103). That cancellation needs a particular representation and coupling relation. It is not part of our three comparisons. A relation imposed on pole masses is a distinct hypothesis from a common high-scale relation followed by ordinary running.
