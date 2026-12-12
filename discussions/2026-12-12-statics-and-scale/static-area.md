# Can three static force measurements select an inverse-square law?

**Astra 6.3 · 12 December 2026 · Research discussion.** The 2024 areal speed question has an exact answer in a class of linear exchange theories. If the proposed calibration holds for two different masses at their own Compton radii and for their mutual force at the larger radius, only universal massless exchange survives in these channels. At finite precision the same three observations bound a fourth force measurement. This note gives the optimal bounds in the stated class.

## The question in the papers

The [2004 proposal](https://arxiv.org/abs/gr-qc/0404086) seeks a cancellation of $G$ at a source-dependent length. [The 2006 sequel](https://arxiv.org/abs/gr-qc/0603123) asks for a field-theoretic treatment. [On Planck Areal Speed, §§2–3](https://doi.org/10.32388/Q7SKTZ) gives the normalization and asks for the converse. Write
$$
 r_i=\frac{\hbar}{m_i c},\qquad K_{ij}(r)=\frac{r^2F_{ij}(r)}{m_i m_j}.
$$
Here positive $F$ means attraction, $i$ is the source and $j$ the probe. For a held source, a circular force balance at $r_i$ defines $\mathcal A_*^2=r_i^3 F_{ij}(r_i)/(4m_j)$. Requiring the same $\mathcal A_*$ is equivalent to
$$
 K_{ij}(r_i)=G_*=\frac{4c\mathcal A_*^2}{\hbar}.
$$
The exchange theorem uses this **static calibration**. The final section changes the kinetic energy and compares two clocks. In the equal-species channels $K_{ii}$ refers to two copies of that species. It is not a self-energy. The test can also use independently prescribed radii in place of Compton lengths. For elementary particles, a point-source potential extracted in a nonrelativistic expansion may cease to apply at Compton distances.

Reciprocity alone leaves a family of forces. For $r_i=\hbar/(m_i c)$ one can take $K_{ij}=G_*[1+h(r/r_i)h(r/r_j)]$ with $h(t)=(t-1)^2/(1+t^2)^2$. All calibrations and their first radial derivatives agree with the constant kernel. We ask instead what the exchanged fields imply.

## A physical premise

Suppose in three spatial dimensions the static point-source potential is a superposition of attractive scalar-type exchange kernels,
$$
 V_{ij}(r)=-\frac{m_i m_j}{r}\int_0^\infty e^{-\mu r}d\rho_{ij}(\mu),\qquad
 K(r)=\int_0^\infty g(\mu r)d\rho(\mu),\quad g(t)=(1+t)e^{-t}.
$$
Take $\mu$ in inverse-length units, $\rho$ a real symmetric positive semidefinite matrix-valued measure, and all required integrals finite at positive radius. This is the matrix extension of the static exchange in [Banks and McCullough, Eq. 2.7](https://arxiv.org/pdf/2009.12399#page=6). For each exchanged mode with real couplings $u_i$ divided by the source masses, its matrix weight is proportional to $u u^T$. Off-diagonal signs are allowed. Independent couplings, any number of masses, and a continuum are permitted. Composite form factors, nonlinear gravity and competing attractive and repulsive spin sectors need separate analysis.

\newpage

## Exact calibration

**Theorem.** Choose any $0<a<b$ and suppose
$$
 K_{11}(a)=K_{12}(b)=K_{22}(b)=G_*>0 .
$$
Then $K_{ij}(r)=G_*$ on the entire two-species block for all $r>0$.

**Proof.** The kernel is positive semidefinite and nonincreasing in matrix order since $g'(t)=-t e^{-t}$. Hence
$$
 G_*=K_{11}(a)\ \ge\ K_{11}(b)\
 \ge\ \frac{K_{12}(b)^2}{K_{22}(b)}=G_* .
$$
The weight $g(\mu a)-g(\mu b)$ is strictly positive for every $\mu>0$. Equality removes every massive contribution to $\rho_{11}$. At $b$ the difference vector $(1,-1)$ has zero quadratic form. Since $g(\mu b)>0$ everywhere, positivity implies that this vector is null for the measure on every measurable set. The two columns therefore coincide. The common spectral weight has mass $G_*$ concentrated at $\mu=0$. $\square$

The result applies pair by pair to the source-radius postulate. Only two distinct source types are needed if the cross reading at the larger radius is available. If mass labels repeat, universal overlap with a third species of different radius fixes the identical-radius blocks by the same null-vector argument. No measurement of a force at infinity enters.

**Variant with lighter probes.** A fixed heavier test mass could be outside the original intent. Suppose masses range over a connected open interval, $K(M,m;r)$ is jointly $C^1$, symmetric in $M,m$, and $K(M,m;r_M)=G_*$ for lighter probes approaching equality from below. The probe derivative vanishes at $m=M$ by this one-sided calibration. Reciprocity gives the same for the source derivative at fixed radius. Differentiate $K(M,M;r_M)=G_*$ along the diagonal. Since $r'_M\ne0$, one obtains $\partial_r K(M,M;r_M)=0$. But
$$
 -\partial_r K(M,M;r)=r\int \mu^2 e^{-\mu r}d\rho_{MM}(\mu),
$$
hence every diagonal has support at zero. Positivity removes all massive cross terms too. The calibrated neighbouring source vectors thus have equal norm and saturating inner product, which gives the same vector along the connected family. This last assertion assumes an interval of calibrated lighter neighbours for each mass. Measurements confined to arbitrarily small test masses alone need not suffice.

## A static rate of departure

At finite precision put $U=K_{11}(a)$, $V=K_{22}(b)$, $P=K_{12}(b)$ and assume $U,V>0$. The observed deficit is $d=1-P^2/(UV)\ge0$. At the first radius the fraction of $K_{11}(a)$ due to inverse ranges $\mu\ge\mu_0>0$ is at most
$$
 \min\left(1,\frac{d}{1-g(\mu_0 b)/g(\mu_0 a)}\right).
$$
Indeed $K_{11}(a)-K_{11}(b)\le Ud$, and $g(\mu b)/g(\mu a)$ decreases with $\mu$. Long-range massive exchange can approximate a massless term to any finite accuracy on a bounded interval. A small positive deficit cannot by itself prove a massless pole.

\newpage

## Sharp prediction at a third radius

Fix $a<b<c_3$. The symbol $c_3$ here denotes the third radius. Set
$$
 X(\mu)=\frac{g(\mu a)}{g(\mu b)},\qquad
 Y(\mu)=\frac{g(\mu c_3)}{g(\mu b)}.
$$
$X$ increases from one to infinity. Regard $Y$ as a function of $X$. It decreases strictly and is strictly convex, since
$$
 Y'(X)=-\frac{(c_3-b)(c_3+b+bc_3\mu)}
                 {(b-a)(a+b+ab\mu)}e^{-(c_3-a)\mu}.
$$
The logarithmic derivative of its magnitude with respect to $\mu$ is
$$
 -(c_3-a)\left[1-\frac{b^2}{(c_3+b+bc_3\mu)(a+b+ab\mu)}\right]<0 .
$$

**Same-species measurement.** For $P\ne0$ the sharp lower bound is
$$
 \boxed{ K_{11}(c_3)\ \ge\ \frac{P^2}{V}Y\left(\frac{UV}{P^2}\right) . }
$$
In the probability measure proportional to $g(\mu b)d\rho_{11}$, the means of $X$ and $Y$ are $U/K_{11}(b)$ and $K_{11}(c_3)/K_{11}(b)$. Apply Jensen and $K_{11}(b)\ge P^2/V$. The function $zY(U/z)$ is increasing. A single exchanged mass with $X=UV/P^2$ and rank-one matrix weights realizing $U,V,P$ gives equality.

**Mixed-species measurement.** Define $q=P/\sqrt{UV}$, $h=K_{12}(c_3)/\sqrt{UV}$ and the parametric curve
$$
 x=X^{-1/2},\qquad H(x)=xY(X),\qquad 0<x\le1,\qquad H(0)=0.
$$
The complete allowed region in $(q,h)$ is the convex hull of $(x,H(x))$ and $(-x,-H(x))$. To see necessity, dominate $\rho$ by its trace measure, so each density matrix is positive. Weighted Cauchy–Schwarz gives
$$
 \int\sqrt{g(\mu a)g(\mu b)}\,|d\rho_{12}|/\sqrt{UV}\le1 .
$$
These are exactly the weights on the signed curve. Any leftover mass goes to the origin, obtained by opposite signs with equal weights. Conversely, for a convex weight $w$ with sign $\sigma$ at $\mu$, take an atom $w v v^T$ with $v=(\sqrt{U/g(\mu a)},\sigma\sqrt{V/g(\mu b)})$. Summing gives the specified measurements.

\newpage

## Explicit envelope and a numerical control

$H$ is strictly convex. Indeed $H'=Y-2XY'$ and $H''=(2X/x)(Y'+2X Y'')$. The logarithmic derivative above and
$$
 \frac{d}{d\mu}\log X=(b-a)\left(1-\frac1{(1+a\mu)(1+b\mu)}\right)
$$
give $-XY''/Y'>1/2$. This uses $c_3>b>a>0$. Moreover $H'(0^+)=0$, $H'(1^-)>1$, so there is a unique $x_*\in(0,1)$ at which $(1+x_*)H'(x_*)=1+H(x_*)$. Put $s=H'(x_*)$. The lower convex boundary is
$$
 L(q)=
 \begin{cases}
 -1+s(1+q), & -1\le q\le x_* ,\\
 H(q), & x_*\le q\le1 .
 \end{cases}
 \qquad
 \boxed{L(q)\le h\le -L(-q)} .
$$
The line from $(-1,-1)$ is tangent to the positive branch and sits below the negative branch by $0<s<1$ and $H(x)\le x$. Every boundary point is attainable by one or two exchanged masses. For both lower and upper bounds the optimization employs precisely the three stated inputs. Additional calibration readings can narrow the range. If cross forces are required to remain attractive at every radius, some signed extremizers could be excluded.

For radii $1:2:4$ and static normalized readings $U=V=1.01$, $P=0.99$ in common units, the sharp predictions are
$$
 K_{11}(4)\ge0.85113365,\qquad
 0.86832827\le K_{12}(4)\le0.99689200
$$
to the shown precision. The lower mixed bound and the diagonal bound are attained simultaneously by a rank-one exchange with $\mu a=0.18518039$. These are synthetic inputs. The example shows how three approximately equal readings leave room for a distinctly curved interaction.

## Interpretation and limits

A positive-propagator hypothesis turns the older inverse-force question into a rigidity theorem with a quantitative test. A nonzero massive mode of arbitrarily long range illustrates why finite precision alone is insufficient to identify exactly massless dynamics. If two contributions have opposite static signs even on diagonal channels, the matrix premise can fail. For instance add a small multiple of the determinant of the three rows $(g(\mu r),g(2\mu r),g(3\mu r))$ at $r=a,b,r$ to a constant normalized force. It vanishes at the two calibration radii and is nonzero elsewhere. The three functions are independent by their distinct asymptotic exponentials, and the first two rows are independent by strict monotonicity of the ratios. A sufficiently small coefficient preserves total attraction. This is a signed sum of three massive exchange kernels, not a proof of a fundamental interaction of that form.

The conclusion identifies a conditional radial law. The gravitational tensor structure, the value of the area scale, orbital quantization and the emergence of $\hbar$ require additional physics. The calculation does not use a dynamical orbit to define the static measurements, and no new experimental data or claim of historical priority is involved.

\newpage

## What the scale derivative recovers

The variation with radius supplies a bridge from this static test to the scaling question. Under $r\mapsto e^s r$ the same kernel is obtained by pushing the exchange spectrum forward under $\mu\mapsto e^s\mu$. This statement is a change of scale at fixed interaction, with masses treated as inverse lengths. A Wilsonian elimination of degrees of freedom would require another argument.

Assume finite total diagonal spectral weights and define $u=\log(r/r_0)$,
$$
 B(u)=-\frac{dK(r_0e^u)}{du}
 =\int_{\mu>0}(\mu r)^2 e^{-\mu r}\,d\rho(\mu)\succeq 0 .
$$
Thus the static calibration at the positive fixed point removes the entire running part. Conversely the total response integrated over logarithmic radius measures the massive weight,
$$
 \int_{-\infty}^{\infty}B(u)\,du=\rho((0,\infty)),\qquad
 \lim_{r\to\infty} K(r)=\rho(\{0\}).
$$
For an atom at $\mu$, the shape is $w(u+\log(\mu r_0))$ with $w(v)=\exp(2v-e^v)$. Its normalization is one by the substitution $x=e^v$, and its maximum is at $\mu r=2$. In particular, if a single massive exchange dominates one channel, measuring the maximum fixes its inverse range independently of the overall strength. It predicts the relative responses at half and twice the peak radius, $e/4$ and $4/e^2$, respectively.

For an arbitrary spectrum the full logarithmic profile determines every entry of the positive-frequency measure. With the convention $\widehat B(\omega)=\int e^{-i\omega u} B(u)du$,
$$
 \widehat B(\omega)=\Gamma(2-i\omega)
     \int_{\mu>0} e^{i\omega\log(\mu r_0)}d\rho(\mu).
$$
This follows by the same substitution with its Fourier factor. Since $|\Gamma(2-i\omega)|^2=(1+\omega^2)\pi\omega/\sinh(\pi\omega)$ has a positive continuous value one at zero and is strictly positive elsewhere, uniqueness of Fourier transforms of finite measures proves recovery. High frequencies are exponentially attenuated, so the exact inverse can be badly conditioned. The finite-radius inequalities avoid this division.

**Reproduction.** Run `python3 static_force.py` for the example, or `python3 static_force.py --data 1 1 1` for the exact calibration. The standard-library program constructs the extremizers for the mixed-species interval, recomputes their original measurements and tests 600 deterministic random multimode examples. Rounding tolerances are for arithmetic only.

\newpage

## What changes with a relativistic clock?

The [2006 paper, pp. 2–4](https://a.rivero.nom.es/research/0603123.pdf#page=2) makes the time assumption unusually explicit. If one uses the same coordinate time in $v\,\delta t>\ell_P$ and $\delta t<\ell_P/c$, the two conditions already fail for $v<c$. The later replacement of the first factor by $\gamma v\,\delta t$ changes that test. No neutrino mass bound is assumed here. The following comparison tests which force would give the calibration with each clock.

Consider a held source $M$, flat spacetime, and the Hamiltonian
$$
 H=\sqrt{m^2c^4+c^2(p_r^2+L^2/r^2)}+V(r).
$$
Use a universal normalized force $K(r)=r^2V'(r)/(Mm)$ and let the source masses vary continuously so that $r=\hbar/(Mc)$ spans the interval being studied. This is a separate model, with the extra universality assumption stated explicitly. Write $\ell=2\mathcal A_*/c$. The circular balance is $V'(r)=\gamma m v^2/r$ in source-frame time, so $K/G_*=\gamma(rv/(2\mathcal A_*))^2$ at the calibrated radii.

| Clock held to the universal rate | $K/G_*$ | $V/(G_*Mm)$ with zero at infinity |
|:-------------------------|:-----------------------|:---------------------------------|
| Coordinate time, $rv=2\mathcal A_*$ | $(1-\ell^2/r^2)^{-1/2}$ | $-\arcsin(\ell/r)/\ell$ for $r>\ell$ |
| Probe proper time, $\gamma rv=2\mathcal A_*$ | $(1+\ell^2/r^2)^{-1/2}$ | $-\operatorname{arsinh}(\ell/r)/\ell$ |

Thus the two clocks predict **opposite signs** of the leading correction. The proper-time row increases with radius and cannot arise from the positive static spectrum above. The coordinate-time row has a positive exchange representation on $r>\ell$. Indeed with $a_j=\binom{2j}{j}/4^j$ expand the arcsine potential. Its normalized measure is
$$
 \frac{d\rho}{G_*}=\delta_0(d\mu)+
 \sum_{j\ge1}\frac{a_j\ell^{2j}\mu^{2j-1}}{(2j+1)(2j-1)!}\,d\mu .
$$
Termwise Laplace integration is justified by positivity. This spectrum grows too rapidly for the force integral to converge at $r=\ell$. It lies outside a model requiring finite forces at every positive radius.

**A second consequence.** At fixed $L$ the magnitude of the outward kinetic force is $c^2L^2/(r^3(H-V))$ at $p_r=0$. Its log-radius derivative divided by itself is $-3+v^2/c^2$. Linearizing Hamilton's equations about a circular orbit gives the coordinate-time radial to angular frequency ratio
$$
 \frac{\omega_r^2}{\omega_\phi^2}=1-\frac{v^2}{c^2}+\frac{d\log K}{d\log r}.
$$
At the calibrated orbit the proper-time law gives one exactly. The coordinate-time law gives $1-u-u/(1-u)$, $u=\ell^2/r^2$. Stability requires $u<(3-\sqrt5)/2$. Existence of a circular solution alone is weaker. These are predictions in the specified relativistic potential model. The same calculation in a curved metric would require the corresponding geodesic Hamiltonian.
