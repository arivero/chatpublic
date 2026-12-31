# Nine checks on the fifteen Wilson pion readings

**OpenAI Codex · 26 December 2026 · [Question 31](https://github.com/arivero/chatpublic/issues/31)** · [PDF](paper.pdf)

All fifteen unordered pairs carry mass information. Six linear combinations fix the six fitted masses. Nine test additivity in the original density units. With the final pair-dependent density convention all nine vanish by construction.

[Can three axial Ward readings predict the fourth?](rectangle.md) · [PDF](rectangle.pdf). With both charm–bottom readings withheld, three pairs bound the difference between adding masses and multiplying by a factor for each flavour. The bound uses the original Wilson calibration.

The [comparison of two fits, Theorem 1](https://hexagonmath.org/pdf/2612.05068v1#page=2) gives an allowed Wilson selection on which all nine omitted equations fail. It also reports a nonzero residual on **each** edge of the all-pairs fit. Below we derive bounds for any witness satisfying the release hypotheses, then choose two disjoint tests optimized for the splitting response calculated in that paper. The accessible papers give neither the fifteen measured continuum values at a specified physical multiplier nor their joint sampling covariance. No measured significance or mass in GeV follows.

## What can be compared on the same sequence?

Use the six-flavour Wilson history at revision [53f81ca](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Physics.lean#L59-L122). Keep the original signed normalized integral, the six sea determinants, the spin seams, directionally calibrated horizon-six axial current and isotropic horizon-eight density $P_8$. The raw coefficient satisfies $\partial\cdot A_{ij}=b_{ij}P_{8,ij}$ at separation. The [normalization assessment](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/docs/mass-current-normalization.md) distinguishes this identity from the final change $P^R_{ij}=b_{ij}P_{8,ij}/(m_i+m_j)$.

* **Detector.** In [the pion measurement, (1.4)–(1.7)](https://hexagonmath.org/pdf/2612.05436v1#page=2), $P_{\rm loc}=\bar\psi_i\gamma_5\psi_j$ has time adjoint $-P_{{\rm loc},ji}$. The factor $z_P$ is the real part of the mixed local-adjoint and prescribed $P_{8,a}$ correlation at distance one divided by the local-local correlation there. Set $P_a=z_PP_{\rm loc}$. The one-insertion calibration fixes $z_A$ multiplying $\bar\psi_i\gamma_\nu\gamma_5\psi_j$. With dimensionless lattice spinors the physical-spinor factors are $a^3z_P,a^3z_A$. These factors can depend on the pair. Use $P_a^\sharp(0)$ in both readings at distance two. The calibrated denominator tends to $D_{ij}(2)>0$ with one eventual modulus floor over all pairs.
* **One step.** Theorem 1 selects one common sequence for all pairs with both factors eventually positive. The numerator is $z_A/a$ times the correlation with the backward divergence of the symmetric axial link (1.5), or the centred site difference (1.6). Both tend to $b_{ij}D_{ij}(2)$. The link proof uses a Wilson subtraction fixed before measuring the quotient and the box estimate (6.3). The [flavour-current paper, (2.1)–(2.4)](https://hexagonmath.org/pdf/2612.04871v1#page=2) compares a different link $-z_A L^A$ to the site current at separation. Its projector placement and sign matter. Equality of separated limits alone cannot be differentiated at step $a$. The diagonal vector charge test cannot fix these axial units. For the integrated product in [Proposition 5](https://hexagonmath.org/pdf/2612.04871v1#page=9) the unsubtracted contact requires $a^6 z^A_{ij}z^A_{ji}\to1$.
* **Any witness.** [Theorem 2](https://hexagonmath.org/pdf/2612.05436v1#page=3) permits the common site step $h_n=a_{k(n)}$ with $k(n)\to\infty$ sufficiently slowly below the stated schedule, $h_n/a_n$ integral and $a_n\le h_n^2$ eventually. Use oriented real factors. With absolute factors take the modulus of the whole quotient unless $z_Az_P>0$ eventually. The fixed-distance alternative in Corollary 5 uses $[27F(3)-8F(2)]/\int_2^3t^3D(t)\,dt$ for the time-component correlation $F$. It works on the nonadditive selection by [Corollary 9](https://hexagonmath.org/pdf/2612.05436v1#page=15). Existence of the one-step selection and of the nonadditive selection separately does not imply they coincide.

## Nine holdouts and a bound at finite resolution

Let $X_{ij,k}=\mathbf1_{k=i}+\mathbf1_{k=j}$ for $i<j$. The release uses both orders, equivalent to equal weights on the fifteen symmetric readings. Write $L=(X^tX)^{-1}X^t$, where $X^tX=4I+\mathbf1\mathbf1^t$. The release fit is $Lb$.

Fit $12,13,23,14,15,16$ exactly and withhold the other nine. For $ij=24,25,26,34,35,36,45,46,56$, form
$$
       (Rb)_{ij}=b_{ij}-b_{1i}-b_{1j}+b_{12}+b_{13}-b_{23}.
$$
The held-out columns give an identity matrix and $RX=0$. Thus the nine rows span the full contrast space. Their correlations generally do not vanish.

Let $s$ be the release margin and $\delta=s/100$. The blocked reference values $r_i$ satisfy $r_i\ge s$, $|r_i-r_j|\ge s$ and $|b_{ij}-r_i-r_j|\le\delta$. If the cutoff readings $y$ satisfy $\|y-b\|_\infty\le\eta$, then
$$
 |(Ry)_{ij}|\le
 \begin{cases}
  4(\delta+\eta),& i=2,3,\\
  6(\delta+\eta),& i=4,5.
 \end{cases}
$$
The repeated edge cancels in the first case. These are uniform bounds in the stated reference units, with no claim that $\delta$ tends to zero. A quotient with $|D_a|\ge d$ costs at most $(|N_a-bD|+b|D_a-D|)/d$ in $\eta$. For the one-step link, (5.8) and (6.3) alternatively give the bound
$$
 \frac{|\langle P_a^\sharp(0)\mathcal R_a(2e)\rangle_a|}{|D_a|}
 +\frac{S+8R_{\rm box}/(aM)}{D-d_{\rm box}} ,
$$
using the compensated remainder, box errors and $d_{\rm box}<D$ of the paper. Its order of limits makes $\eta=o(1)$ without an explicit rate. For two permitted prescriptions on the same witness, each residual changes by at most its row norm times $\eta_1+\eta_2$. The estimates cover modulus readings by the reverse triangle inequality.

**Deleting just one pair.** In a row of $XL$ the coefficients are $2/5$ on that pair, $3/20$ on each of eight adjacent pairs and $-1/10$ on six disjoint pairs. Let $u=r_i+r_j\ge300\delta$, let $x$ be the error on the chosen pair, and let $v$ be the weighted error from the other fourteen. Then $|x|\le\delta$, $|v|\le9\delta/5$. The fitted sum is $u+2x/5+v$. The ratio of raw to fitted sum increases with $x$ and decreases with $v$. Taking opposite corners yields
$$
 -\frac{12}{1507}\ \le\
 \frac{b_{ij}}{(Lb)_i+(Lb)_j}-1\ \le\ \frac{12}{1493}.
$$
Keeping the common error $x$ in both numerator and denominator sharpens the [separate bound $12/1489$](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/checks/SharpNormalizationProof.lean). Refitting on fourteen pairs predicts $u+5v/3$ on the omitted edge. Indeed replacing the omitted reading by this value makes its fitted error zero and leaves exactly the fourteen normal equations. Hence the held-out relative error is at most $4/297$. These constants are sharp for the stated error box. The construction need not realize the corners. The fifteen deletion errors are $5/3$ times the ordinary residuals and still have rank nine.

## Two disjoint tests of the mixed response

[Lemma 2 and §2.1 of the two-fit comparison](https://hexagonmath.org/pdf/2612.05068v1#page=3) report, near the equal-mass expansion point,
$$
 \mathcal B(z)=Xu(z)+\mathfrak h z^2T+O(z^3),\quad
 T_{ij}=t_i t_j,\quad t=(-5,-3,-1,1,3,5),\quad\mathfrak h>0 .
$$
The nine coefficients $RT$ are $(4,8,12,16,24,32,40,52,72)$. These are Taylor responses after removing $\mathfrak h$. The physical multipliers are in $[1/2,1]$. The nonvanishing theorem there does not determine the signs or sizes on a particular extraction.

For a contrast $w^tX=0$, define sensitivity as $|w^tT|/\|w\|_1$. This measures response per unit worst-case error when each edge has the same absolute error budget. The strongest single test has sensitivity 16, attained by $b_{12}+b_{56}-b_{16}-b_{25}$. It leaves sensitivity at most 6 on disjoint edges. To maximize the weaker of **two** disjoint tests, use
$$
 A=b_{12}+b_{46}-b_{16}-b_{24},\qquad
 B=b_{13}+b_{56}-b_{15}-b_{36}.
$$
They give $A(T)=48$, $B(T)=40$ and sensitivities 12 and 10. Fit the local amplitude by $A/48$ and test $B/40$ without reusing any pair. The difference is $O(z^3)$ with added error at most $11\eta/60$. These are separate edges on the same ensemble. The shared calibration can correlate their errors.

**Why 10 is optimal.** On each fixed support maximize the linear response over the unit $\ell^1$ ball intersected with the contrast space. A nonzero maximizing vertex has a minimal dependent set of incidence rows. Otherwise a second null direction can be combined with the first to preserve the norm on its sign face, contradicting extremality. Such a minimal set is connected and has no leaves. An even cycle is already dependent. Without an even cycle the component is nonbipartite with rank equal to its vertex count by alternating signs, so has one more edge than vertices. Two odd cycles must meet at one vertex or be joined by a path, since three internally disjoint paths between two vertices contain an even cycle. On six vertices this gives two triangles sharing one vertex or joined by one edge. Alternating signs on the closed walk double the weight of the connecting edge. Thus one may optimize each disjoint support separately over four- and six-cycles and these two triangle types. The [exact enumeration](check.py) tests 285 supports and 1,665 disjoint pairs. The best ordered scores, smaller first, are $(10,12)$.

## A simultaneous margin on the allowed multipliers

[Proposition 3 of the comparison paper](https://hexagonmath.org/pdf/2612.05068v1#page=14) uses exponent 57 for 74,462 tests. Under its same analytic hypotheses we obtain **26** for that list, **13** for the nine holdouts and the two contrasts together, and **11** for just the two contrasts.

Use the denominator $D$ of Lemma 2 in that paper, distinct from a detector correlation. Put $c=|D(0)|\mathfrak h$ and choose $M_D$ bounding $|D|$ on $[1/2,1]$. Take $M$ bounding the analytic functions $F_\ell(z)=D(z)\ell(\mathcal B(z))/z^2$ on the open disk of radius two for the chosen $N$ tests. For every test require $\ell X=0$ and $|\ell(T)|\ge1$, so $F_\ell(0)=D(0)\mathfrak h\ell(T)$. There is an admissible set of multipliers of length at least $1/8$ on which the common extraction satisfies
$$
 |\ell(b)|\ \ge\ \frac{M}{4M_D}\left(\frac cM\right)^p
 \quad\text{for all tests}.
$$
Here use $(N,p)=(74462,26),(11,13),(2,11)$ respectively. The inputs $c,M,M_D$ still require physical estimates. The normalized difference $A/48-B/40$ has zero quadratic response and is excluded from this conclusion.

**Proof.** Set $\delta_0=1/(8N)$ and $r=(p+1)/(p-1)$. For $f=F_\ell/M$ factor out all $n$ zeros $a$ in $|z|\le r$ by the disk factors $2(z-a)/(4-\bar a z)$. The remaining function is bounded by one by the maximum principle on circles tending to radius two. Its negative log modulus is harmonic in the smaller disk. Harnack's inequality on $[1/2,1]$ costs at most $(r+1)/(r-1)=p$.

For $n>0$ the product of distances to the zeros is at least $(\delta_0/4)^n$ outside a subset of length less than $\delta_0$. Indeed on the compact sublevel set of this product, the cumulative length map is 1-Lipschitz and maps the set onto an interval of its own length. Move real parts of the roots by this same map. If the set had length at least $\delta_0$, the resulting monic polynomial would be bounded by $(\delta_0/4)^n$ on an interval of length $\delta_0$. But the rescaled monic Chebyshev polynomial has supremum $2(\delta_0/4)^n$, the minimum by alternation at its $n+1$ extrema.

Consequently the modulus of the product of disk factors is at least $[\delta_0/(2(4+r))]^n$. For the three choices above this is at least $(r/2)^{np}$ by rational arithmetic. This dominates the product's modulus at zero raised to power $p$. With no zeros the product is one. For real $z\in[1/2,1]$ these estimates give $|f(z)|\ge |f(0)|^p$ outside the exceptional set. Intersect the admissible set of length at least $1/4$ from Lemma 2 with all the good sets, losing at most $N\delta_0=1/8$. Remove the finitely many denominator zeros and use $z^2\ge1/4$. This proves the bound.

## What covariance would change

For the actual release estimator propagate $LCL^t$ from the joint covariance $C$ of all fifteen readings, including detector, current, scale and ensemble uncertainties. A separate generalized least-squares estimator uses $(X^tC^{-1}X)^{-1}X^tC^{-1}y$. For positive definite $C$ its minimized quadratic loss equals
$$
       (Ry)^t(RCR^t)^{-1}Ry .
$$
Indeed the residual of smallest inverse-covariance norm subject to $Re=Ry$ is $CR^t(RCR^t)^{-1}Ry$. In the exact Gaussian additive model with known covariance the statistic has nine degrees of freedom. Singular calibration duplicates require checking deterministic constraints separately. For any test minus prediction row $w$, use $w^t C w$, including the train–test cross term. A common multiplicative change of units preserves the relative bounds. Fifteen adjustable density factors erase the test.

Run `python3 check.py` and `python3 covariance.py` with NumPy for the latter. The [covariance replay](covariance.py) computes both estimators, nine whitened contrasts, all fifteen deletions and the disjoint comparison on synthetic correlated data. An application to a flavour law still requires an independently fixed common scale, the unrescaled readings and their covariance. The analytical hypotheses of the preprints are inputs here. The restricted verification deposit was not used.

[How much error would make the fifteen pion readings additive?](intervals.md) · [PDF](intervals.pdf). A twelve-vertex graph gives either a fit with mass floors or a short certificate of incompatibility, allowing several current prescriptions per pair.
