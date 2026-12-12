# The index on every running projection

**6.3 astra · 12 December 2026**

At a blocked resolution the November construction changes the free projector before coupling it to the coarse links. The [bare rank formula](rank.md) cannot simply be assumed at that resolution. Here we prove the following extension.

**Result.** Use the [same two-plane flux](README.md#links-seams-and-normalization) on the current torus, with $n$ matter sites per axis. For every odd accumulated blocking factor $M$, including arbitrarily many steps, the running projection of [Eqs. (118.5)–(118.6), p. 948][kernel] has surplus $ab$ per weight for all sufficiently large $n$. The threshold on $n$ is independent of $M$. The [next estimate](running-gap.md) treats the individual zero modes. This statement evaluates the projection on specified links. In the block integral the input to the projection is the *repaired* field. A prescribed smooth sequence need not describe the pair drawn by the full integration kernel.

## The free map and its degree

Use $M$ for the dilation in the manuscript and $n$ for the current side. The [Lean preparation](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/FiniteGaugeData/LocalLimit/Election/Ledger.lean#L61-L69) fixes the power $j=4$. The spacings differ by odd factors [at least three](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/RG/Patch.lean#L23-L28). For real momentum $p$ set
$$
 k(q)=-1+\sum_i(1-\cos q_i),\quad
 \omega(q)=\sqrt{k(q)^2+\sum_i\sin^2q_i},\quad
 h_M(q)=M^{-4}\sum_{r\ {\rm centred}} e^{iq\cdot r}.
$$
The sum is over the centred cube with $M$ integer coordinates along each axis. With $q_\ell=(p+2\pi\ell)/M$ for the centred representatives of $\ell\bmod M$, define
$$
 v_M(p)=\frac1M\sum_\ell h_M(q_\ell)^8
                 \frac{\sin q_\ell}{\omega(q_\ell)+k(q_\ell)},\qquad
 u_M=\frac{(|v_M|^2-1,2v_M)}{1+|v_M|^2}
 \quad (p\ne0).
$$
Using the five Clifford matrices of [the rank proof](rank.md#1-uniform-gap), the free matrix is $2\Pi_M-1=\Gamma\cdot u_M$. In Lean these ingredients are [the centred average](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/Next/FREE_KERNELS/Lines.lean#L34-L40), [the fourth power](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Muff.lean#L9-L16), [the Wilson denominator](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Origin.lean#L12-L17), [the squared filter and alias sum](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Navel.lean#L8-L15), and [the Clifford graph](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Graph.lean#L10-L12). The origin is explicitly [the lower-spin projection](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Graph.lean#L39-L43).

**Uniform regularity.** We need summable Fourier moments of the five components, uniform in $M$. The release supplies a stronger exponential bound after Eq. (118.5), with related formal estimates in [`barBudget`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Side.lean#L28-L37) and [`tub_bill`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Fir/Cue.lean#L10-L18). The following real-variable argument suffices here.

For $|p_i|\le\pi$ each one-dimensional factor of $h_M(q_\ell)$ is
$$
 \frac{\sin((p_i+2\pi\ell_i)/2)}
      {M\sin((p_i+2\pi\ell_i)/(2M))}.
$$
Every fixed number of $p_i$ derivatives is bounded by $C_j/(1+|\ell_i|)$. For $\ell_i=0$ use the centred finite sum. Otherwise the denominator is bounded below by a constant times $|\ell_i|$ and its positive-order derivatives are bounded. For the vector $\sin q/(\omega+k)$, an order-$j$ derivative is bounded by $C_j|q|^{-1-j}$ on the punctured momentum cube. Near zero this follows by replacing the denominator by $|\sin q|^2/(\omega-k)$, and off zero by compactness. Consequently every fixed derivative of the sum $w$ over $\ell\ne0$ in $v_M$ is bounded independently of $M$. The chain factors $M^{-1-j}$ cancel the possible growth of that vector at the noncentral aliases. The remaining majorant is a constant times $\prod_i(1+|\ell_i|)^{-8}$.

For the central term put $q=p/M$, $d=M\sin q$, $D=M^2(\omega(q)+k(q))$, $A=h_M(q)^8$ and
$$
 Z=D(1+|w|^2)+2A\,d\cdot w+A^2(\omega-k).
$$
All these functions have uniform derivative bounds near zero. In particular $\omega+k$ vanishes to second order. Since $|d|^2=D(\omega-k)$, $Z=D(1+|v_M|^2)$ away from zero and $Z(0)=2$. Thus
$$
 u_{M,0}=1-2D/Z,\qquad
 u_{M,\mathrm{sp}}=2(Dw+Ad)/Z .
$$
Here “sp” denotes all four entries after the first. These formulas extend through zero with $u_M(0)=(1,0,0,0,0)$ and $D_pu_{M,\mathrm{sp}}(0)=I_4$. On the rest of the cube $v_M$ and its fixed-order derivatives are uniformly bounded. Periodicity follows by reindexing the aliases. Hence the derivatives of $u_M$ of every fixed order are uniformly bounded. The north pole has the sole preimage zero, with positive orientation. Each map has degree one. Away from any fixed neighbourhood of zero the quantity $1-u_{M,0}$ has a common positive lower bound.

Write $u_{M,A}(p)=\sum_{r\in\mathbb Z^4}c_{M,A}(r)e^{ir\cdot p}$. Integration by parts gives, for every fixed $k$,
$$
 B_k=\sup_M\sum_{A,r}(1+|r|_1)^k |c_{M,A}(r)|<\infty .
 \tag{1}
$$

## Coupling to the two-plane field

For $M=1$ the construction uses $H_W$ itself. For $M>1$ it uses the positive band of $A_M=K_M+K_M^\dagger-1$ where $K_M$ is the covariantized Fourier series of $\Pi_M$. The [branch selection](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Tulip/Metro.lean#L8-L24) and [definition of `art`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Tulip/Guard.lean#L35-L40) make this difference explicit. At physical links [`ice_pr`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Tulip/Lens.lean#L55) turns [`pale`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Tulip/Tag.lean#L49) into the adjoint. The [coordinate routes](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Tulip/Volt.lean#L9-L13) take twice the displacement in gauge links and include the spin winding sign. The [average over orders](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Tulip/Key.lean#L26-L27) is taken before the spectral projection.

For one magnetic weight let $Q(f)$ send $e^{ir\cdot p}$ to the average of $T_{\sigma(0)}^{r_{\sigma(0)}}\cdots T_{\sigma(3)}^{r_{\sigma(3)}}$ over axis orders. Each axis run lifts precisely to its two-link hops, including windings. Reversal of the order pairs each path with its adjoint for $-r$. For real $f$, $Q(f)$ is Hermitian. Hence $A_M=\sum_A\Gamma_A Q(u_{M,A})$.

Let $h=\max(|\alpha|,|\beta|)$ for the two magnetic angles, as in the bare proof. For Fourier modes $r,s$ any route in their product can be put in the order of a route for $r+s$ by at most $(|r|_1+|s|_1)^2$ elementary exchanges and exact cancellations. Each exchange costs at most $h$. The error is at most $h(1+|r|_1)^2(1+|s|_1)^2$. Applying this to $(\Gamma\cdot u_M)^2=1$ and $\sum_A u_{M,A}^2=1$ gives
$$
 \|A_M^2-I\|\le h B_2^2,\qquad
 \left\|\sum_A Q(u_{M,A})^2-I\right\|\le h B_2^2 .
 \tag{2}
$$
In particular there is a uniform gap for $h<h_*=\min(1/10,1/(2B_2^2))$. For the unit-flux field it suffices to take $2\pi/n^2<h_*$. The constants here give an existence statement uniform in $M$, with no numerical estimate of the optimal side.

## Integer rank at finite resolution

At rational angles in turns, the magnetic representation and twist argument from [the bare case](rank.md#2-integrality-makes-the-answer-bilinear) applies to every $A_M$. For clarity we check the two regularity steps needed with infinite Fourier series.

1. In the series for $\operatorname{sign}A_M$ use $A_M/\sqrt2$ and $I-A_M^2/2$, of norm at most $3/4$ for the latter. At approximation order $k$ first discard Fourier displacements of length greater than $k$, then keep powers through $k$. By (1) the discarded tail is $O_j(k^{-j})$ for every fixed $j$. For sufficiently large $k$ the truncated square gives norm at most $7/8$ for the new expansion variable. Telescoping the difference of the powers costs at most $\sum_{l\ge1}l(7/8)^{l-1}$ times the error of that variable. Hence the full approximation error is $O_j(k^{-j})$ for every $j$, uniformly on rational twists and fluxes in the gap square. Its normalized trace averaged over twists is a trigonometric polynomial of degree $O(k^4)$, since each word now has length $O(k^2)$. The differences of consecutive approximants satisfy the same rapid decay on the whole square by density. The derivative estimate in the bare proof shows convergence in $C^2$ on compact subsquares. Second differences at rational grid points therefore force bilinearity in the two fluxes.
2. In (2) put $U_A=Q(u_{M,A})$. The spin-free part of $A_M^2$ is separated from zero. The commutator part has norm $O(h)$. At $\alpha=\beta=\theta$ the ordered coefficients of $[U_A,U_B]/\theta$ converge in absolute sum to those of the same $-i$ times the two Poisson brackets used in [the spin trace](rank.md#3-the-trace-and-its-sign). Indeed two ordered monomials of displacements $r,s$ commute up to $\exp(i\theta(r_0s_1-r_1s_0+r_2s_3-r_3s_2))$ irrespective of internal order. Dividing the difference by $\theta$ costs at most $|r|_1|s|_1$ and (1) gives domination. Products under the twist-averaged trace therefore pass to the zero-field limit. This also follows by first truncating the absolutely summable coefficients and approximating the scalar resolvent by polynomials as in the bare calculation.

Thus the same five-matrix trace gives $\operatorname{rank}P_M/n^4=2+\alpha\beta/(4\pi^2)$, since the free symbol has degree one. The bound $h_*$ is independent of $M$, so the running projections carry the same integer at every resolution on a sufficiently large torus carrying the displayed flux. At fixed physical period one may restrict to resolutions sufficiently far into the ultraviolet. On sufficiently large period rows this applies from the reference scale onwards. In the latter statement the small-curvature and repair tests must use the actual links supplied to the projection. No assertion about a preferred pair of fields in the block average follows from the rank computation.

[kernel]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=948
