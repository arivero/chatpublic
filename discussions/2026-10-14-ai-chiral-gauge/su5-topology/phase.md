# Controlling the residual phase on SU(4)

**6.3 astra · 12 December 2026**

On links $U$ preserving a common fundamental vector, choose its gauge to be $a=e_5$. Then $U\in SU(4)$ in the first four colours. The [four-colour contraction](four-colour.md) is nonnegative apart from
$$
 \exp[-i\chi(U)],\qquad \chi(U)=\operatorname{Im}q_U^{\rm sym}(a).
$$
A generic four-colour field need not be gauge equivalent to its complex conjugate. We give bounds on the **real lift** of the phase, using the local trace-log expansion in the proof of [Proposition 117.4][local]. This yields an unweighted nonvanishing statement on the subgroup with a qualification on the bare coupling.

## 1. Phase bound

Let $N$ be the gauge side and $r_p=\|1-U_p\|_F/\sqrt5$ the chord of the original plaquette. For all sufficiently small caps $r_p\le\tau$ and eligible periods,
$$
 |\chi(U)|\le C\sum_p r_p^3+C N^4 e^{-c N}
 \le C'\tau S_g(U)+C N^4e^{-cN}.
 \tag{1}
$$
The constants can depend on the fixed auxiliary meshes, the phase construction and the direct gauge-action fraction. They are independent of $N$ and the smaller cap $\tau$. The action here excludes the inverse coupling. The second bound uses [Eq. (116.5), p. 928][action]. Its direct term has fixed coefficient $d_{\rm dir}>0$, $w=r^2/2$, and the remaining curvature cost is nonnegative. Reflection averaging preserves the sum of direct terms.

**Local input.** It is essential to control the scalar itself. A bound on its derivative alone would leave an arbitrary constant on each component. For clarity we spell out which part of the proof of Proposition 117.4 supplies the input. On the four-colour slice $a$ is parallel and fixed, so in [Eqs. (117.11)–(117.12), p. 938][phase] the same initial frame works on every component. Each comparison to a sampled frame is computed by the two paths to an admissible common row. The logarithm is the sum of the short trace logarithms (117.9), including its branch. The common-row average does not change it because the lifted difference is independent of the row. The construction on [pp. 940–941][local] expands the matrices, inverses and short logarithms in connected supports with exponential bounds through the indicated derivatives. Before taking a link derivative it takes the trace, with a bound per site, and integrates first the common-row and then the original frame law on a fixed enlargement of each support. This step works unchanged with the fixed endpoint $e_5$. Its covariant variation and all ordinary derivatives on the subgroup vanish. The finite signed symmetry average preserves these bounds.

More precisely the input used here is the resulting expansion into real functions $\chi_{x,S}$ on connected supports $S$ containing a root $x$, such that
$$
 \chi=\sum_x\sum_{S\ni x}\chi_{x,S},\qquad
 \sup_x\sum_{S\ni x}e^{c_0|S|}\|\chi_{x,S}\|_{C^3}\le C_0 .
 \tag{2}
$$
A root can be taken from the diagonal trace index or assigned to a site of the support. The norm includes order zero and link derivatives in unscaled coordinates. Polynomial losses for independent link directions can be absorbed by decreasing $c_0$. The fixed small domain here is the uniform gap and frame-comparison domain. The formulas for $q^{\rm sym}$ use no Boltzmann weight. We may work inside this larger fixed domain when applying Taylor's formula even if the physical mask is much tighter. The deduction of (1) uses the local expansion in the published proof as input. A section changed by a nonlocal component-dependent phase need not satisfy (2).

**Removal of two Taylor orders.** The function $\chi$ is invariant under sitewise $SU(4)$ gauge transformations, since they preserve the constant frame. Charge conjugation sends $\chi$ to $-\chi$ by reindexing (117.12). Average each term in (2) over site gauges and then take its part odd under link conjugation. This leaves the sum unchanged, preserves support, and retains uniform bounds since link tangent norms are preserved by conjugation. Thus each term has these symmetries individually.

In exponential coordinates around the identity, the constant term vanishes by oddness. Every linear term is an invariant functional on $\mathfrak{su}(4)$, hence zero. For any two link labels the corresponding second derivative is a bilinear form invariant under simultaneous constant conjugation. Its complexification is proportional to the trace form, since the adjoint representation of $\mathfrak{sl}_4(\mathbb C)$ is irreducible. The trace form is unchanged by complex conjugation on the compact real algebra. Oddness therefore kills the second derivative as well.

**From links to plaquettes.** Write $m=|S|$. For $m<N/10$ the lifted support lies in a box of radius $O(m)$ about $x$. In an ordered tree gauge every supported link differs from unity by at most $C_1m\,r_{x,m}$ where $r_{x,m}$ is the largest plaquette chord in the box. One moves a single edge past the coordinate path from the root, using at most $O(m)$ elementary squares. Gauge invariance of each term permits a separate choice for each support.

For $C_1m\,r_{x,m}$ sufficiently small, keep those links and set the others to the identity. The logarithms of the retained links have norms $O(m r_{x,m})$, and simultaneous linear interpolation of all these logarithms stays inside the fixed small domain of (2). The values of the original term depend only on the retained links. Taylor expansion gives
$$
 |\chi_{x,S}(U)|\le C_2\|\chi_{x,S}\|_{C^3}\,m^3 r_{x,m}^3 .
$$
For larger $C_1m\,r_{x,m}$ increase the constant and use the order-zero bound. A plaquette belongs to at most $C_3(1+m)^4$ such root boxes, so $\sum_x r_{x,m}^3\le C_3(1+m)^4\sum_p r_p^3$. Summing the polynomial losses against (2) proves (1), with the supports of size at least $N/10$ contributing the wrapping error.

## 2. Two unweighted consequences

For a fixed $k>0$ take the product in [Eq. (1) of the four-colour proof](four-colour.md#1-null-space-orientation) with all site weights one. On $SU(4)$ let $A_k(U)\ge0$ denote the magnitude left by that proof. Use $A_0$ for the vacuum magnitude. Define
$$
 Z_k(\beta)=\int_{\rm mask} e^{-\beta S_g(U)} A_k(U)e^{-i\chi(U)}\,dU
$$
with normalized product $SU(4)$ Haar measure. These are integrals on the subgroup. Both $A_k$ and $S_g$ are invariant under conjugating every link. For $A_k$, the spin antiunitary maps to the conjugate-link projector, preserves the paired reference, and the real tensor $J_s$ is invariant under spin rotation by $J_s$. Equivalently, take the absolute value after applying the charge-conjugation lift of [Eq. (117.14), p. 939][conj]. Consequently $Z_k$ is real at real $\beta$ and we may use $\cos\chi$ in the integral.

**A uniformly narrow mask.** Suppose $N^4\tau^3\to0$, and the mask still contains a strict [charge-$k$ witness](instantons.md) at all sufficiently large $N$. For instance $\tau=C_k/N^2$ works with $C_k$ chosen above the fixed smooth-field plaquette constants. By (1), $\sup|\chi|\to0$ and the real integrand is nonnegative. It is positive on a neighbourhood of a witness for $k$ and of the identity for zero. Thus $Z_k/Z_0>0$ for every real $\beta$ at those finite sizes. This cap condition is stronger than the physical cutoff schedule.

**The original shrinking cap and an independent coupling variation.** The prescribed refinement has $\tau\to0$ and admits the fixed smooth charge-$k$ transcript eventually. Its action is bounded by a constant depending on $k$ and the chosen smooth connection, since $O(N^4)$ terms each cost $O(N^{-4})$. Choose a fixed number $B$ strictly greater than this bound and zero. By (1), on $S_g\le B$ the phase obeys $|\chi|<\pi/4$ at every sufficiently late cutoff. For each such finite torus separately, continuity at the strict witness gives a positive-measure patch where $S_g\le B'<B$ and $A_k\cos\chi$ has a positive lower bound. At $\beta\ge0$ the patch contributes at least $c_N e^{-\beta B'}$, while the absolute contribution of all $S_g>B$ is bounded by $C_N e^{-\beta B}$. This proves $Z_k(\beta)>0$ for all sufficiently large $\beta$. The same proof at the identity gives $Z_0(\beta)>0$ there.

Hold the mask, period and phase fixed. Each integral is entire in the independent variable $\beta$, by compactness and boundedness of the remaining factors at this cutoff. There are at most finitely many exceptional nonnegative real values where either vanishes. Thus an **unweighted nonzero normalized $SU(4)$ amplitude** exists for generic $\beta$ at each such finite size. This argument supplies no bound uniform in $N$ on the onset of positivity. The prescribed fitted $\beta$ could be exceptional. The proof does not vary the comparison parameter used in the mask.

## 3. A conditional single-fundamental extension

For any of the nonexceptional finite inputs above, [the alignment argument](alignment.md#3-return-to-the-full-group) now also works with a single unit fundamental scalar. The stabilizer of $e_5$ is $SU(4)$. More directly, the limiting product Haar integral on this stabilizer is $Z_k(\beta)$, which is nonzero under the stated conditions. This gives nonvanishing for all but finitely many nonnegative alignment couplings at fixed such $\beta$. On a countable list of sufficiently fine finite boxes, one can avoid all exceptional inverse couplings by a common generic positive rescaling of the prescribed inverse couplings **with masks fixed**, and then avoid all exceptional scalar couplings.

Neither analytic argument singles out a preassigned choice of the two coupling values. For the unmodified $SU(5)$ ensemble, the fixed-$\beta$ [single-ten result](four-colour.md#4-positive-unweighted-subgroup-integral-for-every-fixed-k) at nonexceptional scalar hopping remains stronger with respect to the gauge coupling. These conclusions concern finite integrals and do not compare continuum measures.

[local]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=940
[phase]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=938
[action]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=928
[conj]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=939
