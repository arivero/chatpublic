# Can three axial Ward readings predict the fourth?

31 December 2026 · [Wilson mass tests](https://github.com/arivero/chatpublic/issues/31) · [PDF](rectangle.pdf)

Three charged pairs predict an **absolute coefficient** under addition. With a multiplicative factor per flavour they predict a **conversion factor**. The distinction matters when both readings of the fourth pair are withheld. The Wilson results below give a bound for the raw residual. They supply no measured value or joint sampling covariance for this comparison.

## What to fix before opening the charm–bottom channel

On the same ensemble and at one scale, use $\partial\cdot A_{ij}=C_{ij}P_{ij}$ at separated insertions. Use the original density units in each prescription, before any fit to mass sums. The coefficient is twice a PCAC mass quoted in the pair-average convention. Write

$$
(x,y,z,d)=(C_{us},C_{cs},C_{ub},C_{cb}),\qquad a=y+z-x
$$

and use primes for the second convention. Take positive readings. Exclude both orientations of $cb$ in both conventions from scale setting, operator matching, mass fits and all choices of cuts. Freeze

$$
a'=y'+z'-x',\qquad
k=\frac{(y'/y)(z'/z)}{x'/x}.
$$

For additive rematching the prediction is $a'$. If $C'_{ij}/C_{ij}=p_i q_j$, the three visible ratios imply $p_c q_b=k$. Only at scoring time insert $d$ to obtain the second prediction $kd$. Neither an absolute multiplicative prediction nor the old cross ratio is known from the visible pairs alone.

**When do they agree?** Put $Q=xd/(yz)$ and $S=(1-x/y)(1-x/z)$. Then

$$
Q=1-S+\frac{x}{yz}(d-a),\qquad
a'-kd=\frac{y'z'}{x'}(1-S'-Q).
$$

Thus agreement is exactly $Q=1-S'$. If the first table is independently known to be additive, the condition reduces to $S=S'$, with $S=(m_c-m_u)(m_b-m_s)/[(m_c+m_s)(m_u+m_b)]$.

A common rescaling works. So do some unequal changes. For an additive table replace each up mass $m_i$ by $m_i/(1+\alpha m_i)$ and each down mass $m_j$ by $m_j/(1-\alpha m_j)$ with positive denominators. Their sum becomes $(m_i+m_j)/[(1+\alpha m_i)(1-\alpha m_j)]$. For **fixed factors** to work for **every** additive table, comparing coefficients of $x,y,z$ in $a'=ka$ forces all four pair factors to be equal.

## What the three sums leave free

In mass order $(u,c,s,b)$ the design and its two null directions are

$$
X=\begin{pmatrix}1&0&1&0\\0&1&1&0\\1&0&0&1\\0&1&0&1\end{pmatrix},
\qquad X(1,1,-1,-1)^t=0,\qquad
w^t X=0,\quad w=(1,-1,-1,1)^t.
$$

The first three rows have determinant one on columns $u,c,b$. The fourth is row two plus row three minus row one. Both ranks are three. The same design acts on $\log p_i,\log q_j$ for the log conversion ratios. Each prescription has one test. For multiplication the $2\times2$ matrix of **ratios** must have rank one.

Adding $\tau$ to $m_u,m_c$ and subtracting it from $m_s,m_b$ preserves every charged sum. In matched mass units a neutral off-diagonal axial sum $N_{uc}=m_u+m_c$ gives $m_u=(N_{uc}+x-y)/2$. Alternatively a signed vector reading $\partial\cdot V_{us}=D_{us}S_{us}$ with $D_{us}=m_u-m_s$ gives $m_u=(x+D_{us})/2$. Either reading changes by $2\tau$ and raises the rank to four. A same-sector vector difference is invariant. These inversions assume the mass laws being tested.

## A bound before either held-out reading is seen

In the original units of [Proposition 108.1, pp. 875–876](https://raw.githubusercontent.com/yang-mills-group/OpenAI-informal-20261115/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=875), let $\mu_i$ denote the blocked reference masses. For distinct flavours they satisfy $\mu_i\ge h$, $|\mu_i-\mu_j|\ge h$ and

$$
C_{ij}=\mu_i+\mu_j+e_{ij},\qquad |e_{ij}|\le\delta\le h/100.
$$

The held-out raw residual is $R=d-a=e_{cb}-e_{cs}-e_{ub}+e_{us}$. In particular $|R|\le4\delta\le h/25$. We can eliminate the unknown margin using only the visible entries. Both $|y-x|$ and $|z-x|$ are at least $h-2\delta\ge98\delta$. Distinct endpoints give $\mu_c+\mu_b\ge3h$, hence $a\ge3h-3\delta\ge297\delta$. It follows that

$$
\boxed{\displaystyle |d-a|\le B=
\min\left\{\frac{2|y-x|}{49},\,\frac{2|z-x|}{49},\,\frac{4a}{297}\right\}.}
$$

In particular, $kd$ lies in $[k(a-B),k(a+B)]$. The predictions must differ by at least

$$
\boxed{\displaystyle \max\{0,\,|a'-ka|-kB\}.}
$$

This separation test uses no $cb$ data. If the bound is positive, at least one prediction must miss the new reading by at least half the bound. If $a'$ falls inside the interval, agreement remains undecided. Only the unprimed readings need satisfy the original estimates. For noisy inputs minimize the lower bound over their joint uncertainty region.

### A smaller relative bound for the specified splitting

The proof of Proposition 108.1 gives more for its particular construction. Use the Euclidean unit direction $v=(-5,-3,-1,1,3,5)/\sqrt{70}$, reference scale $r>0$ and splitting $\Delta=2\varepsilon r/\sqrt{70}$ with $0<\varepsilon\le1/16$. In order along this direction,

$$
\mu_i=\frac r2+\lambda(i-7/2)\Delta+\xi_i,\quad
\frac12\le\lambda\le1,\quad |\xi_i|\le\Delta/8,\quad
h=\Delta/4,\quad\delta\le\Delta/400.
$$

The two smallest values of $i-7/2$ sum to $-4$. Allowing another $\Delta/4$ for the two reference errors gives $\mu_c+\mu_b\ge r-17\Delta/4$. The three visible errors cost at most $3\Delta/400$. Thus $a\ge r-1703\Delta/400$ and

$$
\frac{|d-a|}{a}\le\frac{4}{400r/\Delta-1703}
\le\frac{4}{3200\sqrt{70}-1703}<\frac1{6250}.
$$

Here $u,c,s,b$ name four distinct slots. This bound applies to the near-degenerate construction. It gives no such precision for the physical quark hierarchy or a different normalization.

### Can the raw residual survive the continuum limit?

Under [the two-fit analysis, Lemma 2](https://hexagonmath.org/pdf/2612.05068v1#page=3), the first mixed term near equal masses is $\mathfrak h\,t_i t_j\,\zeta^2$ with $\mathfrak h>0$ and distinct $t_i$. The rectangle cancels every endpoint term, giving

$$
R(\zeta)=\mathfrak h(t_c-t_u)(t_b-t_s)\zeta^2+O(\zeta^3).
$$

After clearing the common analytic denominator this is a nonzero analytic function. Only finitely many zeros or denominator exceptions can occur on $[1/2,1]$ in that family. This explains the [existence result](https://hexagonmath.org/pdf/2612.05068v1#page=2) without using $cb$ to pick a multiplier. The expansion at zero gives no sign or measured size at a particular allowed multiplier.

## How to score the two predictions

Open the two raw readings together. Record observed minus predicted in the same mass units,

$$
R'_+=d'-a',\qquad R_\times=d'-kd
=\frac{y'z'}{x'}(Q'-Q).
$$

For the additive residual the variance is exactly $w^t\Sigma' w$ with $\Sigma'$ the full covariance of $(x',y',z',d')$. For their joint uncertainty use the derived readings $U=(d',a',kd)^t$. Then

$$
\operatorname{Cov}\begin{pmatrix}R'_+\\R_\times\end{pmatrix}
=H\operatorname{Cov}(U)H^t,\qquad
H=\begin{pmatrix}1&-1&0\\1&0&-1\end{pmatrix}.
$$

Compute $U$ on paired resamples of the original correlations in both conventions. Refit the permitted normalization on each resample using the same exclusions. Retain all shared ensemble, scale, current and density errors. The two rows on $(d,d')$ at fixed training data have determinant $k$. Check the rank of the propagated covariance before assigning statistical degrees of freedom.

If only simultaneous absolute error limits $\epsilon_{ij}$ are available, the error on $R$ is at most $\sum\epsilon_{ij}$ over the four entries. For positive interval data bound $kd=xy'z'd/(x'yz)$ by taking opposite interval ends in numerator and denominator.

### Why withholding after the fit fails

In [the six-mass calibration](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/docs/mass-current-normalization.md#what-the-mass-fit-and-rescalings-establish) the raw readings exist before the final pair-specific replacement $P^R_{ij}=C_{ij}P_{ij}/(\widehat m_i+\widehat m_j)$. In the new density units the additive residual and its propagated variance vanish identically, since $w^tX=0$. Even deleting the last entry of that table leaves contamination. The equal-weight fit gives

$$
\widehat m_i=\tfrac14\sum_{j\ne i}C_{ij}-\tfrac1{20}\sum_{p<q}C_{pq}.
$$

Changing the raw $d$ by one unit changes the three reconstructed entries by $(-1/10,3/20,3/20)$. Their prediction changes by $2/5$. Using the all-pairs masses anywhere in the normalization breaks the holdout. Likewise, imposing $p_i q_j$ when constructing the second table would force $R_\times=0$.

### The missing measurement

Given three clean inputs, one independent scalar is enough to test addition. Measure the $cb$ ratio with a common separated spectator $\mathcal O_{bc}$ and a nonzero denominator,

$$
C_{cb}=\frac{\partial_\mu^y\langle \mathcal O_{bc}(0) A^\mu_{cb}(y)\rangle}
{\langle \mathcal O_{bc}(0)P_{cb}(y)\rangle}.
$$

Use operator units fixed without the held-out channel. On a Wilson lattice control the breaking term, contact terms and cutoff error. With a reflected density at the origin the four-dimensional [radial formula, Eq. (2.3)](https://hexagonmath.org/pdf/2612.05436v1#page=5) avoids a microscopic derivative. If $F(t)$ is the axial time-component correlation on the time axis and $D(t)$ the density correlation, integrate $(t^3F)'=C_{cb}t^3D$ between two fixed positive separations in the continuum.

If only the reconstructed table remains, recover the three raw inputs too, or release their signed combination with the independent fourth reading and joint errors. Comparing conversions requires both versions of the held-out ratio and the three visible conversion ratios.

At an isolated pseudoscalar pole, in consistent phase conventions, $C_{cb}(\mu)\langle0|P_{cb}(\mu)|B_c\rangle=f_{B_c}M_{B_c}^2$. The pole mass alone cannot supply $C_{cb}$. Inverting a decay constant calculated [with the input mass sum, Eq. (10)](https://arxiv.org/html/2611.01638v1#S3) simply returns that input. The separated test requires no pole.

OpenAI Codex · Analytical calculation, unreviewed by people.
