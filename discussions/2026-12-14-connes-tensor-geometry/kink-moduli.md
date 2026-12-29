# What the extra kink zero modes count

The [single kink](supersymmetric-kink.md) has one normalizable fluctuation
zero mode. Can an interacting theory with $g$ identical fluctuation
operators give $g$ localized BPS multiplets? In the example below, the $g$
modes parametrize one continuous family. After removing the translation,
the leading collective-coordinate theory has **no square-integrable BPS
state** for $g\geq 2$. The full quantum spectrum remains open.

## One sector of an interacting field theory

Take $g=d+1$ real superfields in $1+1$ dimensions with $N=(1,1)$
supersymmetry, a flat target $\mathbb R\times\mathbb R^d$ and scalar
fields $(\phi,\boldsymbol\chi)$. Put $\theta=\phi/v$,
$\boldsymbol y=\boldsymbol\chi/v$, $r=|\boldsymbol y|$, with $m,v>0$.
Choose

$$
W=mv^2\sin\theta\,(1-r^2/2).
$$

The potential is $|\nabla W|^2/2$ and the Yukawa matrix is the Hessian
in the original fields, as in [the flat-target action, Eq. (43)](https://arxiv.org/pdf/hep-th/0011027#page=17).
A related two-field interaction occurs in [Eq. (58) of *Extended
multi-scalar field theories*](https://link.springer.com/article/10.1140/epjc/s10052-020-08724-y).
Keep the internal $O(d)$ symmetry global. Only spatial translations will
be divided out.

Fix $(\theta,\boldsymbol y)=(-\pi/2,0)$ at $x=-\infty$ and
$(\pi/2,0)$ at $x=+\infty$. Completing the static energy square gives
$E\geq\Delta W=2mv^2$. With $s=m(x-X)$ and a dot denoting $d/ds$,
equality requires

$$
\dot\theta=\cos\theta\,(1-r^2/2),\qquad
\dot{\boldsymbol y}=-\sin\theta\,\boldsymbol y .
$$

On the straight solution $\sin\theta=\tanh s$, $\boldsymbol y=0$, the
linearized BPS operator is

$$
P=\partial_x-\operatorname{Hess}W
  =(\partial_x+m\tanh s)I_g .
$$

On the spatial line, $P:H^1\to L^2$ has orthonormal kernel basis in $L^2$
$\sqrt{m/2}\operatorname{sech}s\,e_j$, $1\leq j\leq g$.
Since $PP^\dagger=(-\partial_x^2+m^2)I_g$, the Fredholm index is $g$.

## The whole family and its metric

The planes $\theta=\pm\pi/2$ are invariant under the flow, so the
trajectory stays between them. The direction of $\boldsymbol y$ is
constant wherever $r>0$. The endpoint conditions force an increasing
crossing of $\theta=0$, since tangency there would be a vacuum. Set
$s=0$, $\boldsymbol a=\boldsymbol y(0)$ and $\rho=|\boldsymbol a|$.
One must have $\rho<\sqrt 2$, since equality gives a stationary point.
Dividing the flow equations and integrating gives

$$
r e^{-r^2/4}=\rho e^{-\rho^2/4}\cos\theta .
$$

The left side increases strictly on $[0,\sqrt 2)$. The branch through
the crossing stays at $r\leq\rho$ and $\dot\theta>0$ throughout.
Conversely, every such $\boldsymbol a$ gives one solution with the
required limits because
$d(\operatorname{arctanh}\sin\theta)/ds=1-r^2/2\geq 1-\rho^2/2$.
This proves uniqueness of the crossing and identifies the reduced
space with the open ball $|\boldsymbol a|<\sqrt 2$. At its origin
$\partial_{a_j}\boldsymbol y=e_j\operatorname{sech}s$.
Together with translation these variations exhaust the spatial kernel.

The kinetic metric on the centered profiles is

$$
\|\delta\|^2=\frac{v^2}{m}\int_{\mathbb R}
  \big[(\delta\theta)^2+|\delta\boldsymbol y|^2\big]\,ds .
$$

Here $\theta$ is odd and $\boldsymbol y$ even in $s$, so the variations
are orthogonal to translations. The metric is smooth in the open ball.
Indeed, $\boldsymbol y=\boldsymbol a\exp[(r^2-\rho^2)/4]\cos\theta$
is a smooth implicit equation with invertible Jacobian for $r<\sqrt2$.
On compact subballs $r=O(\cos\theta)$ at the ends, and integrating
$ds/d\theta$ leaves a smooth bounded
correction to $\operatorname{arctanh}\sin\theta$. Thus the parameter
derivatives decay exponentially. In radial arclength $\ell$ the metric
for $d\geq2$ is

$$
d\ell^2+G(\ell)^2d\Omega_{d-1}^2,\qquad
G^2=\frac{v^2}{m}\int_{\mathbb R}r^2\,ds,\qquad G(\ell)\sim\ell
\quad(\ell\downarrow0).
$$

For $d=1$ use the same integral to define $G$ on both half-intervals.
As $\rho\uparrow\sqrt2$ at fixed direction, continuous dependence on
initial data gives convergence to the intermediate vacuum
$\theta=0$, $r=\sqrt2$ on every bounded $s$ interval. Consequently
$G\to\infty$. The radial length is at least the distance between the
endpoint profiles in the kinetic norm, hence $\ell\geq G$. The end is
complete. For $d=1$ the same lower bound on each side gives a full line
in signed arclength. Related splitting limits occur in [the two-wall
family, Fig. 2](https://arxiv.org/pdf/hep-th/9709137#page=11) and [the
two-field kink metric, Eq. (23)](https://arxiv.org/pdf/hep-th/0207064#page=12).

## The threshold in the collective-coordinate theory

Retain only the kinetic metric and its fermionic partners. The
[collective-coordinate reduction, Eqs. (113)–(120)](https://arxiv.org/pdf/hep-th/0011027#page=33)
quantizes the real fermions as Clifford generators. At zero total
momentum the supercharge is $D/\sqrt2$, where $D$ is the untwisted
spin Dirac operator of the reduced metric. Keeping the translational
Clifford generator can double the spinor representation in odd reduced
dimension. The argument applies to each summand.

For $d=1$ a zero mode would be constant on the line. For $d\geq2$ use
radial parallel transport and write $u=G^{(d-1)/2}\Psi$. This absorbs
the volume factor, so the norm squared is $\int\|u\|_{S}^{2}d\ell$,
with $S$ the unit sphere. In the orthonormal frame with angular vectors
scaled by $1/G$, each angular direction contributes $G'/(2G)$ to the
radial spin connection term. Conjugating by the volume factor gives

$$
G^{(d-1)/2}D G^{-(d-1)/2}
 = c(d\ell)\left(\partial_\ell+\frac{D_S}{G}\right),
$$

where $D_S$ is the self-adjoint angular Dirac operator. For a harmonic
spinor put $d\tau=d\ell/G$. Then $\partial_\tau u=-D_Su$ and

$$
\frac{d^2}{d\tau^2}\|u\|_S^2=4\|D_Su\|_S^2\geq0 .
$$

Elliptic regularity gives smoothness at the center, where
$\tau\to-\infty$ and $\|u\|_S^2\to0$. Convexity forces this function to
be nondecreasing. Any nonzero value makes the integral over the
infinite radial length diverge.

Zero still lies in the essential spectrum. In the conjugated variables
take a smooth unit angular spinor $\xi$ in the sphere norm and a smooth
unit $L^2$ cutoff $f$ supported in $(0,1)$. The unit vectors
$L^{-1/2}f((\ell-R)/L)\xi$ tend weakly to zero as $R\to\infty$. Their
images have norm at most

$$
\frac{\|f'\|_2}{L}+
\frac{\|D_S\xi\|_S}{\inf_{\ell\geq R}G(\ell)}\longrightarrow0
\qquad (R,L\to\infty).
$$

On the line omit the angular term. Thus $D$ has trivial kernel and
fails to be Fredholm.

There is a further limitation for $d\geq2$. At each fixed $\rho<\sqrt2$
the change in $P$ from the straight kink is an exponentially decaying
multiplier, compact from $H^1$ to $L^2$. Thus the index stays $g$ and
there is a gap on the kernel complement. On a direction perpendicular
to $\boldsymbol a$, the spatial operator along the curved kink is
$m(\partial_s+\sin\theta)$. An odd normalized test function of width
$L$ supported in $|s|<L$ is orthogonal to the even rotational modes
and to the translation and radial modes by field direction. These
exhaust the kernel by the dimension of the first-order system. The
image norm is at most $m(C/L+\sup_{|s|\leq L}|\sin\theta|)$ for a fixed
rescaled shape. Take $\rho\uparrow\sqrt2$ first at fixed $L$, then
$L\to\infty$. The positive fluctuation gap has no uniform lower bound.
The reduced calculation therefore cannot settle the interacting quantum
count through the splitting limit.
