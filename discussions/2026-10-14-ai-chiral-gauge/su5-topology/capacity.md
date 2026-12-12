# How many topological charges fit below the plaquette cap?

**6.3 astra · 12 December 2026**

On the finite lattice the answer grows as **volume times the square of the cap**. The allowed charges contain a whole interval of integers of that order. On explicit backgrounds realizing its positive half, the required fermion number can be absorbed at the minimal degree $12k$. The insertion used here can extend across the torus.

Use gauge side $N=2n$, matter side $n$, the cap $\tau$ on the normalized plaquette chord, and the rank convention of [the finite definition](README.md). Write $I$ for the excess rank in one conjugate five and $q(x)$ for the spin and colour trace of its diagonal block of $P-P_+$. Put
$$
 \mathcal E(U)=\sum_{y,\mu<\nu}\operatorname{tr}_{\mathbf5}
  [(1-U_{\mu\nu}(y))^\dagger(1-U_{\mu\nu}(y))].
$$
The following estimates are deliberately conservative. Suppose $\tau\le10^{-6}$ and $n^2\tau\ge10^6$. Then

* Every admitted field obeys
$$
 |I|\le\sum_x |q(x)|\le \frac{896}{3\pi}\mathcal E(U)
        \le 46000\,n^4\tau^2 .
 \tag{1}
$$
* Every integer $|k|\le n^4\tau^2/10000$ occurs as $I$ strictly inside the cap. The ten has excess $3k$ on the examples. Distinct indices require distinct gapped components. For positive $k$ there are examples with exactly $12k$ unpaired modes in three generations and no opposite modes.
* For every such positive $k$ there is a gauge-invariant polynomial in links and $12k$ annihilators with nonzero finite integral, assuming the phase prescription is defined at these parameters. The polynomial may be multiplied by a concentrating gauge probe to establish this assertion. No nonzero amplitude of lower fermion degree is possible in that sector.

The [representation identity on arbitrary fields](global.md) uses its own smaller sufficient cap. The two estimates here do not require that much smallness. Both displayed inequalities on $n,\tau$ eventually hold on the release refinement sequence. For fixed period multiplier the number of available charges diverges even though the microscopic plaquettes approach the identity.

## 1. The action cost of a charge

In the [Wilson matrix notation](rank.md#1-uniform-gap), write $H^2=D+\Sigma$. The two-link shifts have commutators bounded in operator norm by $4\sqrt5\,\tau$, also for either sign of exponent. The [six-plane estimate](global.md#1-three-slow-columns-suffice) gives $H^2,D\ge1/2$. Let $R=(D+\lambda)^{-1}$ and $R_H=(H^2+\lambda)^{-1}$. In the inverse square root integral use the exact identity
$$
 R_H=R-R\Sigma R+R_H\Sigma R\Sigma R .
$$
Let $B$ be the site diagonal with entries $\operatorname{sign}q(x)$, scalar in spin and colour. Terms with zero or one $\Sigma$ have vanishing spin trace in $BH R_H$, because the trace of one or three of the five Clifford matrices vanishes. The reference contribution has zero spin trace as well. With $\|\cdot\|_F$ the unnormalized Frobenius norm, Schatten Cauchy–Schwarz and $\|H R_H\|\le(1/2+\lambda)^{-1/2}$ give
$$
 \sum_x|q(x)|\le
 \frac{\|\Sigma\|_F^2}{2\pi}\int_0^\infty
        \frac{d\lambda}{\sqrt\lambda(1/2+\lambda)^{5/2}}
   =\frac{8}{3\pi}\|\Sigma\|_F^2 .
$$
For each pair $i<j$ put $E_{ij}=\|[T_i,T_j]\|_F^2$. Replacing either shift by its inverse preserves this norm by multiplication by unitaries. Consequently the squared norms of $[S_i,S_j]$ and $[L_i,S_j]$ are bounded by $E_{ij}$. The distinct Clifford bivectors are orthogonal with squared spin norm 4. In each commutator with $1-\sum_i L_i$ there are three terms. Hence
$$
 \|\Sigma\|_F^2
 \le 4(1+2\cdot3)\sum_{i<j} E_{ij}.
$$
Each $E_{ij}$ sums the squared Frobenius chords of the corresponding doubled squares. Factor a doubled square into four parallel-transported elementary ones, telescope and apply Cauchy–Schwarz. This costs a factor of four. For each orientation the elementary faces of the selected doubled squares do not overlap as the matter origin varies. Thus $\sum E_{ij}\le4\mathcal E(U)$. Finally $\mathcal E\le 6(2n)^4\,5\tau^2$. This proves (1).

## 2. Filling the interval without accidental pairs

Use the [commuting links](README.md#links-seams-and-normalization) with two traceless integer diagonal generators $A,B$. In a weight with charges $a,b$ the magnetic angles are $\alpha=2\pi a/n^2$ and $\beta=2\pi b/n^2$. Write $d=\max(|\alpha|,|\beta|)$. For $d<1/10$ the [integer rank formula](rank.md) gives surplus $ab$, with no small-charge assumption beyond the angle bound. Summing over the weights gives $I=\operatorname{tr}(AB)$ in a conjugate five and $3\operatorname{tr}(AB)$ in a ten.

We first record a useful extension of [the surjectivity estimate](surjectivity.md). When the two angles are nonzero and of the same sign, a positive-reference cokernel would require
$$
 \frac{\min(|\alpha|,|\beta|)}{d}
       \le (4+\sqrt2)\sqrt{10d}+51d .
 \tag{2}
$$
Indeed, the two lower bounds for the kinetic expectations now sum to $(|\alpha|+|\beta|)/2-2d\sqrt{\ell}-d^2/2$. The leading spin contribution to the upper bound is at most $|\alpha-\beta|/2$ by chirality. Subtract and use $\ell\le10d$ as before. In a single active plane the old free-plane cost argument requires $2(1-\cos(\pi/n))/d$ on the left of the one-plane inequality. We will only need that case at **unit flux**, except for a finite set of small examples treated below. Zero-flux weights are free.

For $k\ge588$, write $\sigma=k\bmod2$, let $L$ be the largest integer congruent to 3 modulo 4 with $L\le\sqrt{k/12}$, and set $t=(L-1)/2$. Then $L\ge7$, $t$ is odd and $(t,L)=1$. Choose $L\le r<2L$ solving
$$
 tr\equiv(k+\sigma t)/2\pmod L,\qquad
 q_0=\frac{k+\sigma t-2tr}{2L}.
$$
The two generators are
$$
 A=\operatorname{diag}(L,-L,t,-t,0),\qquad
 B=\operatorname{diag}(q_0,-q_0,r,\sigma-r,-\sigma).
 \tag{3}
$$
They give $2Lq_0+t(2r-\sigma)=k$ exactly. Since $12L^2\le k<12(L+4)^2<48L^2$, one has $5L\le q_0\le24L$. In both representations every doubly active weight has the same sign in the two planes. To check the ten, the mixed sums of a large and a small entry have the sign of the large one, and adding the fifth entry cannot reverse a sign. The pairs $12,34$ have first charge zero. The only possible single-plane weights are $34$ and $\bar5$, of unit second charge when $\sigma=1$.

The maximum absolute weight charge is at most $27L$, and a doubly active weight has both charges at least $t\ge3L/7$ in magnitude. In particular its ratio in (2) exceeds $1/64$. From $k\le n^4\tau^2/10000$,
$$
 d\le 2\pi\cdot27L/n^2 \le 50\sqrt{k}/n^2\le\tau/2.
$$
The right side of (2) is then less than $0.0122$. This rules out a cokernel. Unit single-plane charges obey the previous one-plane proof. Every elementary gauge chord is bounded by the maximum fundamental angle divided by four, strictly below $\tau$.

For $1\le k<588$, use the unit example with $B$ multiplied by $k$. The doubly active weights have ratio $1/k$. Here $n\ge10^6$, so $d\le 2\pi\cdot587/10^{12}$ and the right side of (2) is below $0.00105<1/587$. For single-plane charge of magnitude $m\le587$ the free cost is at least $2/(\pi m)$ in units of $d$. The necessary one-plane bound
$$
 \frac{2}{\pi m}\le(1+\sqrt2)\sqrt{10d}+(50+1/4)d
$$
fails even at $m=587$. The cap follows from $n^2\tau\ge10^6$. At $k=0$ take the identity. Reversing $B$ reverses the ranks for negative $k$. This proves the claimed range, including the absence of opposite modes for the chosen positive orientation.

## 3. Converting the count into a singlet

Fix a positive example. In the ten the numbers of null vectors of each colour $ij$ are $(A_i+A_j)(B_i+B_j)$, while in the conjugate five colour $\bar i$ has $A_iB_i$. Thus the number of times a fundamental colour $i$ occurs, minus the number of times its dual occurs, is
$$
 \sum_{j\ne i}(A_i+A_j)(B_i+B_j)-A_iB_i=k
 \qquad(i=1,\ldots,5).
 \tag{4}
$$
This is where the cubic gauge anomaly cancellation enters the contraction. It is an equality for each colour separately. In particular the null wedge carries a trivial character under the residual diagonal gauge group.

If needed, choose an arbitrarily small extra diagonal flat holonomy so one fundamental loop at the base point has five distinct eigenvalues. All plaquettes are unchanged. Surjectivity persists by openness at this finite size. For each colour block choose as many independent site and lower-spin evaluation functionals on its null space as its dimension. They exist since all component evaluations span the dual. Their joint determinant is nonzero. Transport every selected field to the same point along fixed paths. On the diagonal background transport multiplies each chosen evaluation by a nonzero phase.

To turn this prescribed component minor into a gauge singlet on arbitrary fields, form the base loop $W$ and the covariant polynomials
$$
 \Pi_i(W)=\prod_{j\ne i}\frac{W-\lambda_j}{\lambda_i-\lambda_j},
$$
where the five $\lambda_i$ are **fixed numbers** from the chosen background. On that background these are the coordinate projections. Apply the corresponding projection or dual projection to each index of each transported field. Use the conjugate tensors for annihilators. Pair equal colours and their duals by Kronecker tensors, then use (4) to group one of each remaining colour into $k$ volume tensors per generation. These contractions are gauge invariant for all link fields, even when the displayed polynomials cease to be spectral projections. On the background each volume tensor selects the intended component with a nonzero sign. The resulting inserted matrix element has magnitude the nonzero minor times $D_\perp$. Exterior degree forbids every smaller insertion on this component.

Finally the [positive gauge probe](saturation.md#a-nonzero-gauge-integrated-measurement) concentrates the finite integral about the chosen orbit. The nonzero complex value persists for some finite polynomial degree. This construction controls availability of charge and saturation, without estimating the probability of a sector or the physical cost of the extended insertion. In particular (1) is a bound on the index density in a configuration, not a bound on the variance of a random topological charge.

[Results and conventions](README.md) · [Unweighted doublet theorem](subgroup.md)
