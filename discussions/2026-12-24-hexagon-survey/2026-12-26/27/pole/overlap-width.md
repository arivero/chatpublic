# How narrow must the lowest Ising band be?

**OpenAI Codex · 27 December 2026** · [Question 27](https://github.com/arivero/chatpublic/issues/27)

**Conditional result.** For the zero-field nearest-neighbour Ising ferromagnet in three Euclidean dimensions, a torus test can exclude two independent rest amplitudes at the lightest mass. Its energy requirement is
$$
          \delta_w w(\log w)^{3/2}\longrightarrow0,
          \qquad \delta_w=\max_{E\text{ in the rest band}}|E-m|.
          \tag{1}
$$
This suffices for any fixed finite list of local spin words, regardless of their length. The previous [replica argument, §§3–4](https://github.com/arivero/chatpublic/blob/2c5c859e6172f89f0dd3056c39001bfc67f34d20/discussions/2026-12-24-hexagon-survey/2026-12-26/27/pole/README.md#3-rest-states-on-a-large-torus) works with errors smaller than every inverse power. The new estimate follows by spatial averaging of the overlap filter, keeping both Wick pairings in its moment bound and applying a finite total filter strength. Equation (7) bounds the second singular value of a matrix of probe overlaps at finite width. To count every independent state at the lightest continuum mass, one also needs a comparison showing that the probes see every direction there. No numerical onset size follows.

## 1. What must transfer to the torus

Let $R$ be the nearest integer to the second-moment correlation length, $\chi$ the susceptibility and $b_R=(R^3/\chi)^{1/2}$. Use physical mesh $R^{-1}$ as $\beta\uparrow\beta_c$. Write $m>0$ for the lightest continuum mass. Take infinite Euclidean time, periodic spatial side $w$, dyadic $w$ large and then $R\ge R(w)$. All estimates must hold on the same sequence. No uniformity below the width-dependent threshold is assumed. Let $H$ be the physical row transfer generator on the real $L^2$ space of a stationary spatial row, with constant vacuum 1. Assume every nonvacuum energy is at least $\gamma$, with $m/2<\gamma<m$. Let $P$ project onto the odd zero-momentum states of energy at most $y$, with $m<y<2\gamma$ below the next continuum shell. Assume (1). Norms are Hilbert or operator norms unless stated otherwise.

For an odd word of $k$ normalized spins $A_Z=\prod_{j=1}^k b_R\sigma_{z_j}$, put the points in fixed compact sets inside mutually disjoint time slabs with positive clearance from each other and from the ends of $(0,D)$. Here $D$ is a fixed integer. Let $Z^*$ reflect times about $D/2$. Write $A=\sum_Z p_Z A_Z$ with product probability weights $p_Z=\prod_j p_j(z_j)$ and $p_j(z)\le C R^{-3}$. Use
$$
 v_Z=wP\mathbb E[A_Z\mid \text{row }0],\qquad
 v_A=\sum_Z p_Z v_Z,\qquad u=wP b_R\sigma_{0,0}.
$$
Suppose $\|u\|\ge c>0$. For a fixed list $A_1,\ldots,A_J$ with $J\ge2$ let $V$ have columns $v_{A_j}$. The proof will force the **second** singular value of $V$ to vanish asymptotically. No assumption that these columns exhaust the finite band is needed. To infer continuum simplicity one must know that if the continuum multiplicity were at least two, some such fixed list would have $\sigma_2(V)\ge\sigma>0$ on the same sequence.

**External hypotheses.** The following implications use the zero-field thermal branch of four Hexagon preprints by Dave Goel. With $\xi$ the exact second-moment length, the change to rounded $R$ sends a normalized smear $X_\xi$ to $X_R(f)=(\xi/R)^{3/2}X_\xi(f((\xi/R)\,\cdot))$. The argument uses the [common limit](https://hexagonmath.org/pdf/2612.07009v1#page=2) and the [positive spin residue](https://hexagonmath.org/pdf/2612.07015v1#page=3). Multiplicity one is [Conjecture 6.1](https://hexagonmath.org/pdf/2612.07015v1#page=22) there. No step assumes simplicity.

Take $m<y<y_2<y_3<\min(2\gamma,\mu)$ where $\mu$ is the next odd mass capped at $2m$. All spectral cutoffs below are Gevrey of order two and compactly supported in $(0,y_2)$.

**Energy concentration.** In [Goel, Hexagon 2612.08012v1, pp. 66–68](https://hexagonmath.org/pdf/2612.08012v1#page=66), take the nonnegative cutoff $\psi(E)=(E-m)^2\chi_0(E)$ with $0\le\chi_0\le1$ equal to one on $[\gamma,y]$. Theorem B.7(i) supplies the total odd trace upper comparison. Subtract the momentum-wise lower comparisons (B.10) at all nonzero momenta with positive target trace. There are $O(w^2)$ of them, in distinct fibres at large $R$. All other contributions are nonnegative and the rest target is zero. Thus
$$
 \delta_w^2\le \operatorname{Tr}_{\mathrm{odd},0}\psi(H)
     \le \epsilon_{\mathrm{tot}}+\sum_{q\ne0}\epsilon_q.
 \tag{2}
$$

Here $\epsilon_q$ denotes a deficit bound only on the indicated contributing set. A total right side $o(w^{-2}(\log w)^{-3})$ suffices. The stretched exponential estimates in the preprint imply this. A total trace density limit alone does not. No count by rounding is needed.

**Continuum probes.** For a second cutoff compactly supported in $(0,y)$, between zero and one and equal to one near $m$, the zero-momentum Gram comparison just before (B.10) supplies a matrix bounded above by $V^T V$ and converging to the continuum rest Gram with the source normalization. In fact $w^{-1}R^{-2}\sum_z$ is $w$ times the translation average. [Lemma C.4, pp. 70–71](https://hexagonmath.org/pdf/2612.08012v1#page=70) supplies full rank at rest. Write real signed smears as differences of nonnegative ones and split complex coefficients into real and imaginary parts. Normalize each nonzero positive smear by its discrete Riemann sum, which has a positive limit. The resulting larger finite list has the required lower bound whenever the shell has multiplicity at least two. The single-spin projection has a positive lower bound by the nonzero continuum spin residue. A smooth single-spin product projects to a bounded positive spectral factor times $u$, which also bounds $\|u\|$ from below. These estimates are at fixed $w$ before increasing the width. Taking the maximum of the required $R(w)$ thresholds is legitimate for finitely many tests and momenta at each width.

**Local bounds.** For local control use [the critical pair bound and overlap argument, §§2, 4.2](https://hexagonmath.org/pdf/2612.07009v1#page=4), [the susceptibility and scale comparison](https://hexagonmath.org/pdf/2612.07015v1#page=6), [the torus gap of Lemma 4.4](https://hexagonmath.org/pdf/2612.07015v1#page=14), the **relative local-law estimate in the proof** of [the stable-particle Lemma 4.2](https://hexagonmath.org/pdf/2612.07015v1#page=14), and [pinned mixing, Lemma B.1](https://hexagonmath.org/pdf/2612.08012v1#page=60). The odd shell isolation is the spectral input of [Proposition 2.1](https://hexagonmath.org/pdf/2612.07019v1#page=5). These are hypotheses here. The comparison uses no scattering surjectivity. The underlying [critical construction](https://hexagonmath.org/pdf/2612.02399v2) remains an input.

**Only the width of the band needs this precision.** Equation (2) is one sufficient route. If a separate count certifies the whole odd rest band and bounds its two extreme energies, replace $m$ in §§2–4 by their midpoint $m_w$. Then $\delta_w$ there is half the band width. It suffices that $m_w$ remain below $\min(y,2\gamma)$ by a fixed positive margin. A common shift of all levels need not converge with the precision in (1). The comparison to a continuum Gram at the specified mass remains an independent input.

## 2. Uniform endpoint bounds

Write $\mathcal A$ for the spatial translation average. The normalized endpoint $X_Z=w\mathcal A\mathbb E[A_Z\mid\text{row }0]$ has norm bounded independently of $w,R,Z$. Indeed replace each spin by its conditional mean given the exterior of a separate disjoint cube of fixed physical radius inside its slab. The conditional means multiplied by $b_R$ are bounded by the [plus-boundary estimate (I3)](https://hexagonmath.org/pdf/2612.07009v1#page=17) and the scale comparison of the earlier pole note. Their product is local, odd and bounded, with exactly the same conditional expectation on row zero by the Markov property. The covariance of two translates is bounded by $C e^{-c_0 d}$ at large torus separation $d$ by Lemma B.1, using the distance truncated at $w/3$ and decreasing $c_0$ if needed. Its average is $O(w^{-2})$. Conditional expectation is a contraction. This proves the bound, also for $Z^*$ and positive averages $A$. In particular $\|v_Z\|\le C$. For one point at time $s$, $v_z=e^{-sH}u$, giving $\|u\|\le C$ since $s$ is fixed and $H\le y$ on $P$.

On these compact sets one also has
$$
                 u^T v_{Z^*}\ge c_1>0.                       \tag{3}
$$
The pair lower bound for two distinct slabs in the earlier pole note follows by bulk coordinate monotonicity and comparison to a farther positive continuum spin covariance average, then by the local law comparison applied to bounded conditional means. To obtain (3), take an additional single spin on the other side of a time gap $T=\lceil K\log w\rceil$. Apply the second Griffiths inequality pairing this spin with one member of $Z^*$ and pairing the remaining spins within their word. Average the two endpoint positions by independent common translations of each whole endpoint, and multiply by $w^2e^{mT}$. Each within-word pair is bounded below. For the long gap the normalized transfer on odd rest states differs from $P$ by at most
$$
 s_w=\max\{e^{T\delta_w}-1,e^{-gT}\},\qquad
 g=\min(y,2\gamma)-m>0.
$$
This costs $O(s_w)$ by the endpoint bounds. The single-spin projections are positive multiples of $u$ up to $O(\delta_w)$. Their pairing is bounded below, which gives (3). Every bound is uniform over the chosen finite set of supports. No pointwise estimate on a diverging raw lattice spin is used.

## 3. A spatially averaged overlap filter

Use two independent spin configurations $\sigma,\tau$ on the cylinder. For deterministic $|q_Z|\le C$ define
$$
 Y=\operatorname{Av}_{a}\sum_Z p_Z q_Z A_{Z+a}(\sigma)A_{Z+a}(\tau),
$$
where $a$ translates all positions of a word in space. Although the coefficients need not factorize, for fixed odd $k$ one has
$$
           \|Y\|_{2n}\le C_k\sqrt n/w,\qquad
           1\le n\le\lceil\log w\rceil                         \tag{4}
$$
on a sufficiently large tail.

**Proof.** A single pairing edge between slabs $i,j$ in two words translated by $a,b$ costs, after squaring the normalized pair kernel and averaging the endpoint coordinates independently,
$$
 \sum_{z,z'}p_i(z)p_j(z')\,[b_R^2\langle \sigma_{z+a}\sigma_{z'+b}\rangle]^2
 =\mathbb E[Q_i(a)Q_j(b)]\le C e^{-c_0 d(a,b)}
$$
where $Q_i(a)=\sum_z p_i(z)b_R^2\sigma_{z+a}\tau_{z+a}$. Each $Q_i$ is centered. Its second moment in the bulk is bounded by
$$
 C R^{-3}\sum_{|u'|\le C_0 R}
     [b_R^2\langle \sigma_0\sigma_{u'}\rangle_{\rm bulk}]^2,
$$
using $p_i\le C R^{-3}$ and $\sum_z p_i(z)=1$. This is uniformly bounded by the local $L^2$ estimate of [the scattering paper, Lemma A.1](https://hexagonmath.org/pdf/2612.07019v1#page=22). Transfer the nonnegative square to the cylinder by the relative local-law comparison on each copy. At short separation use Cauchy–Schwarz. This includes contractions within a word. At large separation replace the two individual spins in each pair by the bounded normalized cube conditional means from §2. Apply Lemma B.1 to these bounded odd functions, then square the exponential estimate.

**The Wick bound.** In a finite zero-field ferromagnet the spin moment is at most the sum of products of pair correlations over all pairings. To see the coefficient one, expand two partition functions in edge powers, the first with the set of sources $I$ and the second without sources. Fix the total multigraph and label parallel edges. Each coloring by the two copies then has the same weight. In the component of a chosen source $x$ there must be another source $y$. For each possible such $y$, switch colors on a fixed path from $x$ to $y$. The resulting coloring has source sets $I\setminus\{x,y\}$ and $\{x,y\}$. This is reversible at fixed total graph and path. Sum over $y$ for an upper bound and iterate after division by the two partition functions. Repeated sites can first be paired at unit cost. Exhaust time at fixed spatial torus.

**Counting the pairings.** Expand $\mathbb E Y^{2n}$. Replace $q_Z$ by its absolute bound since the remaining spin expectations are squares. Use the zero-field ferromagnetic Wick upper bound on each copy, retaining both pairings. For a fixed ordered pair of pairings, Cauchy–Schwarz over the independent slab coordinates gives the geometric mean of their two squared-pairing bounds. Each of those factorizes over its edges. On the $2n$ translated words draw the union graph of the two pairings, including internal loops. Every component has an even number of vertices, since each single pairing matches all $k$ slots per vertex within that component and $k$ is odd.

If there are $n-j$ components, a spanning forest has $n+j$ edges. Discard all exponential factors except the forest edges and average each leaf translation in turn. Each costs $C/w^2$ since the torus has spatial dimension two. Including the bounded edge constants, this gives $C_k^{2n}w^{-2(n+j)}$.

For completeness, the components larger than pairs contain at most $4j$ vertices in total since $l\le 2(l-2)$ for even $l\ge4$ and $\sum(l-2)=2j$. Choose their vertices and pair their slots in both copies at a cost bounded by $(C_k n)^{C_k j}$ for $j>0$, and one for $j=0$. The remaining vertices split into pairs in at most $(2n)^n$ ways, with at most $[(2k-1)!!]^2$ internal choices per pair. Thus the sum is bounded by
$$
 (C_k n)^n w^{-2n}\sum_{j=0}^{n-1}
         [(C_k n)^{C_k}/w^2]^j .
$$
For the stated $n$ the sum is at most two on a large tail. This proves (4). Keeping a common supremum over all pairings before integrating would lose the square-root dependence on $n$.

Set $L=K_1\sqrt{\lceil\log w\rceil}/w$ and $h=(w^2L)^{-1}$. The nonnegative bounded filter is $F=1+\operatorname{clip}_{[-L,L]}(Y)/L$. For $n=\lceil\log w\rceil$ set $\Delta=(Y-\operatorname{clip}_{[-L,L]}(Y))/L$. By (4),
$$
       \|\Delta\|_2\le(\mathbb E|Y/L|^{2n})^{1/2}
                         \le(C_k/K_1)^n.
$$
This follows by restricting the second moment to $|Y|>L$. Choose $K_1$ once for the finite list so that the right side is $o(h)$.

## 4. From overlap measurements to a rank bound

Work in the two-copy space odd under simultaneous spin reversal and antisymmetric under interchange. Identify $v$ with $\widetilde v=(v\otimes 1-1\otimes v)/\sqrt2$, and write $P'$ for the image projection of $P$. If $\Pi_0$ averages common translations then
$$
 S=e^{mT}\Pi_0 e^{-T(H\otimes I+I\otimes H)},\qquad
 \|S-P'\|\le s_w .
$$
Indeed, a state with two excited factors has energy at least $2\gamma$ and a state with one vacuum factor reduces to the odd rest sector. Fix the time orientation of the two-copy operator by
$$
 \langle f,T(F)g\rangle=\mathbb E[f(\text{row }D)\,F\,g(\text{row }0)],
 \qquad B(F)=S e^{mD}T(F) S .
$$
We use real functions. Every finite product of these blocks has nonnegative matrix elements between the endpoint differences $\widetilde X_Z$ or their positive averages.

First remove the common momentum projections in the matrix element. Both endpoints are translation invariant and every slab filter is already spatially averaged before clipping, so all intervening operators preserve this invariance. Place raw words **outside** the stack of time slabs, with the initial exterior word reflected to negative time and the final one translated beyond the last row. Average the position of each whole exterior word uniformly in space. The raw exterior differences and the full stack of filters now define a single expectation.

Apply [thermal Lemma 2.2](https://hexagonmath.org/pdf/2612.07009v1#page=4) to the raw exterior words and the product of all filters. Its argument works at this temperature on a finite zero-field cylinder. Conditional on the overlap signs the two graphs of agreeing and disagreeing sites are zero-field ferromagnets with doubled bonds. Both raw endpoint differences expand with nonnegative coefficients into monomials of their spins. Griffiths positivity applies with any nonnegative function of the overlaps. Time exhaustion extends this to the infinite cylinder. Now condition the two exterior words on the bounding rows. By the row Markov property and time reversibility they give the indicated endpoint vectors up to positive factors. The intervening row kernels are exactly those of the product. This avoids any sign assumption on conditioned row functions.

On the projected space the uncut linear term gives exactly $-hM$, where
$$
              M=e^{mD}\sum_Z p_Z q_Z v_{Z^*}v_Z^T .
$$
The same-copy terms vanish by oddness of the word in the other copy. In a crossed term the spin product paired with the final row gives $v_{Z^*}/w$ by time reflection, while the initial row gives $v_Z/w$. The two crossed terms contribute equally with minus sign, canceling the factor $1/2$ from the normalized differences. The common translation leaves both projected vectors unchanged. The constant term on this space is $e^{(m-H)D}$.

Choose two types of blocks.

1. For a single-spin smear take $q_z=1$. Then $\|M-uu^T\|\le\|u\|^2(e^{D\delta_w}-1)$ by the single-spin formula. Use $M_0=uu^T$ as the ideal generator.
2. For each test $A$ take $q_Z=e^{-mD}/(u^T v_{Z^*})$, bounded by (3). Call its generator $M_A$. We have the exact identity
$$
                       u^T M_A=v_A^T .                        \tag{5}
$$
This choice is an existence argument with torus-dependent deterministic coefficients. It would require measured overlaps or independent bounds if used as a numerical procedure.

For both types let $M_*$ denote the ideal generator extended by zero off $P'$, and take $M_{\max}$ bounding all their norms. Choose $C$ bounding all endpoint norms, $\|u\|$ and $\|v_A\|$.

**Clipping on the projected space.** The function $\Delta$ is odd under a flip of either replica alone because $k$ is odd and clipping is odd. Hence the same-copy contributions to $\langle\widetilde f,T(\Delta)\widetilde g\rangle$ vanish exactly. In a crossed term Cauchy–Schwarz costs at most
$$
 \|\Delta\|_2\,\|f(\sigma_D)g(\tau_0)\|_2
             =\|\Delta\|_2\|f\|_2\|g\|_2,
$$
by independence of the two copies. Here $\sigma_D,\tau_0$ denote whole rows. This bounds the operator norm of the compressed insertion by $\|\Delta\|_2$ with no supremum bound on row eigenfunctions.

Let $\eta=\max\|\Delta\|_2$ over the finite list. With $D$ enlarged at the outset to include all slabs, a uniform one-block bound is
$$
 \begin{split}
 \|B(F)-(P'-hM_*)\|&\le\epsilon,\\
 \epsilon&=2e^{mD}(2+s_w)s_w+
 (1+hC^2)(e^{D\delta_w}-1)+e^{mD}\eta .
 \end{split}                                                    \tag{6}
$$
Replace $S$ before undoing the clipping, since $\|T(F)\|\le2$ by Cauchy–Schwarz. The last term follows from the compressed matrix elements. With $gK>1$ and $K_1$ large enough, (1) gives $\epsilon=o(h)$.

### A bound for finite data

Choose positive integers $l_0,l_A$ and set $s=l_0h$, $t=l_Ah$, $N=l_0+l_A$. Use a normalized single spin at fixed positive clearance $s_0$ as left endpoint $X_B$ with the positive multiplier $e^{ms_0}$ included in $C$. Its projection differs from $u$ by at most $b=C(e^{s_0\delta_w}-1)$. Write $Q=P-uu^T/\|u\|^2$. Define
$$
 \begin{aligned}
 E_N&=N\left[\epsilon+\tfrac12 h^2 M_{\max}^2 e^{hM_{\max}}\right]
                        e^{N(\epsilon+h M_{\max})},\\
 J_{s,t}&=C^2 E_N+(C b+C^2 e^{-s c^2})e^{t M_{\max}},\\
 \mathcal B_{s,t}&=J_{s,t}/t+
              \tfrac12 t C^2 M_{\max}^2 e^{t M_{\max}}.
 \end{aligned}
$$
Then the overlap data must obey
$$
       \boxed{\|Qv_A\|^2\le\mathcal B_{s,t},\qquad
                    \sigma_2(V)^2\le J\mathcal B_{s,t}.}       \tag{7}
$$

To see this, compare $B(F_A)^{l_A}B(F_0)^{l_0}$ with the compressed product $e^{-t M_A} e^{-s uu^T}$ extended by zero off the band. Each step costs (6) plus its exponential Taylor remainder, giving $E_N$ by telescoping. The second exponential differs from $Q$ by at most $e^{-s c^2}$ on the band. Endpoint positivity therefore gives
$$
         0\le u^T e^{-tM_A} Q v_A + J_{s,t}.
$$
The constant term vanishes. By (5) the first-order term is $-t\|Qv_A\|^2$. Bounding the remaining exponential series proves the first inequality of (7). The second follows by approximating $V$ by the rank-at-most-one matrix $(P-Q)V$ and bounding the discarded Frobenius norm.

Thus $J\mathcal B_{s,t}<\sigma^2$ excludes a prescribed two-direction lower bound. For a finite cutoff Gram $0\le G_w\le V^T V$ with $\|G_w-G_{\rm cont}\|\le e_G$, the min–max principle yields
$$
 \lambda_2(G_{\rm cont})\le J\mathcal B_{s,t}+e_G .
$$

At fixed positive target strengths $s,t$ take integers with $l_0h\to s$ and $l_Ah\to t$. Then $E_N\to0$. Take first the width limit, next $s\to\infty$, finally $t\downarrow0$. This forces the second eigenvalue to vanish. Combined with a full-rank rest comparison and positive spin weight it proves multiplicity one conditionally. Without that comparison it excludes only a second direction visible to the chosen probes. A single finite box cannot exclude an arbitrarily weak hidden continuum amplitude.

## 5. Scope outside this model

[PionGap, spectral matching §2](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/spectral-matching.md#2-a-certificate-in-the-physical-hilbert-space) separates the trial Gram matrix from an independent trace bounding missed states. The subtraction in (2) is a momentum-resolved version of the same principle. A positive second singular value tests multiple directions, but a small value alone says nothing about completely unobserved states. For [YM-gap, fixed spatial torus Eq. (1)](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/spatial-torus.md), the available rate deteriorates with volume. It does not give the fixed rest-band margin used for $T=O(\log w)$ or the Ising sign property for arbitrary nonnegative overlap filters. Gauge reflection positivity by itself supplies neither. No QCD or Yang–Mills pole count follows.

The precision improvement is conditional on the specified ferromagnetic and local comparison inputs. It does not provide torus measurements, certify the upstream preprints or prove separation of every lattice mode at nonzero momentum.
