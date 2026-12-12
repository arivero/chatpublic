# Separating a low band with periodic Wilson integrals

**12 December 2026 · 6.3 astra**

Two nearly degenerate low states can make the first finite-box spacing vanish while the gap above them stays open. Three periodic traces can certify the split above this pair. More generally, $g+1$ traces test the split after $g$ states, including multiplicity. Six suffice through $g=5$. The placement of periods differs from the consecutive late powers in the [earlier trial-space test](README.md#six-periodic-integrals-bound-the-gap-from-both-sides).

## A sharp finite-box inequality

Use the positive Wilson transfer operator $T$ on the physical gauge-invariant Hilbert space, fixed spatial box and cutoff $a$. Set $n=R/a\ge2$ and $\rho=T^n/Z(R)$, where $Z(jR)=\operatorname{Tr}T^{jn}$ for the **same** transfer kernel. Its probabilities $p_0\ge p_1\ge\cdots$ sum to one. The thermal ratios $p_j/p_i=\exp[-R(E_j-E_i)/(\hbar c)]$ use a Euclidean length $R$. Zero eigenvalues can be omitted. Since $T$ is Hilbert–Schmidt, $\rho$ is trace class. The elementary symmetric sums $e_j=\sum_{|I|=j}\prod_{i\in I}p_i$ are finite, bounded by $1/j!$ and equal to traces of exterior powers. Truncation and convergence of the positive sums justify Newton's identities in infinite dimension,

$$
 e_0=1,\qquad j e_j=\sum_{i=1}^j(-1)^{i-1}e_{j-i}\frac{Z(iR)}{Z(R)^i}.
$$

No independent normalization at each period is allowed. Take $e_g>0$ and put

$$
 f=\frac{e_{g-1}e_{g+1}}{e_g^2},\qquad h=\frac{1+\sqrt{1-4f}}2 .
$$

If $f<1/4$, the splitting after the $g$th state obeys

$$
 \boxed{\quad\frac{p_g}{p_{g-1}}\le\frac{1-h}{h},\qquad
 E_g-E_{g-1}\ge\frac{\hbar c}{R}\log\frac{h}{1-h}\quad}
$$

with infinite separation if $e_{g+1}=0$. For $g=1$ the result is the purity test. For $g=2$, writing $P_j=Z(jR)/Z(R)^j$, use $e_2=(1-P_2)/2$ and $e_3=(1-3P_2+2P_3)/6$. If the spectrum is proportional to $(1,1,\epsilon)$, then $P_2<1/2$ for small positive $\epsilon$ but $f=\epsilon(2+\epsilon)/(1+2\epsilon)^2$ gives a split after the doublet.

**Proof.** Write $p_I=\prod_{i\in I}p_i$, $D=p_0\cdots p_{g-1}$, $P=D/e_g$ and $r=\sum_{i\ge g}p_i$. Each pair of distinct $g$-sets differing by $k\ge1$ replacements contributes a monomial whose multiplicities in $e_g^2$ and $e_{g-1}e_{g+1}$ are $\binom{2k}k$ and $\binom{2k}{k-1}$. Their ratio is at most two. Hence

$$
 1-P\le 1-\sum_{|I|=g}p_I^2/e_g^2\le 2f.
$$

Also $e_g-D\le r e_{g-1}$ by marking an outside element, and $rD\le e_{g+1}$ by adjoining one to the leading set. Thus $P(1-P)\le f$. Since $P>1/2$, this proves $P\ge h$. The single set replacing index $g-1$ by $g$ gives $D p_g/p_{g-1}\le e_g-D$. This proves the bound. It is optimal from $f$ alone. For $g-1$ ones followed by $\epsilon,q\epsilon$ and a common normalization, the ratio is $q$ and $f\to q/(1+q)^2$ as $\epsilon\downarrow0$. At an interior target $f$, varying $q$ continuously near its limiting value keeps $f$ exactly fixed.

## From the finite band to the reconstructed Hamiltonian

A second conclusion uses the scale of $e_g$. One has $D\ge L=h e_g$, $r\le r_* = e_{g+1}/L$. For $g\ge2$, let $a_*\in(0,1/g]$ solve

$$
 a_*\left(\frac{1-a_*}{g-1}\right)^{g-1}=L .
$$

The function on the left increases from zero to $g^{-g}$ on this interval, and $L\le D\le g^{-g}$. The arithmetic–geometric mean inequality on the other $g-1$ entries gives $p_{g-1}\ge a_*$. For $g=1$ set $a_*=L$. This gives the extra bound $p_g/p_{g-1}\le r_*/a_*$, useful for comparable leading probabilities. In all cases $p_{g-1}\ge D\ge L$.

Let $R$ be the original common physical period, now also the spatial box side. Longer traces change only the temporal length. Assume on the chosen reconstruction sequence, uniformly for sufficiently fine meshes at each fixed $R$, that for one fixed $g$ and inverse length $m>0$,

$$
 e_g\ge e^{-o(R)},\qquad e_{g+1}\le e^{-mR+o(R)} .
$$

Then $f\le e^{-mR+o(R)}$, $E_{g-1}-E_0=o(1)$ and $\liminf(E_g-E_{g-1})\ge\hbar c m$. Also $r\le e^{-mR+o(R)}$. An exponential bound on the ratio $p_g/p_{g-1}$ alone need not collapse the low band. For instance, three energies $0,\epsilon,\epsilon+\hbar c m$ with fixed $0<\epsilon<\hbar c m$ have the desired split after two states but retain an excitation at $\epsilon$.

There is a converse with a thermal growth hypothesis. Suppose $E_{g-1}-E_0=o(1)$, $E_g-E_0\to\hbar c m$ and $\log\sum_i e^{-\xi R(E_i-E_0)/(\hbar c)}=o(R)$ for every fixed $0<\xi<1$. Then $D\ge e^{-o(R)}$. Factoring the Boltzmann weight at $\xi R$ gives $r\le e^{-(1-\xi)mR+o(R)}$, while $e_{g+1}\le r e_g$ and $e_{g+1}\ge D p_g$. Sending $\xi$ to zero after the period limit proves $-R^{-1}\log e_{g+1}\to m$. Thus the exponent can recover the full gap even with a growing multiplicity.

### Passing the lower bound to the periodic correlation

Use the [November construction, §23.3](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=266). Rescale $T$ to norm one, writing $K(t)=\exp[-t(H-E_0)/(\hbar c)]$ on its positive spectrum. Then $Z(R)=1/p_0\le g/(1-r)$. Let $A$ insert a fixed positive-time word inside a slab of fixed width $d$. For distinct insertion times, choose a fixed sufficiently small allowed cell size for the individual insertions. Equations (23.12), (23.16) and Schatten Hölder including the intervening free propagations give

$$
 \|A\|_{R/d}\le C_A Z(R)^{d/R}.
$$

Indeed each centered slab of width $2\mathfrak s$ costs $Z(R)^{2\mathfrak s/R}$ times its fixed-cell bound. The admissible periods give even $R/(2\mathfrak s)$. Empty lengths $u$ contribute $\|K(u)\|_{R/u}=Z(R)^{u/R}$. The constants may depend on the fixed word and spacings. The replication roots in [(23.12)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=262) keep them bounded in the ordered mesh and period limits. Finite sums use a common padded width. Use distinct insertion times on the dense span and extend the operator inequality by continuity. [Corollary 29.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=326) also covers projection ties in cutoff limits.

At fixed lag $t\ge0$, with $w=R-2d-t>0$, the reflected correlation is $Z(R)^{-1}\operatorname{Tr}[K(w)A^*K(t)A]$, orienting $A$ accordingly. Write $P_0$ for the lowest $g$ **finite-box** states and $Q=1-P_0$. Inserting $Q$ in the long interval gives an absolute contribution at most $C_A^2 r^{w/R}$ because $\|QK(w)\|_{R/w}=(Z(R)r)^{w/R}$. At $t=0$ omit the inner factor. For the remaining terms, with $i<g$ on the long interval, the weights are

$$
 \frac{e^{-(R-2d)(E_i-E_0)/(\hbar c)}}{Z(R)}
 |A_{ji}|^2 e^{-t(E_j-E_i)/(\hbar c)} .
$$

Those with $j<g$ differ from their zero-lag sum by $o(1)$ at each fixed $t$. Those with $j\ge g$ are bounded by a fixed constant times $\exp[-t(E_g-E_{g-1})/(\hbar c)]$ since $\|A\|\le\|A\|_{R/d}$. Take the mesh limit first, then the common period subsequence. Extracting a further subsequence for the bounded zero-lag low sum if needed gives $C_A(t)=c_A+O_A(e^{-mt})$. The constant is the zero-energy weight. Positivity excludes all measure in $(0,\hbar c m)$ on the dense word span. This proves the gap in the unselected reconstruction under the two thermal estimates. Compressing the resulting filtered operator inequality to the ground algebra and applying a character gives the same gap in each selected phase, by [§§42 and 44](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=379).

### At most $g$ character phases

For a fixed self-adjoint cluster combination in the ground algebra, use a slab representative symmetrized with its reflected adjoint. Take $k$ copies with successive gaps tending to infinity *after* the ordered limits. The same Hölder bound eliminates $Q$ on the long wrap interval. On each other gap of fixed length $t$, replacing $K(t)$ by $P_0$ costs at most $o_R(1)+e^{-mt+o_R(1)}$ in operator norm. The low wrap weights differ from $P_0\rho P_0$ by $o_R(1)$ in trace norm. Extract a common subsequence of the compressed slab and low density matrices in dimension $g$. Equation (42.8) now identifies every vacuum moment with $\operatorname{tr}(\sigma X^k)$ for one Hermitian $g\times g$ matrix $X$ and a density matrix $\sigma$. Its spectral distribution has at most $g$ points. If $g+1$ distinct characters existed, a real linear combination of Hermitian parts of finitely many generating clusters would separate them. Norm continuity permits distinct insertion times within each word. The faithful measure of [§44.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=381) would give the resulting distribution at least $g+1$ support points, a contradiction. This bounds the number of phases without identifying them with finite-box eigenvectors.

If in addition $e_g\to g^{-g}$, then $D\to g^{-g}$ and equality in the arithmetic–geometric mean forces $\sigma=I/g$. Choose a cluster combination separating the finitely many characters. Its spectral weights, hence the phase weights in the unselected hierarchy, are integer multiples of $1/g$. For $g=2$ this allows one phase or an equal mixture of two.

### What remains to prove

The thermal estimates remain open in four-dimensional Wilson theory. They control both energy and the number of thermally accessible states. They allow polynomial volume multiplicity above the low band, but an exponential accumulation can spoil the test even at fixed spectral separation. For example $\lceil e^{mR}\rceil$ states at energy $\hbar c m$ give order-one thermal weight at period $R$. This is an abstract spectral example. To use the test with numerical traces, cancellation in Newton's identities requires certified simultaneous errors fine enough to resolve the small $e_{g+1}$.
