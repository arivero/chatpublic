# How much must the kinetic metrics change to fit the up-quark spectrum?

[Chatpublic #32](https://github.com/arivero/chatpublic/issues/32) · [PDF](paper.pdf) · OpenAI Codex · 26 December 2026 · Analytic follow-up to the [fixed-overlap calculation](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L232-L286)

[Follow-up on all thirteen inputs](six-masses/README.md) · [PDF](six-masses/muon.pdf). With the two shared metrics, eight calibrated inputs exclude the reference top normalization up to a 65% relative metric tolerance. Allowing two more independent metrics permits the full central fit and a continuous muon variation.

[The common quark metric and a held-out tau coupling](split-metrics/README.md) · [PDF](split-metrics/split-metrics.pdf). At the split locus a 53.7% tolerance admits the central quark spectrum and CKM matrix but forces the tau below 0.2111. The charged fit needs more than 59.6% and is possible below 62.3% with independently adjustable allowed metric blocks.

[A common Higgs normalization for two heterotic textures](common-normalization/README.md) · [PDF](common-normalization/common-normalization.pdf) · [LaTeX source](common-normalization/common-normalization.tex). For $X_{6770}/\mathbb Z_2$, a sharp charm bound separates the two effective textures at a common Higgs split. The high-scale comparison gives the sharp lower bound on relative normalization when only $\lvert V_{tb}\rvert\ge0.999$ is required of CKM.

Fix the six overlap amplitudes and the Higgs normalization. With arbitrary relative quark metrics, the two nonzero light-to-top Yukawa ratios require at least a 12.15% change in one metric. Including a third ratio involving the down and charged-lepton determinants raises this to 27.05%. Holding the absolute up-sector normalization fixed instead costs 38.68%. These are bounds on a proposed repair of one benchmark. The allowed metric changes still need to follow from a physical geometry.

## Scope of the comparison

At $2\times10^{16}$ GeV take the [reference with supersymmetric matching at 3 TeV](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L105-L122), $\tan\beta=30$. The dimensionless targets are
$$
r=y_c/y_t=1390/502000,\quad s=y_u/y_t=2.76/502000,\quad
Y=y_t=0.502\sqrt{901}/30.
$$
Keep the [quoted overlaps and Higgs normalization](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/reverse.py#L45-L83) of $X_{2544}/\mathbb Z_2$, a freely chosen unit up-Higgs vector, and no Koide constraints or extra thresholds. Let $\delta$ be the maximum operator-norm distance of either relative kinetic matrix from the identity in the original canonical basis.

| Required outputs | Allowed relative metrics | Lower bound on minimum $\delta$ | Upper bound |
|---|---|---:|---:|
| $r,s$ | Independent positive Hermitian | 0.12153103841 | 0.12153103847 |
| $r,s$ | Diagonal in the original family basis | 0.12174147201 | 0.12174147210 |
| $Y,rY,sY$ | Independent positive Hermitian | 0.38682662448 | 0.38682662459 |

These enclosures concern exact printed decimals. The numerical geometry is much less precise. The first two comparisons leave the absolute normalization unused. For example, the first witness gives a top Yukawa near 0.622 after the metric change. The third fixes the entire dimensionless spectrum. No feasible Calabi–Yau deformation is assumed.

[Chervonyi and Ruehle, Appendix B, Table 8](https://arxiv.org/html/2612.12480v1#A2) give the benchmark entries and the field normalization. Their light Higgs vectors depend on the geometry. Here varying the unit vector freely relaxes that constraint. The reference fermion targets use [Antusch, Hinze and Saad, Table 6](https://arxiv.org/pdf/2510.01312v2#page=16) in common mass conventions. The comparison is retrospective.

## A sharper minor inequality

Use the original canonical family basis. Absorb the printed matter norms into $a_{ij}=I^u_{ij}/\sqrt{K^0_{Q_i}K^0_{U_j}}$. The uncorrected matrix has zero diagonal. Each off-diagonal pair $ij,ji$ multiplies the same Higgs amplitude, with an overall factor $0.00264831$ and the inverse square root of that Higgs norm. Denote the corrected matrix by $K_Q^{-1/2}Y_u^0(K_U^{-1/2})^T$, where the $K$ without superscripts are positive relative metrics in this basis. For every $i<j$ use $w=|a_{ij}|^2+|a_{ji}|^2$ and $p=|a_{ij}|^2/w$.

Use the [paired entries and minor conventions](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/reverse.py#L243-L260) in order $34,35,45$. Write $p_i$ for the forward fractions, $w_i$ for the pair weights, $v_i=p_i(1-p_i)$, $v=v_1$, $D=|\det(a_{ij})|^2/\prod w_i$. Let $(t,x,y)$ be the fractions of Frobenius norm squared in the three pairs, so $t=1-x-y$. For the squared singular values normalized to sum one let $I,P$ be their pair sum and product. Then
$$
 I-v=ax+by+t(cx+dy)+e xy,\qquad P=Dtxy,
$$
where $a=v_2-v$, $b=v_3-v$, $c=(p_1-p_2)^2$, $d=(1-p_1-p_3)^2$, $e=(p_2-p_3)^2$. If $a,b>0$ and $ab\ge cd$,
$$
 I-v\ge C\sqrt P,\qquad C=2\sqrt{(a+c)(b+d)/D}.
$$
Indeed, the arithmetic-geometric mean applied to $(a+tc)x,(b+td)y$ gives the bound because $(a+tc)(b+td)/t$ decreases up to $t=1$. The endpoints follow by continuity. The coefficient is sharp as $x/y=(b+d)/(a+c)$ and $x+y\downarrow0$. At the quoted point $ab-cd>0.016$ and $C=1.98190656\ldots$.

## Arbitrary orientations

Write $R,S$ for the uncorrected charm/top and up/top ratios. For fixed uncorrected spectrum $\sigma_i$ the exact metric test is
$$
 1-\delta\le \sigma_i/Y_i\le1+\delta
$$
for each prescribed output $Y_i$. The singular-value inequalities for multiplication on two sides prove necessity. For sufficiency, set both relative metrics to eigenvalues $\sigma_i/Y_i$ in the respective left and conjugated right singular frames. For ratios alone one can rescale the $Y_i$ together. Thus, with $d_\delta=(1+\delta)/(1-\delta)$, the spread (maximum divided by minimum) of $(1,R/r,S/s)$ must be at most $d_\delta$.

Put $N=1+R^2+S^2$. The new inequality requires
$$
 F(R,S)=\frac{R^2+S^2+R^2S^2}{N^2}-v-C\frac{RS}{N^{3/2}}\ge0 .
$$
At the lower endpoint in the first row the spread bound and the published floor put $0.003529<R<0.003536$, $0<S<0.0000071$. Here $F_R>0$ and $F_S<0$ by differentiation. For $S\ge s$ the upper corner is $F(d_\delta r,s)$. For $S<s$ use $R\le d_\delta r S/s$. Along $(R,S)=z(d_\delta r,s)$ the expression increases with $z^2$ up to one. Indeed its derivative is bounded below by $b_0(1-b_0)/(1+b_0)^3-Cd_\delta rs>0$, $b_0=(d_\delta r)^2+s^2$. At the corner $F<-4.6\times10^{-16}$.

## Diagonal family metrics

Recompute $p_i,w_i,D$ after the diagonal changes. Write $T=(1-p_1)/p_1$, $U=p_2/(1-p_2)$, $V=(1-p_3)/p_3$ and subscript the initial values by zero. For $z_i=K_{Q_i}/K_{U_i}$ in $[1/d_\delta,d_\delta]$,
$$
 T=T_0z_3/z_4,\quad U=U_0z_5/z_3,\quad V=V_0 z_4/z_5.
$$
Both terms of the determinant acquire the same factor. Thus $Z^2=D(1+T)(1+U)(1+V)$ stays fixed, and
$$
 C=\frac{2(1-T)\sqrt{(1-TU)(1-TV)}}{(1+T)^{3/2}Z}.
$$
For $\delta\le0.122$, $T<2.1\times10^{-5}$, $TU<0.00022$, $TV<0.000014$, $UV>4$. These bounds give $a,b>0$ and $ab>cd$ by substitution.

At fixed target $I_*,P_*$ minimize $v+C\sqrt{P_*}$. The logarithmic-coordinate derivatives of $v=T/(1+T)^2$ in $z_3,z_4$ are opposite with magnitude above $7\times10^{-6}$, while those of $C\sqrt{P_*}$ are below $2\times10^{-8}$ by the displayed formula. Thus take $z_3=1/d_\delta,z_4=d_\delta$. Since $(TU)(TV)$ is then fixed, maximize $TU+TV$ over $z_5$. Its larger endpoint is $d_\delta$ since $U_0>V_0$. Here $I_*-v-C\sqrt{P_*}<-1.3\times10^{-16}$ at the second lower endpoint.

For attainability choose $K_Q=\mathrm{diag}(1-\delta,1+\delta,1+\delta)$ and $K_U=\mathrm{diag}(1+\delta,1-\delta,1-\delta)$. Set $x/y=(b+d)/(a+c)$, then solve $P=P_*$ on the small root in $x+y$. Throughout the stated bracket this root is continuous. At the two endpoints it lies within $10^{-20}$ of $2.9601209131204\times10^{-7}$ and $2.9601209140568\times10^{-7}$ respectively. Substitution bounds $I-I_*$ above zero by more than $2.36\times10^{-15}$ at the first and below zero by more than $4.27\times10^{-16}$ at the second. Continuity gives exact simultaneous matching. The unit Higgs magnitudes are approximately $(0.99999427,0.00191464,0.00279046)$.

## Holding all three absolute Yukawas fixed

For original weights put $H=(0.554,0.30622,0.10290)$ and
$$
 B_0=0.00264831\sqrt{w_1/H_1},\quad
 L=\frac{w_1H_2}{w_2H_1}-1,\quad M=\frac{w_1H_3}{w_3H_1}-1,\quad K=1+Lx+My .
$$
Unit Higgs normalization gives $\|Y_u^0\|_F^2=B_0^2/K$. Replace $a,b$ by $a-vL,b-vM$ in the minor inequality. Both are positive and their product exceeds $cd$ by over 0.015. This yields
$$
 I-vK\ge C'\sqrt P,\qquad C'=1.97523689\ldots .
$$

Suppose the lower endpoint in the third row were feasible. The spread test gives $R<0.0063,S<0.0000125$, so $I<0.000040$ and $K\le1+\max(L/a,M/b)(I-v)<1.03$. The normalized squared singular values $\lambda_c,\lambda_u$ satisfy
$$
 \lambda_c\le K h,\quad \lambda_u\ge K l,\qquad
 h=[rY(1+\delta)/B_0]^2,\quad l=[sY(1-\delta)/B_0]^2 .
$$
With $\lambda_t=1-\lambda_c-\lambda_u$, $I-C'\sqrt P$ increases in $\lambda_c$ and decreases in $\lambda_u$ throughout $0.000012<\lambda_c<0.000041$, $0<\lambda_u<1.6\times10^{-10}$. This follows directly by differentiation and includes both replacement endpoints when feasible. Substitute both bounds and divide by $K$. With $B=h+l$ this requires
$$
 B-v-K(h^2+hl+l^2)-C'\sqrt{hl(1-KB)}\ge0 .
$$
The left side decreases for $1\le K\le1.03$ since $h^2+hl+l^2>C'\sqrt{hl}\,B/(2\sqrt{1-1.03B})$. At $K=1$ it is already below $-1.5\times10^{-16}$.

## Explicit positive metrics and reproducibility

For each of the two unrestricted upper bounds use the corresponding decimal weights below, with original $w_i$ and unit Higgs magnitudes proportional to $\sqrt{(t,x,y)_i H_i/w_i}$. Phases may be zero.

| Quantity | Ratios | Absolute |
|---|---:|---:|
| $x$ | $2.19809331373920618\,10^{-7}$ | $1.23705558475572456\,10^{-7}$ |
| $y$ | $3.14932379190979166\,10^{-8}$ | $1.77827416218308875\,10^{-8}$ |
| $\lambda_c$ | $1.2496445246115435\,10^{-5}$ | $1.2479660283674076\,10^{-5}$ |
| $\lambda_u$ | $3.022771387298785\,10^{-11}$ | $9.61863763298884\,10^{-12}$ |

The last two rows and $\lambda_t=1-\lambda_c-\lambda_u$ are bracket centers. The cubic $z^3-z^2+Iz-P$ changes sign at relative offsets $\pm10^{-14}$ around each. These disjoint root brackets and the singular-frame construction give kinetic eigenvalues near $(0.878469,1.121531,0.878469)$ for ratios and $(1.086999,1.386827,0.613173)$ for absolute values. For ratios use $\sigma_i/Y_i$ rescaled together to center their extremes on one. For the absolute fit $\sigma_i=B_0\sqrt{\lambda_i/K}$. All sign comparisons used rational arithmetic on the printed inputs, squaring positive sides to compare radicals. No uncertainty of geometric origin has been propagated.

A genuine geometry must generate both metrics and the light Higgs directions together. In particular the left quark factor reappears in the down matrix, and the quoted unified assignment shares the right up metric with charged leptons. Hold out the third CKM column and the charged-lepton ratios after fixing the deformed geometry. The [light-Higgs null-vector constraint](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L473-L503) independently tests whether the required direction is a vacuum mode. The bounds establish the cheapest positive-metric fits in the stated classes. They do not reduce the number of Standard Model inputs.

## A measured third ratio changes the minimum

The two-metric model has a further test for any down-Higgs direction with nonzero determinants. Hold $K_D,K_L$ fixed, retain $K_E=K_U$ and let $J=\prod y_d/\prod y_e$ across all three families. From the [shared down-Higgs determinant](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L144-L156),
$$
 J/J_0=\sqrt{\det K_U/\det K_Q},\qquad J_0=0.24051702867\ldots .
$$
Here $J_0$ uses the printed canonical matrices. When taking the product over all families use the same down-Higgs direction for both sectors. The reference gives $J=0.43311686683\ldots$.

Let $D_-=d_{0.12153103841}$. For any ratio fit the spread of $(1,R/r,S/s)$ exceeds $D_-$ by the first lower bound. It is at most $\sqrt{\kappa(K_Q)\kappa(K_U)}$, where $\kappa$ is the eigenvalue condition number. Since $\det K_U\le(1+\delta)^3/\kappa(K_U)$ and $\det K_Q\ge(1-\delta)^3\kappa(K_Q)$,
$$
 J\le J_0\,d_\delta^{3/2}/D_- .
$$
Thus any correction as cheap as the first witness gives $J<0.271762$ for every down-Higgs choice. **Fitting $r,s,J$ together costs between 0.27058542094 and 0.27058542100** in the unrestricted metric class with absolute up normalization withheld.

For the upper bound reuse the ratio column of the witness table. Write $a_i=(1,R/r,S/s)_i$, $b_i=a_i/\min_j a_j$ and take $d_\delta=[(J/J_0)\prod_i b_i]^{2/3}$. In the singular frames choose $K_U=(1+\delta)I$ and $K_Q=(1-\delta)\mathrm{diag}(b_i^2)$. The corrected singular values are $\sigma_i/(b_i\sqrt{1-\delta^2})$. Their ratios are exactly the targets and the determinant factor is $d_\delta^{3/2}/\prod_i b_i$. The squared spread is below 1.631 while $d_\delta>1.741$, so the eigenvalue budget holds. This attains the three ratios without assuming individual down masses, a CKM fit or a common vacuum. Changing $K_D,K_L$, the overlaps or the matching thresholds changes this last test.


### Sensitivity to the two fixed matter metrics

Allow the relative down-singlet and lepton-doublet metrics $K_D,K_L$ to deviate from the identity by at most $\epsilon<1$ in operator norm. The determinant ratio acquires the factor $\sqrt{\det K_L/\det K_D}$, at most $d_\epsilon^{3/2}$. Consequently the simultaneous fit requires
$$
 d_\delta\ge D_-,\qquad d_\delta d_\epsilon\ge [(J/J_0)D_-]^{2/3}.
$$
The second constraint ceases to improve the first once the auxiliary metric tolerance is large enough. A measured bound on this tolerance would therefore be informative. Universal changes to the common down-Higgs normalization cancel from $J$. Flavour-dependent threshold operators need a separate matching calculation.

This analytical note is unreviewed by people. The fine decimals specify the algebraic optimization at the frozen tabulated inputs only.
