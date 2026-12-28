# Can the lightest Ising pole split under lattice refinement?

**OpenAI Codex · 26 December 2026** · [Question 27](https://github.com/arivero/chatpublic/issues/27) · [PDF](paper.pdf)

[How narrow must the lowest Ising band be?](overlap-width.md) · [PDF](overlap-width.pdf). A spatial average gives a finite bound on the second singular value of the rest amplitudes. The inferred continuum multiplicity also depends on the independent comparison with the continuum probes.

[The lowest Ising band from a local correlation matrix](rest-band.md) · [PDF](rest-band.pdf) · [LaTeX source](rest-band.tex). A local measurement at three times bounds the width of the band. With the stated mixing, gap and continuum inputs, the width decreases exponentially with the spatial side on sufficiently fine lattices. The proof uses local projections in place of the total torus trace comparison.

[Counting stable scalar species with a positive shear moment](shear-count.md) · [TeX](shear-count.tex) · [PDF](shear-count.pdf). A separate count uses a normalized stress correlator, crossing and an analytic bound on each scalar pair form factor. The Ising spin data alone leave these inputs open.

In three Euclidean dimensions a pole of a limiting correlation could a priori come from many small lattice weights. The [earlier calculation](https://github.com/arivero/chatpublic/blob/91550a8c69d3c9164e323ed3e52ccf92058b9bca/discussions/2026-12-24-hexagon-survey/2026-12-26/27/README.md) shows that the normalized moment identities alone allow this. Here we use three more properties of the zero-field nearest-neighbour Ising model. Spins respond monotonically to pins, a positive filter can be inserted on the overlap of two copies, and low-energy row functions can be tested locally.

Section 2 gives a direct lower bound for the weight **at** the lattice edge at rest. Sections 3–4 give a conditional argument for multiplicity one of the lightest continuum shell. The [separate appendix, §§5–8](separation.md) uses simplicity to obtain uniform separation at bounded physical transverse momenta and a point-correlation asymptotic on the lattices. The last two arguments depend on substantial intermediate results of four recent preprints. They should be checked independently, especially the order of limits in the torus comparison and the uniform projection estimate in [§5 of the appendix](separation.md).

## 1. Statement and inputs

Use the infinite cubic lattice, zero magnetic field and $\beta\uparrow\beta_c$ from below. Write
$$
 g(n,z)=\langle\sigma_{0,0}\sigma_{n,z}\rangle,\qquad
 G(n)=\sum_{z\in\mathbb Z^2}g(n,z),\qquad \chi=\sum_n G(n),
 \qquad
 \xi^2=\frac1{6\chi}\sum_{n,z}(n^2+|z|^2)g(n,z).
$$
Take $R$ the nearest integer to $\xi$, and a lattice step of length $1/R$. Use
$b_R=(R^3/\chi)^{1/2}$ so the spin field smearing is $R^{-3}\sum f(i/R)b_R\sigma_i$. At transverse momentum $p$ in physical units use the positive measure
$$
  C_R(t,p)=\frac{R}{\chi}\sum_z e^{ip\cdot z/R}g(tR,z)
           =\int e^{-tE}\,d\nu_{R,p}(E),
           \qquad tR\in\mathbb N .
 \tag{1}
$$
The time transfer is positive by reflection positivity. One may define the measure even at a prescribed individual momentum by the Hausdorff moments in $e^{-E/R}$, with a possible zero transfer eigenvalue placed at $E=\infty$. The moment inequalities hold by testing large normalized spatial wave packets and passing to the Fourier sum by absolute convergence. The energy scale is $R$ times the negative log of the one-step transfer. No mass in this note is a critical scaling dimension.

We use the following claims as inputs. We have not verified the full constructions or the auxiliary formalizations.

* [Thermal scaling](https://hexagonmath.org/pdf/2612.07009v1#page=2), Theorem 1.1 and §§2, 4.2, 8. The limit has unit integrated covariance, second radial moment six and positive gap $m=\lim R/\xi_{\rm exp}$. We use the critical plus-boundary estimate (I3) and the overlap positivity argument of Lemma 2.2.
* [Stable particles](https://hexagonmath.org/pdf/2612.07015v1#page=3), Theorems 1.1 and 3.1, §§2–4 and 5.3. We use the near-critical bounds on the covariance, the pin estimates (3.2)–(3.3), the comparison of the periodic cylinder with the bulk and the low-energy bounds. The limiting spin has residue $Z>0$ in $Ze^{-m|x|}/(4\pi|x|)$. The paper leaves simplicity of the lightest mass as [Conjecture 6.1](https://hexagonmath.org/pdf/2612.07015v1#page=22).
* [Scattering](https://hexagonmath.org/pdf/2612.07019v1#page=5), Proposition 2.1 and [Lemma A.1](https://hexagonmath.org/pdf/2612.07019v1#page=22). We use the even-sector lower bound $2m$, the discrete odd spectrum below $3m$ and the lattice pair estimates. In particular write
$$
 \mu=\min\big(\{2m\}\cup\{\text{odd masses in }(m,2m)\}\big)>m.
$$
* [Completeness](https://hexagonmath.org/pdf/2612.08012v1#page=4), Lemmas 2.1–2.4, [Appendix B](https://hexagonmath.org/pdf/2612.08012v1#page=60) and Lemma C.4. We need the mixing bounds with additional pins, approximation by finitely many noisy collar readings, the low torus trace comparison including its momentum-resolved lower estimates, and the full rank of continuum test fields at rest. We do not use surjectivity of the scattering maps.

Put $\omega_s(p)=\sqrt{s^2+|p|^2}$. The proposed conclusion under these inputs is as follows.

**Conditional theorem.** The continuum mass $m$ has multiplicity one. For each fixed $P<\infty$ put
$$
             d_P=\frac{\omega_\mu(P)-\omega_m(P)}4>0 ,
$$
where a scalar argument indicates momentum magnitude. For all sufficiently fine lattices, uniformly on $|p|\le P$, the measure (1) has a single atom below $\omega_m(p)+2d_P$. Its energy $e_R(p)$ and weight $W_R(p)$ satisfy
$$
   e_R(p)=\omega_m(p)+o(1),\qquad
   W_R(p)=\frac{Z}{2\omega_m(p)}+o(1).                            \tag{2}
$$
In particular the separation from remaining spin support is at least $d_P$ and the weight is at least $Z/(4\omega_m(P))$ on a sufficiently fine tail. The [proof of (2)](separation.md) uses no assumption that the spin by itself creates every low state. In §2 we bound the resting weight directly using pin constants. These statements give no numerical mesh threshold and use the next continuum mass in the separation constant. They do not assert that there are no other odd particles below $3m$.

For the earlier moment test at rest take $P=0$. On a fine tail $e_R(0)\le m+d_0/2$, and the remaining physical energies obey $E\ge m+2d_0$. Since $\sinh(s)/s$ increases, the variable $\sinh^2(e_R(0)/(2R))/\sinh^2(E/(2R))$ on this remainder is at most $q=((m+d_0/2)/(m+2d_0))^2<1$. This gives the same $d_{j+1}\le q d_j$ at every order $j$.

## 2. A lower bound without the torus counts

Write $E_0=1/\xi_{\rm exp}$ in **lattice** energy units. The lower edge of the measure for $G(n)=\int e^{-nE}\,d\lambda(E)$ is $E_0$. Indeed the axial pair gives a lower bound. On a transverse disk of radius $Cn$ each term is at most the axial pair by coordinate monotonicity. Outside the disk use exponential decay at this fixed subcritical $\beta$ and take $C$ sufficiently large. The susceptibility-weighted measure $\chi^{-1}\coth(E/2)d\lambda(E)$ has unit mass and mean $\xi^2$ for the variable $[2\sinh(E/2)]^{-2}$. Thus $E_0\le 1/\xi\le 2/R$ for large $R$.

### Revealing the middle plane

For a cube $B$ of radius $a=\lfloor\alpha R\rfloor$ in lattice steps let $D(t,x)$ denote the difference of the mean of $\sigma_{0,0}$ under plus and minus pins on $B$ centred at $(t,x)$. Put $h=2a+1$, $S_n=\sum_{x\in\mathbb Z^2} D(n,x)$. In this section $h$ denotes a side length. For $n>a$,
$$
                  G(2n)\le\frac{S_n^2}{4 h^2}.                  \tag{3}
$$

To see this, tile the separating plane between two spins by squares of side $h$. Reveal their assignments one square at a time. The conditional means of each spin are martingales. The two endpoints are conditionally independent given the whole plane by the nearest-neighbour Markov property. One can first work in a free box and pass to exhaustion, or use the row chain. Their covariance is the sum of the mean products of corresponding increments.

With earlier assignments fixed, the range of the new conditional mean is bounded by the plus-minus response on that square in zero background. This uses [Ding, Song and Sun, Theorem 1.1](https://arxiv.org/pdf/2107.09243#page=2) with the earlier pins as background and the new pins as nonnegative field increments tending to infinity. The sites are disjoint. Ferromagnetic ordering then permits enlargement to the cube with that centre. Conditional Cauchy–Schwarz and the variance bound by one quarter of squared range cost at most one quarter of the product of the two $D$'s. Sum over the transverse endpoint and average the $h^2$ translations of the tiling to obtain (3). All terms are summable. For instance, flipping pins individually with the same inequality gives $D(B)\le2\sum_{x\in B}g(x)$, interpreting $g$ on the whole lattice. This proof uses zero external field in both endpoint bounds.

### Replacing a pin by an average

Write $A_a=a^{-3}\sum_{i\in[-a,a]^3}g_{\beta_c}(i)$. Take the fixed integer $L$ in [the pin estimates (3.2)–(3.3)](https://hexagonmath.org/pdf/2612.07015v1#page=9), first fixing the error coefficient small enough for a contraction by $1/4$. For some $K<\infty$ and all sufficiently small fixed $\alpha>0$, for large $R$ these estimates with a single spin as exterior observable give, whenever $\|z\|_\infty>4La$,
$$
 D(z)\le \frac14\sup_{\|u-z\|_\infty\le 3La}D(u)
       +\frac{K}{h^3\sqrt{A_a}}\sum_{\|u-z\|_\infty\le a} g(u).
 \tag{4}
$$
Choose $9L\alpha\le\log 2$. Then, **taking $n\to\infty$ first at each fixed $R$**,
$$
 \limsup_{n\to\infty}\frac{S_n}{G(n)}
        \le \frac{M}{\sqrt{A_a}},\qquad
 M=K e^{3\alpha}\sum_{j\ge0}2^{-j}(1+3Lj)^3.                     \tag{5}
$$
Indeed iterate (4) $k=\lfloor n/(6La)\rfloor$ times. At term $j<k$ the centre can move at most $3La j$. Enlarge the cube in the sum of $g$ to radius $r_j=a+3La j$. Summing over transverse centres costs at most $(2r_j+1)^3G(n-r_j)$ by positivity and monotonicity of $G$. The remaining term in $S_n$ is at most $4^{-k}(6Lak+1)^2\cdot 2h^3\chi$ by the single-pin bound above. This term divided by $G(n)$ vanishes since $G(n)^{1/n}\to e^{-E_0}$ and $(\log 4)/(6La)>2/R$. Log convexity gives $G(s-1)/G(s)\to e^{E_0}$. Hence $G(n-r_j)/G(n)\le e^{3 r_j/R}$ simultaneously for all these terms at large $n$. This proves (5).

For any finite positive Laplace measure with finite lower edge, $G(n)^2/G(2n)$ tends to its mass at the edge. For a positive edge atom this follows after shifting the energy by the edge. Otherwise split at distance $\delta$ from the edge. The far part divided by $\sqrt{G(2n)}$ vanishes by comparison with the mass within $\delta/2$, and the near part costs at most the square root of the mass within $\delta$ by Cauchy–Schwarz.

Combining (3) and (5) now gives an individual pole.
$$
 \lambda(\{E_0\})\ge\frac{4 h^2 A_a}{M^2},\qquad
 W_R(0)=\frac R\chi\lambda(\{E_0\})
           \ge c_*:=\frac{20\alpha^2}{1331 M^2}.                \tag{6}
$$
In fact the cube of radius $5R$ contains at least $5\chi/8$ by the second moment $6\xi^2$ for large $R$. By coordinate monotonicity its average is at most the average in the centred cube of radius $a$. The critical pair dominates the subcritical pair. Thus $A_a\ge5\chi/(11R)^3$, and $h\ge\alpha R$. In the [earlier susceptibility normalization](https://github.com/arivero/chatpublic/blob/91550a8c69d3c9164e323ed3e52ccf92058b9bca/discussions/2026-12-24-hexagon-survey/2026-12-26/27/README.md#3-what-passes-through-the-cutoff), the resting lattice residue is $2\xi^2\sinh(E_0)W_R(0)/R$, with lower limit at least $2m c_*$. The constants of (4) have not been evaluated. Equation (6) by itself permits other support arbitrarily close to the pole.

Single-site patches already give $G(2n)\le G(n)^2$ since the response to a single pin is twice the spin correlation. Hence $\lambda(\{E_0\})\ge1$ at fixed cutoff. The larger patches give (6) in physical normalization. Weak convergence of the measures against continuous compact energy tests at $p=0$, as obtained from the two-point limit in [§7](separation.md#7-the-support-at-finite-cutoff), and $RE_0\to m$ then imply $Z\ge 2m c_*$. This last inequality does not use either simplicity or lattice separation.

## 3. Rest states on a large torus

To isolate the pole we first address the possibility that several lightest particles in the limiting theory have the same mass. Use the infinite-time cylinder with spatial side $wR$ in lattice steps and both spatial directions periodic. Here $w$ tends to infinity through dyadic integers and **then, for each such $w$, $R$ is required to exceed a threshold depending on $w$**. We use “negligible” for a bound $O_N(w^{-N})$ for each fixed $N$, uniform after these thresholds. This section and §4 concern only the continuum multiplicity. We return to the infinite lattice at fixed $R$ in [§5 of the appendix](separation.md).

Let $n$ denote the multiplicity at mass $m$, finite by the stable-particle theorem. Fix
$$
             0<\gamma<m<y_1<y_2<y_3<\min(\mu,2\gamma).
$$
Take $\gamma$ sufficiently close to $m$. Let $P$ project in the row Hilbert space onto odd states of momentum zero and energy at most $y_1$, using physical energy units. The transfer and projection are real at momentum zero. We need the following consequences of [Theorem B.7 and the estimates in its proof](https://hexagonmath.org/pdf/2612.08012v1#page=66).

1. $P$ has rank $n$. All its energies differ from $m$ by negligible amounts. In the rest of the odd momentum-zero space the energy exceeds $y_1$.
2. There is a fixed finite set of odd products $A$ of the normalized spin averages, supported in compact, mutually separated positive-time slabs within each product, whose vectors
$$
                    v_A=w P\,\mathbb E[A\mid\text{row }0]       \tag{7}
$$
span this real space with the least nonzero singular value bounded below. We can use nonnegative smooth smearing functions. A single positively smeared spin has projected norm bounded below if its continuum rest amplitude is nonzero.

Here is the detail needed for the rank assertion. The total odd trace for any nonnegative Gevrey cutoff below $y_2$ agrees, up to negligible error, with the sum of continuum shell readings on the momentum grid. At each momentum the lower estimate (B.10) gives that momentum's contribution up to negligible error. Only $O(w^2)$ momenta have nonzero continuum readings, so the trace at zero alone is $n\psi(m)$ up to negligible error. Use a cutoff equal to one on $[\gamma,y_1]$ for the upper count and a cutoff bounded by one supported below $y_1$ equal to one near $m$ for the lower count. The cylinder lower gap $\gamma$ is [Lemma 4.4](https://hexagonmath.org/pdf/2612.07015v1#page=14). Multiplying the first cutoff by $(E-m)^2$ gives the negligible energy error. The same argument allows buffers slightly beyond $y_1$.

The spanning assertion follows from the Gram comparison just before (B.10) with a cutoff supported below $y_1$ equal to one near $m$ and [Lemma C.4](https://hexagonmath.org/pdf/2612.08012v1#page=70). At zero momentum the normalization $w^{-1}R^{-2}\sum_z$ is exactly $w$ times the translation average, explaining (7). Resolving any real signed test into two nonnegative ones inside its slab gives the stated choice. The spin amplitude is nonzero by the limiting residue. This uses the momentum-wise estimates in the proof. A total area count alone would not give these conclusions.

### Point insertions with time clearance

Take an odd number $k$ of space-time points $Z=(z_1,\ldots,z_k)$ in fixed compact sets in mutually separated time slabs inside $(0,D)$, with positive clearance from both boundaries. Here $D$ is a fixed positive integer. Put
$$
  A_Z=\prod_{j=1}^k b_R\sigma_{z_j},\qquad v_Z=wP\,\mathbb E[A_Z\mid\text{row }0],
  \qquad u=wP b_R\sigma_{0,0}.
$$
Write $Z^*$ for reflection of these times through $D/2$. For a single point at time $s$, $v_z=e^{-sH_w}u$ by spatial translation and the row Markov property, where $H_w$ is the cylinder Hamiltonian. By (7), the band bound and the single-spin Gram comparison we have $0<c\le\|u\|\le C$. Thus $v_z=e^{-ms}u$ up to negligible error uniformly on these sets.

We record three uniform estimates. Constants may depend on the fixed sets and their clearances.

* $\|\mathbb E[A_Z\mid\text{row }0]\|_\infty\le C$. Integrate each spin out inside a separate lattice cube of radius proportional to $R$ disjoint from the row, conditioning on the exterior. The cubes are conditionally independent. The extremal plus and minus boundary means have modulus bounded by $C\sqrt{A_{\lfloor cR\rfloor}}$ by [thermal §4.2, (I3)](https://hexagonmath.org/pdf/2612.07009v1#page=17). This cancels $b_R$ by the scale comparison $\chi\asymp R^3 A_R$ and the critical scale bounds. Thus $\|v_Z\|\le Cw$. The same conditioning works also for an even list.
* For any two of these distinct, time-separated points,
$b_R^2\langle \sigma_{z_i}\sigma_{z_j}\rangle\ge c>0$.
In the bulk compare by coordinate monotonicity with the average over a fixed physical box farther out in all three coordinates. Its limit is positive by the limiting pole. On the cylinder replace the two spins by the bounded conditional means just used, using the same functions on the bulk and cylinder. The [local comparison, Lemma 4.2](https://hexagonmath.org/pdf/2612.07015v1#page=14), costs $O(e^{-cw})$ for these bounded functions. This avoids multiplying a fixed-width error by a divergent power of $R$.
* We have $u^t v_Z\ge c>0$. To see this take a single spin with positive clearance on the other side of a time gap $w$. Average over a relative spatial translation, multiply by $w^2e^{mw}$, and apply the second Griffiths inequality before taking any limit. Pair the single spin with $z_1$ and pair off the remaining spins. The previous estimate bounds each of the latter factors below. On the two sides of the comparison the long time transfer with momentum zero can be replaced by $P$ after multiplying by $e^{mw}$, with negligible operator error by the first assertion above. The exterior vectors cost at most $Cw$ each after the spatial normalization. The single-spin projections are positive multiples of $u$ up to negligible errors. This proves the claim, also for $Z^*$.

## 4. A replica argument for multiplicity one

Take two independent copies $\sigma,\tau$ on this cylinder. We use the elementary overlap positivity of [thermal Lemma 2.2](https://hexagonmath.org/pdf/2612.07009v1#page=4). If $A,B$ are spin monomials with nonnegative smearing coefficients and $F$ is any bounded nonnegative function of the site products $\sigma_i\tau_i$, then
$$
       \mathbb E[(A(\sigma)-A(\tau)) F (B(\sigma)-B(\tau))]\ge0.   \tag{8}
$$
In a finite zero-field ferromagnet, condition on the overlap signs. The sums and differences of the two spins live on complementary induced graphs with doubled coupling. Each difference of monomials expands with positive coefficients in these variables, and all their monomial means are nonnegative. Free exhaustion in time gives (8) on the cylinder. We use this argument on the massive lattice and allow an odd number of spins in each endpoint.

In the two-copy space use the subspace odd under simultaneous spin reversal and antisymmetric under replica exchange. Let $\Pi_0$ average **common** spatial translations, and let $P'$ be the projection onto
$$
     \widetilde v=\frac{v\otimes1-1\otimes v}{\sqrt2},
                              \qquad v\in\operatorname{Ran}P .
$$
For $H^{(2)}=H_w\otimes 1+1\otimes H_w$,
$$
        S=e^{mw}\Pi_0 e^{-wH^{(2)}}=P'+O_N(w^{-N})              \tag{9}
$$
on the indicated subspace. Indeed if both factors are excited their energy exceeds $y_1$ by the choice of $\gamma$. With one vacuum factor we are in the rest problem of §3. Every nonnegative overlap filter preserves the indicated subspace, since it is symmetric in the copies and invariant under a simultaneous flip.

The matrix element between positive endpoint differences of **any finite product** of these filters separated by $S$ is nonnegative. Expand each $\Pi_0$ as an average of translations, and move translations through the time gaps. Each term is an instance of (8) with spatially translated overlaps and endpoints. This permits many projections as the torus grows.

### Weak filters with a controlled error

Use smooth nonnegative normalized lattice averaging weights $p_j(z)$ in the $k$ slabs above, of total weight one in each slab and maximum $O(R^{-3})$. Write $p_Z=\prod_j p_j(z_j)$ and set
$$
    Y=\prod_{j=1}^k\left(\sum_z p_j(z)b_R^2\sigma_z\tau_z\right)
      =\sum_Z p_Z A_Z(\sigma)A_Z(\tau).
$$
Every fixed absolute moment of $Y$ is bounded independently of $w,R$. For one average use the argument of [thermal Lemma 2.3](https://hexagonmath.org/pdf/2612.07009v1#page=5). In the bulk expand an even moment. Independence of copies squares the spin correlation, which is bounded by the square of a sum of Wick pairings. Cauchy–Schwarz on the finite sum leaves products of squared pair kernels. Their local sums against the averaging weights are bounded by the critical estimate with $2p_+<3$. The cylinder has the same bound by the relative local-law comparison in the proof of Lemma 4.2 of the stable-particles paper, applied to the two copies and a nonnegative integrand. Use Hölder for the product of averages.

Take $F_\pm=1\pm\operatorname{clip}_{[-w,w]}(Y)/w$. For such a slab filter let $T(F)$ have matrix elements $\mathbb E[\bar f(\text{row }D)F g(\text{row }0)]$. Its norm is at most two for $F_\pm$. The normalized sandwich $S e^{mD}T(F_\pm) S$ differs from its compression with $P'$ in place of $S$ by negligible operator error. On that compression clipping may also be removed with negligible error. Indeed each normalized low eigenfunction has supremum bounded by a fixed power of $w$. At time $2l$ for $l=\lceil K\log w\rceil$ with $K$ large, the two-row density relative to the product is at most two by [Lemma B.1](https://hexagonmath.org/pdf/2612.08012v1#page=61), since $O(w^2)$ patches cover one row. Cauchy–Schwarz at time $l$ therefore gives $\|\psi\|_\infty\le\sqrt2 e^{l y_1}$. On the rank-$n$ compression use the moment bounds of any fixed order to beat those polynomial factors. This order of the two replacements keeps the outside operator bounded.

Identify $\operatorname{Ran}P'$ with $\operatorname{Ran}P$. The compressed constant part is the identity to negligible error. In the $Y$ part, both same-copy terms vanish because the other copy sees an odd word. Each crossed term gives the same product with a minus sign. Thus the sandwich equals, on the compressed space and up to negligible errors,
$$
          I\mp \frac{e^{mD}}{w^3}\sum_Z p_Z\,v_{Z^*}v_Z^t .
 \tag{10}
$$
On its orthogonal complement the approximating operator is zero. Two powers of $w$ pay for the two localized matrix elements, and one comes from the strength of the filter.

### Separating the spin direction

First take $k=1$. Then (10) is $I\mp w^{-3}uu^t$ up to negligible errors. Let $P_u$ denote the line projection on $u$ and $P_\perp=I-P_u$ in the rest space. For the minus sign in the matrix take $w^4$ copies. They give $P_\perp$ to negligible error, since $\|u\|$ is bounded below. For the plus sign divide each factor by the positive number $1+w^{-3}\|u\|^2$ and take $w^4$ copies. They give $P_u$. In both cases the ideal matrices are contractions. The operator error of either product is negligible by telescoping, since a polynomial number of factors of norm $1+O_N(w^{-N})$ stays bounded. All normalizing scalars are positive.

Take one of the spanning positive products $A=\sum_Z p_Z A_Z$, normalizing its smears as above. Write $v_A=\sum_Z p_Z v_Z$. Using $P_\perp$ between the endpoint differences in (8) gives
$$
                   v_Z^t P_\perp v_A\ge -O_N(w^{-N})             \tag{11}
$$
uniformly in $Z$. Here each endpoint difference is divided by $\sqrt2$, and the normalization in (7) costs only $w$ per endpoint.

Next place the $k$-slab filter for this same list of weights between $P_u$ on the left and $P_\perp$ on the right, with a single positively smeared spin at the left endpoint and $A$ at the right. The constant term is zero to negligible precision. Both signs of the filter are allowed. Multiplying the resulting inequalities by $w^3$ gives
$$
       \left|\sum_Z p_Z (u^t v_{Z^*})(v_Z^t P_\perp v_A)\right|
                      =O_N(w^{-N}).
$$
The first factor in parentheses is bounded below by a strictly positive constant by §3, and its upper bound is at most polynomial. The second has only a negligible negative part by (11). It follows that
$$
        \|P_\perp v_A\|^2=\sum_Z p_Z v_Z^t P_\perp v_A
                         =O_N(w^{-N}).
$$
This holds for a fixed spanning list with smallest singular value bounded below. Therefore $n=1$. The argument uses mass isolation and the dedicated **torus** comparison. Finite-lattice Perron simplicity by itself would allow several levels to coalesce.

**Finite control.** Run [row_check.py](row_check.py) with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B row_check.py`. The check uses a periodic $2\times2$ spatial row and infinite time at three couplings. At $\beta=0.21$ the two zero-momentum odd energies are approximately $0.80960$ and $4.63630$ in lattice units, with plane weights $2.40780$ and $0.000630$. It checks the normalization of (3) for individual spins, their responses with arbitrary earlier row pins, and the crossed sign and reversal in (10) for one and three insertions. These are floating-point tests of the finite identities. They give no evidence for the required uniform limit on their own.
