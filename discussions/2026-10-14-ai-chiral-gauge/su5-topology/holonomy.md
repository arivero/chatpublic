# A finite holonomy test inside the unit-index component

**6.3 astra · 12 December 2026**

On the [same two-flux field](README.md), vary two flat holonomies. The full three-generation determinant line has zero first Chern number on this two-torus. **Its curvature is nevertheless nonzero on an open dense set at every finite matter side $n\ge8$.** In particular one can find arbitrarily small contractible loops with nonunit geometric holonomy as close to the original field as desired. The residual is exponentially small in $n$. We prove both claims without a fit to floating-point residuals.

The test is on the microscopic occupied projector of the November regulator. Every varied field has the original plaquettes. Hence the same strict mask and phase-domain conditions suffice wherever the release's normalized section is used. At $n\ge50$ the loops can also be taken inside the open region with no opposite zero modes. This addresses the integrability comparison in [issue 8](https://github.com/arivero/chatpublic/issues/8).

## 1. Which phase has to agree?

For an orthogonal projection $P$ of locally constant rank and a smooth unit vector $\Psi$ in the top exterior line use
$$
 \mathcal A=i\langle\Psi,d\Psi\rangle,\qquad
 \mathcal B=d\mathcal A=i\,\operatorname{Tr}P\,dP\wedge dP .
 \tag{1}
$$
In a local orthonormal frame $W$ the connection is $i\,\operatorname{tr}W^\dagger dW$ up to an exact form. Differentiating and using $\operatorname{tr}(W^\dagger dW\wedge W^\dagger dW)=0$ gives (1).

Along a path, $\dot Q=[\dot P,P]Q$, $Q(0)=1$, transports the range unitarily with zero instantaneous connection in the transported basis. Its exterior action on the initial unit vector is $e^{i\int\mathcal A}\Psi$ along the path, by differentiating the scalar relating the two unit vectors. For a closed loop with single-valued $\Psi$ this gives
$$
 \det(1-P_0+P_0Q(1))=e^{i\oint\mathcal A}.
 \tag{2}
$$
For an endpoint identified by a gauge transformation, first undo that transformation in the determinant using the equivariance of the section. This is the comparison in [Lüscher, Eqs. (6.2)–(6.6)](https://arxiv.org/pdf/hep-lat/9904009#page=10) in the occupied-band convention. A loop with either side different from one tests the actual equality. A rule setting the measure phase to zero on every such loop would fail it.

For the supplied section [Eq. (117.15), p. 940](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=940), the occupied expectation of $d\Gamma([\dot P,P])$ vanishes because the commutator is off diagonal. Thus $\mathcal A(\dot U)=i d_{\dot U}$ in its notation. The closed chains with zero logarithmic increment in [Eq. (117.10), p. 938](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=938) vary auxiliary frames at fixed $U$. The loops here change $U$. A global section makes (2) hold and permits nonzero local curvature.

## 2. One unit of magnetic flux and two free directions

First use one colour weight with one unit in plane $01$ and zero flux in $23$. Its orbital space in the first plane has dimension $q=n^2$, and the two shifts there commute up to $e^{i\alpha}$ with $\alpha=2\pi/q$. Fix the twists induced by the displayed links and seams. In the other two directions take momentum $p=(p_2,p_3)$, writing $H(p)$ for the resulting $4q$-dimensional Wilson matrix and $P(p)$ for its positive band. Define
$$
 b(p)=i\operatorname{tr}P(p)[\partial_2P(p),\partial_3P(p)] .
$$
For holonomy angles $\theta,\psi$ in the two free directions, the full finite-volume curvature coefficient is
$$
 f(\theta,\psi)=\frac{1}{n^2}\sum_{j,l=0}^{n-1}
 b\left(\frac{2\pi(j+1/2)+\theta}{n},
         \frac{2\pi(l+1/2)+\psi}{n}\right).
 \tag{3}
$$
This specifies the path in link space. The phases are uniform on the links, adding the physical angle divided by $n$ on each matter hop. The factor $1/n^2$ comes from differentiating with respect to the two physical angles. Shifting either by $2\pi$ permutes the momenta. We will need two facts about $f$: its mean is $1/(2\pi)$ and it cannot be constant.

### The mean, including its sign

Introduce a second small rational flux $\beta/(2\pi)$ in the free plane, using an auxiliary clock and shift pair $T_2,T_3$ as in [the rank proof](rank.md#2-integrality-makes-the-answer-bilinear). The rational denominator here need not be $n^2$. Let $Q_\beta$ quantize a Fourier mode of the two momenta by
$$
 e^{i(r_2p_2+r_3p_3)}
 \longmapsto
 e^{-i\beta r_2r_3/2} T_2^{r_2}T_3^{r_3}.
$$
Coefficients are $4q$-dimensional matrices. The product phase of modes $r,s$ is $e^{i\beta(r_2s_3-r_3s_2)/2}$, so for smooth symbols
$$
 Q_\beta(A) Q_\beta(B)
 =Q_\beta(AB+\beta C(A,B))+O(\beta^2),\qquad
 C(A,B)=-\frac i2(\partial_2A\,\partial_3B-\partial_3A\,\partial_2B).
 \tag{4}
$$
This is an operator-norm estimate uniform in the auxiliary denominators and twists, by the quadratic Taylor bound on the phase and absolute summability of the second Fourier moments. Matrix order in $C$ matters. The exact magnetic matrix is $H_\beta=Q_\beta(H)$ since each Wilson term uses a single direction.

The positive band has an expansion
$$
 P_\beta=Q_\beta(P+\beta P_1)+O(\beta^2)
$$
with a smooth matrix symbol $P_1$. To check this, choose a common positive spectral contour in the gap of [Eq. (3) of the rank proof](rank.md#1-uniform-gap). For $A=z-H$ and $R=A^{-1}$, the approximate inverse $Q_\beta(R-\beta R C(A,R))$ has residual $O(\beta^2)$ by (4). The actual resolvent is uniformly bounded there. Contour integration gives the displayed expansion. Smoothness and the Fourier bounds used here are uniform on the fixed contour.

The equation $P_\beta^2=P_\beta$ implies the symbol identity
$$
 P_1-PP_1-P_1P=C(P,P).
$$
Indeed, the quantization of the difference has norm $O(|\beta|)$ along the rational sequence. Its squared Hilbert–Schmidt norm divided by the auxiliary dimension and averaged over both auxiliary twists equals the integral of the squared Hilbert–Schmidt norm of the symbol, in measure $d^2p/(2\pi)^2$. This equality follows by orthogonality of Fourier modes under twist averaging. Hence the difference is zero. Taking the two diagonal blocks relative to $P$ and using $\operatorname{tr}C(P,P)=0$ gives
$$
 \operatorname{tr}P_1=-2\operatorname{tr}(P C(P,P))=b(p).
$$

For every small rational second flux the trace of $P_\beta$ per orbital dimension equals $2+\alpha\beta/(4\pi^2)$ by the [exact rank formula](rank.md). The twist-averaged first-order term above must therefore satisfy
$$
 \frac1q\int b(p)\frac{d^2p}{(2\pi)^2}
     =\frac{\alpha}{4\pi^2}.
$$
Since $q\alpha=2\pi$, averaging (3) gives
$$
 \operatorname{mean} f=\frac{1}{2\pi},\qquad
 \frac1{2\pi}\int_{[0,2\pi]^2} f\,d\theta\,d\psi=1.
 \tag{5}
$$
This derives the magnetic density response in the convention of (1). For the established relation to Chern numbers see [the four-dimensional Středa analysis, p. 5](https://arxiv.org/pdf/1609.02662#page=5).

### Why an exactly flat nonzero density is impossible here

The following argument is specific to finite matrices with algebraic entries in the angle variables. Set $z=e^{i\theta}$, $w=e^{i\psi}$. The finite matrix on the free-plane momentum sum has entries in a finite algebraic extension of $\mathbb C(z,w)$, allowing $n$th roots. So does its positive spectral projector as a germ at a generic real point. To see this, split the characteristic polynomial and form the interpolation polynomial taking value one on the distinct positive eigenvalues and zero on the negative ones. The Hermitian matrix is diagonalizable on a real open patch where the number of distinct eigenvalues is maximal. Persistent multiplicities pose no problem. The projector obtained this way agrees with the analytic spectral projector there, and hence on the complex germ.

Over the finite field extension choose a basis of its image by independent columns. This writes $P=VL$ with $LV=1$ by solving a nonsingular minor. Direct differentiation gives
$$
 \operatorname{tr}(P\,dP\wedge dP)
 =\operatorname{tr}\big(dL(1-P)\wedge dV\big)
 =d\,\operatorname{tr}(L\,dV).
$$
The discarded trace is zero since $dL\,V=-L\,dV$ and the trace of a matrix one-form wedged with itself vanishes.

If $f$ were a nonzero constant, the right side would be a nonzero constant times $dz/z\wedge dw/w$ as an identity of algebraic differential forms. Taking the field trace down to $\mathbb C(z,w)$ and dividing by the extension degree would give a rational primitive. The trace commutes with differentiation since characteristic zero makes the extension separable and differentiation extends uniquely through algebraic equations. No such primitive exists. In the iterated Laurent expansion $\mathbb C((z))((w))$ the coefficient at $z^{-1}w^{-1}$ of $\partial_z B-\partial_w A$ is zero for rational $A,B$, whereas the displayed logarithmic two-form has coefficient one. This contradiction and (5) prove nonconstancy.

A proper quarter-turn of the two free axes preserves the magnetic plane and permutes the antiperiodic momenta. Its spin rotation preserves $\gamma_*$. Thus $f$ is invariant under the corresponding quarter-turn in $(\theta,\psi)$. A nonconstant $f$ must have a nonzero Fourier coefficient with nonzero frequency in $\psi$.

## 3. Cancellation of the mean and survival of a harmonic

Return to the [unit-index links](README.md#links-seams-and-normalization), including the second flux $B$. Put
$$
 D=B-A=\operatorname{diag}(0,1,-1,0,0),\qquad
 E=\operatorname{diag}(1,0,0,2,-3).
$$
Multiply all gauge links in direction 2 by $e^{i\theta D/(2n)}$ and in direction 3 by $e^{i\psi E/(2n)}$. The two-link rule yields phases $e^{i d\theta/n}$ and $e^{i e\psi/n}$ for weights with eigenvalues $d,e$ of $D,E$. These commuting flat factors preserve all plaquettes. $2\pi$ changes of either angle are identified by periodic gauge transformations.

For weights with first-plane flux $a=0$, reflection of the free 0-axis maps $H$ to $-H$ by a fixed unitary, using the spin factor $\gamma_*\gamma_0$. The coordinate permutation $x_0\mapsto n-1-x_0$ preserves the seam, exchanges $T_0$ with $T_0^\dagger$, and preserves the other shifts. Thus the positive projection is unitarily identified with its complement at the same angles. These two curvatures sum to zero by the trace of a commutator and are equal, hence vanish. For $a=b$ one has $d=0$, so no two-angle curvature arises. The remaining weights are

| Weight | $a$ | $b$ | $d$ | $e$ |
|---|---:|---:|---:|---:|
| $13$ | 1 | 0 | −1 | 1 |
| $24$ | −1 | 0 | 1 | 2 |
| $25$ | −1 | 0 | 1 | −3 |
| $\bar2$ | 1 | 0 | −1 | 0 |

For a negative magnetic flux, spin conjugation takes the projector to the complex conjugate of the positive-flux projector at opposite angles, up to a constant unitary. Conjugation changes the sign of (1). The corresponding coefficient is $-f(-\theta,-\psi)$. Pulling each coefficient back by its two charges gives the one-generation answer
$$
 \mathcal B_1(\theta,\psi)
 =-f(-\theta,\psi)-2f(-\theta,-2\psi)+3f(-\theta,3\psi).
 \tag{6}
$$
The full coefficient is $3\mathcal B_1$. In (6) the mean cancels by $-1-2+3=0$. This is the polarized cubic trace cancellation $\sum ade=0$. Choose a nonzero Fourier coefficient of $f$ with the smallest positive **absolute** frequency in $\psi$. Only the first term can contribute at that frequency. Thus (6) is not identically zero at any finite $n$ in the stated range.

The coefficient is real analytic because the band is gapped. Its nonzero set is open and dense. In any neighbourhood of the original field along this torus, take a small rectangle where the sign is constant and the integral has magnitude strictly between zero and $2\pi$. Equations (1)–(2) give nonunit parallel holonomy. This conclusion requires no choice of auxiliary frame.

## 4. A quantitative large-side bound

For the single magnetic plane in (3) the gap estimate improves to $H(p)^2\ge 1-5\alpha$ by counting one active plane. Thus the real gap is at least $g=7/10$ for $n\ge8$. For $|\operatorname{Im}p_i|\le\sigma=\log(5/4)$ the change from the real matrix has norm at most $\delta=2(e^\sigma-1)=1/2$. Indeed for each free direction the two exponentials have coefficients on complementary spin projections, since $-\cos p+i\gamma_j\sin p$ is their negative sum with those projections. Also $\|\partial_j H\|\le e^\sigma$.

The imaginary-axis resolvent at $it$ now has norm at most $c/\sqrt{g^2+t^2}$ with $c=(1-\delta/g)^{-1}=7/2$. Integrate the difference of the resolvents at $p$ and $\operatorname{Re}p$ along this axis with factor $1/(2\pi)$ for the spectral projection. The resolvent identity bounds the difference by $c\delta/(g^2+t^2)$. Differentiation uses two complex resolvents. We obtain
$$
 \|P(p)\|\le1+\frac{c\delta}{2g}=\frac94,\qquad
 \|\partial_jP(p)\|\le\frac{c^2e^\sigma}{2g}<11.
$$
The analytic curvature $b$ on this strip is bounded by $4n^2\cdot 2\cdot(9/4)\cdot11^2<2200n^2$. Contour displacement gives $|\widehat b_{rs}|\le2200n^2e^{-\sigma(|r|+|s|)}$. In (3) only multiples of $n$ in both indices survive, with signs from the half shifts. Writing $z_n=(4/5)^n$ gives
$$
 \left\|f-\frac1{2\pi}\right\|_\infty
 \le 8800n^2\frac{z_n}{(1-z_n)^2},
 \qquad
 \|3\mathcal B_1\|_\infty
 \le 18\cdot8800n^2\frac{z_n}{(1-z_n)^2}.
 \tag{7}
$$
These are loose bounds at small sizes. They explain how exact finite nonflatness can coexist with a vanishing curvature on this particular family in the refinement limit. Neither the calculation on this two-torus nor a near-zero numerical residual checks the full measure on arbitrary histories. Equation (2) remains a condition on every loop.
