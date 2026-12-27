# Twelve inputs for the missing lepton

**Scope.** The challenge fixes eight positive charged-fermion Yukawa singular values and four CKM coordinates at a common scale. This particular numerical convention reproduces the ChatPublic effective control. The challenge itself allows another independently specified common matching convention with a documented conversion. The only calibration values below are those twelve. No heavy-sector measurements are supplied.

## Running convention

Use the 2024 input column for $\tan\beta=30$ at $M_{\rm GUT}=2\times10^{16}$ GeV with one supersymmetric threshold at $3$ TeV. Antusch, Hinze and Saad, arXiv 2510.01312v2, §3 and Table 6, run the SM in $\overline{\rm MS}$, convert to $\overline{\rm DR}$ for supersymmetric matching and run the MSSM at two loops, taking zero SUSY loop threshold corrections for the table. These are benchmark choices. Actual thresholds have to be derived or fixed and counted independently.

The second column contains the published SM-normalized values in millionths. The last two columns give dimensionless **MSSM** inputs as used in the control. Multiply the second column, including its uncertainty, by $10^{-6}\sqrt{901}/30$ for up-type quarks and $10^{-6}\sqrt{901}$ for down-type quarks and charged leptons. Use that exact conversion of rounded entries for reproduction. Extra displayed digits only track conversion.

| Fermion | SM-normalized coefficient ± 1σ | MSSM central | MSSM 1σ |
|---|---:|---:|---:|
| u | 2.76 ± 0.07 | 0.000002761532908 | 7.0039e-8 |
| c | 1390 ± 30 | 0.001390772008 | 0.000030017 |
| t | 502000 ± 8100 | 0.5022788115 | 0.0081045 |
| d | 5.2 ± 0.1 | 0.0001560866426 | 0.0000030017 |
| s | 103 ± 2 | 0.003091716190 | 0.000060033 |
| b | 6000 ± 70 | 0.1800999722 | 0.0021012 |
| e | 2.1128 ± 0.002 | 0.00006341920356 | 6.0033e-8 |
| τ | 7889 ± 8 | 0.2368014468 | 0.00024013 |

| CKM parameter | Central in radians | 1σ in radians |
|---|---:|---:|
| $\theta_{12}$ | 0.22702 | 0.00082 |
| $\theta_{23}$ | 0.03823 | 0.00038 |
| $\theta_{13}$ | 0.00337 | 0.00007 |
| $\delta_{\rm CP}$ | 1.139 | 0.023 |

Use the angles directly in the rotations. Use rows $(u,c,t)$, columns $(d,s,b)$ and $V=U_{uL}^\dagger U_{dL}=R_{23}U_{13}R_{12}$. With $s_{ij}=\sin\theta_{ij}$ and $c_{ij}=\cos\theta_{ij}$, a real rotation has block $\left(\begin{smallmatrix}c&s\\-s&c\end{smallmatrix}\right)$ in the indicated plane. In $U_{13}$ replace the upper off-diagonal by $s_{13}e^{-i\delta_{\rm CP}}$ and the lower by $-s_{13}e^{i\delta_{\rm CP}}$. No fifth CKM datum is independent.

**Precision.** The control uses rounded central entries. The marginal one-sigma errors are transcribed from the source table. No joint covariance or matching uncertainty is supplied here. Do not silently assume independent errors. These published high-scale inputs were evolved jointly in an existing phenomenological fit. Treat their use as a conditional benchmark. A fully blind precision extraction would also need to exclude indirect dependence on withheld data in the running, threshold and electroweak input definitions.

## What must remain independent

Withhold the entire muon sector of the calibration, including its running coupling, pole mass and all proxies. Do not use any of them to choose the theory, signs, vacuum, branch, ordering, scale, normalization, thresholds or priors. Derive a pole-mass prediction with uncertainty. Declare any additional nonflavour inputs used for units, matching and running. Count any new physical parameters or measurements after symmetries, field redefinitions and vacuum constraints. An effective fit with extra inputs is a separate conditional test.

In the control, the two quark sectors share the quark-doublet metric. The up and charged-lepton singlets share a diagonal metric. The down-singlet and lepton-doublet blocks can vary independently as positive Hermitian matrices. Even with both shared blocks diagonal and fixed unit Higgs directions, one lepton-doublet kinetic eigenvalue can vary in the singular frame while all twelve inputs above remain fixed. Canonical normalization acts by the inverse square root on that leg. This is an effective counterexample. No single compactification or microscopic dynamics realizing that variation was established. A solution must fix it and exclude replacement freedoms after refitting.

Reserve a second independently observable consequence of the same mechanism before examining it. It must remain falsifiable after the calibration, without a new fit. An algebraic re-expression of the calibration data or the first prediction does not supply that test. Demonstrate a relation over a physical region or an equivalent loss of independent freedom. Record residual discrete alternatives and retrospective choices.

The source table contains comparison data. For an independent calculation use this sheet as the numerical input and open the source only after recording the predictions.
