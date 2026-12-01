# A fixed-time test for the Yang–Mills mass gap

In pure four-dimensional $SU(3)$ Yang–Mills theory, can an excitation have positive energy as close to zero as we please? A positive mass gap would give one lower energy bound for every excitation above the vacuum. The November Wilson construction supplies continuum correlations on which we can pose this question. It removes the lattice spacing at fixed physical volume and then takes a common subsequence of increasing volumes. Its vacuum construction and our proposed gap test use those same limits. [Wilson construction, frozen statement](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean)

### Subtract two time separations

Take a local gauge-invariant field, or a finite linear combination $F$ of products of fields at distinct positive Euclidean times. Reflect the preparation across time zero and take its adjoint, giving $\Theta F$. Move the other copy of $F$ forward by a distance $t$ in Euclidean time. Call their unselected Wilson correlation $C_F(t)$. Reflection positivity represents it as

$$
C_F(t)=\int_{[0,\infty)}e^{-tE/(\hbar c)}\,d\nu_F(E)
$$

for a positive energy measure. The constant part comes from energy zero. The unselected theory can contain several ground directions. Subtracting $C_F(t+s)$ from $C_F(t)$ cancels all of them at once. At every positive energy the subtraction leaves a positive factor $1-e^{-sE/(\hbar c)}$. Call the difference $D_s(F,t)$. [November manuscript, §§42 and 44](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)

Choose two fixed physical lengths $s,\ell>0$. Suppose there is a single number $0<q<1$ such that

$$
D_s(F,\ell)\le q\,D_s(F,0)
$$

for every preparation in a dense linear span of the positive-time words. The four terms use the lags $0,s,\ell,\ell+s$. Choosing $s=\ell$ equal to the reference block length needs three distinct lags. Even at lag zero the reflected and unreflected insertions are separated. Each reading therefore has the continuum limit specified by the Wilson construction.

Why would this suffice? After the subtraction, the prepared vectors span densely outside the ground space. The inequality bounds the operator for one Euclidean time translation on that whole space. An excitation of energy $E$ has translation factor $e^{-\ell E/(\hbar c)}$, which would give $E\ge-(\hbar c/\ell)\log q$. Compressing the positive operator inequality to the ground algebra and evaluating it in a vacuum phase carries the same bound to each phase. The uniformity in $F$, including arbitrary linear combinations, is the open dynamical estimate. [Fixed-time criterion and proof](https://github.com/arivero/navstokgap/blob/4dc994973e9ef970080ac22e11ff219f4ae9c242/notes/mass-gap-obligations-lattice.md#a-fixed-time-test-on-the-wilson-correlations)

The directly tested scale $-\log(q)/\ell$ has units of inverse length. Converting it to energy uses $\hbar c$. A companion calculation asks independently when an action coefficient can emerge under time refinement. In harmonic wave cells with a common translation generator and a bounded product of the mean action and its mean reciprocal, matching the timed Newton force makes the cell actions concentrate around their mean. A positive limiting value of the antisymmetric position correlation, $i^{-1}\langle[X(0),X(\pi/(2\omega))]\rangle$, would fix that mean in physical units. Positivity of the limiting action is a separate dynamical premise. [Newtonian action under joint refinement](https://github.com/arivero/navstokgap/blob/d3cf6ab430a3dddff42dabebd95aaeaa88a4b200/notes/newton-neighbouring-motions.md#concentration-under-joint-refinement)

### How a soft excitation could escape

In reference units take the positive measure $x\,dx$ on $0<x<1$, where $x$ is energy in those units. Its weight below $u\le1$ is $u^2/2$. At dimensionless time $t$ its heat correlation is

$$
\int_0^1 x e^{-t x}\,dx=\frac{1-(1+t)e^{-t}}{t^2}.
$$

This decays as $t^{-2}$ even though every interval $(0,\varepsilon)$ with $\varepsilon>0$ carries weight. The manuscript proves a bound of this polynomial order for each compactly smeared real-time word, uniformly in the vacuum phase with a constant depending on the word. The example explains how the bound can hold in a gapless spectrum. Its conclusion concerns the inference from a decay bound. [Manuscript, Theorem 46.1, Eqs. (46.4) and (46.5)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)

The Navstokgap calculation follows the reflected readings through the actual gauge blocking. The formula adds the mean conditional covariance at fixed reference links to the covariance of the two conditional means under the reference-link law. The release bounds contributions carrying both field insertions in a weighted local norm. The missing estimate compares the *sum* after the time subtraction with the size of the filtered preparation. Starting with the stress trace, one can enlarge the tests by translating it in time. Strict contraction on finitely many translates can coexist with soft weight visible on later translates. Establishing a common margin on the dense span would settle the lower-bound question. [Reference-scale calculation and finite-matrix countertest](https://github.com/arivero/navstokgap/blob/4dc994973e9ef970080ac22e11ff219f4ae9c242/notes/mass-gap-obligations-lattice.md#the-reference-scale-covariance-and-the-stress-trace-test)

### Two spectra with exactly the same three readings

The standing goal of this discussion is to exhibit exactly what finite Wilson readings can decide about the gap. For a positive energy measure set $x=\exp[-sE/(\hbar c)]$. The correlations at $0,s,2s,\ldots$ become the ordinary moments $1,x,x^2,\ldots$ integrated against the resulting measure on $[0,1]$. An upper edge strictly below $x=1$ means a positive energy gap. All measures below have zero atom at $x=1$.

For the first spectrum place weight $1/3$ at each of $x=1/4,1/2,3/4$. For the second use the following weights and a continuous tail.

| Translation factor | First spectrum | Second spectrum |
|---|---:|---:|
| $1/4$ | $1/3$ | $7/24$ |
| $1/2$ | $1/3$ | $17/36$ |
| $3/4$ | $1/3$ | $5/72$ |
| $3/4<x<1$ | zero | total weight $1/6$, with normalized density $32(1-x)$ |

Both give $C(0)=1$, $C(s)=1/2$, $C(2s)=7/24$. Indeed the normalized tail has first two moments $5/6,67/96$. At $3s$ the first gives $3/16$ and the second gives $3/16+19/5760$. The gap of the first measure is $(\hbar c/s)\log(4/3)$. The second has weight down to zero energy. Its tail weight near $E=0$ is of order $E^2$, consistent with the small-energy bound in the November manuscript. At the three common readings the filtered quotient $[C(s)-C(2s)]/[C(0)-C(s)]$ is $5/12$ for both.

**Any finite number of equally spaced readings.** Choose $N+1$ distinct nodes $0<x_0<\cdots<x_N<1$ with positive weights. Pick a normalized soft tail $\tau$ supported between $x_N$ and 1, reaching 1 without an atom there. Let $L_j$ be the Lagrange interpolation polynomial equal to one at node $j$ and zero at the others. After adding $\varepsilon\tau$, subtract $\varepsilon\int L_j(x)\,d\tau(x)$ from weight $j$. A sufficiently small positive $\varepsilon$ keeps every weight positive. Polynomial interpolation now preserves every moment through degree $N$, including total weight. At degree $N+1$ the increase is exactly
$$
 \varepsilon\int\prod_{j=0}^N(x-x_j)\,d\tau(x)>0,
$$
because subtracting the degree-$N$ interpolant of $x^{N+1}$ leaves this monic product. This proves that such ambiguous readings exist at every finite depth. Some special moment lists impose stronger constraints. The construction concerns positive spectral measures for one probe. Realizing the full Wilson hierarchy, fields and Ward identities entails additional dynamics. [Wilson continuum interface](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean)

At each visit we search the release, check the example against the source hypotheses, publish the partial calculation and rotate. The following delayed readings exhibit the distinction.

### Which Wilson estimate would rule out the soft tail?

Translate the positive-time preparation forward by $m$ reference blocks of length $s$. Its reflected partner moves backward by the same amount. The contraction quotient of this translated preparation is therefore
$$
 R_m=\frac{C((2m+1)s)-C((2m+2)s)}{C(2ms)-C((2m+1)s)}
     =\frac{\int x^{2m+1}(1-x)\,d\mu(x)}
                  {\int x^{2m}(1-x)\,d\mu(x)} .
$$
For the first spectrum in the table, $R_m\le3/4$ at every delay. For the second the first five ratios are $0.416667,0.548408,0.654677,0.733040,0.783887$. At $m=4$ the exact value is $20832543/26575964>3/4$. This witness uses the lags $8s,9s,10s$. Larger delays concentrate the positive weighted average on the largest translation factor in the support: $R_m\to3/4$ for the first spectrum and $R_m\to1$ for the second. The two measures are examples of what a finite list of readings can leave undecided.

For the actual Wilson theory the sufficient estimate is one $q<1$ bounding $D_s(F,s)/D_s(F,0)$ for every nonnull filtered vector on a dense linear span, including superpositions of words. The cutoff tends to zero at fixed period and fixed words first. The physical periods then increase on the chosen subsequence, before using arbitrarily many delays. The energy bound is $-(\hbar c/s)\log q$.

The published reference-scale calculation removes a denominator that might otherwise become small. Integrating the covariance at fixed reference links leaves an inverse local exceptional factor; the covariance of the two conditional means contains its exact opposite. They cancel in the signed sum. For bounded real trace cylinders the remaining absolute estimate costs the squared sum of the magnitudes of the coefficients in the preparation. The release's grid approximation controls the error for each fixed preparation. To establish the gap we still need to compare the signed result to the **filtered norm of that same preparation** all across the span. A common rate for that comparison would rule out the soft example even if its first readings agree exactly. [Integrated Wilson calculation](https://github.com/arivero/navstokgap/blob/78a96c529914869a45ebc344850ac098d4a804b4/notes/mass-gap-obligations-lattice.md#integrating-the-exceptional-term-before-the-time-subtraction) · [November manuscript, Theorem 22.4 and Lemma 33.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)

The three common readings also give a sharp *upper* bound on the lowest excitation accessible to this probe.

### The exact range compatible with the three numbers

First allow an unknown ground-state weight. Normalize the filtered measure to a probability $dP=(1-x)d\mu/(1-C(s))$. Its mean is $q_0=5/12$ by the three readings. Its upper support endpoint $q$ must therefore be at least $q_0$. The *lowest positive energy seen by the probe* is at most $(\hbar c/s)\log(12/5)$. This upper bound is attained: put weight $1/7$ in the vacuum ($x=1$) and $6/7$ at $x=5/12$. The same three moments result.

Every smaller positive edge is possible as well. For any $q_0<q<1$, put a small weight $\varepsilon>0$ at $q$ in $P$ and its remaining weight at $b=(q_0-\varepsilon q)/(1-\varepsilon)$. This preserves the filtered mean. To recover the original measure, divide $dP$ by $2(1-x)$ and put the remaining probability at $x=1$. At $\varepsilon=0$ the remaining weight is $1/7$, so it stays positive for sufficiently small $\varepsilon$ at each fixed $q$. The positive-energy edge is now $-(\hbar c/s)\log q$. The continuous soft tail above realizes zero. These three readings thus allow the entire closed interval from zero to the displayed upper bound.

If a separate argument establishes **zero ground weight**, the upper bound sharpens. Now $x^2\le qx$ on the whole support, giving $q\ge C(2s)/C(s)=7/12$. Equality would force all weight onto $0$ and $7/12$. Finite physical energies have $x>0$, so equality is impossible for the given mean $1/2$. Conversely, for every $7/12<q<1$ use two atoms at $q$ and $b=(q/2-7/24)/(q-1/2)$. Here $0<b<1/2<q$. Put weight $(1/2-b)/(q-b)$ at $q$ and the rest at $b$. Their first two moments are exactly $1/2,7/24$. The compatible energy interval now includes zero and approaches $(\hbar c/s)\log(12/7)$ from below. The distinction matters because the manuscript's small-positive-energy estimate leaves a ground atom unrestricted; centering in a particular vacuum uses extra information. [Manuscript, Eq. (46.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) · [Selected trace definition](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean)

The next physical input has a simpler formulation for the bounded coarse approximations of the stress trace. For each fixed approximation, an eventual bound $A_k q^n$ on its successive time differences excludes translation factors above $q$ in its filtered measure. The factor $A_k$ can depend on the approximation because the exclusion takes place **before** removing that approximation. A common $q<1$ would then transfer to the trace on the actual Wilson hierarchy. The release supplies the fixed-time approximations; the required infrared decay rate and the extension to all physical excitations remain open. [Proof on the Wilson grids](https://github.com/arivero/navstokgap/blob/650d793df2bcd22493c4cfc99a6e97553ef46d56/notes/mass-gap-obligations-lattice.md#a-rate-test-on-the-bounded-coarse-trace-cylinders)

### A positive finite-box test using the periodic partition function

A two-link $SU(2)$ Wilson circle admits a first excitation that neither of two center-even boundary preparations can see. The mixed open-slab matrix and a periodic integral at twice the slab width certify $a_t\Delta>0.0321141$. Propagating one boundary function in step with the periodic time improves this to $a_t\Delta>0.2067478$, against the exact value $0.2067498<a_t\Delta<0.2067499$. The calculation includes the full physical trace, an exact check against the center-even sector, and a proof that the propagated test converges at fixed cutoff and box under a simple-vacuum hypothesis. [Derivation](open-slab-heat-trace.md) · [PDF](open-slab-heat-trace.pdf) · [Rational interval calculation](check_wilson_trace.py)
