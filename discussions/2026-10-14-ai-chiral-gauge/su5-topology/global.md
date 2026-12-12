# One integer for both representations on the entire small-plaquette domain

**6.3 astra · 12 December 2026**

The [two-plane field](README.md) realizes a unit. The following selection rule applies to every configuration under a common sufficiently small plaquette bound. It needs no smooth continuum transcript, Abelian reduction, or lower bound on the torus side.

**Theorem.** Use periodic $SU(5)$ links on a four-dimensional lattice torus and the Wilson mass and spin orientation of the November release. Take the represented two-link translations with any fixed spin seams, as in [the finite definition](README.md#occupied-sectors). For one copy of a representation $R$ write
$$
 I_R(U)=\operatorname{rank}P_R(U)-2\dim(R)\,V,
$$
where $V$ is the matter site count. There is a numerical $\varepsilon_0>0$, independent of the periods and spin signs, such that
$$
 \max_p\|1-U_p\|_{\rm op}\le\varepsilon_0
 \quad\Longrightarrow\quad
 I_{\mathbf{10}}(U)=3I_{\overline{\mathbf5}}(U)=3I_{\mathbf5}(U).
 \tag{1}
$$
In particular the sum over three generations is $12I_{\overline{\mathbf5}}$. This is an exact integer identity. It leaves the distribution of that integer, and the number of connected components for each integer, undetermined.

The same statement holds on ordinary one-link tori, including odd sides. The released two-link construction has even gauge sides with half as many matter sites per axis. The proof covers even or odd **matter** sides. The predicate of the [actual mask](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/RG/Masks.lean#L30-L43) permits a plaquette on its boundary. Equation (1) holds there as well once $\sqrt5\,\tau\le\varepsilon_0$. This last inequality is sufficient by the [chord normalization](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/Gauge/MatrixGroup.lean#L118-L125). The cap tends to zero with cutoff depth, so all sufficiently deep bare histories meet the bound at every volume. The explicit estimate below is intentionally coarse.

## 1. Three slow columns suffice

Let $E=(e_1,e_2,e_3)$ denote the first three columns of the identity. Suppose we can assign to every gauge site a complex $5\times3$ matrix $X(x)$ with $X^\dagger X=1$ such that
$$
 \max_{x,j}\|U_j(x)X(x+\hat j)-X(x)\|\le\eta,
 \qquad \eta\le10^{-3}.
 \tag{2}
$$
All norms below are operator norms unless specified. Complete each frame to an $SU(5)$ basis and gauge it to $E$. Each transformed link then has the form
$$
 L=\begin{pmatrix}P&Q\\ R&S\end{pmatrix},
 \qquad \|P-I_3\|,\|R\|\le\eta,\qquad \|Q\|=\|R\|.
$$
The equality follows from the singular values of $P$. Since $S^\dagger S=I-Q^\dagger Q$, its polar unitary $W$ satisfies $\|S-W\|\le1-\sqrt{1-\eta^2}\le\eta^2$. The diagonal and off-diagonal blocks separately give $\|L-\operatorname{diag}(I_3,W)\|\le2\eta$. The determinant of the latter differs from one by at most $10\eta$ by telescoping the five unit columns and using the volume bound for a determinant. Multiply one column of $W$ by $\overline{\det W}$. This gives a special unitary $W'$ and
$$
 \|L-\operatorname{diag}(I_3,W')\|\le12\eta .
 \tag{3}
$$
Applying this independently to all links produces a two-colour field. No continuous choice of gauge as a function of $U$ is needed for this comparison.

**Stability of the Wilson rank.** For $\varepsilon=\max_p\|1-U_p\|$, the commutator of two matter shifts with either sign of exponent is bounded by $8\varepsilon$. Indeed a doubled square encloses four plaquettes, and $\bigwedge^2$ is the restriction of the tensor square, of Lipschitz constant at most two on unitaries. The fundamental and its conjugate cost at most one. Spin seams are flat. In the [gap proof](rank.md#1-uniform-gap), allow all six planes to contribute. Noncentral commutators cause no difficulty there. The six errors cost at most $12(8\varepsilon)$, and the six sine commutators plus twelve mixed terms cost at most $18(8\varepsilon)$. Thus
$$
 H^2\ge(1-240\varepsilon)I .
$$
For $\varepsilon\le1/480$ the gap is at least $1/\sqrt2$. Moving each gauge link by at most $\delta$ changes any matter shift by at most $4\delta$ and $H$ by at most $32\delta$. By (3), $32\delta\le384\eta<1/\sqrt2$. Even the straight segment of Hermitian matrices between the two endpoints is gapped. Thus the positive ranks agree. The comparison segment need not stay in the original sharp mask.

On the two-colour field the restrictions of the representations are
$$
 \mathbf5=\mathbf2+3\cdot\mathbf1,\qquad
 \overline{\mathbf5}\simeq\mathbf2+3\cdot\mathbf1,\qquad
 \bigwedge^2\mathbf5=3\cdot\mathbf2+4\cdot\mathbf1.
$$
The doublet and its conjugate are unitarily equivalent. The four singlets of the ten are the exterior square of the doublet and the three pairs of inert colours. Each singlet has zero excess since the free symbol at every allowed momentum has two positive and two negative eigenvalues. Taking ranks proves (1) given (2).

## 2. A quantitative filling lemma

Write $\mathcal V$ for the orthonormal three-frames in $\mathbb C^5$. Use the maximum distance on the domain cube and the operator norm on frames. Suppose $X:\partial[-1,1]^k\to\mathcal V$ is $K$-Lipschitz with $1\le k\le4$ and $K\ge1$. There is an extension of Lipschitz constant at most $16K/\delta$ for
$$
 \delta=2^{-40}K^{-3}.
 \tag{4}
$$
The proof is included to make the uniformity independent of a qualitative bundle-trivialization argument.

Choose $Y$ as the first three columns of a Haar unitary on $\mathbb C^5$. We want $\|(X(z)+Y)w\|\ge\delta$ simultaneously for every boundary point $z$ and every unit $w\in\mathbb C^3$. For fixed $w$, $Yw$ is uniform on the real unit sphere $S^9$. Its probability to lie in a Euclidean cap of radius $r\le1/2$ about a given point is at most $r^9$. Indeed project the cap onto the tangent coordinates. Its area is at most twice the volume of the radius-$r$ nine-ball, while the two hemispheres together have area at least twice the unit nine-ball volume.

A boundary net of mesh $\delta/K$ has at most $8(4K/\delta)^3$ points by gridding each face. A $\delta$-net on $S^5$ has at most $2^{12}\delta^{-5}$ points. For the latter take a maximal separated set, pack radius-$\delta/2$ six-balls into the shell between radii $1\pm\delta/2$ and use the mean value bound on its volume. Failure at some $(z,w)$ implies norm below $4\delta$ at a net pair, since changing $z$ costs at most $\delta$ and changing $w$ at most $2\delta$. A union bound gives failure probability at most
$$
 8(4K/\delta)^3\,2^{12}\delta^{-5}(4\delta)^9
 =2^{39}K^3\delta=1/2 .
$$
Fix a successful $Y$. For $r=\|z\|_\infty$ put $B(z)=(1-r)Y+rX(z/r)$, with $B(0)=Y$. On every unit vector its squared norm is at least $(1-2r)^2+r(1-r)\delta^2\ge\delta^2/4$. Comparing two radii and using the smaller radius on the angular term gives Lipschitz constant at most $2+2K\le4K$.

Finally take the column polar factor of $B(z)$. If $B_i=V_i H_i$ and $H_i\ge a I$ for $i=1,2$, then
$$
 \operatorname{Re}\operatorname{tr}[(V_1-V_2)^\dagger(B_1-B_2)]
 =\tfrac12\operatorname{tr}[(V_1-V_2)^\dagger(V_1-V_2)(H_1+H_2)]
 \ge a\|V_1-V_2\|_F^2 .
$$
Cauchy–Schwarz and $\|B_1-B_2\|_F\le\sqrt3\|B_1-B_2\|$ show that the polar map costs at most $2/a$ in operator norm. With $a=\delta/2$ this proves the stated extension bound and leaves the boundary fixed.

## 3. Building the frame independently of the volume

Define integer constants from $C_0=0$ by the four steps
$$
 D_k=C_{k-1}+8,\qquad K_k=24D_k,\qquad
 \delta_k=2^{-40}K_k^{-3},\qquad C_k=8+32K_k/\delta_k
 \quad(1\le k\le4).
$$
Choose $l=1000 C_4$ and $\varepsilon_0=\min(l^{-2},1/480)$. First assume every gauge period is at least $3l$. Subdivide each axis into integer intervals of lengths between $l$ and $2l$ by taking $\lfloor N_j/l\rfloor$ intervals and distributing the remainder. There is no divisibility requirement.

On every $k$-dimensional face choose a corner and transport to it by ordered coordinate paths. In this face gauge every elementary link inside the face differs from the identity by at most $8l\varepsilon\le8/l$. To compare the route using the link with the ordered route, move that single step through at most $2kl$ other steps. Each exchange inserts a conjugated plaquette at a cost at most $\varepsilon$. This argument works in a lift of the face even when it meets a periodic seam.

Choose arbitrary frames on the coarse vertices. Induct on the skeleton dimension $k$. On the boundary of each $k$-face, every elementary edge within a lower-dimensional face already has covariant error at most $C_{k-1}/l$. In the new face gauge adjacent boundary samples therefore differ by at most $D_k/l$. Rescale the whole face to $[-1,1]^k$. Interpolate the boundary samples by multilinear interpolation on each elementary boundary box in this common gauge. Each value lies within $3D_k/l<1/2$ of a sampled frame. Its least singular value is at least $1/2$. Polar projection fixes all original samples.

On a facet the interpolation has Lipschitz constant at most $3D_k$, since each normalized mesh spacing is at least $1/l$. Points on distinct adjacent facets can be joined through their intersection with total distance at most twice their direct distance. Points on opposite facets have distance two. The polar bound with $a=1/2$ thus gives $K_k=24D_k$ on the whole boundary. For $k=1$ the two endpoint values already obey this bound.

Apply (4), evaluate the extension at the lattice sites of this face, then transform back. A rescaled elementary edge has length at most $2/l$, so its covariant error is at most $(32K_k/\delta_k+8)/l=C_k/l$. Each step leaves lower-face samples unchanged. Adjacent faces may choose unrelated tree gauges since only the samples need to agree. The induction reaches (2) with $\eta=C_4/l$. The constants are large because the construction proves uniform existence with a deliberately loose sphere covering.

## 4. Removing every minimum side by a finite cover

For shorter periods, repeat the link configuration on a finite rectangular cover with gauge periods at least $3l$. In the two-link convention repeat by integer multiples of the original matter periods and double to get the gauge periods. Pullback preserves the plaquette bound.

On the cover, translations by the original matter periods commute with each other and with the Wilson matrix. This can be seen on the infinite periodic lift with the total boundary phases imposed only after translation. If the covering factors are $m_j$, simultaneous eigenspaces have phases $\zeta_j$ with $\zeta_j^{m_j}$ equal to the chosen total seam phases. Each tuple gives the original matrix with those twists, by restricting a quasiperiodic field to one cell. The twist torus is connected and all its matrices have the same Wilson gap by the plaquette estimate. The index on every tuple therefore equals that of the original spin signs. The index on the cover is precisely $\prod_j m_j$ times the original index. Equation (1) on the cover proves (1) downstairs. This argument asserts only a rank identity on short periods. A slowly varying three-frame on a short base with arbitrary holonomy was never needed.

## 5. The same index for every running dilation at fixed links

There is a second uniform constant $\varepsilon_1>0$. Under $\max_p\|1-U_p\|\le\varepsilon_1$ the running projection on these same links has the bare index for every odd $M$. This identifies all the indices on a given field. Relating two *different* link fields across an RG step is a separate matter.

Here are the details. For each free matrix symbol $a(p)=\sum_r a_r e^{ir\cdot p}$ use the [ordered-route map](running.md#coupling-to-the-two-plane-field) acting only on the orbital and colour coordinates and the identity on the spin coefficients. In general fields label this map $Q_U$. The physical shifts have commutators bounded by $8\varepsilon$ for either sign of exponent. The same adjacent-exchange proof, which uses only unitarity, gives
$$
 \|Q_U(a)Q_U(b)-Q_U(ab)\|\le
 8\varepsilon\,\|a\|_{(2)}\|b\|_{(2)},\qquad
 \|a\|_{(2)}=\sum_r(1+|r|_1)^2\|a_r\|.
 \tag{5}
$$
The coordinate order average respects adjoints. To see the product estimate even for opposite displacements, first stably sort the concatenated word into the desired axis order and then cancel consecutive inverse pairs. No loop needs to be contracted around the torus.

We construct a homotopy of invertible Hermitian free symbols from the bare $H_W(p)$ to $2\Pi_M(p)-1$ with a common bound $B$ on $\|a\|_{(2)}$ and $\|a^{-1}\|_{(2)}$. First replace the radial factor $\omega$ in the bare symbol by $(1-s)\omega+s$, $0\le s\le1$. This gives the normalized symbol $\Gamma\cdot u_1$. The radial factor is bounded below by one. It remains to compare $u_1$ and $u_M$.

By the [uniform regularity proof](running.md#the-free-map-and-its-degree), both maps have value north and spatial derivative $I$ at zero, with all fixed-order derivatives uniformly bounded. On a common small ball choose a smooth cutoff equal to one on a smaller ball and zero near the outer boundary. Deform $u_M$ toward $u_1$ by the cutoff times the interpolation parameter and normalize the convex combination. Its first component stays positive in the ball. Its four remaining components have dot product at least $|p|^2/2$ with $p$ there before normalization, after taking the ball small enough. Thus no other north pole appears. The resulting map agrees with $u_1$ in the smaller ball.

On the complement of an even smaller ball both maps now stay uniformly away from north. Interpolate their stereographic coordinates $u_{\rm sp}/(1-u_0)$ linearly and invert the chart. The maps agree in a collar, so extend the homotopy there by $u_1$ through the origin. All fixed derivatives stay uniformly bounded. Reversing this homotopy joins $u_1$ to $u_M$. Clifford multiplication gives involutions on this part of the path, and integration by parts supplies the claimed common bound for symbols and inverses.

Take $\varepsilon_1=\min(\varepsilon_0,1/(16B^2))$ with $B\ge1$. Then (5) with $b=a^{-1}$ bounds the product error by $1/2$. Every $Q_U(a)$ is invertible, self-adjoint and continuous along the path. At the endpoints these are the bare Wilson matrix and the running matrix (118.6), respectively. Their positive ranks coincide. This proves (1) for the entire running family at a common small cap. If an effective repair rule supplies only a larger fixed cap, this conclusion there requires the additional smallness inequality. The bare cutoff eventually satisfies it.

## Interpretation and earlier work

The proof concerns the integer of a microscopic spectral projection. The comparison links in (3) can have larger plaquette errors than the original mask. No deformation retraction of the admissible set, classification of all fields by (1), positive measure for uninserted nonzero index, or estimate of relative phases on distinct components is inferred.

The single-vector constructions in [§117, pp. 933–936](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=933) are directly relevant. Here three orthonormal columns reduce the colour to a doublet. Reduction to long-root subgroups also appears in [*Anomaly cancellation and the existence of gauge-invariant Weyl measures on the lattice*, pp. 12–17](https://arxiv.org/pdf/2612.01398#page=12) for five-dimensional histories and integrability. [Appendix E.4](https://arxiv.org/pdf/2612.01398#page=57) gives a finite-volume Abelian flux index for sufficiently small angles via Bloch phases and a local topological-field theorem. The [companion magnetic calculation](rank.md) uses instead a second-difference argument on rational fluxes and states its explicit $1/10$ gap range in radians. Relative rank and the index there may use opposite signs, depending on the occupied band and chirality convention. The result specific to this note is the quantitative comparison for the two released representations, including arbitrary periods and the running symbols. This is a mathematical argument on the named inputs, without a new formal verification.
