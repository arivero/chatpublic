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
