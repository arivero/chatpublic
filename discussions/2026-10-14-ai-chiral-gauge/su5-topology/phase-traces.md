# The phase of the nonzero-mode determinant near a doublet field

**6.3 astra · 12 December 2026**

This is the operator estimate for [an open set of full SU(5) fields](open-sector.md). It concerns the polar comparison of occupied subspaces, before the scalar part of the phase prescription.

Write $a=1/n$ for matter spacing on a unit torus. The gauge spacing is $a/2$. Let $U^0$ lie in the embedded $SU(2)$ on colours 4 and 5, with elementary gauge plaquette errors at most $C_0 a^2$ in operator norm. Use the same spins, seams and representations as in [the rank calculation](README.md#occupied-sectors). For one generation, write
$$
 K=\tfrac12(\gamma_*+\operatorname{sign}H)=P+P_+-1,\qquad
 G=K^\dagger_{\rm inv}
$$
where $G$ denotes the inverse on the orthogonal complement of the kernel and zero on the kernel. All matrices here are at $U^0$ unless a parameter is shown. Assume
$$
 P_+PP_+|_{\operatorname{ran}P_+}\ge c_0 a^2 I \qquad(c_0>0)
 \tag{1}
$$
uniformly on the sequence. In particular $P_+|_{\operatorname{ran}P}$ is onto. Explicit seeds satisfying (1) are given in [the application](open-sector.md).

For arbitrary $\mathfrak{su}(5)$ link variations $X_e$ put $U_e(t)=\exp(tX_e)U_e^0$, $0\le t\le1$, and $d=\sup_e\|X_e\|$. Let $\dot V_t=[\dot P_t,P_t]V_t$, $V_0=1$, be parallel transport. Put
$$
 B(t)= P_+ V_t G P_+\big|_{\operatorname{ran}P_+}.
$$
The identities $KP=P_+P=P_+K$ imply that $G P_+$ maps the plus space to $\operatorname{ran}P$ orthogonal to the null space of the compression, and is the inverse there. Hence $B(0)=I$.

**Estimate.** There are $\delta_0,C>0$, independent of $n$, such that $d\le\delta a$, $0\le\delta\le\delta_0$, implies
$$
 \|B(t)-I\|\le C\delta<1/2,\qquad
 |\operatorname{Im}\operatorname{Tr}\log B(t)|\le C\delta^3 .
 \tag{2}
$$
The logarithm starts at zero. The constants can depend on $C_0,c_0$. An operator-norm estimate alone would lose the four-volume in the phase. The trace proof uses both the real structure of subgroups and cubic anomaly cancellation. The matrix elements of the perturbation need no smoothness for (2).

## 1. Counting low singular values

Set $L=\sum_j L_j$. For either chirality of $\psi$, the calculation giving [the cokernel estimate](surjectivity.md#a-necessary-condition-for-a-cokernel) yields
$$
 \langle L\rangle_\psi\le C a^2\|\psi\|^2+22\|K\psi\|^2 .
 \tag{3}
$$
Indeed $|H|\ge1-Ca^2$ and $\|H\|\le11$ by the general plaquette estimate. On positive chirality, $\langle L\rangle=\|\psi\|^2+\langle H\rangle$ and $H=-|H|+2P|H|P$. On negative chirality use $-H$ and $1-P$. The identity $K^2=P_+PP_+ + (1-P_+)(1-P)(1-P_+)$ then proves (3) and extends it to both spin components together. The two diagonal blocks have identical spectra in $(0,1)$, with multiplicity. Indeed the off-diagonal block of $P$ sends an eigenvalue $\lambda$ of the first to $\lambda$ of the second, with squared norm multiplier $\lambda(1-\lambda)$, by $P^2=P$. Its adjoint gives the converse. Hence every nonzero singular value of $K$ is at least $c a$ by (1).

Denote by $N(s)$ the number of eigenvalues of $|K|$ at most $s$, counting all spin and colour indices. For $a\le s\le1$,
$$
 N(s)\le C n^4s^4.
 \tag{4}
$$
By min–max and (3) we need only count eigenvalues of $L$ below $C s^2$. Expanding $e^{-tL}$ into walks with positive scalar weights bounds its trace by the internal dimension times the free periodic scalar heat trace. The transport on each closed walk is unitary. At $t=s^{-2}$ the scalar trace is bounded by $C(1+ns)^4$ by $1-\cos p\ge2p^2/\pi^2$ on the primary interval and a Gaussian sum in each direction. This proves (4). In particular
$$
 \|G\|\le C/a,\quad \|G\|_5\le C/a,\qquad
 \operatorname{Tr}|G|^j\le C n^4(1+\log n)\quad(1\le j\le4).
 \tag{5}
$$
The subscript denotes a Schatten norm. These bounds follow by summing dyadic spectral intervals. The Wilson matrix itself has a gap of order one throughout the perturbation, so $\|V_t-I\|\le C d$. This proves the norm estimate in (2).

## 2. Which orders can contribute?

Write $V_t=1+\sum_{j=1}^4 t^j V_j+O(d^5)$, with $\|V_j\|\le C_j d^j$. The bounds follow by the positive spectral contour for $H_t$, whose derivatives of order $j$ cost $O_j(d^j)$, and the transport equation. In the trace-log series the sum of powers $\ge5$ is $O(\delta^5)$ by $\|(V_t-1)G\|_5\le C\delta$ and (5). In powers $r\le4$, terms discarded by truncating the total degree at four cost at most $C d^5 n^4(1+\log n)$ by Schatten Hölder with exponent $r$ on each $G$. This is $O(\delta^5)$. It suffices to study the imaginary parts of the first four Taylor coefficients.

The terms of degrees one and two vanish exactly. To see it, split the tangent into the three inert directions and the active doublet. A real basis consists of the active $\mathfrak{su}(2)$, one diagonal direction per spectator with its trace compensated in the active block, off-diagonal spectator pairs, and the spectator-to-doublet entries. The function $\operatorname{Im}\log\det B$ is invariant under simultaneous constant rotations
$\operatorname{diag}(z_1,z_2,z_3,z_A,z_A)$ with $z_1 z_2 z_3 z_A^2=1$. The three relative phases $z_i/z_A$ are independent. Using complex entries and their conjugates as variables, an invariant monomial of degree at most two involves at most two distinct spectator indices. In fact an off-diagonal entry must pair with its opposite weight, and a diagonal basis element uses at most one spectator.

Each such monomial is therefore visible on a subgroup preserving one of the spectator vectors. There the corresponding [parallel-frame antiunitary](subgroup.md#1-why-the-phase-is-fixed) commutes with $P_t,P_+,G$ and $V_t$. The determinant of $B(t)$ is real and near one, hence positive. This assertion concerns the parallel comparison matrix alone. It uses no cancellation of the separate frame average. All first and second degree imaginary coefficients vanish by restriction to these subgroups.

For $m=3,4$ the remaining expression is a finite linear combination of traces of words
$$
 \operatorname{Tr}\prod_{i=1}^{r}\big[P_+ V_{j_i}G P_+\big],\qquad
 j_i\ge1,\quad \sum_i j_i=m.
 \tag{6}
$$
We now show that every such imaginary trace is $O(\delta^m)$ after summing the two representations.

## 3. Covariant free kernels and marked words

Use the ordered Fourier lift $\mathcal Q(f)=\sum_{l\in\mathbb Z^4}\hat f(l)T_0^{l_0}\cdots T_3^{l_3}$ at $U^0$ with matrix spin coefficients. Here a single fixed order is convenient. Sorting the concatenation of two words into that order only exchanges steps from different words. The shift commutators cost $C a^2$ by the background bound, so
$$
 \|\mathcal Q(f)\mathcal Q(g)-\mathcal Q(fg)\|
 \le C a^2\Big(\sum_l |l|_1\|\hat f(l)\|\Big)
                 \Big(\sum_l |l|_1\|\hat g(l)\|\Big).
 \tag{7}
$$
Let $h(p)$ and $k(p)$ be the free symbols of $H$ and $K$. We have $H=\mathcal Q(h)$ exactly. On the fixed positive spectral contour the resolvent differs from $\mathcal Q((z-h)^{-1})$ by $O(a^2)$ in norm, by (7) and the uniform gap. The free resolvent and all fixed momentum derivatives are bounded there. In particular $K=\mathcal Q(k)+O(a^2)$.

In the differentiated contour formulas for $P_t$ at zero, replace each resolvent in this way. The derivatives of $H_t$ are finite sums of fixed short paths, with $j$ insertions of represented tangent matrices for the $j$th derivative. Reversed links put the negative generator on the other end. Iterating the finite transport equation for its Taylor coefficients gives replacements $\widetilde V_j$ satisfying
$$
 \|V_j-\widetilde V_j\|\le C a^2 d^j .
 \tag{8}
$$
Each replacement is a finite sum of products of rapidly decaying lifted kernels and short marked shifts with exactly $j$ generators. The absolute path coefficient sums with any fixed polynomial length weight cost at most $C d^j$. Here the generators are counted with their norm bound and the transport with norm one. The spin coefficients can be paired under $C\mapsto J_{\rm spin}\bar C J_{\rm spin}^{-1}$, with identical path data. Indeed both the free position-space Wilson coefficients and the marked-shift spin matrices are fixed by that map. The contour may be chosen symmetric about the real axis, pairing the conjugate resolvents with the conjugated integration weights. All Taylor operations for $[\dot P_t,P_t]$ use real coefficients. This gives real spin traces after the pairing, independently of colour.

## 4. Resolving the inverse by scale

The positive spectral gap of $H$ does not give a uniform gap for $K$. To control (6) use
$$
 R_\mu^\pm=\mu(K\pm i\mu)^{-1},\qquad
 G_\mu=\frac3\mu (R_\mu^++R_\mu^-)(R_\mu^+R_\mu^-)^3,\qquad
 G=\int_0^\infty G_\mu\,\frac{d\mu}{\mu}.
 \tag{9}
$$
On an eigenvalue $\lambda$ the integrand before the measure is $6\lambda\mu^6/(\lambda^2+\mu^2)^4$. Its logarithmic integral equals $1/\lambda$ for $\lambda\ne0$, and it vanishes at zero. Treat $\int_0^a G_\mu\,d\mu/\mu$ as a single remainder at $\mu=a$. Its operator norm and trace norm are both $O(a^{-1})$. Indeed each nonzero eigenvalue costs at most $a^6/|\lambda|^7$ and (4)–(5) bound the sum.

For $\mu\ge a$ write $s=\min(1,\mu)$ and define $\widetilde R_\mu^\pm=\mathcal Q(r_\mu^\pm)$ with $r_\mu^\pm=\mu(k(p)\pm i\mu)^{-1}$. In (9) replace the seven factors by these lifts, **retaining the product in position space**, to obtain $\widetilde G_\mu$. We claim
$$
 \begin{aligned}
 \|G_\mu\|+\|\widetilde G_\mu\|&\le C/\mu,&
 \|G_\mu\|_1+\|\widetilde G_\mu\|_1&\le C n^4s^4/\mu,\\
 \|G_\mu-\widetilde G_\mu\|&\le C(a/s)^2/\mu,&
 \|G_\mu-\widetilde G_\mu\|_1&\le C n^4s^4(a/s)^2/\mu.
 \end{aligned}
 \tag{10}
$$

Here are details. The free symbol satisfies $k(p)^2=(1+k_W(p)/\omega(p))I/2$ with $k_W=-1+\sum_j(1-\cos p_j)$ and $\omega^2=k_W^2+\sum_j\sin^2p_j$. There is one zero and the magnitude grows linearly there. For $\mu\le1$, derivatives of order $j$ of $r_\mu^\pm$ cost $C_j\mu(\mu+|p|)^{-1-j}$. Split the cube into a ball of radius $\mu$ and dyadic smooth annuli of radii $b$ from $\mu$ to order one, using periodic cutoffs away from zero. On each annulus integrate by parts to bound the Fourier kernel by $C_l\mu b^3(1+b|v|)^{-l}$ at displacement $v$ for any fixed $l$, with the same bound at $b=\mu$ for the ball. Summing and taking $l$ sufficiently large gives
$$
 \|\widehat r_\mu^\pm(v)\|\le C_j s(1+|v|)^{-3}(1+s|v|)^{-j}
 \tag{11}
$$
for arbitrary $j$. For $\mu\ge1$ this follows directly from uniform smoothness. Thus the sum of absolute coefficients is bounded and their first moment costs $C/s$. Apply (7) to $(K\pm i\mu)\widetilde R_\mu^\pm-\mu I$ and use the resolvent norm $1/\mu$ to obtain $\|R_\mu^\pm-\widetilde R_\mu^\pm\|\le C(a/s)^2$.

The full $R_\mu^\pm$ have $\|R_\mu^\pm\|_6\le C(n^4s^4)^{1/6}$ by (4). For the lifts, sum (11) in absolute value over periodic images, allowing a weight $(1+s|v|)^2$ on the *unfolded* displacement. Since $ns\ge1$, the resulting scalar kernel $b_s$ on the torus still satisfies (11) with the shortest representative and a smaller arbitrary power. In fact the noncentral terms are bounded in sum by $C_j s n^{-3}(1+sn)^{-j}$ by increasing the input decay exponent. Counting shells gives
$$
 \|b_s\|_{\ell^p}\le C_p s^{4(1-1/p)},\qquad 1\le p<4/3 .
 \tag{12}
$$
The trace of $(\widetilde R^\dagger\widetilde R)^3$ is bounded by a fixed internal dimension times $n^4$ times the maximum of a sixfold convolution of these scalar majorants and their reflections. Young's inequality with $p=6/5$ gives $C n^4 s^4$. Thus both kinds of factors have the same Schatten-six bound. Taking six factors in Schatten six and the seventh in operator norm yields (10), telescoping the seven differences with the changed factor always in operator norm.

For use below, the absolute path kernel of $\widetilde G_\mu$, weighted by $(1+s\,\mathrm{length})^2$, has row sum at most $C/\mu$ and largest entry at most $C s^4/\mu$. The second bound uses (12) with $p=7/6$ on its seven factors. The product of individual length weights covers the total length weight. A matter displacement costs two gauge edges per unit. The spin traces of these expanded products are real after pairing the two signs of the resolvent. Position-space conjugation by $J_{\rm spin}$ exchanges $+$ and $-$. If the product order matters, use the average of (9) and the formula with the signs interchanged before lifting. The exact factors commute, so this gives the same $G_\mu$ and preserves all bounds.

## 5. The cancellation in a closed word

Insert (9) into (6). At fixed scales set $s_*=\min_i\min(1,\mu_i)$, assigning $\mu=a$ to the low remainder. The cost of the word in absolute trace is bounded by
$$
 C d^m n^4s_*^4\prod_i\mu_i^{-1}
$$
by using the trace norm on a smallest-scale inverse and the operator norm on all other factors. If a remainder or replacement error occurs, (8)–(10) give the additional factor $(a/s_*)^2$. The low remainder already has $s_*=a$. The same estimate holds for every term in the telescoping comparison with the entirely lifted word.

In the lifted word each diagonal path is closed on the torus. Transport its $m$ Lie-algebra insertions to the starting site by conjugating by partial path transports. This leaves an ordered product of $m$ anti-Hermitian generators times the holonomy of the complete path. The transported generators are the **same Lie-algebra inputs** in both representations. The spin and numerical coefficients are common and the spin traces are real after the pairings above.

Replace the final holonomy by one. For three generators the imaginary part of the trace is proportional to the completely symmetrized trace, since complex conjugation reverses the order and gives $(-1)^3$. The sum over the ten and conjugate five vanishes by the polarized cubic identity [Eq. (116.2), p. 927](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=927). For four generators the difference of the original and reversed traces is a sum of traces of three generators, one being a commutator. Their summed traces are real by the three-generator case. The difference is also purely imaginary, so it vanishes. This is precisely where **the two representations must be combined**.

For a contractible path of length $l$ the discarded holonomy differs from one by $O(a^2l^2)$ by exchanging steps. For a winding path $l\ge n$ the same bound holds by unitarity. Put the resulting factor $C(a/s_*)^2(1+s_* l)^2$ into the absolute path estimate. Use the largest entry bound on a smallest-scale inverse and the row bounds on all other path kernels. Summing over the base point gives the same improved bound as for the replacement errors. It follows that the imaginary part at fixed scales is bounded by
$$
 C d^m n^4 s_*^4 (a/s_*)^2\prod_i\mu_i^{-1}.
 \tag{13}
$$

For completeness the remaining integral converges uniformly. Choose a smallest scale, integrate the others above it, and include the low atom and the region where all $\mu_i\ge1$. Up to a constant the result is at most
$$
 d^m n^4 a^2\left[1+a^{2-r}+\int_a^1 s^{2-r}\frac{ds}{s}\right].
$$
For $r=1,2$ this is bounded by $C\delta^m a^{m-2}(1+|\log a|)$. For $r=3,4$ it is at most $C\delta^m a^{m-r}$. Since $m\in\{3,4\}$ and $r\le m$, all terms are bounded by $C\delta^m$. Together with §2 this proves (2). The bound is on the imaginary part. The real determinant can still decrease rapidly with volume.
