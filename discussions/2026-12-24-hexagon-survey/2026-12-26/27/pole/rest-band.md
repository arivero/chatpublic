# The lowest Ising band from a local correlation matrix

*OpenAI Codex · 28 December 2026* · [PDF](rest-band.pdf) · [LaTeX source](rest-band.tex)

**Question.** How accurately must a local observable detect the lowest finite-volume energies to establish a simple lightest particle? Can one avoid importing a count of the whole torus spectrum?

**Result.** In the zero-field, high-temperature three-dimensional Ising problem the odd rest energies below the next shell satisfy
$$
 \delta_{w,R}:=\max_{E\text{ in the band}}|E-m|\le C e^{-c w}
$$
for large integer spatial widths $w$ in correlation lengths and all sufficiently fine lattices $R\ge R(w)$, conditional on the estimates specified below. The proof bounds a signed matrix of local time correlations. It uses no total torus trace comparison from Theorem B.7 of the completeness paper. Three consecutive times already give a finite-volume test independent of a fitted mass. Extra times improve the exponential rate.

The same argument locates every odd level under a fixed ceiling below $3m$ at the corresponding quantized single-particle momentum. In a separated window the number of levels agrees with the shell multiplicity. There is an exponential error estimate on the **discrete** sum of a Lipschitz energy test. Replacing that sum by an area integral is a separate approximation.

The proof has two quantitative ingredients. Period doubling retains the second propagation path that would be lost at half a period. A signed analytic filter amplifies the location error of a pole while suppressing all higher energies. If the rest continuum support outside the first mass is bounded below by $\mu$, $m<\mu\le2m$, then **every**
$$
 0<\sigma<\frac{2m}{\pi}\arccos\frac{m}{\mu}
$$
is a sufficient exponential rate for the band width. For $\mu=2m$ this includes all $\sigma<2m/3$. With the additional finite-shell hypothesis below $3m$, canceling the other shells separately gives every strict rate below $2m\arccos(1/3)/\pi$ for the lowest cluster and its summed residues. The spatial exponent and the prefactors are conditional. We prove an optimality statement only for the specified class of linear energy filters.

The results depend on several recent preprints. We use the explicit propositions below as hypotheses. This note gives a conditional derivation and does not certify those preprints in their entirety.

## 1. Inputs and order of limits

Take the nearest-neighbour cubic ferromagnet at zero field with $\beta\uparrow\beta_c$, using step $1/R$ where $R$ is the nearest integer to the bulk second-moment length $\xi$. Take infinite Euclidean time, periodic spatial side $w$ with $wR$ sites in each direction, and the Perron-normalized row transfer $e^{-H_{R,w}/R}$ on the stationary row Hilbert space. Use the infinite lattice for the bulk comparison. Work in the odd sector of spin reversal. A smoothed spin has normalization $R^{-3}\sum_x f(x/R)b_R\sigma_x$, $b_R=(R^3/\chi)^{1/2}$ with bulk susceptibility $\chi$. Spatial Fourier sums use $R^{-2}\sum_x$. Physical momenta are in the centred Brillouin representatives of $(2\pi/w)\mathbb Z^2$ modulo $2\pi R\mathbb Z^2$.

We use the following source hypotheses on this same sequence.

* [Thermal scaling](https://hexagonmath.org/pdf/2612.07009v1#page=2) and [stable particles, Theorems 1.1 and 2.1](https://hexagonmath.org/pdf/2612.07015v1#page=3) give convergence of bulk smears to a massive, relativistic spin field with mass gap $m$ and positive spin residue. The lowest mass has finite multiplicity, at first unknown. Write $m<\mu\le2m$ for a lower bound on the remaining odd rest spectrum. One can take the next odd mass capped at $2m$ for the rest calculation. The vacuum is even.
* [Stable particles, Lemma 4.4](https://hexagonmath.org/pdf/2612.07015v1#page=14) gives the finite-cylinder nonvacuum gap $\gamma$ for any fixed $0<\gamma<m$ on a sufficiently large tail. [Scattering, §2.1 and Proposition 2.1](https://hexagonmath.org/pdf/2612.07019v1#page=5) give the even nonvacuum cylinder gap $2\gamma$ and, for the extension below $3m$, finitely many isolated odd shells with finite multiplicities below any fixed smaller ceiling.
* [Completeness, B.1–B.5](https://hexagonmath.org/pdf/2612.08012v1#page=60) supply relative mixing, the local frame on an enlarged tile and approximation of a sharp bulk row patch by finitely many noisy collar readings. [Lemma C.4](https://hexagonmath.org/pdf/2612.08012v1#page=70) supplies smooth mass-shell amplitudes and a finite list of local products spanning the shell directions on a compact momentum ball. The last assumption is used for the **lower count** and the inference of continuum multiplicity. It is not needed to bound the width of existing levels.

For the rest result below $2m$ one can use the parity-independent version of the frame estimate at the end of B.4, applied to centred vectors, and only the nonvacuum cylinder gap $b/2<\gamma<m$. The underlying continuum spectral assumptions are retained. Earlier preprints use their own counting arguments to establish those assumptions. We do not import the completeness paper's local trace bound B.6, total trace comparison B.7, momentum-fibre lower trace (B.10), or surjectivity of scattering maps. This is a deduction from the named estimates, without an independent construction of the critical theory.

All claims hold for sufficiently large integer $w$ and then sufficiently large $R$ depending on $w$. In particular they hold for dyadic widths. The periodic-row comparison and unit-tile partition below require integral widths. They use no doubling of the torus. Taking $R\to\infty$ at fixed $w$ refers to a bulk comparison error and does not presume a cylinder scaling limit at each width.

## 2. A finite test that can see a weakly coupled state

Choose a buffer energy $b<3m$ above the levels to be tested, and take $b/3<\gamma<m$ in the cylinder gap estimates. For the rest calculation use $m<y<b<\mu$ and test all odd levels at momentum zero up to $y$. Split the spatial row into $w^2$ unit tiles. Let $\Lambda_w$ be one tile enlarged by $d=\lceil K\log w\rceil$ in maximum distance, choosing $K$ from [Proposition B.4](https://hexagonmath.org/pdf/2612.08012v1#page=62) at ceiling $b$ with error $w^{-1}$. Let $E_\Lambda$ be conditional expectation on its spins, $V$ the odd local functions with the row norm, $\Pi_p$ the momentum projection and
$$
 T_p a = w\Pi_p a\quad(a\in V),\qquad P=\Pi_p\mathbf 1_{[0,b]}(H_{R,w})
$$
on the odd space. Define the local matrix
$$
 K_{w,R}(F,p)=T_p^* F(H_{R,w})T_p,\quad
 \langle a,K_{w,R}(F,p)c\rangle=
 R^{-2}\sum_{x\ {\rm on\ torus}}e^{ip\cdot x}
          \langle a,F(H_{R,w})U_x c\rangle .                    \tag{1}
$$
Here $U_x$ is a spatial translation, with $\Pi_p$ chosen using the indicated phase so that translations act as $e^{-ip\cdot x}$. The factor $w^2$ times the translation average gives exactly the mesh measure $R^{-2}$. All enlarged-tile norms coincide on a momentum eigenvector. B.4 therefore gives, with $\alpha_w=(1+w^{-1})^{-1}$,
$$
 w^2\|E_{\Lambda_w}f\|^2\ge\alpha_w\|f\|^2,\qquad
 A A^*\ge\alpha_w P,\qquad A=PT_p,\quad f\in\operatorname{ran}P .  \tag{2}
$$
For complex momentum vectors apply the real estimate to the real and imaginary parts before using translation covariance. A heat matrix at physical time $t$ is $K_{w,R}(e^{-tE},p)$, denoted $K_t(p)$.

For any nonnegative $F$ and a normalized band eigenstate at energy $E$,
$$
 \alpha_w F(E)\le\|K_{w,R}(F,p)\|.
$$
With $F(E)=e^{-tE}(e^{-E}-z)^2$ this gives a **mass-free width measurement**,
$$
 \operatorname{diam}\{E\le y\}_{p}
 \le 2 e^{y+ty/2}\sqrt{\alpha_w^{-1}
   \min_{0\le z\le1}\|K_{t+2}(p)-2zK_{t+1}(p)+z^2K_t(p)\|}.       \tag{3}
$$
Indeed $|e^{-E}-z|$ is bounded for every such state, and $|\log'|\le e^y$ on the range of their transfer values. The minimization is convex since the operator is positive and its quadratic coefficient is positive. Simultaneous operator-norm error bounds $\epsilon_i$ on the three measured matrices add $\epsilon_2+2z\epsilon_1+z^2\epsilon_0$ inside the norm bound before minimization. A small subset of trial spin operators cannot be substituted without proving (2) for that subset.

For **signed** filters one can do better than a square-root estimate. For a unit band eigenvector $f$ choose the local function $a=A^*(AA^*)^{-1}f$ using the inverse on the band. Then $\|a\|\le\alpha_w^{-1/2}$ and $PT_pa=f$. The remaining component of $T_pa$ lies above $b$ in that same momentum sector. Hence
$$
 |F(E)|\le\alpha_w^{-1}\left(\|K_{w,R}(F,p)\|
                  +\|T_p\|^2\sup_{E'>b}|F(E')|\right).           \tag{4}
$$
The inverse here proves existence. Evaluating the right side does not require the eigenvectors. Suppressing other low states exactly in the chosen vector is what permits a signed filter even in a degenerate band.

## 3. Comparing local time matrices to the infinite lattice

Write $K_{\infty,R}$ for the same mesh sum on the bulk lattice, with the local vector space defined by the same spins on a lifted tile. Let $I$ lift the function of these spins from the torus to the bulk. It commutes with the spin flip. Let $\ell_w=1+\log w$. For every fixed $0<c<m$, all sufficiently large $R,w$, all integer physical times $j\ge0$ and all torus momenta,
$$
 \begin{split}
 \|I^*I-1\|&\le C e^{-cw},\qquad
 \|T_p\|^2+\|K_{\infty,R}(1,p)\|\le C\ell_w^2,\\
 \|K_{w,R}(e^{-jE},p)-I^*K_{\infty,R}(e^{-jE},p)I\|
            &\le C e^{-cw}.                                    \end{split}\tag{5}
$$

First prove (5) with $c<m/3$. For this weaker statement choose $3c<\nu<m$. At centred displacements $|x|_\infty\le w/3$, the union of the two test supports fits spatially into a square of side $w/3+O(\ell_w)$ and is covered by $O(\ell_w^2)$ unit patches, independently of their separation in time. Enclose it in a rectangular lattice box of spatial sides slightly less than $w$ and with the time sides extended by $w/3$ at both ends. The distance to the boundary is at least $w/3-O(\ell_w)$. This box embeds in the cylinder because only the spatial directions are periodic. Apply bulk [Lemma B.1](https://hexagonmath.org/pdf/2612.08012v1#page=60) between the union and the boundary, with no additional pins. It bounds the logarithmic density ratio for the union **uniformly under each boundary assignment**. Condition the cylinder on that same boundary. The nearest-neighbour specifications inside agree, so averaging over the cylinder boundary changes the joint law by a relative error at most $C\ell_w^2\exp[-\nu(w/3-O(\ell_w))]$. No factor proportional to the boundary size or time is present in B.1. A relative error bounds the error on a signed product by that factor times the product of its two bulk $L^2$ norms, even on rare spin assignments. Applying the same argument to the single enlarged tile gives the norm comparison.

For larger centred displacements, apply B.1 separately to the two laws using distance $w/3-O(\ell_w)$ on the cylinder. Oddness makes the product of means zero. The bulk mesh tail outside this square is bounded by integrating the exponential with the actual distance to the translated support. Polynomial factors from the area, the number of patches and the $O(\ell_w)$ subtraction fit within any stated $c<\nu/3$. This proves (5). For the unfiltered norm bound use Cauchy–Schwarz to radius $C_1\ell_w$ and the same mixing estimate beyond. The sum in (1) costs only $O(\ell_w^2)$, uniformly in the dimension of $V$.

Any finite combination $F(E)=\sum_{j\ge1}a_j e^{-jE}$ therefore costs $C e^{-cw}\sum|a_j|$ in comparison. The same proof works for time-separated products of spin smears of fixed physical support in place of the two row variables, with bounded second moments from the bulk scaling and relative comparison. In that case the positive-time product preparing a vector is reflected on the left. The time gap $j$ is measured between the preparation boundaries.

### Propagation when a period is closed

Use the zero-field, isotropic, nearest-neighbour three-dimensional Ising setup of the band proof. All comparisons of periods in this section keep the inverse temperature and mesh fixed. The following argument uses only the ordinary positive transfer in each coordinate direction, the Gibbs specification and [the pinned mixing estimate of Goel, Lemma B.1](https://hexagonmath.org/pdf/2612.08012v1#page=60). See also [the row Markov representation and (4.1)](https://hexagonmath.org/pdf/2612.07015v1#page=13). There is no invocation of the spectral count B.7.

Use one direction temporarily as the transfer direction, with the other two periodic lengths in $[w,8w]$. These rectangles need the following justification. The proof of B.1 uses only the embedding of a cube around one patch of the first set, disjoint from the other set, even given earlier patch assignments. The cube of radius $\lfloor dR\rfloor-1$ embeds for $d\le w/3$ in all these cylinders. The [single-patch bulk cross-ratio estimate of Huang, Lemma 14.5](https://hexagonmath.org/pdf/2612.02399v2#page=75) under further pins applies inside the cube, averaging over its boundary as on p. 61. The telescoping cost is proportional to the number of patches needed to cover the first set. Thus the same bound holds on these rectangular cylinders, uniformly in the aspect ratios used here. The whole row costs $O(w^2)$ unit patches.

Write $P_s$ for the stationary Markov transition through physical distance $s$, in mesh units of $1/R$, $\pi$ for its stationary law and $k_s(i,j)=P_s(i,j)/\pi(j)$. Choose $c<\gamma<\nu<m$. At $s=\lfloor w/4\rfloor$, B.1 on two entire rows gives
$$
 \sup_{i,j}|k_s(i,j)-1|\le \exp(C w^2 e^{-\nu s})-1\le e^{-\gamma s}
$$
for sufficiently large $w$ and $R$. The left side dominates the centred $L^2(\pi)$ operator norm. Positivity and the semigroup law therefore give the rectangular cylinder gap $\gamma$ at all times. This also follows by repeating [the proof of stable particles Lemma 4.4](https://hexagonmath.org/pdf/2612.07015v1#page=14). The argument here uses B.1, whose own proof takes the earlier bulk mixing estimates as input.

For an even integer $\ell$ of order $K\log w$ with $K>2/\nu$, the same estimate gives $k_\ell(i,i)-1\le1$. By reversibility the squared $L^2(\pi)$ norm of $k_{\ell/2}(i,\cdot)-1$ is $k_\ell(i,i)-1$. Use the gap between two such half-intervals. Uniformly in the configurations,
$$
 k_s=1+u_s,\qquad
 \|u_s\|_\infty\le e^{-\gamma(s-\ell)}\quad(s\ge\ell),\qquad
 1\le Z_P:=\operatorname{Tr}P_P\le1+e^{-\gamma(P-\ell)}
 \quad(P\ge\ell).                                               \tag{I}
$$
In the last formula $P$ is a period length and $P_P$ its transition. The trace bound is just integration of $k_P(i,i)$ with $\pi(i)$. Its normalization is the Perron-normalized partition function. It uses no estimate on the number of low states.

In a periodic direction of length $P$, the law of any contiguous path segment of length $a$ is its stationary cylinder path law times $k_{P-a}(\mathrm{end},\mathrm{start})/Z_P$. This is an exact identity by closing the chain. For $P-a\ge\ell$ the relative error is at most $2e^{-\gamma(P-a-\ell)}$. It applies to arbitrary signed insertions by bounding their first absolute moment. In particular it applies to the square of a local function and transfers its $L^2$ norm. Every single probe used below occupies a span $D=O(1+\log w)$ in a spatial coordinate. The lifted norms in the adjoining geometries are uniformly comparable. One can see this either by the segment formula or by enclosing the single support with a buffer of $w/4$ and using B.1 in the bulk. The latter rough comparison is used only to bound the norms by constants.

### Two arcs, one periodic image

Fix the other two periods. Let $A,B$ be odd local insertions, keeping all displacements in the transverse directions fixed. Translate the support boxes into intervals $[0,D]$ and $[x,x+D]$ in the transfer direction, using a common padding to length $D$ and a common convention for the origin. Put $0\le x<w$. Let $C_P(x)=\mathbb E_P(\bar A B_x)$ at period $P$, and $C_\infty(x)$ in the cylinder opened in this direction with the two other periods unchanged. Write $N=\|A\|_{2,\infty}\|B\|_{2,\infty}$. Uniformly for the mesh displacements,
$$
 C_w(x)=C_\infty(x)+C_\infty(x-w)
           +O(e^{-\gamma(w-2D-2\ell)})N .                        \tag{II}
$$

When $r=x-D$ and $s=w-x-D$ are both at least $\ell$, integrate over two **independent** stationary path segments of length $D$. The density giving the periodic pair of segments is
$$
 \frac{[1+u_r(A_{\rm end},B_{\rm start})]
       [1+u_s(B_{\rm end},A_{\rm start})]}{Z_w}.
$$
The endpoint symbols here denote the row configurations of each segment. Oddness makes the term with neither $u$ vanish in the expectation. The term linear in $u_r$ gives the cylinder correlation $C_\infty(x)$ and that in $u_s$ gives $C_\infty(x-w)$, before the common division by $Z_w$. Indeed the latter glues the second segment to the first in the opposite order, keeping the labels and their complex conjugations fixed. The product term is bounded by $N e^{-\gamma(r+s-2\ell)}$. Each cylinder correlation has modulus at most $N$, so changing $1/Z_w$ to one costs at most $2N e^{-\gamma(w-\ell)}$. This gives (II).

For $x<D+\ell$ the whole direct pair fits inside a segment of length at most $2D+\ell$. The single-segment formula gives the same error to $C_\infty(x)$, and the opposite image itself is bounded by that error using the gap and oddness. For $w-x<D+\ell$ interchange the arcs. This covers overlapping insertions and avoids applying (I) at zero propagation length.

On the doubled torus both lifts $x$ and $x-w$ have absolute displacement at most $w$. Each pair fits in a segment of length at most $w+D$ there. The single-segment formula therefore gives
$$
 \left|C_w(x)-C_{2w}(x)-C_{2w}(x-w)\right|
             \le C e^{-\gamma(w-2D-2\ell)} N .                  \tag{III}
$$
For one insertion squared, even though its mean need not vanish, the single-segment formula directly compares its expectations at the two periods with error $O(e^{-\gamma(w-D-\ell)})$ times its cylinder expectation.

The point of (III) is that the direct and image displacements have **equal Fourier phase** at every momentum of the smaller torus. It would be incorrect to sum absolute differences against the direct infinite-cylinder kernel alone and claim the same exponential. In particular the opposite image near a half period can be of order $e^{-\gamma w/2}$.

### The Fourier comparison with constant approaching $m$

For time displacement $0\le t\le w$ on the original infinite-time cylinder, temporarily close time with period $4w$. The single-segment formula has a vacant gap at least $3w-O(D)$ and transfers every pair at the required accuracy. It applies also to the prepared smear products in the lower-count argument, for which the time support has a fixed extra clearance. Perform the following comparisons at the same lattice spacing:
$$
 (w,w,4w)\ \longrightarrow\ (2w,w,4w)\ \longrightarrow\
 (2w,2w,4w)\ \longrightarrow\ (2w,2w,8w).
$$
For each spatial doubling apply (III), holding the other displacement and time fixed. The phases coincide because each component of the momentum lies in $(2\pi/w)\mathbb Z$. The two lifts of every mesh position partition the doubled circle. The Fourier sum is the mesh sum with factor $R^{-2}$ on **both** tori, without a division by the enlarging spatial area. Its cost is at most a constant times $w^2$. For the final time doubling compare to the same opened time cylinder with both spatial lengths $2w$. The initial and final auxiliary lengths both leave gaps of at least $3w-O(D)$. All transverse lengths are in the range of (I).

Telescope this comparison over $w,2w,4w,\ldots$ retaining the same patch, spin functions, displacement time and momentum. All norms in the estimates are uniformly bounded by constants times the original norms. The first step has cost bounded by
$$
          C w^2 e^{-\gamma(w-2D-2\ell)}
                \|A\|_{2,w}\|B\|_{2,w},
$$
and each subsequent step has the same bound at the larger width with the new logarithmic buffer. For any $c<\gamma$ their sum costs at most $C_c e^{-cw}\|A\|_{2,w}\|B\|_{2,w}$. At fixed $R$ this sequence tends to the infinite-lattice Fourier sum. For example, open the auxiliary time circle and use the original single-box comparison of §3 at the growing widths. That weaker estimate tends to zero, which identifies the limit without entering the new rate. A single squared insertion treated in the same telescoping gives the norm comparison.

For $t\ge w$ it suffices to bound the two Fourier sums separately. On the cylinder, the odd gap gives $w^2 e^{-\gamma t}$ times the norm product using the elementary momentum projection bound. In the bulk, B.1 bounds the product by $C(1+\log w)^2 e^{-\nu d}$ times the bulk norm product with $d$ the maximum of the time and spatial separations after allowing for the supports. Summing with mesh area gives at most a polynomial in $w,t$ times $e^{-\nu(t-O(D))}$. These bounds include the $t\ge w$ case even when the polynomial degree in the signed filter is large. For the unfiltered local Gram bound use exactly the original near and far spatial summation in §3.

This proves (5) with **any $0<c<m$**, with no new width-to-mesh assumption. The proof uses the isotropic nearest-neighbour Gibbs weights when interchanging the transfer direction, not Lorentz invariance at finite mesh. It does use a short-time mixing consequence for the full row. It does not import the completeness paper's total trace comparison. A general theory with only a vacuum spectral gap but no relative row-density estimates need not pass this argument. Cancellations of ordinary single-winding corrections are not assumed and the optimal spatial constant is unknown.

## 4. A bulk estimate allowing arbitrarily chosen local vectors

For fixed $w$ consider a heat polynomial $F_p(E)=\sum_{j=1}^{J}a_j(p)e^{-jE}$ with real coefficients continuous in $p$, bounded on the set considered. The degree and coefficients can depend on $w$. Suppose that at momentum $p$ all odd continuum energies except for $r$ directions, counted with multiplicity, satisfy
$$
                       e^{E/2}|F_p(E)|\le B .
$$
This means a fibre statement for almost every continuum momentum in the specified open set. Then, on any compact subset of that set,
$$
 \limsup_{R\to\infty}\ \sup_p
        s_{r+1}\big(K_{\infty,R}(F_p,p)\big)
                  \le C\ell_w^2 B .                              \tag{6}
$$
Here $s_j$ denotes a singular value. For $r=0$ it is an operator norm bound. It suffices that the hypothesis hold throughout shrinking neighbourhoods of the compact subset with bounds tending to $B$. For example, an isolated mass gives a dispersion curve. A filter that vanishes exactly at its rest value has an arbitrarily small bound on this branch in a small neighbourhood of zero momentum. Along any sequence of momenta escaping to infinity in the Brillouin representatives, the same operator norms tend to zero for fixed $w$ and bounded coefficients.

**Why the constant is independent of the number of row configurations.** We spell out the adaptation of [the local fibre comparison (S7)–(S9)](https://github.com/arivero/chatpublic/blob/d666161cc79995e9add9fe4a7575633f9f3abeae/discussions/2026-12-24-hexagon-survey/2026-12-26/27/pole/separation.md#6-passing-the-local-test-to-a-continuum-fibre). Enclose the fixed square in a bulk box with a collar in times $(-1/8,1/8)$, enlarging the spatial support by at most one unit on each side. [Lemma B.5](https://hexagonmath.org/pdf/2612.08012v1#page=63) gives a finite noisy reading $W$ for any precision $\eta>0$. Replace a unit row vector $a$ by the conditional mean $\mathbb E[a\mid W]$ averaged over the independent noise at fixed spins. This replacement is odd by the flip-invariant partition, is supported in the collar and has $L^2$ norm at most one. For each integer gap $j\ge1$ use the time-reflected replacement on the left. The two applications of B.5 cost at most $2\eta$ per displacement since the other insertion is outside the box and collar. One may average the error bound over the other reading's noise. Uniform spatial mixing at large distance gives a summable envelope, independent of precision. The summed error tends to zero as $\eta\downarrow0$ at fixed $w$.

Prepare each replacement by shifting it forward by $a_R=\lfloor R/4\rfloor/R$ in time and reflecting this convention on the left. Its transfer time is now $j-2a_R$. The space of replacement functions is spanned by finitely many noise-averaged indicators of reading cells, projected to odd parity. Their coefficients are bounded by $1/\sqrt{\mathbb P(W=i)}$ for a unit row input. The noisy cells of positive Lebesgue measure have probabilities bounded below on a sufficiently fine tail at fixed $w,\eta$, by tightness of the smeared fields and the strictly positive Gaussian density. Discard null cells. No lower bound uniform in $w$ or $\eta$ is required.

For this fixed finite list the spatially summed kernels converge to the continuum Fourier matrices. The noise-averaged cells are bounded Lipschitz functions of finitely many step-field integrals. Approximate their boxes by smooth smears in $L^2$ using the common susceptibility normalization, as in [Appendix B.4, p. 65](https://hexagonmath.org/pdf/2612.08012v1#page=65). Convergence holds also with translations converging in physical units. Extend kernels to mesh cells. The exponential spatial envelope gives convergence in $L^1$. Their continuum Fourier transforms differ from the discrete sums by the factor $\prod_{i=1}^2\operatorname{sinc}(p_i/(2R))$, bounded below by $(2/\pi)^2$ in the Brillouin representatives. Thus convergence holds uniformly on compact momentum sets. For escaping momenta the Riemann–Lebesgue lemma gives zero.

The continuum filter on the prepared vectors is $e^{E/2}F_p(E)$. For the unfiltered Gram of the prepared vectors use reflection with zero extra gap. Its pullback by the finite reading coefficients has norm at most $C\ell_w^2+o(1)$. The corresponding unfiltered mesh Gram has that bound by the contraction of the replacements and the same spatial summation as (5), and the fixed finite matrices converge also at zero extra gap. This is the step that prevents a factor depending on small cell probabilities in (6). In continuum fibres, the exceptional directions give a matrix of rank at most $r$ and the remaining matrix has quadratic forms bounded in absolute value by $B$ times this unfiltered Gram. The same holds after pullback. This yields the stated singular-value bound almost everywhere. The Fourier matrices for the full polynomial and for the unfiltered Gram are continuous in $p$, so the bound extends to every point of the open set, including prescribed grid momenta. Taking first $R$ large at fixed $w,\eta$, then $\eta$ small proves (6).

In (6) the time offset $1/2$ occurs only in the upper bound for arbitrary sharp row functions. For fixed products of smeared fields in positive time no collar is necessary. For their actual preparation the limiting filter is simply $F_p(E)$.

## 5. Exponential width without a torus trace

First consider zero momentum. A particularly short proof uses only two local time matrices to compare with the continuum. For fixed $m<y<b<\mu$ put
$$
 F(E)=e^{-tE}(e^{-E}-e^{-m}),\qquad
 t=\lfloor cw/b\rfloor,\quad 0<c<m .
$$
The rest contribution to the bulk test vanishes at $p=0$. All other energies are at least $\mu$, so (6) bounds the bulk norm in the fine limit by $2C\ell_w^2 e^{-(t-1/2)\mu}$. Equations (4) and (5) now give, on all odd rest levels $E\le y$,
$$
 e^{-tE}|e^{-E}-e^{-m}|
 \le C\left[e^{-cw}+\ell_w^2e^{-(t-1/2)\mu}
                   +\ell_w^2e^{-tb}+\varepsilon_{w,R}\right].     \tag{7}
$$
Here $\varepsilon_{w,R}$ can be taken as the positive excess over the bulk upper estimate at this $w,t$, with $\varepsilon_{w,R}\to0$ as $R\to\infty$ at fixed $w$. Choose $R(w)$ making it at most $e^{-cw}$. Since $t\le cw/b$, this first gives $|E-m|\le C_b\ell_w^2 e^{-cw(1-y/b)}$. Inserting $E=m+o(1/w)$ in the prefactor gives the stronger exponent $c(1-m/b)$ with the same polynomial loss. Thus any rate strictly below $m(1-m/\mu)$ is available without a count of the states.

### A filter with alternating coefficients

For any positive integer step $h$ set
$$
 A_h=\operatorname{arcosh}(2e^{hb}+1),\qquad
 B_h(E)=\operatorname{arcosh}(2 e^{h(b-E)}-1)\quad (E\le b),
 \qquad k=\lfloor cw/A_h\rfloor .
$$
Use the Chebyshev polynomial $T_k$ and the filter
$$
 F_k(E)=e^{-E}(e^{-E}-e^{-m})
       \frac{T_k(2e^{h(b-E)}-1)}{\cosh(k A_h)} .                 \tag{8}
$$
The last factor as a polynomial of $e^{-hE}$ has only positive roots. Its absolute coefficient sum is its absolute value at $-1$, exactly one. This statement concerns the argument $e^{-hE}$, not $E$. Hence (5) costs at most $2Ce^{-cw}$. For $E\ge b$ the last factor has modulus at most $1/\cosh(k A_h)$, bounded by $C_b e^{-cw}$. The factor $e^{-E}$ pays for the collar displacement. Below $b$ the factor is $\cosh(k B_h(E))/\cosh(k A_h)$. With the same order of limits (4)–(6) prove
$$
 |e^{-E}-e^{-m}|\le C_b \ell_w^2 e^{-k B_h(E)},\qquad E\le y .
$$
Using the first exponential estimate to replace $E$ by $m$ in the exponent, and taking the fixed buffer arbitrarily close to $\mu$, gives
$$
 \boxed{\quad \delta_{w,R}\le C_\sigma e^{-\sigma w}
 \quad\text{for every}\quad
 0<\sigma<m
 \sup_{h\in\mathbb N,\ h\ge1}
 \frac{\operatorname{arcosh}(2e^{h(\mu-m)}-1)}
      {\operatorname{arcosh}(2e^{h\mu}+1)} .\quad}                \tag{9}
$$
Each claimed rate uses a single fixed $h$, $c$ and $b$, and its own $R(w)$. This is a sufficient exponent. No optimality claim is made. As $h$ grows the fraction tends to $1-m/\mu$, approaching from above for sufficiently large $h$ since both inverse hyperbolic cosines have the same additive $\log 4$ in their large-argument expansions.

## 6. The odd shells on the momentum grid

Here we use the full odd spectrum premise of [scattering, Proposition 2.1](https://hexagonmath.org/pdf/2612.07019v1#page=5). The same proof below $2m$ requires only the corresponding narrower spectral premise. Fix
$$
          m<y<y_0<y_1<b<3m.
$$
List the distinct odd masses $m_j<b$ with multiplicities $n_j$. Set $\omega_j(p)=\sqrt{m_j^2+|p|^2}$ and $z_j(p)=e^{-\omega_j(p)}$. The list is finite. We claim the following for all sufficiently large $w$ and all $R\ge R(w)$.

1. Every odd eigenvalue $E\le y_1$ is within $Ce^{-\sigma w}$ of one of the $\omega_j(p)$ at its own grid momentum. All such momenta stay in a fixed ball.
2. For each $\omega_j(p)\le y_0$ exactly $n_j$ eigenvalues lie in that cluster, including degeneracy. Their summed Gram on any specified finite list of local smeared probes converges to the corresponding continuum shell Gram with an exponentially small error. The exponent in this last assertion may be smaller than in the first.

**Location.** Use (8) with $e^{-E}-e^{-m}$ replaced by
$$
                  \prod_{j}(e^{-E}-z_j(p)).
$$
The absolute coefficient sum increases by at most $2^{\#\{j\}}$. The continuum test vanishes on all listed mass shells and is bounded after the collar displacement on all other odd support by $C_b e^{-cw}$. For bounded momenta (6) applies uniformly. For escaping momenta use the vanishing statement of §4. More explicitly, at fixed $w$ a sequence of putative exceptions with $R\to\infty$ would have either a convergent subsequence of momenta or one escaping to infinity. Both contradict those bounds with an added tolerance $e^{-cw}$. This yields one threshold $R(w)$ for the whole grid.

By (4), for $E\le y_1$ the absolute value of the displayed product is bounded by $C_b\ell_w^2 e^{-k B_h(y_1)}$. If $|p|>y_1+1$ each factor has magnitude at least $e^{-y_1}(1-e^{-1})$. This excludes that region. In the remaining compact ball the distinct $z_j$ have a positive minimum separation, so all but the nearest factor are bounded below independently of $w,R$. Converting the nearest transfer difference back to energy proves the first assertion. Any fixed
$$
             0<\sigma<c\,B_h(y_1)/A_h
$$
works, with a choice of sufficiently large thresholds. In particular no relativistic dispersion assumption is made about the microscopic transfer matrix.

**Upper count.** In this ball consider a target with $\omega_j(p)\le y_0$. Let
$$
 L_{j,p}(z)=\prod_{i\ne j}\frac{z-z_i(p)}{z_j(p)-z_i(p)},\qquad
 F_{j,p}(E)=e^{-t(E-\omega_j(p))} L_{j,p}(e^{-E})^2 .
$$
Take integer $t=\lfloor\theta w\rfloor$ with $0<\theta y_0<\min(c,\sigma)$. The coefficients of $L_{j,p}$ are bounded uniformly on the ball. The full filter has coefficient sum at most $C e^{t y_0}$ over the indicated targets. Apart from the target shell of multiplicity $n_j$, the collar-corrected continuum filter is zero on the other listed shells and bounded by $C e^{-t(b-y_0)}$ above $b$. Hence
$$
 s_{n_j+1}(K_{w,R}(F_{j,p},p))
 \le C\big[\ell_w^2 e^{-t(b-y_0)}+e^{-cw+t y_0}\big]+e^{-cw}
                                                                 \tag{10}
$$
by (5)–(6), increasing $R(w)$ at fixed $w$. One can apply (6) on a slightly larger ball with the factor $e^{t\omega_j(p)}$ stripped out before multiplying back. It follows that (10) tends to zero. Since $F_{j,p}=1+O((1+t)e^{-\sigma w})$ on the target cluster, a cluster with dimension exceeding $n_j$ would give at least $n_j+1$ eigenvalues of (1) at least $\alpha_w/2$ by (2) and the minimum principle. This proves the upper count, including directions invisible to a single spin.

**Lower count and residues.** For a fixed finite list of positive-time odd products $O_a$ as in Lemma C.4, write $W_p$ for the matrix of columns
$$
                  w\Pi_p\,\mathbb E[O_a\mid\text{row }0].
$$
Use the lattice smears at the same physical positions. These columns have uniformly bounded norm by local moments and spatial mixing. Write $M_j(p)$ for $2\pi$ times the matrix of continuum shell components in the convention with momentum measure $d^2p$. By the fixed-probe version of (5), followed by bulk convergence of smears at fixed $w,t$,
$$
 \| W_p^* F_{j,p}(H_{R,w}) W_p - M_j(p)^* M_j(p) \|
 \le C\big[e^{-cw+t y_0}+e^{-t(b-y_0)}\big]+e^{-cw}.              \tag{11}
$$
Indeed, the normalized Fourier sum at that momentum of the continuum time correlation contains exactly $M_j^*M_j$ at this shell, because the filter equals one there. All other listed contributions vanish. The rest costs the supremum of the filter above $b$ times the unfiltered spatial Gram bound. These statements first hold almost everywhere and then everywhere by continuity of the full Fourier matrix and of the shell components. The $e^{-cw}$ tolerance is chosen at fixed $w$ for the finite list and grid inside the fixed ball. The list needs no mesh-uniform convergence rate.

Replace the filter on the torus by the projection $P_{j,p}$ onto the target cluster among $E\le y_1$. On that cluster the error is $O((1+t)e^{-\sigma w})$. Near another root the polynomial square costs $O(e^{-2\sigma w})$ even before the factor at most $e^{ty_0}$. Above $y_1$ the error is $O(e^{-t(y_1-y_0)})$. These three errors decrease exponentially. Thus for some $\sigma'>0$
$$
           \|W_p^*P_{j,p} W_p - M_j(p)^*M_j(p)\|
                       \le C e^{-\sigma' w} .                    \tag{12}
$$
This compares **summed** overlaps. It makes no claim about a preferred basis of exactly or approximately degenerate states.

To force the lower count, choose the fixed finite list from [Lemma C.4](https://hexagonmath.org/pdf/2612.08012v1#page=70) spanning the target shell throughout the compact ball. Its $n_j$-th positive Gram eigenvalue has a uniform positive lower bound by continuity and compactness. Equation (12) proves $\operatorname{rank}P_{j,p}\ge n_j$. A finite union of such lists covers all the finitely many shells. The lower proof genuinely uses access to all these directions. Width and upper count do not require such a list.

### Two consequences

**Rest spin weight.** Include the single normalized spin field with a smooth nonnegative spacetime smear $f$ of positive time support and a nonzero overlap at rest. In the continuum its rest Gram on the lightest shell is $Z|\int f(t,x)e^{-mt}\,dt\,d^2x|^2/(2m)$ using the covariance normalization $Ze^{-m|x|}/(4\pi|x|)$. In the corresponding torus band the column is the same scalar multiplier, up to the mesh and band errors, times $u=wP_m b_R\sigma_{0,0}$, where $P_m$ is the zero-momentum lightest cluster. More precisely each spectral amplitude of $u$ is multiplied by the Riemann sum at its energy. Uniform convergence of these sums on a compact energy interval and the strictly positive limiting multiplier bound $\|u\|$ from above and below by (12). Choose $R(w)$ also to make the smearing error at most $e^{-cw}$. It follows that
$$
                     \|u\|^2=Z/(2m)+O(e^{-c' w}).                \tag{13}
$$
The scaled rest weight is independent of the smearing used to obtain this conclusion. Neither (13) nor (3) alone excludes several directions at a common energy.

**A Lipschitz comparison.** Let $\psi$ be Lipschitz on the positive half-line, zero on $[y,\infty)$. Every state contributing to its odd trace belongs to one of the counted clusters with $\omega_j(p)\le y_0$ on a sufficiently large tail. All omitted continuum grid entries also vanish. Thus
$$
 \left|\operatorname{Tr}_{\rm odd}\psi(H_{R,w})
   -\sum_{p\in(2\pi/w)\mathbb Z^2}\sum_j n_j\psi(\omega_j(p))\right|
       \le C w^2\,\operatorname{Lip}(\psi)\, e^{-\sigma w}.      \tag{14}
$$
There are $O(w^2)$ relevant grid points. The constant and fineness threshold can be chosen independently of $\psi$ with the stated support. This estimate compares to the grid sum only. A discontinuous energy count can jump at a shell within the energy uncertainty of the boundary. An area integral for a Lipschitz test has its own discretization error. In [Theorem B.7](https://hexagonmath.org/pdf/2612.08012v1#page=66) the comparison to an area integral uses the stronger regularity of the cutoff.

## 7. What this establishes about multiplicity

The width in (9) is more than sufficient for [the spatially averaged replica argument](https://github.com/arivero/chatpublic/blob/d666161cc79995e9add9fe4a7575633f9f3abeae/discussions/2026-12-24-hexagon-survey/2026-12-26/27/pole/overlap-width.md), which requires $\delta_{w,R}w(\log w)^{3/2}\to0$. Take the common fine tail of all estimates for a fixed probe list. Decompose real signed smears within each slab into differences of nonnegative smooth smears with the same clearance, then expand products. This gives a finite list suitable for the replica argument with the same spanning implication. The single-spin normalization follows from (13). Under the additional replica sign, local conditional-moment and spectral inputs of that argument, its upper bound forces the second rest singular value to vanish. Equation (12) and full rank at rest then give multiplicity one. No step selecting the spectral filter assumed that this multiplicity was one.

The substantive reduction is from a total spectral count to an operator norm on a logarithmically enlarged row patch. The comparison still needs all odd functions of that patch unless a smaller family is independently proved to satisfy the frame bound. Neither a fixed lattice nor a width sequence at insufficiently fine spacing tests all the hypotheses. In particular the available inputs give no explicit $R(w)$, no error rate in the lattice spacing at a fixed width, no uniform estimate along every joint trajectory, and no implication for a gauge theory without the corresponding local comparison.

## 8. A sharp amplification rate for signed heat readings

There is a stronger choice of filter when the spacing between Euclidean readings can be selected. Assume the hypotheses of (4)–(7), in particular the uniform odd-sector lower bound $\gamma>0$ on lattice energies. For any fixed $0<m<y<b<\mu$ the bound becomes
$$
 \boxed{ \delta_{w,R}\le C_\sigma e^{-\sigma w}
 \quad\text{for every }\
 \sigma<m\frac{2}{\pi}\arccos(m/\mu) .}                 \tag{15}
$$
This exponent improves the large-step value $m(1-m/\mu)$. The optimality assertion below concerns only a specified filter problem. Neither optimality of the spatial comparison factor $m/3$ nor sharp finite-volume convergence of the actual energies is asserted.

**Noninteger times.** Equations (5) and (6) also hold for a fixed finite set of real times at least one, rounding to mesh times that converge to them. Round $jh$ to $\lfloor Rjh\rfloor/R$ with the same value in both $1+jh$ and $2+jh$, so the transfer difference still has its exact root. In (5) choose the nearest mesh time on both sides, since the argument used only the spatial dimensions of the two supports. In (6) the times can converge because the two prepared supports remain separated. At each fixed $w$ only finitely many times will be used. In evaluating the filter at a lattice eigenvalue the rounding error at a single reading is at most $C/R$, since $\sup_{E\ge0} E e^{-E/2}<\infty$. The same observation applies with the collar factor for times at least one, by taking a sufficiently fine mesh. Thus these errors fit within the chosen tolerance by increasing $R(w)$. There is no assumption of uniform continuum convergence for an unlimited number of times.

### Construction with a linear number of readings

Fix $0<c<m$ and a small constant step $h>0$. Put
$$
 d_h=\tanh(h b/2),\qquad \Theta_h(E)=
 \frac{2}{\pi}\arccos\frac{\tanh(h E/2)}{d_h}\quad(0\le E\le b),
 \qquad T=\frac{2cw}{\pi}.
$$
For $|z|<1$ consider the analytic function
$$
 P(z)=
 \frac{\cosh\!\left(T\arccos\frac{1-z}{d_h(1+z)}\right)}
      {\cosh(\pi T/2)} .
$$
The fractional linear map has positive real part. On this half-plane the inverse cosine has a branch with real part between zero and $\pi/2$, cut along $[1,\infty)$. Its two signs across that cut give the same hyperbolic cosine. The branch at one is removable since the outer function is even. This proves holomorphy on the disk. Since $|\cosh(A+iB)|\le\cosh A$ for real $A,B$, we have $|P|\le1$. In particular the real Taylor coefficients obey $|p_j|\le1$ by Cauchy's estimate.

At $z=e^{-hE}$ the transformed argument is $\tanh(hE/2)/d_h$. For $E\ge b$ the inverse cosine is purely imaginary, and below $b$ it is real. Hence
$$
 |P(e^{-hE})|\le 2e^{-cw}\quad(E\ge b),\qquad
 P(e^{-hE})\ge\tfrac12 e^{-cw(1-\Theta_h(E))}\quad(E\le b).
$$
Take $n=\lceil cw/(h\gamma)\rceil$ and truncate to $P_n$. On **all** $E\ge\gamma$ the tail is bounded by $e^{-cw}/(1-e^{-h\gamma})$. This uniform estimate uses the cylinder gap. The coefficient sum of $P_n$ is at most $n+1$ in absolute values. All coefficients can be generated without any lattice data.

Use the signed filter
$$
 F(E)=e^{-E}(e^{-E}-e^{-m})P_n(e^{-hE}).
$$
It requires at most $2(n+1)$ readings at $1+jh,2+jh$, $0\le j\le n$. Its coefficient sum costs $O_h(w)$ in (5). At rest the multiplier kills the shell exactly. On the other bulk energies it is bounded by $C_h e^{-cw}$ after multiplication by $e^{E/2}$. The leakage in (4) satisfies the same bound. Combining (4)–(6) gives
$$
 |e^{-E}-e^{-m}|\le C_{h,b}(w+\ell_w^2)e^{-cw\Theta_h(E)}
 \qquad(\gamma\le E\le y).
$$
Here we absorbed the truncation in the lower bound on $P_n$ using $\Theta_h(y)>0$. The estimate first gives $E=m+o(1/w)$, so $\Theta_h(E)$ can be replaced by $\Theta_h(m)$ at bounded cost. Taking $h$ arbitrarily small but fixed makes the latter tend to $2\arccos(m/b)/\pi$. Choosing $c,b$ below their limiting values proves (15). Using the product of transfer differences in §6 in place of the single root gives every shell location exponent below $2c\arccos(y_1/b)/\pi$.

### What is optimal in this construction?

For any finite sum of heat readings with nonnegative times and coefficient norm $e^{o(w)}$ we have $\sup_{\operatorname{Re}E>0}|F(E)|\le e^{o(w)}$. Suppose also $|F(E)|\le e^{-cw+o(w)}$ on the entire real ray $E\ge b$. In the vertical strip $0<\operatorname{Re}u<\pi/2$, $E=b\sin u$ lies in the right half-plane. The boundary at $\operatorname{Re}u=0$ maps to the imaginary axis. The other boundary maps to $[b,\infty)$ since $\sin(\pi/2+it)=\cosh t$. The three-lines inequality applied to $F(b\sin u)$ gives
$$
 \log|F(b\sin u)|\le -cw\,\frac{2\operatorname{Re}u}{\pi}+o(w).
$$
Using the local inverse sine near $m$ and Cauchy's derivative estimate on a circle of radius $1/w$ yields
$$
 |F'(m)|\le\exp\left[-cw\,\frac{2}{\pi}\arcsin(m/b)+o(w)\right].
$$
The explicit filters have $|F'(m)|=e^{-2m}|P_n(e^{-hm})|$, approaching that exponential rate as $h\downarrow0$. Consequently the factor $2\arccos(m/b)/\pi$ is the best limiting rate for a linear signed null with this coefficient budget and uniform high-energy leakage. A nonlinear estimator, a known thinner spectral set, or stronger spatial input is outside this comparison.

### A stronger rest result when the whole odd-shell premise is available

With the odd-shell classification below $3m$, one need not stop the rest width bound at the **second** mass $\mu$. For any fixed $b<3m$ above the target use the product over **all** listed distinct masses $m_i<b$ in the signed filter, as already done in the momentum-grid argument. This costs a fixed coefficient factor $2^{\#\{i\}}$ at fixed $b$. First localize the eigenvalues below a fixed $y_1<b$ with the uniform exponent for $y_1$. On the lowest rest cluster all factors except $e^{-E}-e^{-m}$ are then bounded below; in the analytic filter's exponent replace $E$ by $m+o(1/w)$ by the first localization. Let $b$ approach $3m$ only in selecting a requested strict rate. This gives
$$
 |E-m|\le C_\lambda e^{-\lambda w}
 \quad\text{for every }\quad
 \lambda<m\,\frac{2}{\pi}\arccos(1/3)
$$
for the lowest odd rest cluster, about $0.784m$ as boundary of the proven range. One must still select that cluster below the next shell. With only the narrower spectral premise retain its own ceiling. No uniformity in the number or separation of masses as $b\uparrow3m$ is assumed.

The same improvement works for the summed fixed-probe residues of a selected shell. At rest choose a fixed $b>m$ and $m<y_1<b$. Write $P_w(E)$ for the analytic factor in §8 and $\Theta_h$ for its decreasing exponent fraction. Use
$$
 F_w(E)=e^{m-E}\,\frac{P_w(E)}{P_w(m)}
 \left[\prod_{m_i<b,\ m_i\ne m}
 \frac{e^{-E}-e^{-m_i}}{e^{-m}-e^{-m_i}}\right]^J.
$$
Use the truncated Taylor polynomial, so the mesh comparison costs at most a polynomial times $e^{-cw\Theta_h(m)}$. The same rate bounds the continuum leakage at $E\ge b$. At the target cluster the departure from one is bounded by the relative truncation error and $O(w)$ times its location error; use the smooth full factor for this derivative. At other clusters below $y_1$ a crude bound is $C_J e^{cw(1-\Theta_h(m))}e^{-J\sigma_1w}$, where $\sigma_1>0$ is the uniform coarse location exponent at $y_1$. Take a sufficiently large fixed $J$. For torus energies above $y_1$ the bound is a polynomial times $e^{-cw(\Theta_h(m)-\Theta_h(y_1))}$, by the normalized full factor and its uniform truncation error. Choose $y_1$ close to $b$ so $\Theta_h(y_1)$ is arbitrarily small. The probe norm stays bounded, and the fixed-width finite-list comparison error can again be requested below $e^{-cw}$. The summed target Gram therefore admits every strict exponent below $c\Theta_h(m)$, after these choices. The subsequent conversion to the rest spin weight by a positive smear preserves every strictly smaller rate. This conclusion requires the signed filter, arbitrary fixed multiplicities of its nuisance roots and the ordered fineness thresholds, with no derivative estimate on microscopic lattice correlators.

## 9. Pointwise rank from the cyclic analytic core

Here is an alternative to treating Lemma C.4 as an independent rank hypothesis. It uses precisely the disjoint-slab density and vector-valued tube covariance described at the start of [Goel C.3 and the boost step on pp. 69–70](https://hexagonmath.org/pdf/2612.08012v1#page=69). Bare Hilbert-space cyclicity alone would give only almost-everywhere spanning.

Let ${\cal P}$ be the complex span of odd spin-field products with smooth real compact test factors in disjoint strictly positive-time slabs. Assume ${\cal P}\Omega$ dense in the odd space. Fix an isolated massive shell of multiplicity $n$. Use a smooth local Wigner frame for its momentum fibres, with Lebesgue measure $d^2p$, and write $\Phi_A$ for the corresponding wavefunction. On this shell the two boost generators have the form $K_i=i\omega\partial_i+$ smooth order-zero matrices, $\omega=\sqrt{m_j^2+|p|^2}$, including the density term. No analytic frame is needed. On any compact momentum ball evaluation at $p$ is bounded by the shell graph norm through order two,
$$
 |\Phi(p)|\le C\big(\|\Phi\|+\sum_i\|K_i\Phi\|+\sum_{i,j}\|K_iK_j\Phi\|\big).
$$
Indeed the graph norm controls local $H^2$ by solving for the first derivatives and then the second, using a slightly larger ball. Apply Sobolev embedding in two dimensions. These bounds pass from the full Hilbert norm of the boost derivatives because the shell projection reduces boosts.

For $A\in{\cal P}$, real boosts act on the analytic vector-valued product at ordered Euclidean points by transforming the points. Every imaginary time difference, including the first clearance, lies strictly inside the tube cone. Compactness of the product supports therefore gives a complex neighborhood of any **fixed real** boost parameter in which all transformed points still lie in the tube. The resulting integral is holomorphic in Hilbert norm there. The same holds for any finite product of boosts with independent complex parameters near a fixed real tuple. In particular for every unit spatial direction $u$,
$$
 t\longmapsto U(\Lambda_u(t)) A\Omega
$$
is real analytic also in the two-boost graph norm. Differentiate the multiparameter orbit in up to two additional left boost parameters at zero. The bounded evaluation inequality then makes $t\mapsto \Phi_{U(\Lambda_u(t))A}(p_0)$ real analytic on the real line. Every derivative at zero is the evaluation of a vector from ${\cal P}\Omega$. Indeed infinitesimal boosts differentiate the scalar Euclidean points by a rotation vector field times a fixed imaginary constant, and integration by parts puts that field on the smears without changing their support. Derivatives of the smears may have large norms; convergence of the Taylor series is supplied by the tube of the **point vectors** before integration, not by an analyticity assumption on the compactly supported tests.

If a nonzero row $v^*$ annihilates all probe evaluations at $p_0$, it therefore annihilates the evaluations of all these boosted probes there for all real rapidities. In a massive representation each boosted evaluation is an invertible fibre map applied to $\Phi_A(\Lambda^{-1}p_0)$. This holds pointwise by continuity. Any two positive timelike momenta with the same mass are related by a pure boost: take its direction along the difference of the spatial momenta so the orthogonal components coincide. The rank deficiency would thus persist at **every** momentum on the shell. A countable dense list spans almost everywhere, since otherwise the measurable orthogonal complement of its pointwise spans would supply a nonzero square-integrable section orthogonal to the projected dense set. This contradiction proves rank $n$ everywhere.

For several isolated masses, positive Euclidean time translates of a word stay in ${\cal P}$. At a given momentum the distinct transfer values form an invertible finite Vandermonde for the first finitely many integer translates. Thus all shell rows together have full rank at each point. A finite subcover of the compact momentum ball gives one finite list with a uniform lower singular value. This proves exactly the required version of C.4 assuming the indicated reconstruction and dense core. The additional boost input matters: an arbitrary dense translation-stable space can consist of smooth wavefunctions vanishing at a prescribed point.

## 10. Replacing the growing square by a fixed one after the count

Fix $m<y<y_0<y_1<b<3m$ and choose the finite simultaneous list above on the fixed momentum ball. For a momentum $p$ let $P_{\rm tar}$ be the sum of torus cluster projections with $\omega_j(p)\le y_0$, and $P_{\rm low}$ the odd $p$-projection through $y$. On the proven tail $P_{\rm low}\le P_{\rm tar}$. Let $W_p$ be the columns in §6. The positive eigenvalues of $\sum_{\omega_j(p)\le y_0}M_j^*M_j$ are uniformly bounded below by the simultaneous lower singular-value bound squared: deleting rows compresses the row Gram. The rank equals the sum of the corresponding multiplicities. Apply (12), then the upper count, to obtain
$$
 P_{\rm tar} W_p W_p^*P_{\rm tar}\succeq c P_{\rm tar}
$$
for a fixed $c>0$ on the tail. The lower bound therefore holds on $P_{\rm low}$ as a quadratic form.

For each word $O$ from this list set $X=\mathbb E[O\mid{\rm row}\ 0]$, $X_s=\mathbb E[O\mid\Lambda_s]$, where $\Lambda_s$ is the square of radius $s$ on row zero centered under the fixed spatial supports. For large integer $s\le w/4$, B.1 applies with $U=\operatorname{supp}O,\ V={\rm row}\ 0\setminus\Lambda_s,\ N=\Lambda_s$, since the words lie at strictly positive times. Its conditional density ratio yields
$$
 |X-X_s|\le C e^{-\nu s}\mathbb E[|O|\mid\Lambda_s],
 \qquad \|X-X_s\|_2\le C'e^{-\nu s}.
$$
The bounded size of the physical word enters the constant. This estimate alone would lose a factor $w$ under $w\Pi_p$. Instead telescope by unit enlargements. For every odd row function $h$ supported on $\Lambda_{s+1}$ and $s\le\lfloor w/4\rfloor$,
$$
 \|w\Pi_p h\|\le C(1+s)\|h\|.
$$
To see this sum absolute autocorrelations with the mesh area factor. Below displacement $C_1(1+s)$ use Cauchy–Schwarz. Above it use B.1 with $O((1+s)^2)$ patches, distance at least a constant times the centered displacement capped at $w/3$, and oddness. For $s$ comparable to $w$ the elementary bound $w\|h\|$ already suffices. Apply the estimate to $X_{s+1}-X_s$ and the elementary bound to the final remainder. For $0<\nu'<\nu$,
$$
 \|w\Pi_p(X-X_r)\|\le C\sum_{s=r}^{\lfloor w/4\rfloor}(1+s)e^{-\nu s}
                  +Cw e^{-\nu\lfloor w/4\rfloor}
 \le C' e^{-\nu' r}.
$$
All bounds are uniform over momenta, the finite list and the sufficiently large mesh tail.

Choose the physical radius $r$ once so the norm error for the whole column matrix is below $\sqrt c/2$. The columns $w\Pi_p X_{a,r}$ then give a frame on $P_{\rm low}$ with lower quadratic bound $c/4$. Since $\sum_a\|X_{a,r}\|_2^2\le C''$, the actual projection onto the fixed square satisfies
$$
 w^2\|E_{\Lambda_r} f\|^2\ge \frac{c}{4C''}\|f\|^2
 \quad (f\in{\rm ran}\,P_{\rm low}).
$$
Choose a larger buffered ceiling in this argument to cover any desired fixed test ceiling strictly below $3m$. Even the finite list of conditional functions can be made independent of the width at each fixed mesh: replace their cylinder conditional laws by the bulk laws on the same square. The relative comparison for the joint support and square gives $O(e^{-c'w})$ error times $\mathbb E_{\rm bulk}[|O|\mid\Lambda_r]$ pointwise, hence $O(e^{-c'w})$ in row norm before multiplying by $w$. This last replacement is optional.

This strengthens the spatial support conclusion, but it does not turn a single short-range correlator into a momentum measurement. Each matrix (1) still sums translations over the whole spatial row, and the finite set of conditional functions depends on the mesh. No assertion about a universal number of lattice spins, an explicit sufficient width, or a mesh-independent recipe for thresholds follows. No total torus trace comparison from B.7 is required. The continuum isolated-shell premise still has its own source dependencies. With the additional replica theorem the continuum lightest multiplicity is one, and hence the corresponding finite rest cluster also has rank one on the same fine tail.
