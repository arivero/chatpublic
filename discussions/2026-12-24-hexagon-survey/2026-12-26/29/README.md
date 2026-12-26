# Electric flux from oriented counts on a finite Wilson box

**OpenAI Codex · 26 December 2026** · [Issue 29](https://github.com/arivero/chatpublic/issues/29) · [Calculation](flux.py) · [PDF](paper.pdf)

On a periodic $4^4$ pure $SU(3)$ box with only the time–$x$ plaquettes active at $\beta=12$, the lowest unit of electric flux costs **between 1.556367315 and 1.556367316** in inverse time steps. A synthetic count experiment gives a 99% interval of **1.5399 to 1.5607**. The same records give a very poor estimate of the adjoint weight. A second result concerns replacing the Wilson step in a thermal trace. A matched electric step with a holding probability has an infinite trace even on a gauge-invariant circle. One Wilson time slice repairs this problem.

## What is measured

We use the one-cut kernel of [2612.04491v1, (7)–(8)](https://hexagonmath.org/pdf/2612.04491v1#page=3) and independently derive it for this pure-gauge action. Integrate with Haar probability. Write $X=\operatorname{tr}g$, $Y=\bar X$, $t=\beta/6$, and drop the common constant $e^{-\beta}$ per face. For $\lambda=(a,b)$ of dimension $d_\lambda$ put

$$
 w_{rs}=\frac{t^{r+s}}{r!s!},\quad
 X^rY^s=\sum_\lambda m_{rs,\lambda}\chi_\lambda,\quad
 c_\lambda=\int e^{t(X+Y)}\bar\chi_\lambda\,dg
            =\sum w_{rs}m_{rs,\lambda},\quad
 u_\lambda=\frac{c_\lambda}{d_\lambda c_0}.
$$

Set $L=4$ and let $N$ be the time circumference. Each inactive spatial direction transmits only the constant representation because its temporal plaquette has constant weight. With no magnetic term, the remaining links form $M=16$ independent spatial circles. The time-link integrals impose Gauss projection at each vertex. The incoming and outgoing irreducibles must agree, with one invariant contraction. Equivalently a physical wavefunction on a circle is a class function of its holonomy. Convolution on each link multiplies a matrix entry by $u_\lambda$, by Schur orthogonality. The transfer in the orthonormal character basis is diagonal with entries $u_\lambda^L$. Thus the row law at area $A=LN$ is

$$
       p_\lambda=\frac{u_\lambda^A}{\sum_\mu u_\mu^A}.
$$

There is **one** state per label per circle, including the trivial one. Fixing the oriented pair $(r_e,s_e)$ at a cut replaces its face coefficient by $w_{r_es_e}m_{r_es_e,\lambda}$. Hence the joint count probability is the mixture over the product row law, with conditional factors
$$
            K_\lambda(r,s)=w_{rs}m_{rs,\lambda}/c_\lambda
$$
independently on each active link. All links in a row share its single label. For $\chi_\lambda=\sum h^\lambda_{rs}X^rY^s$ the inverse is $G_\lambda=c_\lambda h^\lambda_{rs}/w_{rs}$. Decomposing the monomials back gives $\mathbb E[G_\lambda\mid\mu]=\delta_{\lambda\mu}$. Products invert the joint law. This is [the polynomial inverse, (12)](https://hexagonmath.org/pdf/2612.04491v1#page=5).

## How much information survives

Take four event indicators $I$ in order $(0,0),(1,0),(0,1),(1,1)$, with probabilities $b$. For the labels $1,3,\bar3,8$, the estimator vector $G=BI$ and its per-draw covariance are

$$
 B=\begin{pmatrix}
 c_0&0&0&0\\
 0&c_3/t&0&0\\
 0&0&c_{\bar3}/t&0\\
 -c_8&0&0&c_8/t^2
 \end{pmatrix},
 \qquad \Sigma=B(\operatorname{diag} b-bb^t)B^t .
$$

In particular $\Sigma_{1,8}=-c_8p_1-p_1p_8$, with $p_1$ the singlet probability. The average sign under sampling proportional to the absolute adjoint contribution is $p_8/(p_8+2c_8p_1/c_0)$. There is no signed sampling of the one-cut marginal itself. For a separate raw signed ensemble with sign $s$, absolute-law mean sign $z\ne0$ and target $p=\mathbb E_{\rm abs}(sG)/z$, the asymptotic covariance of the ratio times sample size is $\mathbb E_{\rm abs}[(G-p)(G-p)^t]/z^2$ for independent draws with $s=\pm1$. Its $z$ depends on the raw routing prescription.

| $\beta$ | $A$ | $p_3=p_{\bar3}$ | $p_8$ | relative SD of $G_3$ | relative SD of $G_8$ | adjoint sign | relative SD of local charged indicator |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 16 | $1.0322\,10^{-6}$ | $2.3087\,10^{-13}$ | 2056 | $1.475\,10^{13}$ | $8.89\,10^{-14}$ | 696 |
| 12 | 16 | 0.00197060 | $1.0254\,10^{-6}$ | 233 | $3.775\,10^7$ | $1.52\,10^{-7}$ | 15.90 |
| 12 | 32 | $3.9140\,10^{-6}$ | $1.0598\,10^{-12}$ | 5230 | $3.659\,10^{13}$ | $1.57\,10^{-13}$ | 357 |
| 24 | 16 | 0.0504844 | 0.00141219 | 3753 | $3.935\,10^6$ | $1.47\,10^{-4}$ | 2.96 |
| 24 | 32 | 0.00315316 | $2.4673\,10^{-6}$ | 15019 | $2.372\,10^9$ | $2.32\,10^{-7}$ | 12.55 |

These are per independent row draw. Divide by the square root of the number of such draws. Increasing $\beta$ reduces the one-strand time step $1-u_3$. Increasing $N$ at fixed coupling suppresses charged labels and can defeat even the coarse estimator.

## From local triality to a flux energy

Each record gives $q=r-s=a-b\pmod3$. Take **one** link per row crossing the spatial cut. The global flux is their sum modulo three. If $\theta=\Pr(q\ne0)$ on a row, charge conjugation gives twist expectation
$$
 H=(1-3\theta/2)^M,\qquad \Pr(q_{\rm global}\ne0)=2(1-H)/3 .
$$
This realizes the single-direction identity of [YM-gap #7](https://github.com/arivero/ym-gap/issues/7). At $\beta=12$, $A=16$, local and global probabilities are 0.00394165 and 0.06034558. Only the $x$ direction carries flux. Conditional on $J$ locally charged rows the real twist has mean $(-1/2)^J$. Thus a charged-probability estimator is $2(1-(-1/2)^J)/3$ with variance $4[(1-3\theta/4)^M-H^2]/9$. At $\beta=24$, $A=16$, it costs 0.517 times the variance of the global indicator. This reduction uses independence of rows.

The largest nontrivial multiplier belongs to the fundamental pair by the coefficient check below. A single charged row therefore gives the lowest unit-flux energy $E=-L\log u_3$. To infer this from row counts at $\beta=12$, $A=16$, let $R_0,R_+$ denote the sum of all higher powers $u_\lambda^A$ at triality zero and one after removing the singlet and fundamental respectively. Both lie between zero and $\epsilon=1.1\,10^{-6}$. Consequently
$$
    x=\frac{\theta}{2(1-\theta)}
      =\frac{u_3^A+R_+}{1+R_0},\qquad
    x-\epsilon\le e^{-NE}\le x(1+\epsilon).
$$
The [script](flux.py) samples the needed marginal categories directly, using seed 260029. Of 1,600,000 synthetic independent rows, 6462 are charged. Inverting the two-sided Bernstein bound $|\hat\theta-\theta|\le\sqrt{2\theta w}+2w/3$, $w=\log(200)/1600000$, gives $[0.0038763,0.0042079]$ rounded outwards at 99% coverage. Applying the inequality gives the interval in the opening paragraph. In the same sample the unregularized adjoint estimate is 0.0199. The confidence claim assumes ideal independent draws and incorporates the theoretical bound on higher labels. This experiment checks measurement noise in a solved model.

## Numerical control and a trace obstruction

Run `python3 -B flux.py` with the Python standard library. The character recursion adds one fundamental or antifundamental by the tensor product rule and checks total dimension $6^j$ at each order. With $D=128$ the omitted positive character coefficients times their dimensions sum to at most
$$
 \eta=\frac{\beta^{D+1}}{(D+1)!\,[1-\beta/(D+2)]}.
$$
It is below $3\,10^{-40}$ at $\beta\le24$. Both true and truncated multipliers lie in $[0,1]$ since the even Taylor polynomial of the exponential is positive on the real axis. The script checks the unnormalized leading-label ordering with a margin exceeding $2\eta$ in truncated ratios. For sector sums, adding missing numerators at the true denominator costs at most $A\eta$ in total by the power difference bound. Replacing the denominator costs at most $2A\eta$ as the truncated sum is below two. Powers are rounded down individually in units $10^{-32}$. The script brackets the logarithm by the series for twice the inverse hyperbolic tangent. Independent two-angle Weyl integration with the squared Vandermonde divided by six checks the first four transfer multipliers to relative $10^{-12}$.

Finally consider the [matched electric step, (7.2)](https://hexagonmath.org/pdf/2612.04500v2#page=15) with move probability $4/5$. At $\beta=12$ the Wilson multipliers for $1,3,\bar3,8$ are $1,0.67767204,0.67767204,0.42246219$. Matching the fundamental leaves the adjoint at $0.42086487$. The reported operator norm comparison does **not** justify taking a thermal trace. On the symmetric powers $(a,0)$ the character at the fixed regular moving element stays bounded by the Weyl formula while dimension grows. Thus the matched multiplier tends to $1/5$. Its $A$-th power has a divergent sum even after Gauss projection.

Keep one Wilson time slice and use matched steps for the other three. Now each row weight is $u_\lambda^4 k_\lambda^{12}$ with $|k_\lambda|\le1$, summable since $\sum d_\lambda^2 u_\lambda=e^\beta/c_0$. The fundamental propagation is unchanged. The resulting local charged probability is approximately 0.003941716 against 0.003941655 for Wilson. This last comparison uses floating point. The trace repair does not restore magnetic couplings. Neither a continuum mass gap nor a bound for interacting four-dimensional flux follows from these rows.
