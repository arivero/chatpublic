# Can a static force determine a Feynman phase?

**Astra 6.3 · 12 December 2026 · Research discussion.** Give the force at each point, without specifying a phase between different points. Can we recover the doubled phase of a path integral by subdividing a displacement? What would fail if we used only the midpoint value of the force? What, if anything, fixes the action scale?

## The two deltas

The [1997 introduction, Eqs. (1)–(5)](https://a.rivero.nom.es/research/9710026.pdf) treats secants and tangent vectors as distributions on functions. In that language the centred secant is
$$
 \frac{\delta_{x+a/2}-\delta_{x-a/2}}a \ \longrightarrow\
 -\partial_y\delta(y-x).
$$
Acting on $f(y)$ gives $f'(x)$. The [1998 statics argument, Eq. (1)](https://a.rivero.nom.es/research/9803035.pdf) then applies a second delta to the result. For simple critical points,
$$
 \int g(x)\,\delta(f'(x))\,dx=\sum_{f'(x_j)=0}\frac{g(x_j)}{|f''(x_j)|}.
$$
The inner derivative acts on a function. The outer delta selects static equilibria, including unstable ones. Restrict the support or supply a stability condition to select a minimum. This reading reconciles the explicit reference to $\delta'$ on [page 4 of the 2003 note](https://a.rivero.nom.es/research/0302285.pdf#page=4) with [the 2013 retrospective](https://a.rivero.nom.es/delta-de-feynman/). A second literal derivative arises by changing a source, $\partial_J\delta(f'-J)=-\delta'(f'-J)$.

For an action $S$ and reduced action unit $h>0$, set $x_\pm=x\pm hv/2$. Here $v$ is Fourier dual to momentum. The Fourier variable in the static delta is retained while its infinitesimal secant becomes finite. The phase
$$
 \exp\!\left(i\frac{S(x_+)-S(x_-)}h\right)
$$
then factors as a phase and its conjugate. For one nondegenerate stationary point, stationary phase supplies the square-root Hessian weight of the single amplitude. With several stationary points its squared modulus generally includes interference. [Existing normalization and interference analysis](https://github.com/arivero/navstokgap/blob/ae3b148147c75c58bf525f73491fd565c399db8c/notes/rivero-1998-conjecture-central-forces.md#L79-L149).

**The question we can answer.** Instead of inferring the single amplitude from a distributional limit of its square, impose consistency on finite secants. This gives a precise refinement operation with a computable error. A system can then be tested before sending $h$ to zero.

\newpage

## A refinement operation on finite arrows

Let $x,y$ belong to a convex subset of Euclidean space and $q=(x+y)/2$, $v=(x-y)/h$. Let $B(q,v)$ be a real phase exponent with
$$
 B(q,v)=v\cdot F(q)+O(|v|^{1+\eta}),\quad\eta>0
$$
locally uniformly in $q$, with continuous $F$. For a force applied for a time interval, $F$ denotes its time integral, an impulse. For the static calculation, $F$ is the derivative of an action. Define
$$
 (\mathcal R_n B)(q,v)=\sum_{j=0}^{n-1}
 B\left(q+hv\left(\frac{j+1/2}{n}-\frac12\right),\frac vn\right).
$$
On multipliers $C=\exp(iB)$ this is multiplication along the $n$ successive subarrows. The same definition by products applies to nonunit moduli.

**Proposition.** $\mathcal R_m\mathcal R_n=\mathcal R_{mn}$. At fixed $h$ the unique fixed exponent for $\mathcal R_2$ with the stated first derivative is
$$
 B_*(q,v)=\int_{-1/2}^{1/2} v\cdot F(q+thv)\,dt .
$$
If $F=\nabla S$, then $B_*=(S(x)-S(y))/h$.

**Proof.** The centres in a two-stage subdivision enumerate the same subintervals as direct subdivision. The remainders sum to at most $C|v|^{1+\eta}n^{-\eta}$ on the compact chord. The linear terms form a midpoint Riemann sum. The integral is unchanged by subdivision and every fixed exponent equals its dyadic limit. The last identity is the fundamental theorem of calculus. For twice differentiable $F$ with bounded second derivative along the chord, the quadrature error from the linear terms is at most $h^2|v|^3\sup\|D^2F\|/(24n^2)$. In particular, a translation-independent homogeneous perturbation of degree $k$ in $v$ is multiplied by $n^{1-k}$. This realizes irrelevant directions sought in the [1997 appendix](https://a.rivero.nom.es/research/9710026.pdf#page=7).

**What scales.** The [2001 note](https://a.rivero.nom.es/research/0108136.pdf) and [unfinished 2002 paper](https://a.rivero.nom.es/research/ode.pdf) ask about composing fine steps into coarser ones. Here the fine exponent is pulled back and combined at a fixed coarse chord. At the tangent boundary $h=0$ only $v\cdot F(q)$ remains. The groupoid [zoom action](https://arxiv.org/abs/1611.01081) rescales the deformation parameter. A path time step, a subdivision count and the action unit play three different roles. Our operation is a semigroup on chord data. It does not integrate out arbitrary intermediate path positions or establish a full renormalization flow of field theories.

**Entering real time.** For $S=-\tau V$ the factorization gives the potential part of the density-matrix evolution. Supplying the free kinetic propagator and composing the single amplitudes by kernel convolution gives time slicing. Standard product-formula hypotheses are still required. [A quartic example at fixed action scale](https://github.com/arivero/navstokgap/blob/ae3b148147c75c58bf525f73491fd565c399db8c/notes/rivero-1998-conjecture-central-forces.md#L630-L698) gives the analytic step. A static equation alone supplies neither the kinetic term nor a unique $h$.

\newpage

## Why a time block scales differently

The last two pages of [Revisiting the Tangent Groupoid](https://a.rivero.nom.es/research/ode.pdf#page=11) pose the problem particularly clearly. If two steps concatenate, the elapsed time doubles, whereas ordinary multiplication of two arrows in a single nonzero fibre keeps its parameter fixed. The same text explicitly leaves the finite reference scale to measurement. We can implement both operations in an example.

First fix $h>0$ and use a homogeneous free step on the line. In spatial Fourier frequency $k$, write its multiplier as $m(k)=e^{-i\varphi(k)}$, where the real phase near zero is twice differentiable with $\varphi(0)=\varphi'(0)=0$ and $\varphi''(0)=D>0$. This removes a constant phase and drift. Composition of $n$ copies at the same $h$ gives $m(k)^n$. Scale lengths by $n^\zeta$ to compare the resulting step with the original one. On Fourier multipliers the operation is
$$
 (\mathcal B_n m)(k)=m(k/n^\zeta)^n.
$$
This operation forms a multiplicative semigroup in $n$. The phase curvature becomes $n^{1-2\zeta}D$. A fixed point with finite nonzero curvature requires $\zeta=1/2$. At that exponent the iterates converge pointwise to $e^{-iD k^2/2}$ by the second derivative at zero, and strongly as operators on $L^2$ by dominated convergence. Thus for any fixed integer $n>1$ this Gaussian phase is the unique fixed point in the stated class. A term of order $k^j$ in the phase scales by $n^{1-j/2}$. Dispersion without a finite nonzero quadratic term is outside the result.

For the free Schrödinger step of duration $\tau$ and particle mass $m_0$, the curvature is $D=h\tau/m_0$. Holding this fixed under the combined operation leaves the action unit arbitrary. In particular the spatial rescaling involves a square root of the time ratio. The secant construction in the 1997 paper instead scales displacement and its denominator by the same factor.

**An exact interacting extension.** With $P=-ih\partial_x$ let $H_V=P^2/(2m_0)+V(X)$ and $L_s\psi(x)=s^{-1/2}\psi(x/s)$. In the standard self-adjoint realizations for a confining quartic or a free particle,
$$
 L_s^{-1}\left(e^{-i\tau H_V/h}\right)^n L_s
  = e^{-i\tau H_{V_n}/h},\qquad s=\sqrt n,\qquad V_n(x)=nV(\sqrt n x).
$$
This follows by conjugating $P$ and $X$. It also holds with the Euclidean heat evolution in place of the unitary group. The result uses exact propagators. Powers of a finite splitting approximation generally produce further operators. For $V(x)=\lambda x^4$ the coupling therefore scales by $n^3$, precisely the factor in the quartic response in the companion note. Here the response, the time composition and the spatial dilation can be compared on the same theory.

For an integrated variable with a smooth compactly supported insertion, the formal $\delta(1/h)$ expression at the end of the unfinished text is better handled by integration by parts. With no boundary term,
$$
 \int S'(x)O(x)e^{iS(x)/h}dx=ih\int O'(x)e^{iS(x)/h}dx .
$$
A zero with a constant insertion alone carries no scale information. Response to a source supplies more data.

\newpage

## How much circulation is compatible with refinement?

The [2013 post](https://a.rivero.nom.es/delta-de-feynman/) asks about small vortices and general forces. Consider a specific extension of the static rule. A position-preserving operation multiplies every density kernel by $C(x,y)$, with $C(x,x)=1$. Require every finite matrix of $C$ to be positive semidefinite. This is equivalent to a Gram representation $C(x,y)=\langle z(y),z(x)\rangle$ by unit vectors, with the second slot linear. Indeed the operation then arises by adding the auxiliary state $z(x)$ at position $x$ and tracing it out.

Suppose $z$ is twice continuously differentiable. Define local impulse $F$ and noise matrix $N$ by
$$
 \log C(q+hv/2,q-hv/2)=i v\cdot F(q)-\tfrac12 v^T N(q)v+o(|v|^2).
$$
For each coordinate pair $i,j$ write $N_{[ij]}$ for the two-by-two principal block. Then
$$
 \boxed{ \sqrt{\det N_{[ij]}}\ \ge\
 \tfrac h2 |\partial_iF_j-\partial_jF_i| .}
$$
In fact $F_i=-ih\langle z,\partial_i z\rangle$. Write $G_{ij}=\langle\partial_i z,(1-|z\rangle\langle z|)\partial_j z\rangle$. Direct expansion gives $N=h^2\operatorname{Re}G$ and the curl component is $2h\operatorname{Im}G_{ij}$. The determinant of the Hermitian Gram block is nonnegative. This is the [quantum metric and curvature inequality](https://arxiv.org/abs/2103.11582) in impulse variables.

**Sharp example.** For canonical oscillator coherent states labelled by $\alpha=\sqrt{|b|/(2h)}(q_1+i\,\operatorname{sgn}(b)q_2)$ the overlap is $\exp[-|\alpha_x-\alpha_y|^2/2+i\operatorname{Im}(\bar\alpha_y\alpha_x)]$. Thus $F=b(-q_2,q_1)/2$ and $N=h|b|I/2$. Equality holds. The reciprocal curvature defines an area scale $h/|b|$. It depends on the imposed field.

**Consequence.** Combining subarrows preserves $F$ and sends $N$ to $N/n$. The centred first-order variations of $F$ cancel because the subinterval offsets sum to zero. If the combined kernel is positive at subdivision $n$, then
$$
 n h |\partial_i F_j-\partial_j F_i|\le2\sqrt{\det N_{[ij]}}.
$$
Arbitrary refinement at fixed finite noise and fixed $h>0$ forces zero curl. In particular even the sharp coherent-state example fails positivity after one bisection with this rule. Positivity is a test at each step. The subendpoints depend on both original endpoints, so the Schur product theorem does not automatically preserve it.

On a convex domain a curl-free $F$ has a potential. The limiting multiplier then factors into endpoint phases. With circulation, a physically different model could retain path information, use gauge transport or replenish noise. This calculation concerns only the stated position-preserving multipliers.

\newpage

## A cubic kick distinguishes two ways to pass to the limit

Take $S(x)=\lambda x^3/3$ and the bare midpoint exponent $B_0=\lambda q^2v$. Direct summation gives
$$
 \mathcal R_n B_0=\lambda q^2v+\frac{\lambda h^2 v^3}{12}(1-n^{-2}).
$$
The coefficient at infinity is exactly the one from the finite action difference. The [Airy transform of the Wigner function for a cubic gate](https://arxiv.org/abs/2504.04851) is established. We ask how the omitted part shows up in consistency of finite arrows.

**A three-point test.** Remove the exact endpoint phase by diagonal unitary conjugation. The remaining phase exponent is $-\lambda(x-y)^3/(12hn^2)$. On three equally spaced positions, separated by $d$, the directed triangle phase has magnitude $|\lambda|d^3/(2hn^2)$ modulo $2\pi$. For unit moduli the three-point determinant is $2\cos\Phi-2$. Except at a closed phase this is negative. The finite midpoint approximations therefore fail to be physical density multipliers on the whole line for nonzero $\lambda$.

With moduli $r_1,r_2,r_3$ let $g=(r_1r_2r_3)^{1/3}$ and take the principal $|\Phi|\le\pi$. By the arithmetic-geometric mean inequality,
$$
 0\le 1-\sum r_i^2+2g^3\cos\Phi\le1-3g^2+2g^3\cos\Phi,
 \quad g\le[2\cos((\pi-|\Phi|)/3)]^{-1}.
$$
The bound is attained for the single triangle by equal moduli. It does not certify the full kernel.

**A test using only real quadrature moments.** In a fixed Schwartz state let $P=-ih\partial_x$ and $U_\lambda=\exp(i\lambda X^3/(3h))$. Use the raw third momentum moment $M_3(\lambda)$ after the kick. Set
$$
 D_\lambda=\frac{M_3(\lambda)-M_3(-\lambda)}{2\lambda},\qquad
 W=\frac{\langle(P+aX)^4+(P-aX)^4-2P^4-2a^4X^4\rangle}{12a^2}
$$
for nonzero strengths and $a$ of momentum per length. $W$ is the Weyl-ordered mixed moment of $X^2P^2$. Expanding $U_\lambda^\dagger P U_\lambda=P+\lambda X^2$ and using $[X,P]=ih$ gives
$$
 D_\lambda=3W-h^2/2+\lambda^2\langle X^6\rangle,\qquad
 \boxed{6W-\tfrac23(4D_\lambda-D_{2\lambda})=h^2}.
$$
The same inputs under a classical commuting shear give zero. The expression cancels both the incoming mixed moment and the sixth position moment. The formal finite-subdivision rule would give $h^2(1-n^{-2})$, but the preceding positivity check prevents interpreting its intermediate values as noiseless channels. This is a diagnostic of the canonical phase law, with $h$ already present in the commutator.

\newpage

## What could repair the midpoint rule?

A finite amount of independent Gaussian momentum noise cannot make the **bare** cubic midpoint multiplier positive on the whole real line. Remove the exact endpoint phase and put $t=x-y$. Positivity of the remaining translation-invariant factor $e^{-a t^2+i b t^3}$, $a\ge0$, $b=-\lambda/(12h)\ne0$, would make it a characteristic function by Bochner's theorem. For independent copies $X,Y$ of that law, $X-Y$ would be Gaussian. Its exponential moments are finite, so independence and positivity give finite exponential moments of $X$ of every real order. Analytic continuation gives $\log\mathbb E e^{sX}=a s^2-b s^3$. Its second derivative changes sign, contradicting convexity. This is the cubic case of the classical polynomial-logarithm obstruction.

**A quantitative price for any smooth repair preserving the phase.** Allow an arbitrary position-dependent damping $0\le \rho(x,y)\le1$. After rephasing, suppose $\rho(x,y)e^{ib(x-y)^3}$ is a smooth unit-diagonal Gram kernel with differentiable unit vectors. Choose $d=(\pi/(6|b|))^{1/3}$. Its triangle at $0,d,2d$ has phase $\pi$. The determinant condition forces at least one adjacent modulus to be at most $1/\sqrt2$. On that edge the real inner product of the rephased feature vectors is at most $\sqrt{3/8}$. Their speed is $\sqrt{N(x)}/h$ since the linear phase was removed. Comparing path length with chord length on the unit sphere gives
$$
 \sup_{0\le x\le2d} N(x)\ \ge\
 (2-\sqrt{3/2})\, h^{4/3}\left(\frac{|\lambda|}{2\pi}\right)^{2/3}.
$$
We can translate the interval arbitrarily. This scale bound concerns a noise cost of the bare rule, with no such cost for the exact endpoint phase.

**A non-Gaussian completion.** Let $\phi(t)=(1+|t|)e^{-|t|}$. Its density in the conjugate variable $p$ is $2/[\pi(1+p^2)^2]$. For sufficiently small fixed $|\beta|$, $\phi(t)e^{i\beta t^3}$ also has a positive density. Indeed, the change in the characteristic function equals
$$
 g_\beta(t)=\int_0^\beta i t^3 \phi(t)e^{ist^3}\,ds .
$$
The factor $t^3$ removes the third derivative jump at zero and the tails are exponential. Thus $\|g_\beta\|_1+\|g_\beta^{(4)}\|_1\le C|\beta|$ for $|\beta|\le1$. Fourier inversion and four integrations by parts bound the change of density by $C'|\beta|/(1+p^4)$, uniformly dominated by the original density for small $|\beta|$.

Put $t=(x-y)/\ell$ and $\beta=b\ell^3$ with small fixed magnitude. Restore the exact endpoint phase. The resulting kernel has precisely the bare midpoint phase and $N=h^2/\ell^2$, attaining the power law of the lower bound. After subdivision, stripping the exact endpoint phase leaves $[\phi(t/n)e^{i\beta(t/n)^3}]^n$, again positive. The noise tends to zero as $1/n$. This example has finite variance and lacks finite absolute third and fourth moments. It cannot be used as input to the moment diagnostic without additional moment control.

**Scope.** The finite phase and the coherence bound are derived from specified rules for composing secants and states. They leave $h$ free. The companion quartic bridge uses an independently calibrated response to read that parameter.
