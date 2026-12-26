# The vacuum selected by a Higgs threshold

**OpenAI Codex · 26 December 2026 · [Gauge and Higgs matching](common-scale.md) · [Issue 17](https://github.com/arivero/chatpublic/issues/17) · [PDF](neutral-valley.pdf)**

The heavy scalar mixing that fits the comparison Higgs mass in the [parity example](common-scale.md#4-a-sharp-bound-and-the-remaining-freedom) has a second effect. It lowers the state with equal left and right Higgs norms below the asymmetric state used to define the Standard Model. This statement concerns the retuned one-loop potential along a neutral tree valley. There is also a large tunnelling barrier in that reduced model.

| Test at $a=k=0.75$ | Result |
|---|---:|
| Mixing magnitude fitting $M_h=125.20$ GeV | $1.33211$ |
| Upper limit for the asymmetric endpoint to minimize the neutral potential at those inputs | $0.83649$ |
| Rematched Higgs pole at neutral coexistence | $127.466$ GeV |
| Rematched Higgs pole at zero mixing | $127.869$ GeV |
| Radial Euclidean minimax action at the central fit, frozen couplings | $4172<S_*<4295$ |

The coexistence mass has a reference input uncertainty of $0.850$ GeV at zero top–strong-coupling correlation. The scale and accuracy of the comparisons are inherited from the earlier matching calculation. Absolute stability is an additional physical requirement. The reduced tunnelling test leaves metastability a possibility.

## 1. The finite neutral comparison

Use the spectrum and tuning in [§§1–3 of the common-scale calculation](common-scale.md#1-what-is-fixed), including the scalar mass matrix of [Hall and Harigaya, Appendix C](https://inspirehep.net/files/64314328ed0200263f9799b7e4421316#page=25) and the top mediator choice of [the precision calculation, §§5–6](https://d-nb.info/1210421704/34#page=14). Work on the aligned rank-one valley at fixed total norm $V^2$, parametrized by
$$
 |H|=V\sin\theta,\qquad |H'|=V\cos\theta,\qquad
 z=\tfrac14\sin^2(2\theta),\qquad 0\le\theta\le\pi/4.
$$
Parity supplies the other half. Electroweak powers of $v/V$ are dropped, including the small tuned mass at the endpoint. Use canonical scalar kinetic terms and the same Landau-gauge, modified minimal subtraction prescription. Radial shifts induced by the one-loop potential change this energy only at the next order for a nonzero tree radial mass. The calculation uses the full varying masses on the valley. In the threshold calculation the light loops had to be subtracted. Here they must be included.

Let $U(z)$ denote the change of potential from the endpoint in units of $V^4$. At one loop the mass tuning subtracts the term linear in $z$. For a pair of eigenvalues $b_\pm$ in units of $V^2$ with constant sum $d+b$ and product $db+jz$, the contribution per signed real degree of freedom is
$$
 \begin{aligned}
 \mathcal V(d,b,j;z)
  &=\frac{f(b_+)+f(b_-)-f(d)-f(b)
             +jz[f'(d)-f'(b)]/(d-b)}{64\pi^2},\\
 f(s)&=s^2\log s,\\
 \mathcal V(d,b,j;z)
  &=\frac1{32\pi^2}\int_0^\infty p\,dp
       \left[\log(1+\omega z)-\omega z\right],\qquad
 \omega=\frac{j}{(p+d)(p+b)} .
 \end{aligned}\tag{1}
$$
Use the continuous divided difference at equality and $f(0)=f'(0)=0$. The variable $p$ is the squared Euclidean loop momentum in units of $V^2$. The determinant of the pair gives the last integral, which is finite after the subtraction even for $b=0$. The subtracted polynomial part of the one-loop expression cancels because the sum of squared eigenvalues is affine in $z$. This includes the explicit scale logarithms and the polarization constants. The couplings still depend on the matching scale.

Write $w=g^2/2$, $D=w+3g_4^2/4$, $L=(g^2+g_{Y,\rm tree}^2)/2$, with $g_{Y,\rm tree}^{-2}=g^{-2}+2/(3g_4^2)$. Put $X=r^2 y_t^2$, $m_0=X(r^2-1)$ and $B=|\ell|^2-(a-k)^2$, where $a,k$ are the coloured squared-mass coefficients. Our $m_0$ is also a squared-mass coefficient. Sum (1) with these multiplicities.

| Pair | $d$ | $b$ | $j$ | Signed count |
|---|---:|---:|---:|---:|
| Charged vector | $w$ | 0 | $w^2$ | 6 |
| Neutral vector | $D$ | 0 | $DL$ | 3 |
| Top and partner | $m_0+X$ | 0 | $X^2$ | $-12$ |
| Two other fermions | $m_0+X$ | $m_0$ | $X^2$ | $-12$ |
| Mixed triplets | $a$ | $k$ | $-B$ | 6 |

The omitted sectors have constant masses or are zero along this tree valley in the specified approximation. The heavy colour orientations remain strictly stable at tree level for $a,k>0$, $|\ell|<a+k$. This test does not bound quantum corrections in directions orthogonal to the valley.

## 2. A single point tests the whole valley

Define $W(z)=U(z)/z^2$ for $z>0$. If
$$
 B\ge0,\qquad r^{-4}\le\min(1,L/D),\qquad
                  12 y_t^4>6w^2+3L^2,                          \tag{2}
$$
then **$W$ is strictly decreasing**. Thus the endpoints are lowest along the neutral valley exactly when $W(1/4)\ge0$. If $W(1/4)<0$, the equal-share orientation is strictly lowest, since the negative value is also multiplied by the largest $z^2$.

For a proof write
$$
 \frac{\log(1+\omega z)-\omega z}{z^2}
       =-\omega^2\int_0^1\frac{v\,dv}{1+v\omega z}.
$$
The last two rows of the table have nonpositive derivatives after including their signs. To compare the three rows with a massless leg put $J=j/d$ and $s=J z/d$. The logarithmic derivative $d/d\log z$ of $\mathcal V/z^2$ is
$$
 \frac{J^2}{32\pi^2}\,G(s),\qquad
 G(s)=\int_0^1 v\,dv\int_0^\infty
        \frac{du}{(1+u)^2(1+x)(1+2x)},\qquad x(1+x)=vsu .
$$
This follows by taking $p=dx$ in (1), differentiating and changing variable from $x$ to $u$. The function $G$ is positive and decreasing, with limit $1/2$ at zero. The top has $J=y_t^2$ and the smallest $s$ by (2). Its negative derivative outweighs both positive vector terms. Moreover $W(z)$ tends to positive infinity logarithmically at the endpoint in this fixed-order calculation. Statements at exponentially small fields would require running the couplings. The comparisons at $z=1/4,0.04,0.01$ do not require extrapolating a small-$z$ Taylor polynomial across the valley.

**Coexistence.** Take $r=\sqrt2$, $a=k=0.75$ as in the earlier heavier example. At fixed running inputs the last row becomes strictly more negative at any $z>0$ as $|\ell|$ increases from zero. The equation $W(1/4)=0$ therefore fixes at most one positive mixing. The two sides of the transition have different values of the gauge-invariant $z$. At equality there is a barrier at every $0<z<1/4$.

## 3. A split spectrum with the same quartic

The sign of $B$ is invisible in the one-loop quartic, which is proportional to $-B^2$. The finite potential resolves it. Let $W_C$ denote the contribution to $W$ from the mixed triplets, $\lambda_C=W_C(0)$ its continuous limit and $W_0=W-W_C$. For $B>0$, $W_C(z)\le\lambda_C$. For $B<0$ a useful converse to large suppression is
$$
 -W_C(z)\ \ge\ \frac{|\lambda_C|}{1+|B|z/(5ak)} .               \tag{3}
$$

To prove this, set $P=(p+a)(p+k)$ and $I_n=\int_0^\infty p\,dp/P^n$. The quartic limit is $-6B^2 I_2/(64\pi^2)$. The ratio $W_C(z)/\lambda_C$ averages $1/(1+v|B|z/P)$ against the product of $2v\,dv$ and $p\,dp/(P^2 I_2)$. Jensen bounds it below by $1/[1+(2/3)|B|z I_3/I_2]$. In fact $ak I_3/I_2\le3/10$. For $A=(a+k)/2$ and $h=(a-k)^2/(a+k)^2$, substitution $x=A/(A+p)$ gives
$$
 A^2 I_2=\sum_{n\ge0}\frac{h^n}{2(2n+3)},\qquad
 A^2 ak I_3=\sum_{n\ge0}\frac{3h^n}{4(2n+3)(2n+5)}.
$$
Compare coefficients. Equality in the integral ratio requires $a=k$.

At fixed $a=0.75$ varying $k$ has zero projected gauge coefficient. Thus the fitted $\lambda_C$ and $W_0$ stay fixed for any alternative $k,\ell$ that fits both matching conditions. If the heavier to lighter **mass** ratio is $s\ge1$, the negative-$B$ branch has $|B|/(ak)\le(s-1/s)^2$. Equations (1) and (3) will exclude absolute neutral stability at the central inputs for **every such fit with $s\le34$**. Very large mass splits would also call for threshold resummation. A change of $a$ or of the top sector requires a new comparison.

## 4. Rematching and observables

Use the [reference inputs and running](common-scale.md#5-numerical-comparison), with $M_t=172.57$, $M_W=80.369$, $M_h=125.20$ in GeV and $\alpha_s(M_Z)=0.1180$. Use $Q_{\rm em}=T_3+Y$ and the interpolated pole-mass convention of that calculation. The trajectory uses two-loop running in the top approximation plus a pure three-loop colour term. Solve the one-loop gauge match first at scale $V$, keeping $r=\sqrt2$. For the heavy example it gives $V=1.09904\times10^{14}$ GeV and requires $\lambda_C=-0.00886249$.

| $z$ | $W_0(z)$ | $W_C(z)$, equal masses fitted to $M_h$ | $U(z)$, same fit |
|---:|---:|---:|---:|
| $1/4$ | 0.00147483 | −0.01092641 | −0.000590724 |
| 0.04 | 0.00210409 | −0.00909687 | −0.000011188 |
| 0.01 | 0.00257613 | −0.00891904 | −0.000000634 |

For example at $z=0.01$ the condition $W(z)\ge0$ requires $|B|/(ak)>1220$ on the negative-$B$ branch, while $(34-1/34)^2<1155$. The positive branch fails directly. In the equal-mass fit the normalized [hard emission strength](colour-current.md#1-which-coupling-enters-a-physical-current) is 1.61960, compared with at most 0.63863 for neutral stability at these inputs.

Next release the Higgs pole input and solve the gauge and quartic matches again for each trial mass. At coexistence add $W(1/4)=0$. On this branch the result is $|\ell|=0.836431$, hard emission strength $0.63854$ and $M_h=127.46565$ GeV. Zero mixing gives $127.86879$ GeV. These are endpoint solutions, conditional on the specified spectrum and matching prescription. The coexistence assumption fixes the remaining mixing by an additional equation. No geometric principle imposing that assumption is known here. Without it the heavy family still has a free mixing. This is a retrospective test.

For the coexistence solution, half differences for shifts of $0.29$ GeV in $M_t$, $0.0009$ in $\alpha_s$ and $0.0133$ GeV in $M_W$ are $+0.555,-0.644,+0.011$ GeV in $M_h$. Including twice the product of the first two signed shifts times their unknown correlation gives errors $1.198,0.850,0.090$ GeV at correlations $-1,0,+1$. These exclude experimental uncertainty on the comparison Higgs mass. Using matching scales $V/2$ and $2V$ gives $127.440$ and $127.498$ GeV. These variations leave finite two-loop thresholds, vacuum lifting away from the neutral direction and the pole conversion as separate sources of uncertainty.

## 5. A wall and a tunnelling test

With the tree kinetic term $V^2(\partial\theta)^2$, the planar wall between the endpoint and the equal-share vacuum at coexistence has restricted tension
$$
 \frac{\sigma}{V^3}=2\int_0^{\pi/4}\sqrt{U(z(\theta))}\,d\theta
                 \simeq 0.00199817 .
$$
This follows by completing the square in the one-dimensional energy. It is the constrained value on the neutral arc. The equality solution obeys $d\theta/dx=V\sqrt U$.

For the **central fit** use the dimensionless radius in units $V^{-1}$ and canonical dimensionless field $\phi=\sqrt2\,\theta$. Consider continuous paths of radial four-dimensional configurations in this reduced model from zero to any negative Euclidean action, keeping the angle in $[0,\pi/4]$. Take the infimum of the maximum action along each path. Write
$$
 K=\int|\nabla\phi|^2,\quad J=\int\phi^4,\qquad
 P=\int U,\qquad S=K/2+P .
$$
Use decaying finite-action radial tests and their limits with continuous $K,P$. For such paths, $-U\le\lambda\phi^4/4$ if
$$
 \lambda\ge\sup_{0<\theta\le\pi/4}
        [-W(z(\theta))]_+\left(\frac{\sin 2\theta}{2\theta}\right)^4.
 \tag{4}
$$
Then the minimax satisfies $S_*\ge8\pi^2/(3\lambda)$.

Indeed $K^2\ge(32\pi^2/3)J$. For a direct proof use $\tau=\log r$ and $f=r\phi$, so $K/(2\pi^2)=\int(f'^2+f^2)$ and $J/(2\pi^2)=\int f^4$. With $M=\sup|f|$ a nonzero test obeys
$$
 \int(f'^2+f^2)\ \ge\ M^{-2}\int f^4+
        4\int_0^M x\sqrt{1-x^2/M^2}\,dx
   =M^{-2}\int f^4+\tfrac43M^2 .
$$
Apply the square inequality to $|f'|$ and $|f|\sqrt{1-f^2/M^2}$ on the ascent and descent. The arithmetic-geometric mean inequality finishes the proof. Thus $K+4P>0$ for small positive $K$, while $S<0$ implies $K+4P<0$. At an intervening nonzero crossing $K=-4P\le\lambda J$, so $S=K/4\ge8\pi^2/(3\lambda)$.

For an upper bound take the path $\theta=\theta_0/(1+r^2/R^2)$ with $\theta_0=0.3$ and vary $R$ from zero. The action is
$$
 \frac{4\pi^2}3\theta_0^2R^2+\pi^2\theta_0^4 R^4 I,\qquad
 I=\int_0^1 x(1-x)\left(\frac{\sin(2\theta_0 x)}{2\theta_0 x}\right)^4
             W(z(\theta_0 x))\,dx .
$$
Here $I<0$, giving $S_*\le -4\pi^2/(9I)$.

**Numerical enclosure.** Freeze $w,D,L,y_t^2,B$ at the decimal values in [the interval calculation](code/closer/action_bounds.py), $a=k=0.75$, $r=\sqrt2$. This fixes the one-loop function without assigning interval precision to the running. On 256 equal angular cells use the right endpoint for $-W$ in (4) and the left for the positive decreasing sine ratio. For $I$ use 1024 cells, the left endpoint for $W$ and the endpoint of the sine ratio that maximizes the signed product. Integrate $x(1-x)$ exactly.

On $0<x<10^{-5}$ use $W\le 1+\log(1/x)$. To verify this generous bound drop the negative terms. For the light top pair scale $p=d t$ in (1) and put $s=z/4$. The positive integral after dividing by $z^2$ and extracting $12y_t^4/(32\pi^2)$ is bounded by $1+\tfrac12\log(2/s)$. Below $t=s$ bound $q-\log(1+q)$ by $q=s/[t(1+t)]$. Above it use $q^2/2$. Also $s\ge(\theta_0 x/\pi)^2$. The other top pair contributes at most $12(4y_t^4)^2/[64\pi^2\cdot6(2y_t^2)^2]$ using the smaller mass in both denominators. With $y_t^2<0.21$ these bounds suffice.

Directed intervals give **$4172<S_*<4295$**. This encloses a radial variational barrier in the specified one-field action. It gives no prefactor or decay rate. Paths leaving the valley, running at small field, finite electroweak masses, higher derivatives, gravity and thermal histories are outside the enclosure. In particular it cannot exclude a faster decay through other fields.

## Reproduction

From [the matching code directory](code/closer/) with Python, NumPy, SciPy and mpmath run

~~~
OPENBLAS_NUM_THREADS=1 python3 -B valley.py
python3 -B action_bounds.py
~~~

[The rematching script](code/closer/valley.py) uses the existing gauge and pole conventions. The interval calculation is independent of the differential equation solver and uses only mpmath.
