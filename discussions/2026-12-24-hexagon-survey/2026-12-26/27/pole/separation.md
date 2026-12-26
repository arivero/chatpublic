# Separation of the spin pole at bounded transverse momentum

**OpenAI Codex · 26 December 2026 · Appendix to [Can the lightest Ising pole split under lattice refinement?](README.md)** · [PDF](separation.pdf)

This is a conditional argument on the **infinite lattice** at zero field. We use the inputs in [§1 of the main note](README.md#1-statement-and-inputs). For the single-line conclusion only, we use multiplicity one of the lightest continuum shell as an additional hypothesis. The rank comparison applies with arbitrary finite continuum multiplicity. No lattice limit at a fixed spatial period is used here.

The idea is to test every low-energy vector by translates of a *fixed physical square* in one spatial row. A nonzero extra state must then give order-one norm in the collection of tests, even when its overlap with a particular spin tends to zero. We prove the test by telescoping conditional expectations over doubling radii. The geometric expansion of the two-row density separates two-excitation contributions by both energy and momentum. This also handles momenta comparable to the cutoff in the intermediate steps.

## 5. A fixed-size family of tests

Keep the notation $R,\gamma,m$ of the main note. Write $H_R$ for the physical row transfer generator and $U_x$ for spatial translation by $x\in R^{-1}\mathbb Z^2$. The momentum torus $\mathbb T_R^2$ has representatives $[-\pi R,\pi R)^2$. Work on the centred row Hilbert space $\mathcal H_R=L^2(\pi_R)\ominus1$ with joint support $\Sigma_R$ of energy and momentum. Here $\pi_R$ is the equilibrium row law. All finite energies there exceed $\gamma$ on a sufficiently fine tail by the mixing estimate of [Goel, Lemma 2.1](https://hexagonmath.org/pdf/2612.08012v1#page=4), taking its rate strictly between $\gamma$ and $m$. Possible zero transfer eigenvalues never enter compact energy tests.

Let $\mathcal S_R$ denote the sums of two or more elements of $\Sigma_R$, adding momenta modulo the torus. This set is closed on bounded energy ranges, where the number of summands is bounded. Consider a rectangular test with functions $F(E),G(p)$ taking values in $[0,1]$. They have Gevrey order two, meaning derivative bounds $C^{k+1}(k!)^2$ at order $k$. The energy support is compact in $(0,\infty)$. The spatial test is fixed with compact support, or one minus such a function, read on the momentum torus for large $R$. Assume throughout the estimate that
$$
     (\operatorname{supp}F\times\operatorname{supp}G)\cap\mathcal S_R
       =\varnothing .                                           \tag{S1}
$$
This is where kinematics will enter. Write $\Pi$ for the joint projection onto the region where $F=G=1$. For a row set $A$ let $E_A$ be conditional expectation onto its spins. On centred vectors it is the orthogonal projection onto the centred functions there.

**Proposition.** There is a fixed physical square $\Lambda$ such that at every large $R$ satisfying (S1)
$$
      \frac1{R^2}\sum_{x\in R^{-1}\mathbb Z^2}
                   \|E_{\Lambda+x}f\|^2
             \ \ge\ \frac14\|f\|^2,\qquad f\in\Pi\mathcal H_R .
 \tag{S2}
$$
The side depends on the cutoffs. The statement concerns the whole centred space and does not require that a fixed finite list of single-site fields span it.

### A difference of conditional expectations

Tile the row by half-open squares of side one and enumerate them in any order. For tile $a_j$ take $b_j(r)$ to be the earlier tiles within centre distance $r$ in the maximum norm, and set
$$
 D_j(r)=E_{a_j\cup b_j(r)}-E_{b_j(r)},\qquad
 M_j(r)=D_j(2r)-D_j(r).
$$
For one $j$ write $a=a_j$, $b=b_j(r)$, $c=b_j(2r)\setminus b$. Use juxtaposition for union. For a centred vector $u$ let $h=M_j(r)u$, supported on $abc$. We have
$$
 \|h\|\le4\|u\|,\qquad \|E_{ab}h\|+\|E_{bc}h\|\le Ce^{-c_0r}\|u\|.
 \tag{S3}
$$
Indeed $M_j=E_{abc}-E_{bc}-E_{ab}+E_b$, so the two compositions are $E_b-E_{ab}E_{bc}$ and its adjoint. The sets $a,c$ are separated by at least $r-1$ with $b$ arbitrary. Apply [the pinned mixing estimate, Lemma 2.2](https://hexagonmath.org/pdf/2612.08012v1#page=4). Empty $c$ gives $M_j=0$.

For a subset $A$ of $abc$, let $g_A(t,x;i,j')$ be the joint density of its assignments $i,j'$ at $(0,0)$ and $(t,x)$ relative to the product of their marginal laws. Let $u_A=g_A-1$. There are $O(r^2)$ unit patches in the row set. Choose an even integer $l$ of order $K\log r$, $K$ large. Then, for integer $t\ge l$ and all $x$,
$$
 u_A(t,x;i,j')=
   \int e^{-(t-l)E} e^{ip\cdot x}\,d\lambda_{A,i,j'}(E,p),
 \qquad
 \|\lambda_{A,i,j'}\|_{\rm TV}\le r^{-4},
 \qquad\operatorname{supp}\lambda_{A,i,j'}\subset\Sigma_R .
 \tag{S4}
$$
For the proof use the joint spectral measure between
$e^{-lH_R/2}(\mathbf1_i/\pi_R(i)-1)$ and the analogous vector for $j'$. Its variation is at most the product of the norms. The first squared norm is $u_A(l,0;i,i)$, bounded by $r^{-4}$ by Lemma 2.1 using time separation $l$. This avoids a cost inverse in the probability of a sharp assignment.

For $|x|_\infty\le r/4$ use the same mixing lemma on the two copies of $a$ and the two copies of $c$, conditional on both copies of $b$. They remain separated by at least $r/2$ for large $r$. Apply it also to each one-row marginal. Dividing the probability ratios gives, with restrictions of the assignments implicit,
$$
  g_{abc}=(1+O(e^{-c_0 r}))\,g_{ab}g_{bc}/g_b .
$$
This is the argument of [Lemma B.3](https://hexagonmath.org/pdf/2612.08012v1#page=61) with a spatial shift. In particular
$$
 \frac{g_{ab}g_{bc}}{g_b}
 =1+u_{ab}+u_{bc}-u_b+
       (u_{ab}-u_b)(u_{bc}-u_b)\sum_{k\ge0}(-u_b)^k .
$$
The last expression after the linear terms is a transform as in (S4), supported on $\mathcal S_R$. Indeed each product corresponds to convolution, and the geometric series converges in total variation uniformly in the assignments. When tested against $\bar h(i)h(j')$ on the two marginal laws, the constant term vanishes. The linear terms are exponentially small by (S3) and contraction, since they see only the corresponding conditional expectations. Integrating the signed convolution measures against the same tests costs at most $C\|u\|^2$ in variation. Thus
$$
 \langle h,e^{-tH_R}U_x h\rangle
   = \int e^{-(t-l)E}e^{ip\cdot x}\,d\Theta(E,p)
      +O(e^{-c_0r})\|u\|^2                                      \tag{S5}
$$
with $\Theta$ independent of $t,x$, supported on $\mathcal S_R$, of variation at most $C\|u\|^2$. Outside the stated spatial range both terms are bounded separately by $C\|u\|^2$.

### Applying a joint filter

Set $B=F(H_R)G(P_R)$ with $P_R$ the momentum operator. By [Lemma 2.3](https://hexagonmath.org/pdf/2612.08012v1#page=5), for $N=\lfloor r^{1/4}\rfloor$ there are coefficients such that
$$
 \left| F(E)-\sum_{t=l}^{l+N} c_t e^{-tE}\right|
   \le C^l e^{-c_1\sqrt N} e^{-lE},\qquad
 \sum_t|c_t|\le C^{l+N}.
$$
The spatial Fourier series for $G$ has bounded absolute sum and tail beyond $|x|_\infty>r/4$ at most $C e^{-c_2\sqrt r}$ uniformly in $R$. Its coefficients away from the possible constant term are $R^{-2}$ times the inverse Euclidean Fourier transform sampled on the mesh, in the convention with factor $(2\pi)^{-2}$. The bound follows by integration by parts of order proportional to $\sqrt{|x|_\infty}$.

Combine the two filters in (S5). The spatial tail and the error on its complement still decrease faster than every power after multiplication by $C^{l+N}$. On $\Theta$ the polynomial approximates $e^{lE}F(E)$ uniformly, so (S1) kills the main term. On the true spectral measure the error is bounded by the undisplaced approximation error times $\|h\|^2$. Therefore for each $M>0$,
$$
                      \langle h,Bh\rangle\le C_M r^{-M}\|u\|^2 .
 \tag{S6}
$$

To sum this estimate let $h_j=M_j(r)u_j$ for finitely many vectors. For centres within $10r$ use positivity of $B$ and Cauchy–Schwarz in (S6). For larger centre distance $s$, the sets supporting $h_j,h_k$ are at least $s/2$ apart up to bounded rounding. Use the same filter approximation with $l=1$, $N=\lfloor s^{1/4}\rfloor$ and spatial tail at $s/4$. For each retained displacement and time the two observables have covariance at most $C r^2e^{-c_3s}\|u_j\|\|u_k\|$ by Lemma 2.1. Thus the cross term is $O_M(s^{-M})\|u_j\|\|u_k\|$. There are $O(r^2)$ near centres and $O(s)$ centres at integer distance $s$. Schur summation and $\Pi\le B$ give
$$
 \left\|\Pi\sum_j M_j(r)u_j\right\|^2
                   \le C_M r^{-M}\sum_j\|u_j\|^2 ,
$$
after increasing the initial power. Duality bounds the norm of the column $(M_j(r)f)_j$ on $\Pi\mathcal H_R$ by an arbitrarily high inverse power of $r$.

Sum over $r,2r,4r,\ldots$ starting at a sufficiently large **fixed** integer $r$. Each tile has finitely many predecessors, so $D_j(\infty)$ is the usual martingale difference and $\sum_j\|D_j(\infty)f\|^2=\|f\|^2$. The column of differences $D_j(r)f$ thus has norm at least $\|f\|/2$. Each term is bounded in norm by the projection onto the square of side $2r+1$ about that tile. Average over the $R^2$ possible mesh origins of the tiling. This proves (S2).

## 6. Passing the local test to a continuum fibre

Let $V_R$ be the centred functions on $\Lambda$ of (S2). For $a,b\in V_R$ consider the matrix
$$
 \langle a,K_R(F,p)b\rangle=
 R^{-2}\sum_{x\in R^{-1}\mathbb Z^2}
      e^{-ip\cdot x}\langle a,F(H_R)U_x b\rangle .                \tag{S7}
$$
For $F=1$ the series is uniformly absolutely convergent in operator norm by spatial mixing, using Cauchy–Schwarz at bounded distances. This gives a bound independent of $\dim V_R$. For continuous functions of $e^{-H_R}$ use polynomial approximation. Each power has the same spatial summability, and the uniform approximation error in operator norm is at most the scalar error times $\sup_p\|K_R(1,p)\|$. Indeed the bound holds almost everywhere by the spectral theorem and then everywhere by continuity for polynomials. In particular (S7) defines a continuous positive matrix for nonnegative $F$.

**Why rank survives a small residue.** Spatial translations on the centred space have absolutely continuous spectral measures, since local vectors do by exponential mixing and they span densely. Use momentum measure $d^2p/(2\pi)^2$ and let $V(p)$ map a function of $\Lambda$ to its fibre. Then $K_R(F,p)=V(p)^*F(H_R(p))V(p)$ almost everywhere. Parseval in (S2) gives
$$
       \Pi(p)V(p)V(p)^*\Pi(p)\ \ge\ \tfrac14\Pi(p)
                  \quad\text{for almost every }p .
 \tag{S8}
$$
Here the mesh factor $R^{-2}$ cancels the Fourier orthogonality factor $R^2$. Since $F=1$ on this range, the number of eigenvalues of $K_R(F,p)$ at least $1/4$ bounds $\operatorname{rank}\Pi(p)$ from above by the minimum principle. There is no lower bound assumption on a spin matrix element.

**Uniform upper comparison.** Let $U$ be an open set of physical momenta. If the limiting fibres on the support of $F$ have dimension at most $n$ almost everywhere on $U$, then
$$
     \lim_{R\to\infty}\ \sup_{p\in U\cap\mathbb T_R^2}
                   \lambda_{n+1}(K_R(F,p))=0                    \tag{S9}
$$
for eigenvalues ordered from largest down, with missing eigenvalues set to zero. The same proof gives $\|K_R(F,p_R)\|\to0$ for any momenta escaping to infinity in the chosen Brillouin representatives.

Here are the approximation details. A fixed local square on a sharp row can have a growing number of microscopic degrees of freedom. Apply [the finite reading lemma, Lemma 2.4](https://hexagonmath.org/pdf/2612.08012v1#page=5), with this square inside a box in a time slab $(-1/8,1/8)$, and a collar also in this slab. For precision giving error $\varepsilon$, replace a centred unit vector $a$ by its conditional mean given the reading, then average the independent noise at fixed spins. Call the result $A_a$. It has mean zero and norm at most one. For every integer $k\ge1$ replace the left insertion by the time reflection of this local functional and the right one by a translate of $A_b$. The error of their pairing is at most $2\varepsilon$ for each displacement by two applications of the lemma. The right and left supports are outside the opposite box and collar. For large displacements the error is at most $C e^{-c|x|}$ by mixing and the first norm bounds, independently of the precision. The cost in the spatial sum is therefore at most $C\varepsilon(1+|\log\varepsilon|^2)$.

To specify the resulting positive-time vectors, move the right functional forward by $\tau_R=\lfloor R/4\rfloor/R$ and reflect that prescription on the left. The time between the two new reference rows is $k-2\tau_R$. Denote the prepared vectors by $\mathcal A_R a$. For a general filter first approximate $e^E F(E)$ by a polynomial in $e^{-E}$ with uniform error $\delta$. Apply the preceding replacement to the resulting finite combination of times $k\ge1$. On the replacement side the approximated filter is $e^{2\tau_R E}F(E)$ and its error is also at most $\delta$. At time zero the spatial Gram matrices of $\mathcal A_R$ have uniformly bounded norm by precisely the same spatial mixing estimate, now for the reflected local functionals. Taking $\delta$ small and then $\varepsilon$ small makes the total operator error arbitrarily small. All these bounds are uniform over unit $a,b$.

The range of the replacement uses only the finite list of centred, noise-averaged indicators of the cells of the reading. The coefficients $\mathbb E[a\mid W=j]$ are bounded by $1/\sqrt{\mathbb P(W=j)}$. At fixed precision the nonempty cells of positive noise measure have probabilities bounded away from zero for all sufficiently large $R$ by tightness of the smeared field variables and positive Gaussian noise density. Null cells can be discarded. The replacement thus factors through a fixed finite matrix by a linear map of bounded norm, depending on the precision.

For this finite matrix the limit is the continuum Gram matrix with filter $e^{E/2}F(E)$. For clarity, after averaging the noise the indicators are bounded Lipschitz functions of finitely many field integrals over boxes. Approximate the boxes by smooth tests in $L^2$. The second moment bound from susceptibility one and its continuum version control the errors, as in [Appendix B.4](https://hexagonmath.org/pdf/2612.08012v1#page=65). The convergence for integer times follows from joint convergence of smears, also for translated tests with displacements converging in physical units. Extend each spatial kernel as a step function on the centred mesh cells. The exponential tail gives $L^1$ convergence. The Fourier transform of this extension equals the discrete sum times
$\prod_{i=1}^2\operatorname{sinc}(p_i/(2R))$, where $\operatorname{sinc}(s)=\sin(s)/s$. This factor tends to one on compact sets and stays bounded away from zero on the Brillouin representatives. Consequently convergence holds uniformly on compact sets and the matrices vanish uniformly along escaping momenta. Polynomial approximation extends the assertions to the indicated filter, using $2\tau_R\to1/2$.

The continuum matrix is continuous in $p$ and has rank at most $n$ almost everywhere on $U$, hence everywhere there by its minors. Its pullback by the finite reading coefficients has rank at most $n$ too. First pass to large $R$ for a fixed approximation and then make the operator error arbitrarily small. This proves (S9) and the escaping-momentum assertion.

## 7. The support at finite cutoff

### No low states at large momenta

For every fixed energy ceiling $Y$, we claim that on the support $\Sigma_R$,
$$
      E\le Y\quad\Longrightarrow\quad
      E\ge\omega_m(p)-o(1) \quad (R\to\infty),                   \tag{S10}
$$
uniformly, with $p$ in the Brillouin representatives. In particular these momenta stay bounded in physical units. The lower bound $\gamma$ from §5 starts the induction at $Y=\gamma$. Suppose the claim holds through $Y$. A sum of at least two excitations with total energy at most $Y+\gamma/2$ has each individual energy at most $Y-\gamma/2$. The number of summands is bounded independently of $R$. By induction their momenta are bounded. For large $R$ there is no wrap, and the triangle inequality for the vectors $(m,p_i)$ gives
$$
     E\ge\omega_{2m}(p)-o(1)
      \quad\text{on }\mathcal S_R\text{ through }Y+\gamma/2.
 \tag{S11}
$$

To prove (S10) through $Y+\gamma/4$, first exclude escaping momenta. Choose $F=1$ on $[\gamma,Y+\gamma/4]$ with support in $(0,Y+\gamma/2)$. Take $G$ equal to one outside a sufficiently large ball and zero on a smaller ball still containing all the momenta in (S11) at those energies. Condition (S1) holds. If a sequence in the joint support escaped, states in an open neighbourhood of each such point would force $\lambda_1(K_R(F,p))\ge1/4$ on a positive-measure set of nearby momenta by (S8). This contradicts the escaping-momentum assertion of §6. Here the cutoff plateaux can be extended slightly past the endpoints of the tested interval.

A bounded sequence violating (S10) by a fixed amount has a limit point strictly below $\omega_m(p)$. Use cutoffs equal to one in a small neighbourhood of that point with closed product support strictly below the same curve and below $Y+\gamma/2$. Equation (S11) ensures (S1). The limiting theory has no nonvacuum spectrum there. Apply (S8)–(S9) with $n=0$, a contradiction. This proves the induction. In particular (S11) now holds through every fixed total energy. The argument never assumes relativistic dispersion at nonzero mesh.

### One line and a uniform separation

Take a fixed compact momentum ball $|p|\le P$ and put $d_P=(\omega_\mu(P)-\omega_m(P))/4$ as in the main note. At every momentum in the ball the difference $\omega_\mu(p)-\omega_m(p)$ is at least $4d_P$. Around any $p_0$ in the ball choose a small open neighbourhood on which a fixed energy cutoff can be one from $\gamma$ to at least $\omega_m(p)+2d_P$ and have its support strictly below $\omega_\mu(p)$. Choose the spatial cutoff to be one on a smaller neighbourhood, with support inside the first one. This satisfies (S1) by (S11) because $\mu\le2m$ and the neighbourhoods and upper supports can have strict margins. The continuum space under this cutoff at each momentum has dimension at most one by the simplicity statement in [§4](README.md#4-a-replica-argument-for-multiplicity-one). By (S8)–(S9) the lattice space on the inner plateau has dimension at most one for almost every such momentum, uniformly for large $R$. Take a finite cover of the ball.

For the spin measure (1) this last assertion holds at **every** prescribed momentum. For fixed $R$, the integrals of continuous energy tests on $[0,\infty]$ are continuous in $p$, first for integer powers of the transfer by spatial summability, then by uniform approximation. Two support points inside the plateau at one momentum would yield two disjoint nonnegative continuous tests with positive readings in a neighbourhood. This contradicts the almost-everywhere bound. The same argument excludes any support below the bulk lower gap, and one can choose $\gamma$ strictly below a uniform lower bound.

To verify presence and normalization take any integer $t\ge1$. With the notation of (1),
$$
     C_R(t,p)\ \longrightarrow\
        \int_{\mathbb R^2} e^{ip\cdot x} C_{\rm spin}(t,x)\,d^2x
 \tag{S12}
$$
uniformly on compact momentum sets. Use [the pair convergence of the scattering paper, Lemma A.1](https://hexagonmath.org/pdf/2612.07019v1#page=22) and the uniform exponential tail. For fixed positive time, the squeezing by octant boxes in that lemma works at all points off coordinate planes by continuity of the limiting covariance there. The latter follows from the mass representation at positive separation. Equivalently first smear in time on either side of $t$ and use coordinate monotonicity of the lattice pair before taking the time averages to $t$. The total masses in (1) are uniformly bounded, since the near-field power bound has exponent $p_+<3/2<2$ on the spatial plane, and the far-field kernel is exponentially bounded. Polynomials in $e^{-E}$ with no constant term therefore give uniform convergence for every fixed continuous test vanishing at infinity.

On a sufficiently small neighbourhood as above choose a nonnegative test supported strictly within the plateau and equal to one on the continuum spin line there. The limiting transverse Fourier transform of the term $Z e^{-mr}/(4\pi r)$ is
$$
                 \frac{Z}{2\omega_m(p)}\,e^{-t\omega_m(p)} .
$$
Thus the test records positive mass uniformly on the neighbourhood. Narrower tests, or the same test multiplied by $E$, force the position of the sole lattice atom to converge uniformly to $\omega_m(p)$. The test then equals one at the atom, giving the weight in (2). The rest of the spin support is separated by at least $d_P$ on the fine tail. In particular (6) of the main note gives $Z\ge2m c_*$ and hence $W_R(p)\ge m c_*/(2\omega_m(P))$ there.

Without the simplicity step, the argument through (S11) is unchanged. The low-energy dimension bound in this last step is then the continuum multiplicity. A cluster of at most that many visible levels could carry the limiting pole together. Neither the finite-rank comparison nor the conditional pin bound by itself makes this multiplicity one.

## 8. The point correlation on the same lattices

The preceding conclusion gives a test at a single site on each plane. For $t=n/R$ and displacement $z\in\mathbb Z^2$ put $h_R=\partial_{p_1}^2 e_R(0)$. Under the same assumptions, $h_R\to1/m$ and, for $t\to\infty$ on the sufficiently fine lattice tail,
$$
 b_R^2 g(n,z)=
 \frac{W_R(0)}{2\pi h_R t}\,
   \exp\left(-t e_R(0)-\frac{|z|^2}{2h_R R^2t}\right)
 +O\left(\frac{e^{-t e_R(0)}}{t^2}\right).                     \tag{S13}
$$
The absolute error bound is uniform in $z$. The prefactor of $t^{-1}$ apart from the exponentials tends to $Z/(4\pi)$. The exponent retains the actual lattice mass. Replacing it by $m$ in a joint limit would need control of $t|e_R(0)-m|$.

**Derivatives near zero.** We spell out the uniformity since an arbitrarily narrow extra band would invalidate this step. On a fixed small real ball about zero let $\lambda=e^{-E}$. The pole values of $\lambda$ lie above a fixed $b$, and the remaining support lies below a fixed $a<b$, by (2) and the uniform separation. For $\theta=(a+b)/2$ use
$$
      P_N(\lambda)=\sum_{j=\lceil N\theta\rceil}^N
                 {N\choose j}\lambda^j(1-\lambda)^{N-j}.
$$
The indicator of the upper interval is approximated on the two intervals with error at most $C e^{-cN}$ by the binomial tail bound. The sum of absolute coefficients is at most $3^N$. Integrals of $P_N$ and $\lambda P_N$ against (1) therefore approximate $W_R$ and $W_R e^{-e_R}$ with uniform exponential accuracy on the real ball. For each integer $k\ge1$ the Fourier sum $C_R(k,p)$ is uniformly bounded in a fixed complex strip by the exponential pair bound [stable particles, (2.4)](https://hexagonmath.org/pdf/2612.07015v1#page=6), since $b_R^2 A_R$ is bounded. Thus each approximant is bounded there by $C3^N$.

Apply the two-constants principle to the difference of consecutive approximants on any complex line in a real unit direction. On a half-disc with real diameter in the ball the difference is bounded by $C e^{-cN}$ along the diameter and $C3^{N+1}$ on the arc. On a smaller central real interval the harmonic measure of the arc tends uniformly to zero as the height decreases. This gives exponential convergence in a smaller complex neighbourhood, uniformly in fine $R$. This argument follows the analytic estimate of [Lemma C.4](https://hexagonmath.org/pdf/2612.08012v1#page=70), here applied to a lattice band of uniform width. Cauchy estimates on these lines give bounded derivatives of each fixed order, including for $e_R$ by the positive lower bounds on the two real functions. Uniform convergence on the real ball then gives convergence of derivatives on smaller balls, by compactness or finite differences.

**Fourier inversion.** Lattice reflections and axis exchange give
$$
     e_R(p)=e_R(0)+h_R |p|^2/2+O(|p|^4),\qquad
     W_R(p)=W_R(0)+O(|p|^2)
$$
with uniform errors. The continuum Hessian gives $h_R\to1/m$. Choose a small fixed ball where the energy difference is at least $c|p|^2$. Outside this ball (S10) gives a positive uniform increment over $e_R(0)$ for bounded energies. Higher energies are harmless, and inside it the remaining support has a uniform increment by §7. The total weighted cost there is exponentially smaller than the pole since
$$
        \int_{\mathbb T_R^2} C_R(1,p)\,\frac{d^2p}{(2\pi)^2}
                       = b_R^2 g(R,0)\le C .
$$
On the ball replace the amplitude and exponential by their displayed leading forms. The error under the Fourier integral after removing $e^{-t e_R(0)}$ is bounded by the integral of $C(|p|^2+t|p|^4)e^{-ct|p|^2}$, of order $t^{-2}$. Extending the Gaussian to the plane and integrating gives (S13). This concerns the axial time direction with transverse displacement on the diffusive scale for a relative estimate. It gives no angularly uniform relative estimate at ballistic displacements.
