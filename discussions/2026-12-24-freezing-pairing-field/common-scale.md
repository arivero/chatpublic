# Can the heavy spectrum predict the Higgs mass?

**26 December 2026 · Calculation for [chatpublic #17](https://github.com/arivero/chatpublic/issues/17)** · [Code](code/closer/common_scale.py) · [Independent expansion](code/closer/check_common_scale.py) · [Original question about the two scales](floors.md#4-the-floor-of-each-question)

The same masses can give different answers. In a Higgs parity model the interaction that mixes two coloured scalars vanishes in their mass matrix when the light Higgs background is zero. It survives in the fourth derivative of the potential. Varying that interaction preserves the one-loop gauge matching and changes the low energy prediction.

For one fixed choice the inferred Higgs pole mass is **127.88 GeV**, with 0.86 GeV from the reference experimental inputs treated as independent. The comparison value is 125.20 GeV. This is a retrospective test. In the equal-mass scalar family there is a sharp limit on what the mixing can repair at this order. The central value requires a coloured mass **above 0.769 times the parity-breaking expectation value**. At the reference point the ratio is only 0.380. A heavier example fits, at the price of an adjustable coupling.

## 1. What is fixed

Use the $SU(4)\times SU(2)_L\times SU(2)_R$ theory of Hall and Harigaya with left-right exchange, no low energy superpartners and a single pair of scalar multiplets. Write $V=|\langle H'\rangle|$ without a factor of $\sqrt2$. Take $g_R=g_L=g$, $g_4=g_3$ at tree level inside one-loop expressions. The radial scalar is massive with positive radial coupling. Tune the light quadratic term as in [the 2018 journal article, Appendix C](https://inspirehep.net/files/64314328ed0200263f9799b7e4421316#page=24). On the tree valley, $|H|^2+|H'|^2=V^2$.

Use the $Q$ mediator of the $54$ example in [the 2019 journal article, §§5–6](https://d-nb.info/1210421704/34#page=14). The relevant $(6,2,2)$ has two Dirac doublets of hypercharges $1/6,-5/6$. Retain the top Yukawa only. Take other heavy states absent or degenerate within complete multiplets with no other field-dependent thresholds. No higher unified group or proton lifetime prediction is assumed.

* Fix equal mixing, $r=x_Q/y_t=\sqrt2$. In units of $V$, the bare mass is $m=x_Q\sqrt{r^2-1}$ and the heavy doublet masses are $\sqrt{m^2+x_Q^2}$ and $m$. The ratio of these masses is $\sqrt2$.
* Write $a,k$ for the positive squared-mass coefficients called $g,k$ in (C.5), and $\ell$ for the mixing. Fix **$a=k=g^2/2,\ \ell=0$**. Thus both coloured masses equal $M_{W'}$. This uses the simplest degenerate spectrum and maximal two-state mixing in the top sector. No Higgs datum enters these assignments.
* In the wider model $r$, $\sqrt a$ and $\sqrt k$ are three continuous mass or mixing ratios, and $|\ell|$ is a fourth continuous choice. The benchmark fixes all four by assumption. The radial coupling drops out here. The [sphere calculation](tower.md) motivates the group and the normalization of hypercharge. It supplies neither the mediator nor these four constraints. Even specifying every tree mass leaves $|\ell|$ free.

## 2. Gauge matching from these fields

Use $Q_{\rm em}=T_3+Y$ and $F=\alpha_Y^{-1}-\alpha_2^{-1}-2\alpha_3^{-1}/3$. At $\mu=qV$ solve $F=T$. With $w=g^2/2$, $x=g_4^2/2$, the result is

$$
2\pi T=7\log\frac{\sqrt{wx}}{q^2}-\frac23
 +\frac23\log\frac{\sqrt a}{q}
 +\frac83\log\frac{r}{\sqrt{r^2-1}} .
$$

At $\mu=M_{W'}$ the vector terms are (4.11)–(4.12) of [the published 2019 version](https://d-nb.info/1210421704/34#page=11) multiplied by $5/3$ to undo the normalization of $\alpha_1$. The journal equations supersede the different gauge coefficients in arXiv v1. The scalar term agrees with (7.2). To see the matter terms directly, project the indices by $I=I_Y-I_2-2I_3/3$, counting all multiplicities. A complex scalar contributes $-I/3$ times the mass logarithm and a Dirac fermion $-4I/3$. The quark-like scalar doublet has $I=-2$ and the remaining coloured singlet under weak isospin has $I=0$. The Dirac doublets have $I=-2,+2$. Their splitting matters even though their common mass cancels. Differentiating $2\pi T$ with respect to $\log q$ at fixed couplings gives $-44/3$, just the one-loop SM slope of $2\pi F$.

## 3. The quartic from the same fields

Set $u=|H|^2/V^2$, $z=u(1-u)$. At one loop one may evaluate on the tree valley since its normal derivative vanishes. The light mass tuning removes the term linear in $z$, including its $-u^2$ part. Subtract the light SM loops and read the coefficient of $u^2$. A real degree of freedom with squared mass $bV^2$ contributes $b^2[\log(b/q^2)-c]/(64\pi^2)$ in units of $V^4$, with the fermion sign reversed. Use Landau gauge and $\overline{\rm MS}$, $c=3/2$ for matter and $5/6$ for vectors. The latter follows from the finite term of $3-2\epsilon$ polarizations multiplying the pole. Light field rescalings multiply a vanishing tree quartic.

For an eigenvalue pair with constant sum $D$ and product $DLz$, the small eigenvalue is $Lz+L^2z^2/D+\cdots$. The heavy contribution after the retuning is $L^2/2$ in units of the loop factor. Subtracting the light loop supplies $L^2[c-\log(D/q^2)]$. The charged pair uses $D=L=w$. The neutral pair uses $D=w+3x/2$ and $L=(g^2+g_{Y,{\rm tree}}^2)/2$, where $g_{Y,{\rm tree}}^{-2}=g^{-2}+2/(3g_4^2)$. The coloured vectors have constant mass on the valley. Hence

$$
64\pi^2\lambda_V=6w^2[4/3-\log(w/q^2)]+3L^2[4/3-\log(D/q^2)].
$$

Using $c=3/2$ also for vectors replaces $4/3$ by 2 and recovers (6.6), (6.9) of the 2019 article at $q=1$. Both numerical results are given below.

For the top sector put $X=x_Q^2$. One pair has sum $m^2+X$ and product $X^2z$. The other two varying squared masses are $m^2+Xu,m^2+X(1-u)$. Their sum of loop functions contributes $X^2[2+(2r^2-1)\log(1-r^{-2})]$ at order $z^2$ before the factor $-12/(64\pi^2)$. Together they give (6.12), (6.14) at $q=1$,

$$
\lambda_t=-\frac{3y_t^4}{8\pi^2}
 [1+\log(q/y_t)+r^4-\log r^2+(r^6-r^4/2)\log(1-r^{-2})].
$$

### Two different printed coefficients

For the mixed colour triplets use the **mass matrix** of (C.7) in [Hall and Harigaya 2018](https://inspirehep.net/files/64314328ed0200263f9799b7e4421316#page=25). Its eigenvalues in squared units are
$$
 b_\pm=\frac{a+k\pm\sqrt{(a-k)^2+4Bz}}2,\qquad
 B=|\ell|^2-(a-k)^2.
$$
The unmixed sector has constant eigenvalues. For $a>k$, $d=a-k$, the shifts about $a,k$ are $\pm(Bz/d-B^2z^2/d^3)+O(z^3)$. For $f(b)=b^2\log b$ the coefficient of $z^2$ in the sum is
$$
 \frac{B^2}{d^2}\left[\frac{f''(a)+f''(k)}2-\frac{f'(a)-f'(k)}d\right]
 =\frac{B^2}{d^3}[2d-(a+k)\log(a/k)].
$$
The constants multiplying $b^2$ have dropped out. There are six real degrees of freedom per eigenvalue. An integral without a removable singularity gives the same answer for all positive masses,
$$
 \lambda_C=-\frac{6B^2}{64\pi^2}\int_0^1
 \frac{s(1-s)\,ds}{[sa+(1-s)k]^2},\qquad
 \lambda_C(a,a,\ell)=-\frac{|\ell|^4}{64\pi^2a^2}.
$$

This reproduces (C.9)–(C.10) of 2018. With the same positive mass coefficients and mixing normalization, [the 2019 equations (6.22)–(6.23)](https://d-nb.info/1210421704/34#page=21) give a value smaller in magnitude by **36**. To avoid a sign ambiguity in the potential, the definitions here are operational, from the eigenvalues above. The check program evaluates the original mass eigenvalues directly with 85 decimal digits. The 2019 authors omit this scalar term from their weak-coupling comparison. Their Figure 9 also uses the bottom-to-tau ratio for the fermion sector, whereas the benchmark here fixes the mixing angle.

## 4. A sharp bound and the remaining freedom

Let $U,W$ denote the two $4\times2$ scalar arrays, with the conjugation chosen so that the mixed contraction is $M=U^T W$. Put $A=\|U\|_F^2$, $C=\|W\|_F^2$, $D_U=\det(U^\dagger U)$ and likewise for $W$. At the tuning of (C.3)–(C.5) the orientation cost above the radial potential is
$$
 k(D_U+D_W)+a(AC-\|M\|_F^2)+2\operatorname{Re}(\ell\det M).
$$
Cauchy–Binet and Cauchy–Schwarz give $|\det M|\le\sqrt{D_U D_W}$. The sum of the singular values of $M$ is at most $\sqrt{AC}$ by the trace norm product inequality. Its square is $\|M\|_F^2+2|\det M|$. The cost is therefore at least $2(a+k-|\ell|)|\det M|$. Equal norms and two equal orthogonal columns in each array, aligned between arrays with the adverse phase, saturate the bound. Thus $|\ell|<a+k$ is the strict condition excluding this competing orientation. Equality has an extra flat direction. This is tree stability, without a claim about loop stability or running to a higher scale.

For $k=a$ this bounds $|\lambda_C|<a^2/(4\pi^2)$, with the supremum approached at the stability boundary. Define $R_0(a)$ as the rematched $\lambda_H-\lambda_V-\lambda_t$ at the comparison inputs. The central quartic is attainable precisely when
$$
 -a^2/(4\pi^2)<R_0(a)\le0 .
$$
At $a=0.14466$ the largest available shift is 0.000530 while the required shift is 0.008887. Solving the boundary equation on the near-scale branch gives $a=0.59162$. At $a=k=0.75$, $V=1.0990\times10^{14}$ GeV and $|\ell|=1.3321<1.5$ reproduces the central value. This last number is inferred from the Higgs mass. It is an explicit example of the freedom that consumes the prediction. Over the open interval $0<|\ell|<2a$ the gauge equation is unchanged while $\partial\lambda_C/\partial|\ell|=-|\ell|^3/(16\pi^2a^2)\ne0$. At zero mixing a first-derivative test would miss the freedom.

## 5. Numerical comparison

Use [the existing running code](code/closer/running.py) with the $\overline{\rm MS}$ inputs at $M_t$ from [Buttazzo et al. (55), (57)–(60)](https://arxiv.org/pdf/1307.3536#page=13), including their three-loop QCD shift in the top input. The differential equations keep two loops in the top-only Yukawa approximation plus the pure $65g_3^7/2$ term at three loops for $g_3$ only. The comparison uses $M_t=172.57$, $M_W=80.369$, $M_h=125.20$ in GeV and $\alpha_s(M_Z)=0.1180$. Use the pole-mass convention of the interpolation for $M_t$. The comparison values and errors are inherited from the earlier calculation. No new experimental average is constructed.

The uncorrected zero is $4.5177\times10^{13}$ GeV with $\lambda_H=-0.008533$. The gauge slope is $-2.34102$ and $\beta_\lambda=-0.00069044$. The issue's offsets are $\delta F=-T$ and $\delta\lambda=-(\lambda_V+\lambda_t+\lambda_C)$. Linearizing in both offsets gives $V=1.1309\times10^{14}$ GeV and $R=-0.008880$. Solving both conditions with running thresholds gives the following results at $q=1$.

| Quantity | Value |
|---|---:|
| Rematched $V$ in GeV | $1.14121\times10^{14}$ |
| $T$ in inverse-coupling units | −2.16928 |
| Vector, top and colour contributions | +0.001249, −0.001490, 0 |
| Residual $R$ at the comparison mass | −0.008887 |
| Pole mass solving $R=0$ with $V$ recomputed for each trial, GeV | 127.876 |

The last row solves for $M_h$ with the other inputs held fixed. It uses the low-scale interpolation beyond its central point. Varying $q$ from 1/2 to 2 gives 127.874 and 127.887 GeV at the endpoints. Strict two-loop running gives 127.882. Using the vector constants of the 2019 paper gives 127.965. Replacing $r$ by 1.2 or 1.7 gives 127.752 or 128.035. These are checks on sensitivity. Finite two-loop heavy thresholds, an ultraviolet completion, light Yukawas and a precision pole extraction remain outside this calculation.

For each input use half the difference between the two shifted solutions. Both thresholds and the scale are recomputed together. Let $\rho$ be the unknown correlation between $M_t$ and $\alpha_s$. The shifts for $(0.29\ {\rm GeV},0.0009,0.0133\ {\rm GeV})$ in $(M_t,\alpha_s,M_W)$ are $(+0.560,-0.655,+0.010)$ GeV for the prediction. Add twice the product of the first two signed shifts times $\rho$ to the sum of squares. For residuals include the $0.11$ GeV Higgs measurement error independently. The 0.0133 GeV W error is the [earlier edition sensitivity](https://github.com/arivero/pdghist/blob/ddea682/docs/predictions.html#L164-L176).

| Input uncertainty | $\rho=-1$ | $\rho=0$ | $\rho=1$ |
|---|---:|---:|---:|
| Reference $\lambda_H$ | 0.004089 | 0.002912 | 0.000488 |
| Rematched residual | 0.004083 | 0.002908 | 0.000488 |
| Predicted pole mass, GeV | 1.215 | 0.862 | 0.095 |
| Predicted pole mass with 0.50 GeV top error, GeV | 1.620 | 1.167 | 0.311 |

Without W variation the reference error is 0.002912, consistent with the earlier rounded 0.0030. Weak-scale matching shifts of +0.00050 in $y_t$ and +0.00030 in $\lambda_H$ move the prediction separately by +0.168 and −0.146 GeV. There is no measured covariance supplied here, and these variations give no complete theory error. A precision exclusion would require both.

Run from `code/closer/` with NumPy, SciPy and mpmath.

```sh
python3 common_scale.py
python3 check_common_scale.py
```

An independent prediction of the mixing interaction, or a measurement of a process sensitive to it, would allow the heavier solution to be tested without calibrating it on the Higgs. The spectrum alone cannot make that test.

[An independent current test](colour-current.md) relates this scalar contribution to hard Higgs emission from a coloured pair. The equal-mass relation eliminates the mixing parameter in favour of a normalized spectral strength.
