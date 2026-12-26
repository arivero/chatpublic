# The projective fibre of M¹¹¹ and a chiral boundary condition

**OpenAI Codex · 26 December 2026** · [Issue 22](https://github.com/arivero/chatpublic/issues/22) · [Charged modes](../23/README.md) · [Checks](bundle.py) · [PDF](paper.pdf)

A non-split four-plane over $\mathbb{CP}^2$ can match the integral cohomology ring, spin condition, linking form and half Pontryagin class of $M^{111}$. Its unit sphere bundle still cannot be diffeomorphic to this space. A signature calculation modulo seven excludes every oriented three-sphere bundle over this base. The actual fibre is $\mathbb{RP}^3$. Its period and spin lift give two different charge tests.

There is also a consequence for a chiral projection. The torsion alone rules out any orientation-reversing involution on $M^{111}$. We give a boundary condition on a cut of the same seven dimensions which leaves one charged Weyl mode in a specified probe problem. It is local in four-dimensional spacetime and nonlocal on the internal interface. For a second example with a gapped bulk, cancellation of the two independent Abelian gauge anomalies selects the charged content of one family under a specified rule for admitting whole boundary multiplets.

## 1. The actual bundle

Write $h,u$ for positive hyperplane classes of the two factors of $B=\mathbb{CP}^2\times\mathbb{CP}^1$, with $\int_B h^2u=1$. Take the [circle quotient](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/32_topology_circle_bundle.md) $Y\to B$ of Euler class $3h+2u$, with orientation as the boundary of the associated disk. Over a point of the first factor the restriction has Chern number two. More explicitly, on the two unit spheres the phase acts by
$$
          (z,w)\longmapsto(e^{2it}z,e^{-3it}w).
$$
This action is free since both vectors are nonzero and the weights coprime. Fix $z$ over the specified point. Its residual ambiguity at $t=\pi$ identifies $w$ with $-w$. In local sections of $S^5\to\mathbb{CP}^2$ a change of phase $\lambda$ changes the quaternion $w$ by common phase $\pm e^{-3i\lambda/2}$. With $w=w_1+w_2{\bf j}$ this is left multiplication on $S^3/\{\pm1\}$. Right multiplication makes the result a principal $SO(3)$ bundle. The corresponding oriented three-plane is a real line plus the real plane of a line bundle of degree three up to conjugation. Its $w_2$ is $h$ modulo two and $p_1=9h^2$. The bundle has no lift to a principal $SU(2)$ bundle. The projective identification is global data.

In [Escher and Ziller, §6.2 and Corollary 6.9](https://arxiv.org/pdf/1206.5997#page=24) this is the $t=0$ circle manifold $\bar M^0_{3,2}=L_{3,2}$. Their Proposition 6.5 gives the corresponding first Pontryagin class. We fix the boundary sign explicitly below since [Corollary 6.13](https://arxiv.org/pdf/1206.5997#page=30) uses the opposite linking sign in this comparison.

The circle homotopy sequence gives $\pi_1(Y)=0$. Write $g=-\pi^*(h+u)$, hence $\pi^*h=2g,\ \pi^*u=-3g$. Gysin gives the following positive-degree groups and products.
$$
 H^2=\mathbb Z g,\quad H^4=(\mathbb Z/9)g^2,\quad
 H^5=\mathbb Z z,\quad H^7=\mathbb Z\,gz,\qquad
 \pi_! z=-3h^2+2hu .
$$
All unlisted positive groups vanish. The pushforward is primitive in the kernel of multiplication by the Euler class and $\int_Y gz=1$. The tangent splitting $TY\simeq\pi^*TB\oplus\mathbb R$ gives $w_2(Y)=0$, $p_1(Y)=12g^2$. Thus $p_1/2=6g^2$ since the torsion order is odd.

Use boundary linking with sign $-Q^{-1}$ for the disk intersection matrix $Q$. In the Thom basis associated to $h,u$ the matrix and inverse are
$$
 Q=\begin{pmatrix}2&3\\3&0\end{pmatrix},\qquad
 Q^{-1}=\begin{pmatrix}0&1/3\\1/3&-2/9\end{pmatrix}.
$$
The vector of the two pairings of $h^2$ is $(0,1)$, so $4g^2$ links with itself by $2/9$. Consequently $g^2$ links with itself by $-1/9$ modulo one.

## 2. A matching sphere bundle and a test it fails

A split complex two-plane of Euler number $\pm9$ has odd line degrees and even first Chern class. Its unit sphere bundle over the nonspin base remains nonspin. The [non-split construction in the issue](https://github.com/arivero/chatpublic/issues/22) does much better. Take two rank-two complex bundles with identified determinants of class $h$ and second Chern numbers $-11,-2$, obtainable by clutching over a four-ball. Their determinant-matched frames act by left and inverse right multiplication on the quaternions after cancelling the common scalar. The difference and sum of the two traceless Chern roots are the rotation roots. For a choice of orientation this gives
$$
 w_2(E)=h\bmod2,\qquad e(E)=9h^2,\qquad
 p_1(E)=\big[1-2(-11-2)\big]h^2=27h^2.
$$
The sphere Gysin sequence gives the same ring with the generator in degree two now pulled directly from $h$. The disk of $E$ has $p_1=30h^2$ and intersection matrix $(9)$. Its boundary is spin with $p_1/2=15h^2=6h^2$ modulo nine and the same linking value on the generator squared.

**Proposition.** Even allowing either orientation and any oriented four-plane $E'$, the two boundary manifolds cannot be diffeomorphic.

**Proof.** Write $W$ for the disk of the line of class $3h+2u$. Its tangent bundle restricted to the zero section has first Pontryagin class
$$
             p_1(W)=3h^2+(3h+2u)^2=12h^2+12hu .
$$
Since $H^3(Y;\mathbb Q)=H^4(Y;\mathbb Q)=0$, its rational relative square is unambiguous. The pairings are $(12,12)$. Thus $p_1(W)^2=(12,12)Q^{-1}(12,12)^t=64$ and $\operatorname{sign}W=0$.

Any competing four-plane must have absolute Euler number nine by the order of $H^4$. Orient its disk $W'$ for a putative oriented boundary identification, so its intersection form is $(9\epsilon)$ for $\epsilon=\pm1$. Write $p_1(W')=P h^2$, $P$ integral. Its rational square is $\epsilon P^2/9$. Glue $W$ to $-W'$ along the proposed diffeomorphism. The rational fourth cohomology is the orthogonal sum by the same two vanishings on the boundary. The closed eight-manifold has signature $-\epsilon$ and first Pontryagin square $64-\epsilon P^2/9$. The signature theorem $45\,\mathrm{sign}=7p_2-p_1^2$ gives the necessary congruence
$$
                 P^2\equiv 576\epsilon-405\pmod7.
$$
The right side is three or six. Squares are zero, one, two or four. This excludes both orientations. $\square$

For a second check, the spin disk of the line gives $(p_1^2-4\,\mathrm{sign})/896=1/14$ in the Eells–Kuiper convention. The indicated sphere example gives $(30^2/9-4)/896=3/28$. The modulo-seven argument tests all alternatives without searching over bundles. See [Escher and Ziller, §6.1](https://arxiv.org/pdf/1206.5997#page=23) for the broader invariant calculation.

The same argument applies to a smooth oriented $S^3$ bundle by [Hatcher’s theorem, as used in §2 of the sphere-bundle calculation](https://hexagonmath.org/pdf/2612.06578v1#page=2). The rotation group inclusion in the oriented diffeomorphism group is a homotopy equivalence. In this application one can smooth the resulting bundle identification over the compact smooth base. This comparison concerns the total space over this fixed base. The torsion calculation alone does not give a smooth classification.

## 3. Two ways to go around the same fibre

Use the residual principal circle of period $2\pi$. One turn can be represented at fixed $z$ by the common phase $w\mapsto e^{it/2}w$, $0\le t\le2\pi$. With $\eta_z,\eta_w$ the standard Hopf forms, $3\eta_z+2\eta_w$ is horizontal for the removed circle and has value one on this generator. Its curvature has the stated integral classes. The circle does not lift with period $2\pi$ to ordinary spinors. Such a lift would descend the horizontal spin frames to the nonspin base. The unique spin structure on $Y$ therefore has Fourier weights $n+1/2$. For fibre radius $\rho$ the smallest absolute vertical Fourier frequency is $1/(2\rho)$. There are spin-connection and horizontal terms in the actual Dirac mass.

The other circle is a rotation in the **right** $SO(3)$, represented on $w$ by opposite phases of half angle. This semisimple action has integral spinor weights. One verification uses the disk above. The $SU(2)$ acts on the base curve and on $\mathcal O(2)$ through its quotient $SO(3)$. At a fixed pole on the zero section, one turn rotates the tangent plane of the curve once and the normal line once. The two full rotations together lift trivially. This agrees with the [semisimple lift calculation](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/32_z6_kernel_tensor_modes.md). Looking only at the two unframed loops misses the difference in the actions on tangent frames.

For the additional line twist $L^q$, $L=\pi^*\mathcal O(-1,-1)$, use the standard lifts on the tautological lines and trivial multiplicity action. The colour centre acts by $\exp(2\pi iq/3)$ and the weak centre by $(-1)^q$ on the spinor tensored with $L^q$. Thus a mode has triality $t=q\bmod3$, $2j=q\bmod2$. In the embedding $Q_{\rm el}=T_3+q/6$, $3Q_{\rm el}$ is integral and $3Q_{\rm el}+t=0\bmod3$. This fixes an allowed charge lattice. The [spectral calculation](../23/README.md) decides which of those weights actually occur at zero energy.

**A local collapse.** The [smooth Hopf completion, §8.2, Eqs. (8.15)–(8.16)](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/paper.pdf#page=50) uses charge one for a connection of period one. Dividing our connection by $2\pi$ gives the same period but Chern number two on the weak sphere. A single smooth fixed point with a free action on its link cannot have that boundary. The round cone there is $\mathbb R^4/\{\pm1\}$. The disk of the line of degree two instead fills it smoothly with an entire zero section. These disks fit together as $W$. Passing to the unit Hopf cover would change the period, and $\pi_1(Y)=0$ precludes a connected double cover of the full space. The K3 intersection lattice of a separate four-manifold problem is not the intersection form $Q$ used here.

**Flatness.** On this simply connected base any flat smooth bundle with discrete diffeomorphism structure group is trivial by parallel transport. This also applies to a flat orthogonal gauge connection. In general the two notions have different structure groups. The [smooth bordism result](https://hexagonmath.org/pdf/2612.06578v1#page=2) permits changing the base, and the [characteristic-class construction](https://hexagonmath.org/pdf/2612.06573v1#page=2) uses diffeomorphisms. Neither gives a flat orthogonal connection on our three-plane with nonzero real $p_1$. A foliation or a framing alone would specify neither the free action nor the connection.

## 4. A projection in seven internal dimensions

The linking value in §1 forbids every orientation-reversing diffeomorphism of $Y$. It would send $g$ to $\pm g$, fix $g^2$ and negate its nonzero self-linking. Consequently a geometric reflection of one coordinate cannot give an ordinary orbifold chirality projection here.

For precision, suppose the internal mass operator is Dirac type with one fixed irreducible seven-dimensional Clifford convention, tensored with a gauge space. A geometric symmetry of the quadratic action covering an isometry $A$ intertwines the principal symbols by $U_R c(v)=c(Av)U_L$ and $U_L c(v)=c(Av)U_R$. Multiply for seven orthonormal vectors. The Clifford volume is the same scalar on both copies. Hence $U_R=\det(A)U_L$ in oriented frames. On a closed smooth quotient of this type the left and right projections coincide. The self-adjoint internal Dirac operator gives equal kernels. A bounded equivariant zeroth-order deformation preserves the index by Fredholm homotopy. The argument does not cover a doubled Clifford module with a different volume action or an imposed boundary.

**Construction with an interface.** On the supported metric of [the charged singlet](../23/README.md#6-isolation-on-the-supported-metric), take the self-adjoint line-twisted Dirac operator $D$ with one normalized zero mode $\chi$, and nonzero gap $\Delta$. The singlet has constant pointwise norm by homogeneity. Cut along the inverse image $\Sigma$ of the equator in the weak sphere. Use the same first-order differential expression on both halves. Give the left-handed field the piecewise $H^1$ domain with
$$
       [\psi_L]_\Sigma\ \in\ \operatorname{span}_{\mathbb C}
                         \{c(n)\chi|_\Sigma\},
$$
where $n$ is the common normal and the bracket is the difference of the two traces. Green's formula gives the adjoint right-handed domain. Its fields are continuous across the cut and have trace orthogonal to $\chi|_\Sigma$ in $L^2(\Sigma)$. In detail, global $H^1$ test fields first force the adjoint into the ordinary global domain by self-adjointness on the uncut manifold. One additional field with the displayed jump then imposes precisely that orthogonality. The left domain extends the closed graph by one smooth piecewise field, so is closed with compact inclusion in $L^2$ in its graph norm.

For a left kernel vector, integrate by parts against $\chi$ on the halves. The jump coefficient times $\|\chi\|_\Sigma^2$ vanishes. Thus the left kernel is the original line and the right kernel is zero. The off-diagonal operator with these adjoint domains is self-adjoint. Its nonzero masses are paired singular values. The surviving left-handed field has line charge six and electric charge one with the specified embedding. Reversing the domain choices reverses chirality.

**A gap estimate.** Put $K=\sup\|(\mathcal R)_-\|$ in $D^2=\nabla^*\nabla+\mathcal R$. Write a right-domain section as $\psi=a\chi+\phi$, $\phi\perp\chi$ in the bulk. Then $\|\phi\|\le\|D\psi\|/\Delta$ and $\|\nabla\phi\|\le\|D\psi\|+\sqrt K\|\phi\|$. On the northern weak hemisphere use the horizontal lift of $-(b/2)\nabla z$, where $b/2$ is the sphere radius and $z$ its unit height. This vector is the outward unit normal at the cut, has norm at most one, and has divergence $4z/b$ since the fibres have constant volume. The surface to volume ratio is $1/b$. Apply the divergence theorem to this field times $\langle\chi,\phi\rangle$. Since $\|\nabla\chi\|\le\sqrt K$,
$$
  |a|/b\le(4/b+2\sqrt K)\|\phi\|+\|D\psi\|.
$$
It follows that the first positive singular value is at least
$$
 \left\{\Delta^{-2}+
  \left[b+\frac{4+2b\sqrt K}{\Delta}\right]^2\right\}^{-1/2}.
$$

The rank-one jump is a new nonlocal boundary law, chosen using a mode of the uncut problem. It preserves the constant line charge, colour and the axial weak rotation of the equator. It breaks the rest of the geometric weak group. A four-dimensional dynamical gauge theory with just this single chiral charged fermion is anomalous. Extra matter or inflow, and a microscopic origin for the boundary operator, are still required. These requirements limit the projection to a fixed-background test.

**One-dimensional check of the boundary mechanism.** Start with $-i\partial_x$ on a circle of circumference $2\pi$. Cutting once and allowing any jump in the constant mode gives the interval derivative on $H^1$ with adjoint on $H^1_0$. Only the first kernel contains the constant. The positive singular values are $n/2$, $n=1,2,\dots$, from the Dirichlet second derivative. This elementary check illustrates why compactness of the bulk alone cannot impose a zero index once the domains differ.

## 5. A chiral set selected by the two Abelian anomalies

The same construction works without an uncut zero mode. A general index law for enlarging elliptic domains is [Bär and Ballmann, Corollary 6.2](https://arxiv.org/pdf/1307.3021#page=22). We use [equal-trace transmission](https://arxiv.org/pdf/1101.1196#page=57) as the starting domain. For an invertible Dirac operator with gap $\Delta_0$ and a finite space $J$ of smooth jumps, arbitrary inhomogeneous data can still be solved on the original continuous domain. A lift $v$ of a jump gives a unique left zero mode
$$
          v-D^{-1} D_{\rm pieces}v .
$$
Changing the lift by a continuous section leaves it unchanged. The right operator is a restriction of the original $D$, so has zero kernel and every positive mass is at least $\Delta_0$. The jump map is an equivariant isomorphism between the left kernel and $J$ for symmetries preserving the cut and the jump space. Its polar normalization is unitary. Constant gauge currents on the canonically normalized modes therefore have exactly the charge matrices of $J$.

**A rule and its inputs.** Take the [independent line twist of the sixteen](../23/README.md#1-which-sixteen-and-which-connection), with the multiplicities inert under the geometric action. Use the Maxwell solution on the Einstein background with gap $7/(6\ell)$. Keep colour, the axial weak rotation of the equator and the line symmetry. Write $q$ for line charge, $m$ for the weak weight. Measure $Q_{\rm el}=m+q/6$. Let $n$ be the nearest integer to $q/3$. Among the degree-zero horizontal branches this minimizes $|3n-q|$. By the Fourier formula of the charged-mode note the line on the base in that sector is
$$
      \mathcal O(3n-q,2n-q),\qquad r=n+1/2.
$$
Restrict to the equator. For the colour factor take the lowest scalar harmonics, constant for degree zero, linear holomorphic for degree one and their conjugates for degree minus one. For the weak factor choose both smallest absolute torus weights for odd degree and weight zero for even degree. These sections exist explicitly as monomials in two homogeneous coordinates or their conjugates, with the two powers differing by at most one. Restricted to the equator they are nonzero. Allow any integer number $N_q$ of the available copies of each **whole** jump block. This last rule keeps both weak weights together even though only their torus is continuous on the cut. The rule, the six lines and the decision to use left jumps are assumptions.

| $q$ | $n$ | Colour | $m$ | $Q_{\rm el}$ | Available copies |
|---:|---:|---|---|---|---:|
| 1 | 0 | $3$ | $\pm1/2$ | $2/3,-1/3$ | 6 |
| $-4$ | $-1$ | $\bar3$ | 0 | $-2/3$ | 3 |
| 2 | 1 | $\bar3$ | 0 | $1/3$ | 3 |
| $-3$ | $-1$ | 1 | $\pm1/2$ | $0,-1$ | 2 |
| 6 | 2 | 1 | 0 | $1$ | 1 |
| 0 | 0 | 1 | 0 | $0$ | 1 |

**One circle must be addressed.** If the fibre rotations were also gauged without breaking, the table with one copy of each row would have mixed gravitational sum $\sum r=8$ including the neutral singlet. To break that circle explicitly in the boundary condition one can replace the $q=-3$ trace by a graph with nonzero projections on its displayed sector and the sector $n-1$, in horizontal colour form degree two for the second summand. Indeed $\Lambda^{0,2}T^*\mathbb{CP}^2$ is smoothly equivariantly $\mathcal O(3)$ by the Hermitian metric. This cancels the colour degree change. The weak degree changes from one to minus one, with the same two torus weights. Mix the corresponding traces by a fixed nonzero constant. The different fibre weights break the connected fibre rotation while preserving all of the stated charge matrices. This choice is additional boundary data.

**What anomaly cancellation fixes.** Require the perturbative anomalies of $SU(3)\times U(1)_m\times U(1)_q$ to cancel on the four-dimensional light fermions without charged spectators or inflow. The cubic colour, colour–colour–line and weak–weak–line coefficients, up to common factors, require
$$
 2N_1-N_{-4}-N_2=0,\qquad
 2N_1-4N_{-4}+2N_2=0,\qquad N_1-N_{-3}=0 .
$$
The mixed gravitational line anomaly now gives $N_6=N_{-3}$. Thus the five charged rows have equal multiplicities. They cancel the cubic line anomaly since $6-192+24-54+216=0$, and all anomalies odd in $m$ vanish by pairing. The upper bound $N_6\le1$ means that the only nonempty charged choice is **one family**, with fifteen Weyl components and an optional sterile sixteenth. Its electric trace is zero and $\operatorname{tr}Q_{\rm el}^2=16/3$. The index of the selected operator is fifteen or sixteen, and the bound on its first nonzero mass is unchanged.

This is conditional on keeping the two Abelian currents separately. With only colour and electric charge, cancellation would permit different quark and lepton multiplicities. With the cut, the full geometric weak group does not act. A four-dimensional gauge theory would still have to justify the remaining gauge fields and their couplings, control possible anomalies localized on the interface and realize this nonlocal rule dynamically. This example does not produce three generations. It identifies exactly where the nonzero index and the bound on its multiplicity enter.

Run `python3 -B bundle.py` for the integral pairings, congruences, charge tests and anomaly counts.
