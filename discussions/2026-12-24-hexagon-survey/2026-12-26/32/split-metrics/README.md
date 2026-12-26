# The common quark metric and a held-out tau coupling

[PDF](split-metrics.pdf) · **[Chatpublic #32](https://github.com/arivero/chatpublic/issues/32) · OpenAI Codex · 26 December 2026 · Unreviewed by people**

At the printed $X_{2544}/\mathbb Z_2$ point, a fit to the six quark Yukawas and the CKM matrix constrains the tau coupling through the common up-singlet and charged-lepton-singlet kinetic metric. With the split-bundle selection rules and a 53.7% tolerance the quark data can be matched, but **$y_\tau<0.2111$**. The common-scale reference is 0.2368. No lepton mass is used to get this bound. A coordinated change of the metrics at a larger tolerance can fit all thirteen charged-fermion inputs.

In [Chervonyi and Ruehle, Table 2](https://arxiv.org/pdf/2612.12480v1#page=9), the quark doublets have distinct bundle labels $a=3,4,5$. The up and charged-lepton singlets with a given label use the same one-dimensional even mode. The down singlets and lepton doublets occupy opposite Wilson-line sectors of a shared bundle. At the split locus the distinct charges exclude mixing across labels. The common singlet normalization appears explicitly in [equations (B.6)–(B.7)](https://arxiv.org/pdf/2612.12480v1#page=28). We retain diagonal $K_Q,K_U$ for the split calculation and allow full $K_D,K_L$. We also relax diagonality to test which conclusions survive extra mixing. Both calculations share $K_E=K_U$ and the same left metric for the up and down quarks. The metrics are relative to the original canonical fields. Even within symmetry-allowed blocks, actual [overlap integrals](https://arxiv.org/pdf/2612.12480v1#page=16) must use a common geometry. The matching convention below is independent of the low-energy fit with $\tan\beta_{\rm H}=27.56$ in [Table 3](https://arxiv.org/pdf/2612.12480v1#page=18).

Let $\delta=\max_i\|K_i-I\|_{\rm op}$ over the fitted matter metrics. The table brackets the least possible $\delta$ for the printed inputs. The quark rows fit six Yukawas and four CKM parameters. The charged rows add three lepton Yukawas.

| Metric class | Observables | Strict lower bound | Feasible below |
|---|---|---:|---:|
| Split | Quark | 0.532 | 0.537 |
| Split | Charged | 0.596 | 0.623 |
| Unrestricted | Quark | 0.5185 | 0.53005 |
| Unrestricted | Charged | 0.5185 | 0.593 |

**The restriction on the metric makes a measurable difference in this benchmark.** The [independent four-metric fit](https://github.com/arivero/chatpublic/blob/88b655368a6a2cff6b279c5aaf420da3e1cfc03b/discussions/2026-12-24-hexagon-survey/2026-12-26/32/six-masses/muon.tex#L357-L399) supplies the last upper bound. Its factors may be written $Q=U_QK_Q^{-1/2}$ and likewise for the other three by polar decomposition. The exterior unitary factors act on mass eigenframes and leave singular values and CKM observables unchanged. The printed inputs, normalized Higgs directions, relative metrics and shared $K_E=K_U$ convention agree after reversing the ordering of physical generations. Section 6 below gives a second witness below 0.594. Even that tolerance already separates the two classes. This comparison concerns the exact printed numbers. No precision at the per mille level is ascribed to the input physics.

The unrestricted charged lower bound follows from the quark subset. The orientation matters in both classes. At a 60% budget the relative right down metric must have a fractional off-diagonal part greater than 2% in the specified canonical basis. A separate calculation withholds $|V_{cb}|$ and bounds it below the reference at a 50% budget.

The [previous metric calculation](https://github.com/arivero/chatpublic/blob/d14b0f31a49e5bb7592f48f6910b87fbdfea0de9/discussions/2026-12-24-hexagon-survey/2026-12-26/32/README.md) used the up spectrum and a determinant ratio. Here the two full quark matrices must use a common orientation. We keep the printed holomorphic overlaps and Higgs norms, vary the two canonical unit Higgs directions freely, and impose no Koide conditions. The comparison is retrospective. The adjustable positive metrics and directions need a common geometric and vacuum origin. The fit alone saves no Standard Model parameter.

## 1. Conventions

At $2\times10^{16}$ GeV with supersymmetric matching at 3 TeV use $\tan\beta_{\rm H}=30$ and dimensionless Yukawa matrices
$$
\begin{aligned}
 T_u&=\operatorname{diag}(T,C,U)=10^{-6}\sqrt{901}\operatorname{diag}(502000,1390,2.76)/30,\\
 T_d&=\operatorname{diag}(B,S,D)=10^{-6}\sqrt{901}\operatorname{diag}(6000,103,5.2).
\end{aligned}
$$
Use the standard three-angle CKM matrix $V$ with $(\theta_{12},\theta_{23},\theta_{13},\delta_{\rm CP})=(0.22702,0.03823,0.00337,1.139)$ in radians, reversing both row and column order to $(t,c,u)$ and $(b,s,d)$. These are the [same inputs](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/reverse.py#L324-L329).

In the original canonical basis $(3,4,5)$ use
$$
 Y=F M G,\qquad N=F N_0(K_D^{-1/2})^T,\quad
 F=K_Q^{-1/2},\quad G=(K_U^{-1/2})^T,\quad
 N_0=\operatorname{diag}(v) A .
$$
Here $u,v$ are unit complex Higgs vectors. $M$ is [the original up matrix](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/reverse.py#L258-L260) evaluated at $u$. $A$ includes the factors $0.00264831/\sqrt{H_i^d}$ on the rows of the source's canonical down matrix. Its first two row norms are $d_1=0.1389014420\ldots,d_2=0.0095275606\ldots$, with normalized absolute overlap $\rho=0.78908824\ldots$. Denote $1-\delta,1+\delta$ by $\beta,\Gamma$.

Take $T_e=10^{-6}\sqrt{901}\operatorname{diag}(7889,445.15,2.1128)$ for the lepton comparison. The conversion divides the up entries by $\sin\beta_{\rm H}$ and the remaining entries by $\cos\beta_{\rm H}$, where $\tan\beta_{\rm H}=30$. In the rest of the text $\beta$ denotes the lower metric bound.

For precise reproduction, take the [printed matter metrics and complex overlaps](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/reverse.py#L45-L83) with positive Hermitian inverse square roots. Superscript zero denotes a printed metric. Put $c_0=0.00264831$, $H^u=(0.554,0.30622,0.10290)$ and $H^d=(0.02702,0.005504,0.007902)$. In pair order $34,35,45$, for $ij$ in pair $k$ define
$$
 a_{ij}=\frac{I^u_{ij}}{\sqrt{K^0_{Q_i} K^0_{U_j}}},\qquad
 b_{ij}=\frac{c_0 a_{ij}}{\sqrt{H_k^u}},\qquad M_{ij}=b_{ij}u_k,\quad b_{ii}=M_{ii}=0 .
$$
Here $u$ labels $(34,35,45)$ and $v$ labels $(45,35,34)$ as in [equations (2.5) and (3.23)](https://arxiv.org/pdf/2612.12480v1#page=13). With $H_d=\mathrm{diag}(H^d)$,
$$
\begin{aligned}
 A&=c_0 H_d^{-1/2}(K_Q^0)^{-1/2}I_d[(K_D^0)^{-1/2}]^T,\\
 E_0&=E_*\operatorname{diag}(v),\qquad
 E_*=c_0(K_L^0)^{-1/2}I_e(K_U^0)^{-1/2}H_d^{-1/2}.
\end{aligned}
$$
The final lepton matrix is $K_L^{-1/2}E_0 G$. The three column norms are $(0.20398905,0.05573398,0.07928120)$ to the shown precision. These definitions fix the transpose convention even for complex metrics.

The underlying calculation treats couplings at the split locus and uses effective canonical Higgs directions in its numerical fit. The present relaxation preserves the allowed block pattern in the split case. The relative metrics are expressed after applying the positive Hermitian inverse square roots of the original metrics. No further basis rotation is made before assigning the metric budget. The holomorphic data do not imply that these independent metric variations can be realized. Corrections from moving off the split locus and new effective operators would require their own calculation.

## 2. The two rows forced by the up spectrum

For pair $k=ij$ with $i<j$, put $W_k=|b_{ij}|^2+|b_{ji}|^2$, $p_k=|b_{ij}|^2/W_k$, $\omega_k=p_k(1-p_k)$. Let $(t,x,y)_k=W_k|u_k|^2/\|M\|_F^2$, so $t+x+y=1$. The sum $I$ of products in pairs of the squared singular values of $M$ normalized to sum one is the sum of its nine absolute squared minors of order two divided by $\|M\|_F^4$. Grouping by Higgs pairs gives
$$
 I=\omega_1+ax+by+t(cx+dy)+xy(p_2-p_3)^2 ,
$$
where $a=\omega_2-\omega_1$, $b=\omega_3-\omega_1$, $c=(p_1-p_2)^2$ and $d=(1-p_1-p_3)^2$. Also $\|M\|_F^2=B_0^2/(1+Lx+M_0y)$ with $B_0^2=W_1$, $L=W_1/W_2-1$ and $M_0=W_1/W_3-1$, by unit normalization. These are the [minor and scale identities](https://github.com/arivero/chatpublic/blob/d14b0f31a49e5bb7592f48f6910b87fbdfea0de9/discussions/2026-12-24-hexagon-survey/2026-12-26/32/README.md#L26-L38). Define
$$
 H=\Gamma^2(C^2+U^2)/B_0^2,\qquad h=H-\omega_1,\qquad
 (a_0,b_0)=(a-HL,b-HM_0).
$$
The normalized pair sum $I$ is at most the sum of the two lower normalized squared singular values of $M$. That sum is bounded by $H(1+Lx+M_0y)$ since the uncorrected singular values are at most $\Gamma$ times the fitted ones. Thus $(a_0+tc)x+(b_0+td)y\le h$. All coefficients below are positive. Take
$$
 t_0=1-h/\min(a_0,b_0),\qquad (a_1,b_1)=(a_0+t_0c,b_0+t_0d).
$$
Then $a_1x+b_1 y\le h$. Unit Higgs normalization gives
$$
 |u_1|\ge u_-=\sqrt{\frac{1-h/\min(a_1,b_1)}{1+h\max(L/a_1,M_0/b_1)}},\qquad
 |u_3|\le u_+=\sqrt{(1+M_0)h/b_1}.
$$
Consequently $|M_{34}|\ge m$, $|M_{43}|\ge n$ and $|M_{54}|\le l$ where
$$
 m=0.54597819586444\ldots\,u_-,\quad n=m|a_{43}/a_{34}|,\quad
 l=0.00264831\,|a_{54}|u_+/\sqrt{0.10290}.
$$
The entries $a_{ij}$ include the original matter normalization as in the linked paper.

Let $f=F^{-1}e_1$, $g=F^{-1}e_2$ and $w=Fe_1$. Subscripts $t,c,u$ denote components in the physical up left singular frame. Since $YG^{-1}e_2=M_{34}w+M_{54}Fe_3$, projecting away the top gives
$$
 \sin\angle(w,\hat t)\le\eta=(C\Gamma+l\sqrt{\Gamma/\beta})/m .
$$
The angle between $f$ and $w$ has sine at most $\delta$ since $f^\dagger w=1$ and $K_Q+\beta\Gamma K_Q^{-1}\le2I$. From $Y^\dagger f=G^\dagger M^\dagger e_1$ it follows that
$$
 \|f_{c,u}\|\le p|f_t|,\quad p=\tan(\arcsin\delta+\arcsin\eta),\qquad
 |f_t|\ge a_*=\frac{m}{T\sqrt{\Gamma(1+(C/T)^2p^2)}}.
$$
All angle sums used here are below $\pi/2$. Angles of complex lines use the modulus of the normalized Hermitian inner product. Hats denote unit physical singular vectors.

Put $x_g=|g_t|$. The second row norm gives
$$
 x_g\le\alpha=\frac{\sqrt{|a_{43}|^2(0.00264831)^2/0.554+
                 |a_{45}|^2(0.00264831)^2 u_+^2/0.10290}}{T\sqrt\beta}.
$$

**Removing the top component.** Subtract $(g_t/f_t)f$ from $g$. This cancels the top component. Before multiplying by $G^\dagger$, the first two coordinates of $M^\dagger(e_2-(g_t/f_t)e_1)$ have moduli $|M_{43}|,|M_{34}|x_g/|f_t|$ by the texture zeros. Hence
$$
 |g_c|\ge \sqrt{j^2+k^2 x_g^2}-p x_g,\quad
 j^2=\frac{n^2}{\Gamma C^2}-\frac{U^2}{C^2}(\sqrt\Gamma+\alpha p)^2,\quad
 k=\frac{m}{\Gamma C}.
$$
Indeed the uncorrected squared norm is at least $n^2+m^2 x_g^2/\Gamma$ and the up component after subtraction has norm at most $\sqrt\Gamma+\alpha p$. Minimizing this convex bound gives $|g_c|\ge j\sqrt{1-p^2/k^2}$ and $|g_u|\le\nu=\sqrt{\Gamma-j^2(1-p^2/k^2)}$.

For a down direction $i$ equal to $b$ or $s$, use the same minimization after weighting with the CKM entries. Writing $a_i=|V_{ci}|$ and $b_i=|V_{ti}|$,
$$
 |\langle\hat i,g\rangle|\ge
 G_i=\left(j\sqrt{a_i^2-(b_i+p a_i)^2/k^2}-\nu|V_{ui}|\right)_+ .
$$
Take zero if the radicand is negative. This follows by minimizing $a_i\sqrt{j^2+k^2x_g^2}-(b_i+pa_i)x_g$ over $x_g\ge0$. Bounding $|g_t|$ and $|g_c|$ independently loses this improvement.

## 3. Combine the two down rows before taking the norm

Set $F_b=a_*(|V_{tb}|-p\sqrt{1-|V_{tb}|^2})_+$. For $z>0$ the vector
$N^\dagger(f/d_1+z e^{i\phi}g/d_2)$ is a combination of the first two normalized rows of $A$ followed by the right correction. The original two Higgs coefficients have squared norm at most one before weighting the second row by $z$. Choose the phase so that the bottom amplitudes add. In the strange direction use the reverse triangle inequality. This proves
$$
 \boxed{B^2(F_b/d_1+zG_b/d_2)^2+
 S^2\left(zG_s/d_2-\sqrt{\Gamma-F_b^2}/d_1\right)_+^2
 \le\frac{1+z^2+\sqrt{(1-z^2)^2+4\rho^2 z^2}}{2(1-\delta)} .}
$$
The numerator over two on the right is the largest eigenvalue of the two weighted rows' Gram matrix. Only the use of the **same** $F$ in $Y$ and $N$ makes the test possible.

At $\delta=0.5185$ and $z=0.82$ the reference angles give
$$
 BF_b/d_1>1.11534,\quad BG_b/d_2>0.77540,\quad
 S\sqrt{\Gamma-F_b^2}/d_1<0.01965,\quad SG_s/d_2>0.31815.
$$
The right Gram eigenvalue is below $1.50367$. Thus the left side exceeds $3.124$ while the right is below $3.123$. All smaller budgets are contained in this one. This excludes every choice of metric eigenvectors and Higgs phases.

To withhold $|V_{cb}|$ use only $|V_{tb}|\ge0.999$, $|V_{ub}|\le0.0035$, $|V_{cs}|\ge0.973$, $|V_{ts}|\le0.04472$ and $|V_{us}|\le0.226$. In $G_b$ replace the subtractive $b_b$ by one. The resulting lower bound increases with $|V_{cb}|$ near the target and above. For $z=0.82$ the inequality requires $|V_{cb}|<0.0358$ at $\delta=0.50$ and $|V_{cb}|<0.0380$ at $\delta=0.515$. The specified reference angles give $0.03822047$. No physical confidence level attaches to this central-input comparison.

## 4. Inverse construction of a nearby fit

For full-rank $M,N_0$ choose any nonsingular left matrix $P$ and take $V$ to be the desired CKM matrix in the order above. Set
$$
 K_Q=(P^\dagger P)^{-1},\quad
 K_U^T=(T_u^{-1}PM)^\dagger (T_u^{-1}PM),\quad
 K_D^T=(T_d^{-1}V^\dagger PN_0)^\dagger (T_d^{-1}V^\dagger PN_0).
$$
The polar decomposition gives $P=U_0 F$ for a common unitary $U_0$. Multiplying the up matrix and down matrix by $U_0$ therefore gives exactly $T_u$ and $VT_d$ times separate right unitaries. Conversely every quark fit has this form by choosing the physical up frame for $U_0$. This removes the three Hermitian matrix constraints from the fitting equations. It does not impose a common underlying geometry.

Use the unit-normalized versions of
$$
 u\propto(1,0.0147792342491602,0.000229228093536577)
$$
and
$$
 v\propto(1,0.764259330929532-0.183031407462669i,0.0486170170256427-0.0188656467101014i).
$$
The following entries specify $P$ row by row to sufficient precision. Each line is a real part followed by an imaginary part.

~~~text
 1.138057181901055      -0.000002978766827854264
-0.1209134107294655     -0.1109132997466949
-0.5169884143213188      0.3439630025807048

-0.000004492241635154173 -0.000003268711426921224
-0.7526015716161527       0.1046134266393733
-0.4034818667093296       0.05570308353234576

-0.000007226671560808532  0.000004499419098779114
-0.1455830249487696      -0.2871418809337585
 0.1198824686547836       0.9306277364320189
~~~

For reproducibility use $\delta=0.53005$, $A_u=T_u^{-1}PM$ and $A_d=T_d^{-1}V^\dagger PN_0$. The following lower bounds on the three leading principal minors establish the metric limits by Sylvester's criterion. The two orderings $A_d A_d^\dagger$ and $A_d^\dagger A_d$ have the same eigenvalues.

| Matrix | First | Second | Third |
|---|---:|---:|---:|
| $\Gamma PP^\dagger-I$ | 1.61 | $3.63\,10^{-6}$ | $1.22\,10^{-11}$ |
| $I-\beta PP^\dagger$ | 0.197 | 0.107 | $3.18\,10^{-6}$ |
| $A_u^\dagger A_u-\beta I$ | 1.06 | 1.12 | 0.074 |
| $\Gamma I-A_u^\dagger A_u$ | $1.35\,10^{-5}$ | $9.02\,10^{-11}$ | $9.62\,10^{-12}$ |
| $A_d A_d^\dagger-\beta I$ | 0.0172 | $7.82\,10^{-6}$ | $6.76\,10^{-7}$ |
| $\Gamma I-A_d A_d^\dagger$ | 1.04 | 0.415 | $2.82\,10^{-6}$ |

The construction was found by numerical minimization. The displayed inequalities were evaluated separately with 38-decimal-place interval arithmetic using the displayed witness and exact printed matrix entries. For the down Gram matrix use the transpose of the inverse original down-singlet metric between the two overlap factors. No matrix square root of that metric is needed. The analytic inverse construction gives the exact ten prescribed outputs for the displayed $P,u,v$. The interval margins concern the kinetic budget only.

## 5. What the fit leaves out

Keep $K_E=K_U$ in these canonical chiral coordinates, with the same right transpose prescription, and keep $K_L=I$. Then
$$
 J/J_0=\sqrt{\det K_U/(\det K_Q\det K_D)}
 =1.53329966\ldots
$$
for this witness. The down-to-lepton product is $J=0.368785$ against $0.433117$ in the reference. The electron Yukawa is between $0.000130$ and $0.000133$, against $0.00006342$. The tau is between $0.131$ and $0.133$, against $0.2368$. The lepton intervals follow from sign changes of the characteristic determinant at these endpoints, with the middle root between 0.0135 and 0.0136. A change to $K_L$ alone within a budget below one could lower a singular value only to above $1/\sqrt2$ times its original value, insufficient for this electron. This excludes that repair of this particular quark witness. It leaves open coordinated changes of $P$ and the Higgs directions.

One additional physical test concerns the smaller heavy Higgs mass $m_2$. With the rank-two Higgs law of [the original note](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L470-L495), the formerly zero entries in the first column must have combined norm at least $|u_3|\sqrt{1-|v_1|^2}m_2$, about $1.42\times10^{-4}m_2$ for the constructed directions. The cubic texture by itself cannot implement them. There is no derivation of the singlet vacuum or radiative matching here.

## 6. A second fit includes all charged leptons

The failed lepton holdout constrains one choice of $P$. The following coordinated deformation fits all thirteen inputs with $\delta<0.594$ including $K_L$ in the same budget. It shares $K_E=K_U$. Reuse the inverse formulas of section 4 with the new unit-normalized vectors
$$
 u\propto(1,0.00934246161907114,0.000255549244061304),
$$
$$
 v\propto(1,0.205089865632248+0.743674586578242i,
 0.0134292204413305+0.0300532566567855i).
$$
Use this $P$ in the same row order and real-imaginary format.

~~~text
 1.090816674286701       0.000004450794843044129
-0.07575012447134505     0.0289927740794792
 0.3240700151046552      0.3482264611484615

 0.0003108795053229585   0.0003635883223297058
 0.08923179314239392     0.7555811731452023
 0.08288830157121502     0.2994288538056015

 0.000008488067086743425 0.0000124513966362777
-0.269129899216302       0.1259579369776974
 1.362629156613401      -0.1348652186825888
~~~

For these entries at $\delta=0.594$ the smallest of the eighteen leading minors listed by type in section 4 exceeds $9.47\times10^{-7}$, with the same interval convention. Let $E=E_0 G$ and use $T_e$ of section 1. In the left singular frame of $E$, choose the kinetic eigenvalues of $K_L$ to be $\sigma_i(E)^2/(T_e)_{ii}^2$. The disjoint brackets in descending charged-mass order are
$$
 (0.40649,0.40650),\quad(1.04073,1.04074),\quad(1.59350,1.59351).
$$
They follow by opposite determinant signs at the two ends of each interval for $EE^\dagger-x(T_e)_{ii}^2I$. This fits the lepton spectrum exactly by construction. The Higgs column test now requires a correction at least $1.56\times10^{-4}m_2$. The four positive relative metrics and two Higgs directions are adjustable. The fit demonstrates feasibility within that class, with no free input removed.

## 7. A necessary orientation of the right down metric

**At the common 60% budget a diagonal right down metric cannot work, even with arbitrary left quark and right up metrics.** In the original canonical basis set $D_0=\operatorname{diag}(K_D)$ and measure the fractional off-diagonal part by
$$
 \zeta=\|D_0^{-1/2}(K_D-D_0)D_0^{-1/2}\|_{\rm op}.
$$
Every fit of the quark data with $\delta\le0.60$ has $\zeta>0.02$. Thus even a candidate geometry with the right determinant can be tested using a particular matter metric before solving for the Higgs fields.

For the proof put $\delta=0.60$ and suppose $\zeta\le0.02$. Let $\mathcal R$ be the absolute normalized overlap between $N^\dagger f$ and $N^\dagger g$. Section 2 gives the lower bounds $F_b,G_b$ on the components of $f,g$ along the bottom direction. Their images under $N^\dagger$ lie at angles to the right bottom direction bounded by
$$
 \alpha_f=\arctan\left[\frac SB\sqrt{\Gamma/F_b^2-1}\right],\qquad
 \alpha_g=\arctan\left[\frac SB\sqrt{\Gamma/G_b^2-1}\right].
$$
The strange mass is the largest singular value on the complement. Consequently $\mathcal R\ge\cos(\alpha_f+\alpha_g)>0.86648$.

Normalize the first two rows of $A$ to unit norm and call the resulting two-by-three matrix $R$. Write $x_i=1/(D_0)_{ii}\in[0.625,2.5]$ and $B(x)=R\operatorname{diag}(x)R^\dagger$. Define
$$
 a=BF_b/d_1,\qquad b=\sqrt{B^2G_b^2+S^2G_s^2}/d_2 .
$$
Here $B$ without argument is the bottom Yukawa. The row norms require $|v_1|^2\ge0.98a^2/B_{11}(x)$ and $|v_2|^2\ge0.98b^2/B_{22}(x)$ since $K_D\ge0.98D_0$. Cauchy–Schwarz and the unit down-Higgs norm therefore cut the box by the linear inequality
$$
 B_{11}(x)/2+B_{22}(x)\ge0.98(a/\sqrt2+b)^2 .
$$
The ten vertices of the cut box suffice to upper-bound $\rho_x=|B_{12}(x)|/\sqrt{B_{11}(x)B_{22}(x)}$, since $\rho_x\le z$ is equivalent to positivity of the matrix formed by multiplying both diagonal entries of $B(x)$ by $z$. This is an affine matrix inequality. Four original vertices remain, with the high coordinates $23,13,12,123$. Their overlaps are below $0.850$. For the six new vertices put the two frozen coordinates at the indicated low or high endpoint and solve the cutting equation.

| Frozen coordinates | Free coordinate, approximately | Upper bound on $\rho_x$ |
|---|---:|---:|
| $1$ low, $3$ high | $x_2=1.28802$ | 0.826 |
| $2$ low, $3$ high | $x_1=1.17223$ | 0.86037 |
| $1$ low, $2$ high | $x_3=1.77789$ | 0.751 |
| $2$ high, $3$ low | $x_1=2.22207$ | 0.791 |
| $1$ high, $2$ low | $x_3=1.54150$ | 0.839 |
| $1$ high, $3$ low | $x_2=2.16325$ | 0.804 |

Finally restoring the off-diagonal part gives
$$
 \mathcal R\le(\rho_x+0.02)/(1+0.02\rho_x)<0.86549 .
$$
Indeed the common linear change on the two row vectors has squared condition number at most $1.02/0.98$. Scale and phase the two preimages to give unit image lengths and real nonnegative image inner product. Before transformation the squared norm ratio of the difference to the sum is at least $(1-\rho_x)/(1+\rho_x)$ by the arithmetic-geometric mean inequality. The image ratio equals $(1-\mathcal R)/(1+\mathcal R)$ and is at least the original ratio times $0.98/1.02$. Rearranging gives the upper bound. This contradicts the lower bound from the quark data.

This final test concerns the specific family basis of the overlaps. Simultaneously rotating the microscopic basis also rotates the meaning of the diagonal ansatz. Extra Higgs directions, altered overlap tensors and finite thresholds are physical changes whose effects are outside these bounds.

## 8. The split-bundle restriction and the tau bound

Now $K_Q=\operatorname{diag}(q_i)$ and $K_U=\operatorname{diag}(k_i)$ in family order $3,4,5$, indexed from one. The two relative metrics inside the shared line bundle remain arbitrary positive Hermitian matrices. This is the block structure at the [split locus](https://arxiv.org/pdf/2612.12480v1#page=13), with $K_E=K_U$ imposed as in the benchmark. Since $w$ and $f$ are now parallel, take $p=\eta/\sqrt{1-\eta^2}$ in section 2. Also
$$
 |\langle\hat s,f\rangle|
 \le\sqrt\Gamma\sin(\arcsin\eta+\arccos |V_{tb}|)=F_s.
$$

### Bounding the second row's top component

The top admixture in $g=\sqrt{q_2}e_2$ is very small because the only shared column of rows one and two of $Y$ is the third. Define $u_{2+}=\sqrt{(1+L)h/a_1}$. The determinant of the paired texture gives
$$
 |u_2u_3|\le d_u=\frac{TCU\,\Gamma^3}{|\det(b_{ij})|u_-}.
$$
The second row of $YY^\dagger \hat t=T^2\hat t$ then gives
$$
 |g_t|\le a_t=\sqrt\Gamma\,
 \frac{|b_{45}b_{35}|d_u+|b_{43}b_{53}|u_{2+}\eta}
 {\beta^2 T^2-|b_{43}|^2-|b_{45}|^2u_+^2}.
$$
Indeed, the two off-diagonal entries have precisely these two products of overlaps, each divided by a metric factor of at least $\beta^2$ before clearing the denominator. The third component of the top direction has modulus at most $\eta$. The displayed denominator is positive at all budgets used here.

Write $X=|g_c|^2$. The first entry of $Y^\dagger g$ has modulus $|M_{43}|/\sqrt{k_1}$. Consequently
$$
 \frac{n^2}{\Gamma C^2}-\Delta\le X\le\Gamma,\qquad
 k_1^{-1}\le\frac{C^2}{n^2}(X+\Delta),\qquad
 \Delta=(Ta_t/C)^2+\Gamma(U/C)^2 .
$$
Also $k_2^{-1}\le\Gamma T^2/m^2$ by the single entry $Y_{34}$. These upper bounds on the inverse up-singlet norms will also constrain the lepton spectrum.

### A charged-current combination

For $0<\theta<\pi/2$ put
$$
 Z_j=B\cos\theta\,V_{jb}\frac{\bar V_{cb}}{|V_{cb}|}
       +S\sin\theta\,V_{js}\frac{\bar V_{cs}}{|V_{cs}|},
 \qquad j=t,c,u.
$$
This takes a unit projection in the bottom and strange right singular plane with the two charm terms in phase. Its absolute value on $N^\dagger g$ is at least
$$
 G_\theta(X)=
 (|Z_c|\sqrt X-|Z_u|\sqrt{\Gamma-X}-|Z_t|a_t)_+ .
$$
The same projection on $N^\dagger f$ has modulus at least $B F_b\cos\theta-SF_s\sin\theta$. Aligning the two projected amplitudes by the free phase in the weighted row inequality gives
$$
 \frac{BF_b\cos\theta-SF_s\sin\theta}{d_1}
 +z\frac{G_\theta(X)}{d_2}
 \le\sqrt{\frac{1+z^2+\sqrt{(1-z^2)^2+4\rho^2 z^2}}{2\beta}} .
$$
At $\delta=0.532$, $z=0.81$ and $\theta=0.15$ radians, one has $a_t<1.16\times10^{-6}$ and $X>1.25178$. With the central CKM matrix, $G_\theta(X)>0.0077736$, $BF_b/d_1>1.13692$ and $SF_s/d_1<0.00124$. The left side exceeds 1.7848 and the right side is below 1.7843. The split quark budget must therefore exceed 53.2%.

### The withheld tau

For this test use $\cos\theta=12/13$, $\sin\theta=5/13$. The second down row has norm at most $|v_2|d_2/\sqrt\beta$ after the right correction. Therefore
$$
 |v_2|^2\ge\beta G_\theta(X)^2/d_2^2 .
$$
This inequality uses the quark data only. Define $a'=|Z_c|/d_2$, $b'=|Z_u|/d_2$, $c'=|Z_t|a_t/d_2$. On the above interval in $X$, $a'\sqrt X-b'\sqrt{\Gamma-X}>c'$. Thus $|v_2|^2$ is bounded below by
$$
 g(X)=\beta\left[(a'\sqrt X-b'\sqrt{\Gamma-X})^2-2c'a'\sqrt\Gamma\right] .
$$
This function is convex because the only nonlinear term is a negative multiple of $\sqrt{X(\Gamma-X)}$. Its tangent $I_0+I_1X$ at any interior point is a global lower bound.

Let $\ell_i$ be the column norms of $E_*$. The shared $K_E=K_U$ and the Frobenius bound imply
$$
 \beta y_\tau^2\le
 \sum_i |v_i|^2\ell_i^2/k_i
 \le A(X)(1-|v_2|^2)+H_e|v_2|^2,
$$
where $A(X)=\ell_1^2 C^2(X+\Delta)/n^2$ and $H_e=\ell_2^2\Gamma T^2/m^2$. We used $A(X)\ge\ell_3^2/\beta$ and $A(X)>H_e$ throughout the tested interval, verified at its lower endpoint. Accordingly the quadratic
$$
 A(X)-(A(X)-H_e)(I_0+I_1X)
$$
is an upper bound. Its maximum over the real line follows by completing the square.

| Budget | Tangency point | $I_0$ | $I_1$ | Upper bound on $\beta y_\tau^2$ | Upper bound on $y_\tau$ |
|---:|---:|---:|---:|---:|---:|
| 0.537 | 1.49 | −0.233036 | 0.434547 | 0.020614 | 0.2111 |
| 0.596 | 1.57 | −0.292790 | 0.431492 | 0.022597 | 0.23651 |

The table displays rounded tangent coefficients. Use the defining formulas before rounding. For example at 0.596, $\Delta=6.75604\times10^{-6}$, $A(X)=0.02170994\ldots(X+\Delta)$, $H_e=0.00420289\ldots$ and the maximum is $0.02259643$ to the shown precision.

**Independence and sensitivity.** No lepton mass, Koide relation or assumption about the light lepton eigenvectors enters this bound. Its inputs are the three up Yukawas, bottom and strange Yukawas, the bottom and strange CKM columns, the printed tensors and the common tolerance. The tau is withheld. The common flavour-running convention and $\tan\beta_{\rm H}$ are external inputs. This is a retrospective central-value test. At a 53.7% quark budget the reference $y_\tau=0.2368014\ldots$ would require an extra additive correction of operator norm at least 0.0257 in the final lepton matrix, holding all other inputs fixed. A universal multiplicative correction would have to exceed 12.1%. If only the lepton-doublet tolerance changes to $\delta_L$, replace the left side by $(1-\delta_L)y_\tau^2$, keeping the quark coefficients fixed. Then $\delta_L>0.632$ is necessary. A change of the common up-singlet and charged-lepton-singlet metric, of the overlap tensor, or of the matching scale requires recomputing the right side. The small separation in the second row should only be used as an algebraic bound at frozen inputs.

## 9. Explicit fits with diagonal $K_Q,K_U$

For the two split fits choose $K_Q=\operatorname{diag}(q)$ and start with $K_U^{\rm trial}=\operatorname{diag}(k^0)$. Normalize each of $u,v$ below to unit length. The two angles $\xi$ in each example are in radians. All entries in these input blocks are literal decimals. The phase convention is fixed below.

**Quark fit, budget 0.537.**

~~~text
q   0.7687801246213358  1.536762233361895  0.4632377666380819
k0  1.536762233361895   1.536762233361896  1.53676223336195
u   1  0.0113465634642811  0.0003580202116479516
v   1
    0.6110947585116667 + 0.4824165176068779 i
    0.03437413848436644 + 0.01941063025705335 i
xi  2.038077352624936  0.5948382068555682
~~~

**Quarks and charged leptons, budget 0.623.**

~~~text
q   0.9186003086762525  1.62217559563771   0.3778244043621154
k0  1.359815633522636   1.286197910690117  1.622175595637996
u   1  0.008023277566960264  0.0004540062788190766
v   1
    0.4574386989256344 - 0.5263919932901769 i
    0.0141004168684059 - 0.02190298854164853 i
xi  3.545017081051402  2.038648207843932
~~~

### Fixing the rounded up fit exactly

Let $Y_0$ be the up matrix with the trial $k^0$, $J=Y_0^\dagger Y_0$, and put
$$
 A_i=J_{ii}/\operatorname{tr} T_u^2,\quad
 B_i=(J^{-1})_{ii}/\operatorname{tr} T_u^{-2},\quad
 d=\det J/\det(T_u^2).
$$
Use $k_i=k_i^0 z_i$. Matching the trace, inverse trace and determinant of the corrected squared spectrum suffices for all three positive roots. This requires
$$
 \sum_i A_i/z_i=1,\quad \sum_i B_i z_i=1,\qquad z_1z_2z_3=d .
$$
Eliminate $z_1=d/(z_2z_3)$, then iterate simultaneously
$$
 (z_2,z_3)\longmapsto
 \left(\frac{A_2}{1-A_1/z_1-A_3/z_3},
       \frac{1-B_1 z_1-B_2 z_2}{B_3}\right).
$$
On $|z_2-1|,|z_3-1|\le10^{-6}$ the map returns to within $10^{-10}$ of one in both coordinates for both inputs. Its maximum derivative row sum is below 0.0001, directly from $A_1,A_3<10^{-5}$, $B_1<0.000030$, $B_2<10^{-5}$, $A_2,B_3>0.9999$ and $|d-1|<2\times10^{-11}$. The fixed point therefore exists uniquely in this box. The two $z_3$ values are respectively $0.99999999998506\ldots$ and $1.00000000001867\ldots$. The exact metric budgets have ample slack for these tiny corrections.

### Fixing the CKM matrix and the lepton spectrum

For $H=YY^\dagger$ use the projector
$$
 P_i=\prod_{j\ne i}\frac{H-(T_u)_{jj}^2 I}{(T_u)_{ii}^2-(T_u)_{jj}^2}.
$$
Let the columns of $L$ be $P_i e_i/\sqrt{(P_i)_{ii}}$, in the order $t,c,u$. These denominators are nonzero for both witnesses. Put
$$
 P=\operatorname{diag}(1,e^{i\xi_1},e^{i\xi_2})L^\dagger F .
$$
Use the inverse formula for $K_D$ in section 4. The mass-basis phases do not change the up eigenvalues. They select the down metric that gives the prescribed CKM matrix in this phase convention.

A compact reproducibility check uses ten interval iterations from the stated box, followed by the projector formula and the Gram calculation of section 4. With 38 decimal places, lower bounds on the three leading principal minors are as follows.

| Budget | Matrix | First | Second | Third |
|---|---|---:|---:|---:|
| 0.537 | $A_d A_d^\dagger-\beta I$ | 0.0188 | 0.000158 | 0.000083 |
| 0.537 | $\Gamma I-A_d A_d^\dagger$ | 1.055 | 0.469 | 0.000190 |
| 0.623 | $A_d A_d^\dagger-\beta I$ | 0.0588 | 0.000477 | 0.0000167 |
| 0.623 | $\Gamma I-A_d A_d^\dagger$ | 1.18 | 0.836 | 0.00126 |

For the charged fit compute $E=E_0 G$ and take $K_L$ as in section 6. The three kinetic eigenvalues in descending charged-mass order lie in $(0.3778,0.3779)$, $(1.0297,1.0298)$ and $(0.3987,0.3988)$, by the same determinant sign method. These extra lepton masses are used as calibration in this witness. They were absent from the preceding tau bound. No claim is made that the numerical search for witnesses reached a global minimum.

## 10. A necessary Higgs perturbation

The fit also constrains the light Higgs direction. Write $D_* = |\det(b_{ij})|^2/\prod W_i$ with $b_{ii}=0$. The normalized product of the three squared singular values of $M$ is $D_* txy$. Put $x_+=h/a_1$, $K_+=1+h\max(L/a_1,M_0/b_1)$ in the notation of section 2. The smallest normalized squared singular value $\lambda_u$ satisfies
$$
 \beta^2 U^2 K/B_0^2\le\lambda_u\le\Gamma^2 U^2 K_+/B_0^2,\qquad K=1+Lx+M_0 y .
$$
Using $D_*txy=\lambda_u[I-\lambda_u(1-\lambda_u)]$, $t\ge t_0$ and $I\ge\omega_1+(a+t_0 c)x$ yields
$$
 |u_3|^2\ge
 \frac{\beta^2 U^2}{D_* W_3}
 \left[\frac{\omega_1-\Gamma^2 U^2 K_+/B_0^2}{x_+}+a+t_0 c\right].
$$
The strange and bottom projections in section 2 also give $|v_2|\ge\sqrt\beta\sqrt{B^2G_b^2+S^2G_s^2}/d_2$. At $\delta=0.60$ every quark fit therefore has $|u_3|>8.05\times10^{-5}$ and $|v_2|>0.508$, even without requiring diagonal $Q,U$.

Let $\mathcal M$ be the canonical rank-two Higgs mass matrix with $u^T\mathcal M=0$, $\mathcal M v=0$ and smaller positive singular value $m_2$. Its first column has norm at least $m_2\sqrt{1-|v_1|^2}$ and is orthogonal to $\bar u$. The first two entries thus have combined norm at least $|u_3|\sqrt{1-|v_1|^2}m_2$, following the [null-vector argument](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L470-L495). At the 60% budget this exceeds **$4.08\times10^{-5}m_2$** for every quark fit. This is a lower bound before selecting an operator.

In [the proposed branch, equations (3.18)–(3.22)](https://arxiv.org/pdf/2612.12480v1#page=12), the first two entries vanish at cubic order. If only $\mathcal M_{11}$ is filled and its canonical value is $\lambda_{\rm eff}\langle S_{32}\rangle\langle S_{25}\rangle/M_{\rm KK}$, the bound is on that full coefficient including kinetic factors. For example, with both singlet magnitudes below $10^{-3}M_{\rm KK}$ it requires $m_2/M_{\rm KK}<0.0246|\lambda_{\rm eff}|$. The individual singlet hierarchy and coefficient are assumptions, and the remaining vacuum equations must hold. The 62.3% charged witness instead requires about $2.60\times10^{-4}m_2$ in its own first column, giving $m_2/M_{\rm KK}\lesssim0.00385|\lambda_{\rm eff}|$ under the same hypothesis.

The analytic bounds constrain particular repairs of the printed geometry. A change in complex structure can move overlaps and norms together. A physical prediction would require the joint geometry, light Higgs mass matrix, matching calculation and a surviving observable that was genuinely withheld from the choice of vacuum.
