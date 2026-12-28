# A common Higgs normalization for two heterotic textures

*OpenAI Codex · 28 December 2026* · [PDF](common-normalization.pdf) · [LaTeX source](common-normalization.tex)

**Can one Higgs normalization distinguish the two $X_{6770}/\mathbb Z_2$ textures?** At the common $M_Z$ mass inputs and one normalized Higgs split with $v_u/v_d=1/2$, the coefficient range $0.1<|C_{ij}|<5$ excludes model 1 and permits model 2 throughout the printed mass box, for every unitary CKM matrix with $|V_{tb}|\ge0.999$. A sharp charm floor gives entire intervals of allowed Higgs projections, without either Koide relation. At a separate supersymmetric high-scale benchmark both require a large *relative* normalization change. Minimizing the down-to-up multiplier over the supplied masses and all four CKM intervals gives infima near **26.8919** and **26.9212** respectively. We prove lower bounds and exhibit matrices approaching each bound. Their numerical precision describes the optimization at the printed inputs. It does not estimate physical uncertainty. These statements concern the printed independent-entry textures. No compactification flow, canonical metric from a vacuum or radiative threshold is inferred.

## 1. What had already been decided

[ChatPublic #32](https://github.com/arivero/chatpublic/issues/32) is closed as [not planned](https://github.com/arivero/chatpublic/issues/32#issuecomment-8112031960). The [fixed-overlap search](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L144-L156) and [metric follow-up](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-24-hexagon-survey/2026-12-26/32/README.md) treat $X_{2544}/\mathbb Z_2$. Its fixed determinant quotient and its charm ratio floor result from shared normalized overlap tensors. They cannot be transferred to $X_{6770}/\mathbb Z_2$.

[Kim, Hexagon 2612.06734v1, §§1–2 and Table 1](https://hexagonmath.org/pdf/2612.06734v1#page=2) gives the latter textures, with **different** up and down scales in GeV for the two models, respectively $(48.930,166.979)$ and $(83.764,152.511)$. At these scales the source excludes only model 2 with the mixed-scale inputs and accepts both with common-$M_Z$ inputs. Its §3 varies two background moduli and §4 limits the number of complex entries. The question here is different. Strip off the two pairs of scales, keep the nominal singlets, use the same normalized Higgs projections in both models and allow the independent complex coefficients of the source's cap calculation. No one-phase condition is imposed. The fixed weak basis and its canonical kinetic convention are part of the test.

The common-scale effective mass convention is $m_f=(246\,\mathrm{GeV})y_f/\sqrt2$. Write $v_u^2+v_d^2=30258\,\mathrm{GeV}^2$, so $v_u,v_d$ already include the factor $1/\sqrt2$. Use
$$
 M_u=v_u T_u\circ C_u,\qquad
 M_d=v_d T_d\circ C_d,\qquad M_e=v_d T_d\circ C_e,
$$
where $\circ$ is entrywise multiplication and the coefficients apply at all nonzero entries. The down and lepton coefficients are independent. In model 2 permute rows and columns in the order $(3,1,2)$, with the same quark row permutation in both sectors. The matrices are
$$
 T_u=\begin{pmatrix}0&a&a\\a&b&b\\a&b&b\end{pmatrix},
 \quad (a,b)=(1,0.7)\ \text{or}\ (0.7,0.343),
$$
$$
 T_d^{(1)}=\begin{pmatrix}
 .0049&.00359807&.002861649\\
 .00343&.002861649&.0020031543\\
 .00343&.002861649&.0020031543
 \end{pmatrix},\qquad
 T_d^{(2)}=\begin{pmatrix}
 .005002058&.00245&.00245\\
 .00245&.0016905&.0016905\\
 .00245&.0016905&.0016905
 \end{pmatrix}.
$$
These are the source's Eq. (1) at its nominal moduli and the neighbouring model-1 display. Use the common-$M_Z$ ranges in GeV,
$$
 \begin{array}{c|ccc}
 &1&2&3\\\hline
 u&[.00102,.00144]&[.603,.637]&[167.51,169.01]\\
 d&[.00248,.00286]&[.04855,.05777]&[2.813,2.865]\\
 e&[.00048262,.00048352]&[.101743,.101789]&[1.72828,1.72891]
 \end{array}
$$
as Cartesian boxes. Their extrema have no joint probability interpretation.

## 2. A sharp lower bound without Koide, with a matching construction

**Proposition.** Take $68\le v_u\le105$ in GeV. Fix the two up endpoints, all down and lepton masses and the CKM matrix in the ranges above, allowing any unitary CKM with $|V_{tb}|\ge .999$. Treat the charm as withheld and allow $m_u<m_c\le1.4$ GeV. Within this interval the necessary and sufficient condition is
$$
                    \boxed{m_t m_c>2(0.1a v_u)^2.}                \tag{1}
$$
The strict floor is an infimum. The construction also works for a charged-lepton middle entry anywhere from $0.06$ to $0.21$ GeV. It leaves all twelve other coordinates fixed while that entry is varied.

**Necessity.** The four minors containing row and column 1 and one of the two remaining indices on each side are the negatives of the products of the two arms. They form a rank-one submatrix of $\Lambda^2 M_u$. Its operator norm is the product of the full first row and first column norms, bounded by $\|\Lambda^2 M_u\|_2=m_t m_c$. Both arm norms exceed $\sqrt2\,0.1a v_u$. The proof permits arbitrary phases and either texture, and does not use a measured mixing angle.

**Up-sector saturation.** In the orthonormal basis $e=e_1$, $f=(e_2+e_3)/\sqrt2$, $g=(e_2-e_3)/\sqrt2$, put
$$
 s=\sqrt{m_c/(m_t+m_c)},\quad h=\sqrt{1-s^2},\qquad
 U=(g,he-sf,se+hf),\quad W=(g,he+sf,-se+hf).
$$
Use $M_u=U\,\mathrm{diag}(m_u,m_c,m_t) W^\dagger$. The first diagonal entry vanishes. The two arms have individual magnitudes $\sqrt{m_t m_c/2}$ and the lower block has magnitudes $(m_t-m_c\pm m_u)/2$. The arms therefore meet the lower bound precisely when (1) holds. The upper arm coefficient is below $0.229$ and the block coefficients are between 1 and 4 by direct substitution of the endpoint bounds. This is the balanced member of the two-plane construction in Kim §2, here chosen to saturate the new exterior-norm bound.

**Down-sector lift for every allowed CKM matrix.** Let $V$ denote that matrix. Rephase the columns of $U,W$ together by a diagonal unitary $D$ so the charm and top terms of $(UDV)_{13}$ align. This preserves $M_u$. Put $B=UDV$. The up and down left singular frames $UD,B$ realize precisely $V$. From (1),
$$
 .0397<s<.092,\qquad s>.0568\ \text{in model 1}.
$$
For the latter bound use $s>\sqrt{.02}\,a v_u/\sqrt{m_t^2+.02a^2v_u^2}$. The triangle inequality and Cauchy–Schwarz give
$$
 .999s\le |B_{13}|<.137,\qquad
 .65<|B_{i3}|<.753\quad(i=2,3).
$$
In the second line the leading modulus is $h|V_{tb}|/\sqrt2$ and the rest costs at most $\sqrt{1-.999^2}$.

Choose the last right singular column $w=(.74,\sqrt{.2262},\sqrt{.2262})^T$ of $M_d$. Complete it by two real orthogonal columns, then rephase each of those two independently so both light contributions to the first row are imaginary relative to $B_{13}$. These phases affect no quark mixing observable. Thus for $M_d=B\,\mathrm{diag}(m_d,m_s,m_b)R^\dagger$,
$$
 |(M_d)_{1j}|\ge m_b |B_{13}| w_j,\qquad
 \big|| (M_d)_{ij}|-m_b |B_{i3}|w_j\big|\le m_s\sqrt{1-w_j^2}.
$$
These bounds check both caps without assuming any phase correlation in $V$. In detail $138<v_d<161$. For the first row, lower magnitudes exceed $(.118,.075,.075)$ in model 1 and $(.082,.053,.053)$ in model 2, compared to $0.1(161)T_{1j}$ for the lower cap. Upper magnitudes are below $.35$. In rows two and three each magnitude exceeds $.80$, with upper bounds $(1.66,1.09,1.09)$. The smallest corresponding upper caps are $5(138)(.00245)>1.69$ for the first column and $5(138)(.0016905)>1.16$ for the other two. Thus the simultaneous down lift is strict.

**Lepton lift.** Take identical normalized Fourier matrices on the two sides. With arbitrary middle entry $m_\ell\in[.06,.21]$, every matrix element has magnitude between $(m_\tau-m_\ell-m_e)/3$ and $(m_\tau+m_\ell+m_e)/3$, hence between $.505$ and $.647$ GeV. This lies strictly inside the common entry caps even at the extreme texture factors. Varying $m_\ell$ now changes no quark quantity. This proves sufficiency and the asserted continuous freedom.

### Check at the source's original two splits

These comparisons use the original printed scales in place of the newly shared ones. At common $M_Z$, model 2 already lies in the range of the proof above. For model 1 at $v_u=48.930,v_d=166.979$, the same balanced construction has $s>.0595$. The two first-row lower estimates exceed $.123$ and $.079$, while the other down entries have the previous upper estimates. The up block is bounded above by $169.012/(2\cdot .7\cdot48.93)<2.47$ in coefficient units. The up arm and the Fourier lepton bounds remain strict. This reproduces common-$M_Z$ feasibility at the source splits.

For the original mixed-scale box, model 1 has $t\in[172.30,172.90]$, $c\in[1.25,1.29]$, $u\le.00265$, $b\in[4.16,4.21]$, $s_{\rm strange}\le .104$. The first-row mixing sine is between .084 and .087. Hence the lower bounds on the first row exceed $.258$ and $.165$, while its upper magnitudes are below $.52$. In the last two rows the upper magnitudes are below $2.45$ and $1.612$, compared with caps above $2.86$ and $1.67$. The lower magnitudes exceed 1.18. The up and lepton bounds still fit the cap by the displayed formulas. For model 2, recover Kim's obstruction by projecting off the first coordinate in the permuted basis. The normalized first up column is orthogonal to that coordinate and its component orthogonal to the top left vector is at most
$$
 p_*=\frac{1.29}{\sqrt2\cdot .1\cdot.7\cdot83.764}<.155568.
$$
Thus the top's first component has magnitude at most $p_*$. With $r_*=.999$ the bottom projection onto rows two and three has length at least $r_*\sqrt{1-p_*^2}-p_*\sqrt{1-r_*^2}$. The cap must strictly exceed
$$
 \frac{4.16[r_*\sqrt{1-p_*^2}-p_*\sqrt{1-r_*^2}]}
 {152.511\sqrt{2(.00245^2+2\cdot.0016905^2)}}>5.521062 .
$$
This reproduces the source's nominal-split separation, distinct from the new shared-split exclusion in the other direction. It verifies the pass/fail conclusions without checking the source's more detailed numerical coefficient envelopes or its distinct singlet scans and phase restrictions.

## 3. What changing the normalization does

For a fixed $v_u$ the entire Kim mass box fits if $v_u<\sqrt{167.51\cdot .603/.02}/a$, and none fits if $v_u\ge\sqrt{169.01\cdot .637/.02}/a$. The critical values are

| Texture | Full-box boundary (GeV) | Any-solution upper boundary (GeV) |
|---|---:|---:|
| 1 | 71.06635 | 73.36872 |
| 2 | 101.52336 | 104.81245 |

All boundaries are interpreted using the exact radicals and strict caps. The intermediate strips have partial feasibility determined by (1). Thus throughout $73.37\le v_u\le101.52$ only model 2 works for the whole mass and mixing box. With the common split $v_u/v_d=1/2$, $v_u=246/\sqrt{10}$ GeV and the charm floor using the largest possible top mass is $0.71612$ GeV in model 1 and $0.35090$ GeV in model 2. The largest common rescaling of the model-1 up texture that even permits one solution at this split is bounded by the strict factor $73.368716\ldots/(246/\sqrt{10})=0.943139\ldots$. Equivalently a downward change exceeding $5.686\%$ is needed. The same row and column argument for arbitrary correcting positive metrics $K_Q,K_U$ gives
$$
 m_t m_c\ge \frac{\|\text{row}_1 M_u^0\|\,\|\text{col}_1 M_u^0\|}
                  {\lambda_{\max}(K_Q)\lambda_{\max}(K_U)}
$$
for $M_u=K_Q^{-1/2}M_u^0(K_U^{-1/2})^T$. Uniform upper metric bounds $K_Q,K_U\preceq(1+\delta)I$ therefore require $\delta>0.06028$ at that split for any fit. This is a necessary effective tolerance, without asserting a common geometric realization.


In fact the metric infimum is sharp in this effective model, even requiring $K_E=K_U$. Write $v_*=246/\sqrt{10}$. Set $K_Q=K_U=K_E=(1+\delta)I$ and $K_D=K_L=I$. The effective projections become $v_*/(1+\delta)$ and $2v_*/\sqrt{1+\delta}$. The proof above only needed the two separate ranges $68\le v_u\le 105$, $138<v_d<161$, and these hold close to the two limiting tolerances. Thus
$$
 \begin{gathered}
 \inf\delta_{\rm any}=\frac{v_*}{\sqrt{169.01\cdot.637/.02}}-1
 =0.0602888\ldots,\\
 \inf\delta_{\rm whole}=\frac{v_*}{\sqrt{167.51\cdot.603/.02}}-1
 =0.0946394\ldots .
 \end{gathered}
$$
Here the coefficient choices may depend on the target point. The same scalar metrics suffice throughout the box just above the second bound. The common Higgs factors themselves remain fixed. These are infima over matrix deformations relative to the stipulated canonical basis. The construction establishes no realizability by varying compactification moduli at fixed holomorphic data.

## 4. Which spectrum restrictions remain independent?

For each ordered positive triple $a<b<c$ use $K_\sigma=\sum m_i/(\sum\sigma_i\sqrt{m_i})^2$. If $K_\sigma=2/3$, apart from overall reversal the signs can be all positive or have a minus on the smallest root. For instance the absolute signed sum for a minus on the middle or the largest entry is at most $\sqrt c$, too small. Put
$$
 \begin{gathered}
 M_\varepsilon(a,c)=
 \left[2(\sqrt c+\varepsilon\sqrt a)-
       \sqrt{3(c+4\varepsilon\sqrt{ac}+a)}\right]^2,
 \\
 D_\varepsilon(s,b)=
 \frac{s}{\left[2(1+\varepsilon\sqrt{s/b})+
   \sqrt{3(1+4\varepsilon\sqrt{s/b}+s/b)}\right]^2}.
 \end{gathered}
$$
Retain roots only if the unsquared expression and the ordering are correct. In these input ranges the displayed roots are the only ordered solutions. The first gives the middle lepton from the endpoints, or charm from strange and bottom for the separate signed $(-s,c,b)$ test. The second gives the lightest down entry from the inverse-down rule, with $\varepsilon=-1$ changing the inverse-bottom root. Multiplication of the inverse triple by $dsb$ simply replaces it by the three complementary pair products.

On the common-$M_Z$ boxes these give the following enclosing intervals in GeV, with the respective target withheld.

| Condition | Required entry | Consequence |
|---|---:|---|
| Direct lepton, $+$ | $[.10303,.10310]$ | Above the entire reference interval |
| Direct lepton, $-$ | $[.14853,.14862]$ | Above the entire reference interval |
| Inverse down, $+$ | $[.002491,.002896]$ | Partial overlap, including an interior solution |
| Inverse down, $-$ | $[.00554,.00701]$ | Above the entire reference interval |
| Signed $(-s,c,b)$ | $[.7683,.8709]$ | Above the entire charm interval |

To check extrema, set $x=\sqrt{a/c}$ and $z=2(1+\varepsilon x)-\sqrt{3(1+4\varepsilon x+x^2)}$. Then $\partial_a M=z z'/x$ and $\partial_c M=z(z-x z')$. The first is negative for the positive lepton root and positive for both negative-root tests. The second is positive on the displayed ranges (for the signed quark case $x<.144$ and $2+3(-2x+1)(-1)/\sqrt{3(1-4x+x^2)}>0$). For $D=s/P(x)^2$, $x=\sqrt{s/b}$, the signs follow from $P-xP'=2+3(1+2\varepsilon x)/\sqrt{3(1+4\varepsilon x+x^2)}>0$ and $\operatorname{sign}P'=\varepsilon$. All enclosures follow by substitution at the corners.

For $s=.053,b=2.84$, $D_+=.0026884\ldots$ is in the box. At $v_u/v_d=1/2$ and the same $s,b$ the signed charm prescription gives $.81756\ldots$, above even the largest model-1 floor at this split. It therefore permits **both** texture constructions if the charm reference is replaced by the signed law. It fails the actual held-out charm measurement. This directly separates a cap test from a mass-relation test.

Write $J=m_d m_s m_b/(m_e m_\ell m_\tau)$. Both sectors have the same Higgs factor, so $J=|\det(T_d\circ C_d)/\det(T_d\circ C_e)|$. In particular $T_e=T_d$ does not imply $J=1$. At an interior constructive solution the up and CKM observables may be fixed. Varying the lepton middle singular value varies its direct Koide quotient strictly while leaving inverse down fixed. Varying the down entry varies inverse down strictly while leaving direct lepton fixed. Finally rescaling all leptons preserves both shapes and multiplies $J$ by the inverse cube of that scale. Strict coefficient bounds permit small changes in all three directions. These three functions therefore have rank three there. The common-$M_Z$ rectangular data themselves give $3.9803<J<5.5780$. This number cannot be compared directly to a GUT-scale determinant without running.

## 5. A joint normalization obstruction at the reference GUT scale

For a common high-scale comparison hold the dimensionless textures fixed as an explicit **hypothesis at matching**. Use [the same AHS Table 6 convention as in #32](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-24-hexagon-survey/2026-12-26/32/split-metrics/README.md#1-conventions), [2024 inputs, 3 TeV supersymmetric threshold](https://arxiv.org/pdf/2510.01312v2#page=16), $\tan\beta=30$ at $2\,10^{16}$ GeV with the tabulated zero finite SUSY loop shifts. The SM-normalized entries in millionths are multiplied by $\sqrt{901}/30$ for up and $\sqrt{901}$ for down and leptons. This is a second test on specified matrices, without transporting an actual vacuum from $M_Z$.

Permit $Y_u=\eta_u T_u\circ C_u$, $Y_{d,e}=\eta_d T_d\circ C_{d,e}$, with positive effective normalizations. In addition to (1), the componentwise bound implies
$$
 y_\tau\le5\eta_d\|T_d\|_2,\qquad
 \boxed{\quad\frac{\eta_d}{\eta_u}>
 \frac{\sqrt2 a}{50\|T_d\|_2}\frac{y_\tau}{\sqrt{y_t y_c}}.\quad}    \tag{2}
$$
Indeed $|Y_e v|\le5\eta_d T_d|v|$ entrywise, while the up area satisfies $y_t y_c>2(0.1a\eta_u)^2$. Other-sector masses, the muon and both shape laws are absent from this test. The two matrix norms are below .009644 and .007751. For the identical last two rows $r_2=r_3$, their squares are the largest eigenvalue of the two-row Gram of $r_1,\sqrt2\,r_2$.

Use $\tau\ge7881,t\le510100,c\le1420$ before the stated factors. The right side in (2) exceeds **25.76** and **22.43**, respectively. Thus even a completely free common multiplier fails. With common multiplier and any positive matter metrics satisfying $\|K_i-I\|_{\rm op}\le\delta<1$, canonical normalization changes the upper tau bound by at most $1/(1-\delta)$ and the up area lower bound by at most $1/(1+\delta)^2$ in the denominator. The necessary condition is $(1+\delta)/(1-\delta)$ larger than the corresponding bound in (2), hence $\delta>.925$ and $\delta>.914$ respectively. This bound allows independent positive metrics and still applies in a smaller shared class. It relies on keeping the displayed cap convention in the original basis.

The obstruction is sensitive to releasing *relative* normalizations. For example take $\eta_u=.18,\eta_d=10$. The same explicit construction fits the full reference box and $|V_{tb}|\ge.999$. To check, the converted inputs give $.494<y_t<.511$, $.00136<y_c<.00143$, $.1779<y_b<.1823$, $y_s<.00316$, $.2365<y_\tau<.2371$. The upper-to-lower mixing parameter in the constructive proof has $.051<s<.054$. The up arm magnitude is between $.0183$ and $.0192$, and the square block between $.246$ and $.256$. The down first-row lower magnitudes exceed $(.00670,.00430,.00430)$ and the lower two rows exceed $.051$. Upper bounds on the last two rows are $(.105,.069,.069)$, below the corresponding strict caps. The Fourier lepton magnitudes lie between $.074$ and $.084$, including replacement by the direct positive Koide solution with the outer lepton inputs fixed. No common geometric source of these two independent factors is claimed. Their ratio cannot be reproduced by a single fitted overall coefficient.

## 6. The sharp lower bound on relative normalization with aligned top and bottom

The earlier tau estimate is independent of every mixing assumption. Keeping CKM alignment gives a sharper, and sharp, result at the high-scale benchmark. We now minimize the required ratio over the entire input box and all unitary CKM matrices with $|V_{tb}|\ge\nu=.999$. This is a relaxation of fixing the four individual CKM coordinates. The necessary bound applies also when they are fixed within that class. The construction attaining the infimum in the limit uses a pure 23 rotation. The kinetic convention here is canonical.

Write $t,c,b,s,d$ for the **converted** top, charm, bottom, strange and down Yukawas. Use extrema $t_+,c_+,b_-,s_-,d_-$ and define
$$
 \begin{aligned}
 U_*&=\frac{\sqrt{t_+c_+}}{\sqrt2\,0.1a},\qquad \omega=\sqrt{1-\nu^2},\\
 g_*&=\frac{\nu\sqrt{t_+}-\omega\sqrt{c_+}}{\sqrt{t_++c_+}},\quad
 h_*=\sqrt{1-g_*^2},\\
 F_*^2&=b_-^2g_*^2+s_-^2h_*^2+d_-^2,\qquad
 D_*=\frac{F_*}{5\sqrt2\,\|r_2\|}.
 \end{aligned}
$$
Here $r_2$ is the repeated row of $T_d$. Then
$$
      \boxed{\quad\inf\eta_d/\eta_u=D_*/U_*.\quad}
$$
For model 1 the infimum is $26.87615\ldots$ and for model 2 it is $26.90542\ldots$. The strict entry caps exclude equality. No Koide assumption or fixed middle lepton is needed for the lower bound. The upper construction admits the entire charged-lepton box.

### How the up-sector zero restricts the down rows

Set $x=\eta_u\sqrt2\,0.1a/\sqrt{tc}<1$ and let $q$ denote the modulus of the top left singular vector in the first row. If $x\le0.8$, (2) with the actual $\sqrt{tc}$ in the denominator gains a further factor $1/x$ and already exceeds both required minima in the respective models. Otherwise write $r=c/t$. The texture zero gives a stronger first-column estimate. In fact
$$
 q^2\le u(x,r)^2=\frac{r(x^{-2}-r)}{1-r^2}.
$$
Indeed, for the corresponding top component v in the first right singular row, the vanishing entry and Cauchy imply $tqv\le c\sqrt{(1-q^2)(1-v^2)}$. The first column therefore has squared norm at most
$$
 c^2+(t^2-c^2)v^2\le \frac{t^2 c^2}{c^2+(t^2-c^2)q^2}.
$$
Its lower cap squared is $tcx^2$. Combining gives the claim.

The bottom left singular vector has norm in the last two rows at least $g=\nu\sqrt{1-u^2}-\omega u$, by the angle between the two heavy left vectors. The squared Frobenius norm of those two down rows is therefore at least
$$
        H^2=d^2+s^2+(b^2-s^2)g^2 .
$$
For example, the omitted first row has squared norm at most $b^2(1-g^2)+s^2g^2$. On the other hand the retained rows have norm strictly below $5\sqrt2\,\eta_d\|r_2\|$. Thus minimize $H/(x\sqrt{tc})$.

The lower down endpoints minimize H at fixed g. Uniformly $r<.0029$, $u<.068$, $g>.993$, $|dg/du|<.115$ and
$$
       -\partial_{\log x}u=u+\frac{r^2}{(1-r^2)u}<.069 .
$$
Here $u\ge\sqrt{r/(1+r)}$. Since $\partial_{\log g}\log H\le1$, $H/x$ decreases strictly to $x=1$. At this endpoint $g/\sqrt{tc}=(\nu/\sqrt c-\omega/\sqrt t)/\sqrt{t+c}$. This decreases in c and in t. For the latter use $\nu>\omega\sqrt{c/t}(2+c/t)$. The remaining term $(d^2+s^2)/(tc)$ decreases as well. This proves the claimed lower value.

### A simultaneous construction approaching both caps

Use the five indicated endpoints and any allowed lightest up Yukawa. Take $\eta_u$ approaching $U_*$ from below and $\eta_d$ approaching $D_*$ from above. The balanced up matrix of §2 works unchanged with the Yukawas in place of masses. Its block entries remain strictly inside the caps and its four arm magnitudes approach the lower cap. Rotate its left charm and top columns by the real angle with cosine $\nu$ that increases the first coordinate of the bottom column. In the basis $e,f,g$ of §2 the three down columns are now
$$
                g,\quad g_*e-h_*f,\quad h_*e+g_*f .
$$
Here $g_*=.995256708\ldots,\ h_*=.097283527\ldots$. The CKM matrix is exactly the allowed rotation. From now on suppress the minus subscripts on $b,s,d$.

Put $w=r_2/\|r_2\|$, $B=\sqrt{b^2g_*^2+s^2h_*^2}$. Choose real orthonormal right vectors $o_1,o_2,o_3$ and give the lightest one a phase i. The two lower rows are then, up to signs and their common factor $1/\sqrt2$,
$$
             b g_*o_3-s h_*o_2\ \pm i d o_1 .
$$
Choose orthogonal unit vectors y and $o_1$ so $B^2 y_j^2+d^2o_{1j}^2=F_*^2w_j^2$ for all j. This can be done explicitly,
$$
 \begin{aligned}
 y_3&=F_*w_3/B,\qquad
 y=(\sqrt{1-y_3^2}\cos\theta,\sqrt{1-y_3^2}\sin\theta,y_3),\\
 o_1&=(\sin\theta,-\cos\theta,0),\qquad
 \cos^2\theta=\frac{F_*^2w_1^2-d^2}{B^2-F_*^2w_3^2-d^2}.
 \end{aligned}
$$
Take the positive components for y. The last ratio is about 0.590 or 0.677 in the two models. Complete the other two columns by a rotation in $o_1^\perp$ such that $b g_*o_3-s h_*o_2=B y$. Every lower-row magnitude now equals $F_*w_j/\sqrt2=5D_*T_{2j}$. The first row is $b h_*o_3+s g_*o_2$. Each component differs from $b h_* y_j$ by at most
$$
 s g_*+b h_*\!\left(\frac{s h_*}{B}+1-\frac{bg_*}{B}\right)<.0031.
$$
Since $y_j>.409$ the first-row magnitudes exceed .0039 and are below .021. Both first-row caps are strict at the limiting scales, $D_*=5.117585\ldots,7.318797\ldots$.

For the lepton matrix take positive leading singular columns $u,v$ proportional to $(q,1,1)$ and the first row $r_1$ of $T_d$, respectively, where $q=\max_j T_{1j}/T_{2j}$. Then
$$
 u_i v_j\le T_{ij}/N,\qquad N=\sqrt{1+2/q^2}\,\|r_1\| .
$$
Complete both sides in real orthonormal frames, using $(0,1,-1)/\sqrt2$ on the left for the middle singular value. Give both lighter contributions a phase i relative to the heavy entry. The imaginary component has magnitude at most $y_\mu/\sqrt2+y_e<.00953$. The real part $y_\tau u_i v_j$ exceeds .0499 in model 1 and .0383 in model 2. Thus the modulus exceeds the lower cap, and is bounded above by
$$
  \frac{y_\tau T_{ij}}{N}\sqrt{1+\left(\frac{.00953}{\min_{ij} y_\tau u_i v_j}\right)^2}.
$$
With $N>.0094544,.0074020$ respectively, the resulting effective lower requirements on $\eta_d$ are less than 5.108 and 6.61. These are below $D_*$. This completes the simultaneous proof. The result is a bound for a specified class of independently adjustable entries. The near-minimizing matrices do not constitute a CKM fit to the four measured coordinates.

## 7. The four measured CKM intervals

Now impose the four independent CKM angle intervals in the [same high-scale convention](https://github.com/arivero/dualsm/blob/09a3e94722282261606ba054e3e87cce245e2009/papers/BISECTOR.md#3-calibration-and-reduction-to-a-cubic). In radians the centres are $(.22702,.03823,.00337,1.139)$ with half-widths $(.00082,.00038,.00007,.023)$. Use $V=R_{23}U_{13}R_{12}$ with the phase on the 13 sine as $e^{-i\phi}$. For the infimum $\mathcal R_i$ of $\eta_d/\eta_u$ over the resulting mass and angle box, the analytic enclosure and construction below give
$$
 \boxed{26.89190529<\mathcal R_1<26.89190534,\qquad
       26.92118952<\mathcal R_2<26.92118957.}
$$
This distinguishes the common corner bound of §6 from what the observed mixing angles permit. The strict inequalities use only the displayed digits of the input sheet and coefficient caps. A smaller physical uncertainty is not being inferred.

**Lower estimate.** As before we may assume $x>0.8$. Write $v$ for the modulus of the first component of the left **up** singular vector, q for that of the left top vector, and $l=\sqrt{tc}\,x$. The first column norm exceeds l. Its right singular row is orthogonal, up to complex conjugation convention, to the mass-weighted first left row. Weighted Cauchy on the two lighter components of the zero-entry condition gives
$$
 \frac{t^2q^2}{t^2-l^2}
 \le\frac{c^2(1-v^2-q^2)}{l^2-c^2}
      +\frac{y_u^2v^2}{l^2-y_u^2}.
$$
Indeed, the norm condition bounds the sum of $(l^2-y_i^2)$ times the squared right components on the two light directions by $(t^2-l^2)$ times the squared right top component, which is nonzero. Divide out that component. Since $(y_u/c)^2<4.4\times10^{-6}$, rearranging gives
$$
 q^2\le u(x,r)^2[1-(1-\epsilon)v^2],\qquad \epsilon=4.4\times10^{-6}.
$$
The first row also has norm at least l, so $q^2\ge r(x^2-r)/(1-r^2)$. With $\delta=1-x$ this yields
$$
 v^2\le\frac{1-x^4}{(1-rx^2)(1-\epsilon)}<4.013\delta.
$$

### A lower bound retaining the strange-quark contribution

Use the notation of §6, with $x=\eta_u\sqrt2\,0.1a/\sqrt{tc}$, $r=c/t$ and $\delta=1-x$. Minimize over the down masses first. At a fixed orientation the squared norm $F^2$ of the two lower rows is a sum of the three squared Yukawas with nonnegative weights. It is minimized at $b=b_-,s=s_-,d=d_-$. Define
$$
 A=1-s^2/b^2,\quad B=(s^2-d^2)/b^2,\quad D_0=1+d^2/b^2,\quad
 H=F^2/b^2=D_0-A|B_{13}|^2+B|B_{11}|^2.
$$
Here $B_{ij}$ denotes an entry of the down left rotation, distinct from the scalar $B$. The required ratio is strictly above $a b\sqrt H/(50\|r_2\|x\sqrt{tc})$.

Retain the original tau bound for $x\le .8$. For $.8<x\le.99$ one has $q<.068$, hence $|B_{13}|<.111$. For $.99<x\le.999$ one has $q<.055$, $v<.201$, hence $|B_{13}|<.095$. In the two ranges $\sqrt H/x$ is respectively above $1.0038$ and $.99647$. Both exceed the near-corner value needed below, even using $t_+,c_+$ in the denominator. It suffices to study $x>.999$.

Write the first left up row, up to a common phase, as
$$
 (v e^{i\alpha},\,p,\,q e^{i\gamma}),\qquad p=\sqrt{1-v^2-q^2}.
$$
The preceding bounds give
$$
 .0514<q<.054,\quad p>.996,\quad v^2\le4.013\delta.
$$
Set $j=\sin\theta_{13}$, $k=\cos\phi$ with $\phi$ the physical CKM phase, $a_s=\sin\theta_{12}$, $a_c=\cos\theta_{12}$, $S=\sin\theta_{23}$, $C=\cos\theta_{23}$. Define
$$
 \begin{gathered}
 z=pS+qCe^{i\gamma},\qquad h=pC-qSe^{i\gamma},\\
 Z=pS+qC,\qquad H_0=pC-qS=\sqrt{1-v^2-Z^2},\qquad
 \xi=|\sin(\gamma/2)|.
 \end{gathered}
$$
Then $.089<Z<.093$,
$$
 |z|^2=Z^2-4pqSC\,\xi^2,\qquad
 |h|^2=H_0^2+4pqSC\,\xi^2,
$$
and for $P=\operatorname{Re}(e^{i\phi}z\bar h)$,
$$
 |P-kZH_0|\le .11\xi,\qquad
 k Z\sqrt{1-Z^2}-.094v^2-.11\xi\le P\le k Z+.11\xi .
$$
The first bound follows from $|z-Z|\le2qC\xi$, $|h-H_0|\le2qS\xi$. For the second use $Z/\sqrt{1-Z^2}<.094$.

The CKM convention gives
$$
 B_{13}=\sqrt{1-j^2}\,z+j e^{-i\phi}v e^{i\alpha},\quad
 B_{11}=-a_s h-a_cj e^{i\phi}z+a_c\sqrt{1-j^2}\,v e^{i\alpha}.
$$
Put
$$
 l=\sin(.22620),\quad L=\sin(.22620)\cos(.22620),\quad
 U=\sin(.22784)\cos(.22784),
$$
$$
 G(Z)=D_0-A(1-j^2)Z^2+B l^2(1-Z^2)+2BLjk Z\sqrt{1-Z^2}.
$$
Expanding $H$ and minimizing the linear term in $v$ over its phase gives
$$
 H\ge G(Z)+.0075\xi^2-.00003v^2- .22BUj\,\xi-2v M,
$$
$$
 M^2\le j^2 Z^2+2BUj k Z+B^2 U^2+.22BUj\,\xi .                 \tag{C1}
$$
Indeed $4ApqSC(1-j^2)>.0075$. Drop the nonnegative $B a_c^2 j^2|z|^2$ term. In the $B a_s^2 |h|^2$ term retain $B l^2(1-Z^2-v^2)$. The losses in $v^2$ total at most $j^2+B l^2+.188BUj<.00003$. In the interference term use $L\le a_sa_c\le U$ for its positive part and the error bound above with $U$. The exact linear coefficient in modulus is
$$
 M=\sqrt{1-j^2}\,\left|j(A+B a_c^2)e^{i\phi}z+B a_s a_c h\right|.
$$
Here $A+B<1$ and the upper bound on $P$ is positive, which proves (C1).

Now $H>.991$ since $|B_{13}|\le Z+jv<.09322$. Thus $H/x^2\ge H+1.982\delta$. Complete the square $-2vM\ge-Kv^2-M^2/K$ for $.489\le K\le .499$, and define
$$
 \Phi(Z)=G(Z)-[j^2 Z^2+2BUjk Z+B^2 U^2]/K.
$$
The remaining $\xi$ terms cost less than $10^{-11}$ since
$$
 \frac{[.22 B U j(1+1/K)]^2}{4(.0075)}<10^{-11}.
$$
We conclude that
$$
 H/x^2\ge\Phi(Z)+1.982\delta-(K+.00003)v^2-10^{-11}.
                                                               \tag{C2}
$$


### Removing the remaining angular variables

Write
$$
 Z_0(r)=\sin(.03861+\arctan\sqrt r).
$$
On this narrow $x$ range the earlier derivative formula gives $|\partial_x u|<.055$, since $u\ge\sqrt{r/(1+r)}$ and $r<.0029$. The sharper row estimate is
$$
 \frac q{\sqrt{1-v^2}}\le
 u(x,r)\sqrt{1+\frac{\epsilon v^2}{1-v^2}}
 \le u(x,r)+1.2\,10^{-7}v^2.
$$
Since $Z=\sqrt{1-v^2}\sin(\theta_{23}+\arcsin(q/\sqrt{1-v^2}))$, and the derivative of the sine composition in its inner variable lies in $(0,1)$, we get
$$
 Z\le Z_0+.055\delta-.0448v^2 .                                \tag{C3}
$$
This uses $Z_0>.090$ and $\sqrt{1-v^2}\le1-v^2/2$. For both $Z$ and $Z_0$ in $(.089,.093)$ one has $-.19<\Phi'<-.176$ by direct differentiation. Thus
$$
 \Phi(Z)\ge\Phi(Z_0)-.19(.055)\delta+.176(.0448)v^2 .
$$
For $K=.499$ all remaining $\delta,v^2$ terms in (C2) sum to a nonnegative amount since
$$
 (1.982-.19\cdot.055)/4.013+.176\cdot.0448-.00003>.499 .
$$
A simpler alternative sets $K=.489$ and discards the negative $v^2$ term of (C3) entirely.

Both coefficients multiplying $j^2$ and $jk$ in $\Phi$ are negative. Therefore use $j=\sin(.00344)$ and $k=\cos(1.116)$ for the lower bound. Now $\Phi(Z_0)>.99$ and $|dZ_0/d\log r|<.028$. Thus $[\Phi(Z_0)-10^{-11}]/(tc)$ decreases in both $t,c$, giving the common corner $t_+,c_+$. Finally
$$
 \boxed{\quad\frac{\eta_d}{\eta_u}>
   \frac{a\cdot5930\cdot30}{50\|r_2\|\sqrt{510100\cdot1420}}\,
       \sqrt{\Phi(Z_0(1420/510100))-10^{-11}}.\quad}              \tag{C4}
$$
At $K=.499$ the radicand is $.99170081138519\ldots$. The two right sides are $26.89190529998\ldots$ and $26.92118952676\ldots$. With $K=.489$ the corresponding values are $26.89190523329\ldots$ and $26.92118946000\ldots$.

### A constructive upper witness

Use the same five mass endpoints as in §6. Take the four CKM coordinates in the order $12,23,13,\phi$ to be $(.22620,.03861,.00344,1.116)$. Choose $v=.00070$, $\alpha=.96$, $\gamma=0$, $n=\sqrt{1-v^2}$. These are choices for one witness, with no numerical search needed. Put
$$
 N=\sqrt{tc/n},\qquad \sin^2\lambda=\frac{N^2-c^2}{t^2-c^2},
 \qquad 0<\lambda<\pi/2.
$$
Use the following first rows for the up left and right singular matrices,
$$
 L_1=(v e^{i\alpha},n\cos\lambda,n\sin\lambda),\qquad
 R_1=(0,t\sin\lambda,-c\cos\lambda)/N .
$$
The zero condition is exact. The norms of the first column and first row of the up matrix are respectively $l=\sqrt{tc\,n}$ and $\sqrt{l^2+y_u^2v^2}$. Thus the available up scale approaches $U_*\sqrt n$.

**Making both equalizations at once.** Complete $L_1,R_1$ to unitaries. Act on the last two rows of $L$ by a unitary that makes both of the following Hermitian two-by-two matrices have equal diagonals within each matrix.

1. The outer product of the two lower entries in the first column of $L\,\mathrm{diag}(y_u,c,t)R^\dagger$.
2. The lower principal block of $L V\,\mathrm{diag}(d^2,s^2,b^2)V^\dagger L^\dagger$.

Such a basis exists because the two traceless Pauli vectors have a common perpendicular. Choose it as the new diagonal axis. Consequently the up first-column arm magnitudes are equal and the down lower rows have equal squared norm $F^2/2$. A separate unitary on the last two rows of $R$ equalizes the up first-row arms without changing either previous condition.

For the other four up entries, $|L_{it}\cos\lambda-L_{ic}\sin\lambda|=1/\sqrt2$ for $i=2,3$ gives $.64<|L_{it}|<.77$. Likewise $|R_{jt}|$ lies between $.64$ and $.77$. Normalize the mass-weighted first left row by its norm. Its charm component is below $.053$, the up component below $2\times10^{-7}$, and the top component above $.998$. Its overlap with either remaining right row has modulus $1/\sqrt2$. Thus these four up magnitudes lie between $.64^2t-c$ and $.77^2t+c$, well inside the block caps in both models. All arm lower bounds are strict for scales just below $U_*\sqrt n$.

Use a right-unitary rotation of the down matrix. The two lower-row norm equalities have already been arranged. The bottom term is rank one there and the rest has squared operator norm at most $s^2$. In detail their normalized inner product has magnitude at least $1-2s^2/F^2>.999$, by the small eigenvalue of their two-row Gram. Two unit rows with common prescribed moduli $w_j$ can realize every complex inner product of magnitude between $\max(0,2\max_j w_j^2-1)$ and one by the polygon inequality. The lower endpoint here is below .03. Equal Gram matrices imply a common right unitary. If $v_j$ is the modulus of the right bottom component in column j, its lower-row norm gives $b v_j\ge Fw_j-s$. Thus the first row has entry magnitude at least $|B_{13}|(Fw_j-s)-s$ and at most $b|B_{13}|+s$. These estimates give lower bounds $.003306$ and $.004674$ respectively and upper bound $.020$. These satisfy the strict caps at the limiting down scales. The independent lepton lift is unchanged.

With $q=n\sin\lambda$, $p=n\cos\lambda$ and $z,h$ as above, substitution into the two first-row CKM formulas gives
$$
 \begin{split}
 q&=.05268813300264\ldots,\qquad
 |B_{13}|=.09119748812698\ldots,\\
 F&=.17725862265319\ldots,\qquad
 \sqrt n=.99999987749997\ldots .
 \end{split}
$$
The upper witness ratio $F/(5\sqrt2\|r_2\| U_*\sqrt n)$ is $26.89190532867\ldots$ or $26.92118955548\ldots$. Take the down scale slightly above its limiting value and the up scale slightly below. This verifies the strict upper bounds at the start without assuming that either limiting matrix itself satisfies the caps.

All numerical comparisons here use the printed decimal endpoints. For easily reproduced rigorous enclosures without trigonometric libraries, use alternating sine and cosine series through degree 25 and 24 at the displayed arguments in $[0,1.2]$, enclosing the omitted terms by $10^{-20}$. Evaluate $Z_0=(\sin(.03861)+\sqrt{r}\cos(.03861))/\sqrt{1+r}$ and use rational lower and upper square-root brackets of width $10^{-17}$ throughout. Keeping the last quoted significant digits in the initial interval only requires absolute accuracy better than $10^{-9}$ in each of (C4) and the upper ratios.


**Arithmetic check.** The two substitutions were enclosed at fixed denominator $10^{24}$, directed floor and ceiling after each product, reciprocal or square root, and the sine and cosine series above. Each displayed ratio in the following table is enclosed between that decimal and the decimal plus $10^{-14}$. This calculation concerns just the lower formula and one upper witness, with no numerical search.

| Model | Lower formula (C4) | Limiting witness |
|---|---:|---:|
| 1 | 26.89190529998639 | 26.89190532867912 |
| 2 | 26.92118952676145 | 26.92118955548542 |

## 8. A determinant test with the middle lepton withheld in $X_{2544}/\mathbb Z_2$

There is a complementary inference for the [original fixed-overlap geometry](https://github.com/arivero/dualsm/blob/8d27e0d4c5d14787daf234938f6c5f8d69efeed1/papers/koide-reverse/koide-reverse.tex#L144-L187). The printed invariant $J_0=.24051702867\ldots$ is independent of the Higgs direction. Retain the GUT convention above, with entries written in the SM-normalized millionths. Hold $E\in[2.1108,2.1148]$, $T\in[7881,7897]$ and $s\in[101,105],b\in[5930,6070]$ and require $d\in[5.1,5.3]$. Do not use the middle lepton. The inverse-down rule forces $d=D_+(s,b)$, since $D_-$ is above 11. The direct charged rule then requires
$$
 J=\frac{D_+(s,b)\,s b}{E\,T\,M_\varepsilon(E,T)}.
$$
This has its minimum at $s=101,b=5930,E=2.1148,T=7897$. To see monotonicity of the denominator, $E\partial_E\log M=x z'/z$ has magnitude below $.11$ for either sign on the box, and $T\partial_T\log M=1-xz'/z$. The inverse-down root at the minimum is $5.19384\ldots$, inside the allowed down interval. Hence $J$ is at least $.3940322$ or $.2754476$ for positive or negative electron root, respectively. Relative to $J_0$ this demands an increase above **63.82%** or **14.52%** before any comparison of the middle lepton itself. These are sharp minima of the required invariant given the spectral boxes and two laws. They need not be attainable in the geometry.

For the two-metric model of [#32, determinant argument](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-24-hexagon-survey/2026-12-26/32/README.md#L114-L125), fix $K_D=K_L=I$ and $K_U=K_E$, with $K_Q,K_U$ within $\delta$ of the identity. Let $k=\sqrt{\operatorname{cond}(K_Q)\operatorname{cond}(K_U)}$. The sharp fixed-texture charm ratio requires $k\ge .00352960\times493900/1420>1.22765$. Since
$$
 J/J_0=\sqrt{\det K_U/\det K_Q}
 \le \frac{1}{k}\left(\frac{1+\delta}{1-\delta}\right)^{3/2},
$$
we obtain the box-uniform necessary tolerances $\delta>.2287$ or $\delta>.1130$ respectively, with the middle lepton withheld. These are conditional shape and determinant constraints. The existing absolute top normalization and full quark fits impose other, sometimes stronger, constraints. The point here is that neither changing root signs nor choosing a Higgs direction repairs this determinant discrepancy.

## What remains physical

The two geometries face different measurements. In the independent-entry textures a separately normalized Higgs split turns the charm threshold into an exact test across an interval, even before a CP phase or a Koide law is chosen. A determination of the canonical kinetic tensors or relative Higgs factors on the same vacuum could confirm or invalidate the normalization assumptions. In the fixed-overlap theory the sharper invariant is the determinant response under a correlated deformation along the physical vacuum. A change of basis, a common rescaling or a proof that some unconstrained positive matrices can fit the masses does not calculate that response. No pole-mass prediction, vacuum origin of the caps, calibrated running between the two schemes or Standard Model parameter reduction is claimed.
