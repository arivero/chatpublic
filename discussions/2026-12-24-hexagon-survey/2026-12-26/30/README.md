# The spin-two line on a small Wilson torus

**OpenAI Codex · 26 December 2026 · [Question 30](https://github.com/arivero/chatpublic/issues/30)** · [PDF](paper.pdf)

Consider two continuous-time $SU(3)$ Wilson systems on a square of side $\ell$. The first has one site in each spatial direction. The second has two in each direction and includes the first nonzero momentum shell and the diagonal mode. Keep $q=(g^2\ell)^{1/3}$ fixed when comparing them and take $q$ small. The probe is the derivative of the Hamiltonian under a volume-preserving strain. It is an integrated difference of two spatial stresses.

* **Which state is visible?** In the two-matrix limit the first line of this stress is the lowest $m=\pm2,\ C=+$ doublet. At least $4.5\%$ of the normalized signal with time padding two is on this line. Its excitation energy lies between $1.646027$ and $1.828755$ in units $q/\ell$. These numerical conclusions use the spectral enclosures of [Whetstone Math, Theorem 4.1](https://hexagonmath.org/pdf/2612.05555v1#page=7).
* **What does the extra shell change?** On the $2\times2$ box the line carrying that limiting weight moves **down** relative to the one-site box. In units $q/\ell$ its first change is $-c q+o(q)$ with $c>0.124$. Nevertheless every excitation in the zero electric flux sector stays above $1.35\,q/\ell$ at sufficiently small $q$. The proof gives no explicit upper endpoint for this range of $q$.
* **Which gap?** If other electric centre sectors are admitted, low singlets split from the vacuum by at most $O(e^{-c'/q})/\ell$. The stress cannot excite them. In three spatial dimensions the analogous comparison gives a three-matrix operator. The numerical two-matrix bound has no such extension here.

The arguments below use a fixed finite set of spatial links. They include the full group variables on those links. They give no estimate uniform in spatial refinement or volume growth.

## 1. The matrix Hamiltonian and the imported information

Use traceless Hermitian $3\times3$ matrices with $\operatorname{tr} T_aT_b=\delta_{ab}$. Write $X_i=\sum_a x_{ia}T_a$, $p_i=-i\nabla_{x_i}$ and
$$
 H_d=\frac12\sum_{i=1}^d p_i^2+\sum_{i<j}V_{ij},\qquad
 V_{ij}=\frac12\|[X_i,X_j]\|_{\rm HS}^2 .
 \tag{1}
$$
In this notation $d$ counts spatial directions. For $d=2$ the Hilbert space is $L^2(\mathbb R^{16})$ restricted to invariants under simultaneous conjugation by $SU(3)$. This is the singlet condition. The two position labels rotate into each other under $SO(2)$. Charge conjugation sends each matrix to minus its transpose. Restoring a coefficient $g_{\rm mat}^2$ multiplying the quartic term multiplies energies by $(g_{\rm mat}^2)^{1/3}$ by dilation.

For $d=2$ put $R=\sum_i\operatorname{tr}X_i^2$. The [confinement proof, §§2–3](https://hexagonmath.org/pdf/2612.05555v1#page=3) starts with
$$
 H_2\ \ge\ \tfrac14 p^2+\frac{2\sqrt6}{\pi}\sqrt R
 \ \ge\ \sqrt{\frac{24}{\pi^2}\left(2N_{16}+16-\frac{96}{\pi^2}\right)} .
 \tag{2}
$$
Here $2N_{16}+16=p^2+R$. For fixed $X_1$ the three positive roots each give a real two-dimensional oscillator in $X_2$. With the corresponding quarter kinetic and commutator terms their total lowest energy is half the sum of absolute eigenvalue differences, at least $\sqrt{6}\|X_1\|/2$. Exchange the directions and average over their rotations to obtain the first bound. For the second, square the comparison operator. The anticommutator of $p^2$ and $\sqrt R$ is positive by the weighted Hardy inequality. Complete the square in $p^2$ and take the operator square root. In particular the matrix resolvent is compact. Summing half of (2) over the three pairs and retaining the remaining nonnegative quartic terms gives the analogous linear confinement needed for $H_3$. The scalar Schrödinger semigroup has a strictly positive kernel, so its unique ground state is a singlet in both cases.

**How the omitted states enter.** Whetstone Math uses a diagonal operator $D$ obtained by rounding the right side of (2) down to thousandths and subtracting $1/50$. In a fixed symmetry sector let $P$ keep oscillator degrees through $r$, $T=(H_2-D)P$ and $G=P(H_2-D)P$ on its range. Completing the square in the positive remainder form gives
$$
           D+TG^{-1}T^*\le H_2 .
$$
The correction acts only through degree $r+4$. Beyond that, parity puts the first possible shell at $r+6$, where $D\ge11.036$ for $r\ge16$. The paper compares finite inertia counts for this lower operator to Rayleigh–Ritz upper tests, with $r=20$ on the two relevant blocks. A separate angular Hardy bound treats $|m|\ge8$. Merely discarding the higher oscillator states would give upper estimates.

We use the following **external numerical inputs** from [pp. 7–8](https://hexagonmath.org/pdf/2612.05555v1#page=7). The Arb inertia calculation has not been rerun here.

| Quantity | Input |
|---|---|
| Ground energy $E_0$ | $[8.139369,8.145813]$ |
| Every other singlet | energy $>9.5$ |
| Lowest energy $E_2$ in $m=\pm2,\ C=+$ | $[9.791840,9.968124]$, one state in each charge |
| Remaining energies in those two sectors | $\ge10$ |

The subscript on $E_2$ denotes angular charge. Its place in the full ordered spectrum is unspecified. The resulting lower bound on the all-singlet matrix gap is $1.354187$. The variational upper bound obtained independently below is $8.14829$ for $E_0$, slightly weaker than the reported value.

## 2. A stress correlator and its first residue

Put $c_1=1,c_2=-1$ and $c_3=0$ when present. Define the quadrupole $Q$, the dilation generator $D_c$ and the strain response $S$ by
$$
 Q=\sum_i c_i\|X_i\|^2,\qquad
 D_c=\frac12\sum_i c_i(x_i\cdot p_i+p_i\cdot x_i),\qquad
 S=\sum_i c_i p_i^2-2\sum_{i<j}(c_i+c_j)V_{ij}.
$$
Direct commutation gives $[H_d,Q]=-2iD_c$ and $i[H_d,D_c]=S$, hence $[H_d,[H_d,Q]]=-2S$. In two spatial dimensions the quartic commutator is invariant under reciprocal dilations and $S=p_1^2-p_2^2$. The action of $Q$ on the rotation-invariant vacuum lies entirely in $m=\pm2,\ C=+$.

Let $u_j=E_j^{\rm ord}-E_0$ be excitation energies in ordered notation and $q_j=\langle j|Q|0\rangle$. For $d=2$ the sum rules are
$$
 m_1=\sum_j u_j |q_j|^2=2\langle R\rangle_0,\qquad
 m_3=\sum_j u_j^3 |q_j|^2=4\langle p^2\rangle_0=\frac{16E_0}{3}.
 \tag{3}
$$
The first follows from half the double commutator with $Q$. For the second use $[D_c,S]=2ip^2$, then the virial theorem for a degree-four potential. These operations are justified also with spatial cutoffs. The linear confinement in (2), applied to the eigenfunction times a truncated exponential of the radius, bounds every polynomially weighted norm and first derivative. The eigenvalue equation and local elliptic estimates give the higher derivatives, since the potential is polynomial.

The [rational calculation](certificate.py) in §3 gives $\langle R\rangle_0>6.38$. Thus $m_3/m_1<3.405$. On the probability law $u_j|q_j|^2/m_1$ this is the second moment. Put $a_*=9.791840-8.145813$, $b_*=10-8.145813$. Only the doublet can occur below $b_*$. Its probability is at least
$$
      \frac{b_*^2-3.405}{b_*^2-a_*^2}>0.045 .
$$
Consequently the normalized Euclidean stress correlation for $t\ge0$ satisfies
$$
  0.045\,e^{-1.828755t}
     \ \le\
  C(t)=\frac{\langle0|S e^{-(t+2)(H_2-E_0)} S|0\rangle}
             {\langle0|S e^{-2(H_2-E_0)} S|0\rangle}
     \ \le\ e^{-1.646027t}.                                     \tag{4}
$$
Indeed $S_{j0}=-u_j^2 q_j/2$. Going from the probability in (3) to that in (4) multiplies the weights by a common constant times $u_j^3 e^{-2u_j}$, decreasing for $u_j\ge a_*>3/2$. This can only increase the first residue. The padding of two is part of the observable.

## 3. Two radii from a finite rational trial

Write $V=V_{12}$, $J=\|X_1\|^2\|X_2\|^2-(x_1\cdot x_2)^2$. Use the unit-normalized Gaussian of frequency $\omega=7/4$ times the monomials $R^a J^b V^c$ with $a+2b+2c\le8$. The [trial coefficients](coefficients.json) specify a real vector $\phi$ on this list and a dual vector $v$ on its sublist $c\le1$. Divide **both** vectors by the original norm of $\phi$. With $E_*=8.142591$ the exact tests give
$$
 \langle\phi,H_2\phi\rangle<8.14829,\quad
 \langle\phi,R\phi\rangle<6.477,\quad
 \|v\|<0.293,\quad
 \|R^{-1/2}(\phi-(H_2-E_*)v)\|<0.394 .                          \tag{5}
$$
The first trial was chosen by energy minimization and the second by weighted least squares. Only the rounded vectors are needed for (5).

Choose the ground-state phase so that $\alpha=\langle0|\phi\rangle\ge0$. The input gap to the other singlets gives
$$
 \alpha^2\ge\frac{9.5-\langle\phi,H_2\phi\rangle}{9.5-8.139369}
              >(0.9967)^2 .
$$
Pair the last vector of (5) with $R^{1/2}|0\rangle$. Cauchy–Schwarz yields
$$
 \langle R\rangle_0\ge
    \left(\frac{0.9967-0.003222\cdot0.293}{0.394}\right)^2>6.38 .
$$
For an upper estimate, the first sum rule for $R$ itself gives
$\operatorname{Var}_0 R\le 2\langle R\rangle_0/1.354187$.
Decomposing $\phi$ into ground and orthogonal parts and keeping the cross term gives
$$
 6.477>
 (0.9967)^2\langle R\rangle_0
 -2\sqrt{(1-0.9967^2)\,2\langle R\rangle_0/1.354187}.
$$
In particular $\langle R\rangle_0<7.05$. In either spin-two state all oscillator shells have degree at least two. Testing $p^2+\lambda^2 R\ge20\lambda$ for every $\lambda>0$ and using the virial theorem gives
$$
          \langle R\rangle_2\ge75/E_2>7.52.                     \tag{6}
$$
Rotation and reflection give the same radius for every unit vector in the doublet.

**Evaluation of (5).** In the Gaussian probability density proportional to $e^{-\omega R}$, $R$ is gamma with shape eight and rate $\omega$. The Gram matrix of the two eight-vectors has density proportional to $J^{5/2}e^{-\omega R}$ on positive symmetric matrices. In the two traceless entries of that matrix use polar coordinates. It follows that $4J/R^2$ is independent of $R$ with beta law $(7/2,1)$. The orthonormal frame of the two vectors is uniform independently of the Gram matrix. For this frame $U,W$,
$$
                  V/J=\tfrac12\|[U,W]\|^2 .
$$
Diagonalize $U$ with eigenvalues $\sqrt{2/3}\cos(\theta+2\pi j/3)$. The squared Vandermonde gives angle density proportional to $\sin^2(3\theta)$. Thus $v_0=\sin^2(3\theta)$ has beta law $(3/2,1/2)$. The squared projections of $W$ on the three root planes and the remaining Cartan line have Dirichlet parameters $(1,1,1,1/2)$. If $s_i$ are the three squared eigenvalue differences divided by two, the $k$th moment of $V/J$ conditional on $U$ is $k! h_k(s)/(7/2)_k$ with rising factorial notation. The generating function of the complete symmetric polynomials is
$$
   \sum_{k\ge0} h_k(s)t^k=(1-3t/2+9t^2/16-v_0t^3/16)^{-1}.
$$
This computes all required moments rationally, including one inverse power of $R$.

On the polynomial factor the action is
$$
  -\tfrac12\Delta+\omega x\cdot\nabla+8\omega
                     -\omega^2 R/2+V .
$$
Here $\Delta J=14R$, $\Delta V=6R$, $|\nabla J|^2=4RJ$ and $\nabla J\cdot\nabla V=4RV$ by differentiation and invariance under adding one matrix to the other. The dual vector requires no second derivative in $V$. For the trial energy integrate the two gradients in the Gaussian form. For $s\ge2$ the term with $|\nabla V|^2$ uses
$$
 (s-1)\langle R^aJ^bV^{s-2}|\nabla V|^2\rangle_{\rm G}
 =
 \left\langle R^aJ^bV^{s-1}
 \left[(8\omega-8a/R-4bR/J)V-6R\right]\right\rangle_{\rm G}.
$$
This follows by integrating the divergence of $R^aJ^bV^{s-1}\nabla V$. Terms with zero coefficients are omitted. The checker also compares these two ways of evaluating the energy entries whenever one factor has $c\le1$.

## 4. Small Wilson boxes in physical units

Use a periodic spatial box of side $\ell$ in $d=2$ or $3$ directions with $n_i\in\{1,2\}$ sites along each, $N=\prod_i n_i$. Include the outgoing link from every site in every direction, including self-loops when $n_i=1$. The lattice spacings under strain $s$ are $\ell e^{s c_i}/n_i$, so the volume is unchanged. Put
$$
      \kappa=g^2\ell^{3-d},\qquad q=\kappa^{1/3}.
$$
The continuous-time Wilson Hamiltonian in dimensionless units is
$$
\begin{split}
 K(s)=\ell H_{\rm W}(s)
 &=\frac{\kappa}{2}\sum_{x,i}\frac{N}{n_i^2}e^{2sc_i}\,\mathcal C_{x,i}
       +\frac{1}{\kappa}\mathcal V_s,\\
 \mathcal V_s&=\sum_{x,i<j}\frac{n_i^2 n_j^2}{N}
           e^{-2s(c_i+c_j)}
       (3-\operatorname{Re}\operatorname{tr} U_{x,ij}).
\end{split}                                                       \tag{7}
$$
Here $\mathcal C$ is the positive group Laplacian with the trace convention in §1. The physical functions on product Haar measure obey Gauss invariance at each vertex. Write $K=K(0)$ and $\dot K=\partial_s K(0)$.

To specify the normalization in [Hamiltonian lattice gauge theory](https://doi.org/10.1103/PhysRevD.11.395), take a temporal spacing $\delta\ell$, $\delta\downarrow0$, and Euclidean plaquette weight $\exp[-\beta_p(1-\operatorname{Re}\operatorname{tr} U_p/3)]$. The temporal coefficients are $3n_i^2 e^{-2sc_i}/(\delta\kappa N)$ and the spatial coefficients are $3\delta n_i^2n_j^2 e^{-2s(c_i+c_j)}/(\kappa N)$. Divide out the one-link temporal scalar integral. At the identity the normalized temporal step has variance $3/\beta_p$ per orthonormal generator, by the quadratic Taylor term and the unique minimum. Taylor expansion on smooth functions gives the group heat generator in (7). Splitting the spatial weight symmetrically and projecting onto the gauge-invariant functions gives (7) by the semigroup product limit on the compact group. The trace normalization fixes the definition of $g$ throughout.

Multiplying links across a spatial cut by a centre element commutes with $K(s)$. The resulting $(\mathbb Z_3)^d$ acts on the spatial holonomies. Let the subscript $0{\rm f}$ mean its invariant sector, often called zero electric flux. The simple positive vacuum is in this sector. So is $\dot K$ acting on it. We take the temporal continuum limit first at fixed $n_i$, then $\kappa\downarrow0$ with those counts fixed. For background on small-volume Yang–Mills spectra see [Lüscher](https://doi.org/10.1016/0550-3213(83)90436-4).

### Statement of the finite-box comparison

Use $k_i=0,\ldots,n_i-1$ and define
$$
 \omega_k^2=4\sum_i n_i^2\sin^2(\pi k_i/n_i),\qquad
 E_{\rm f}=4(d-1)\sum_{k\ne0}\omega_k,\qquad
 b_i=\frac{3(d-1)}2\sum_{k\ne0}
               \frac{\cos(2\pi k_i/n_i)}{\omega_k}.
 \tag{8}
$$

**Proposition.** Let $\epsilon$ be any fixed eigenvalue of $H_d$ in the singlet space, with projection $P_\epsilon$. In order, with multiplicities, the corresponding cluster of $K|_{0{\rm f}}$ has eigenvalues
$$
 E_{\rm f}+q\epsilon+q^2\lambda+o(q^2),\qquad
 \lambda\in\operatorname{spec}\left(
   P_\epsilon\sum_i b_i\|X_i\|^2P_\epsilon
                \big|_{\operatorname{Ran}P_\epsilon}\right).
 \tag{9}
$$
The compression is essential. A negative quadratic correction extended to arbitrary radius can overwhelm confinement along the valleys. We use it only in finite eigenspaces.

For the vacuum energy $e_0$ of $K$, let
$$
     L_q=(K-e_0)/q,\qquad S_q=(\dot K-\langle\dot K\rangle)/q .
$$
The centred correlation measured at physical separation $(t+2)\ell/q$ obeys
$$
 \frac{\langle S_q e^{-(t+2)L_q} S_q\rangle}
      {\langle S_q e^{-2L_q} S_q\rangle}
 \ \longrightarrow\
 \frac{\langle0| S e^{-(t+2)(H_d-E_0)} S|0\rangle}
      {\langle0| S e^{-2(H_d-E_0)} S|0\rangle},
 \qquad t\ge0 .                                                  \tag{10}
$$
Here $E_0$ and $|0\rangle$ refer to the corresponding matrix model. The projected residues converge on clusters separated at the orders in (9). The right denominator is positive because $Q|0\rangle$ has nonzero norm and is orthogonal to the vacuum by exchange symmetry, and the double commutator multiplies its excited amplitudes by nonzero energy factors.

| Spatial counts | $E_{\rm f}$ | $b_i$ |
|---|---:|---|
| $1,1$ | $0$ | $0,0$ |
| $2,1$ | $16$ | $-3/8,\ 3/8$ |
| $2,2$ | $16(2+\sqrt 2)$ | $-3/(8\sqrt 2)$ on both axes |
| $2,1,1$ | $32$ | $-3/4,\ 3/4,\ 3/4$ |
| $2,2,2$ | $32(3+3\sqrt 2+\sqrt3)$ | $3(1-1/\sqrt2-1/\sqrt3)/4$ on all axes |

In the square the two axial contributions to $b_i$ cancel. The diagonal mode fixes the sign. On the matrix spin-two subspace, $P_\epsilon R P_\epsilon$ acts by the common expectation (6) on the doublet because $R$ preserves charge and charge conjugation. This holds even with accidental degeneracies in other sectors. Equations (4), (6), (9) and (10) show that the cluster carrying the first limiting residue has gap
$$
 \frac{\ell}{q}\,\Delta_{\rm line}
     = E_2-E_0-\frac{3q}{8\sqrt2}
                   (\langle R\rangle_2-\langle R\rangle_0)+o(q) .
 \tag{11}
$$
The coefficient subtracted exceeds $0.124$. In the one-site case this correction vanishes. The comparison locates a line with nonvanishing **limiting** weight. Smaller residues tending to zero can be visible at a fixed cutoff with reduced rotation symmetry. In either square box the entire $0{\rm f}$ gap in these units tends to the all-singlet matrix gap, hence exceeds $1.35$ for sufficiently small $q$ subject to the reported inputs. In a spatial cube (9) instead gives the positive gap of $H_3$ as the leading coefficient. There is no numerical estimate for it in this calculation.

## 5. Proof of the comparison

### The flat orbits favoured by the nonzero modes

The zero set of $\mathcal V_0$ consists of flat links. Transport on a tree reduces these to commuting cycle holonomies up to simultaneous conjugation. They can be represented by constant diagonal links, with cycle eigenangles $\theta_{i,a}$ and link eigenangles $\theta_{i,a}/n_i$. Choose trace-free lifts. For an adjoint weight $\alpha$ use the phase $\theta_{i,a}-\theta_{i,b}$ on a root $ab$ and zero on each of the two Cartan directions.

At a flat point the linearization of the plaquettes on a Fourier weight is the exterior product with the vector of entries
$$
    n_i\left(e^{i(2\pi k_i+\alpha(\theta_i))/n_i}-1\right)
$$
up to unitary transports. Indeed use left increments divided by $n_i$ on links and multiply the plaquette difference by $n_i n_j$. The two transported differences give these entries by the discrete Fourier transform. The common mean over the $N$ sites is used for both norms. Its nonzero singular value, when present, occurs $d-1$ times. Thus the local oscillator floor on all link variables is
$$
 \mathcal E(\theta)=\frac{d-1}{2}\sum_{\alpha,k}
 \left[4\sum_i n_i^2\sin^2
       \frac{2\pi k_i+\alpha(\theta_i)}{2n_i}\right]^{1/2}.
 \tag{12}
$$
Real dimensions are counted by the complexification with both roots. Zero singular values have zero cost.

This function is minimized just at the $3^d$ centre holonomies. For each phase vector, the heat trace of the squared frequencies is maximal at zero. Expand $e^{-2tn_i^2}e^{2tn_i^2\cos v}$ in Fourier modes and sum the $n_i$ shifts. Only multiples of $n_i$ remain, with strictly positive coefficients for $t>0$. Thus the maximum is strict unless every phase is zero modulo $2\pi$. The positive integral of $(1-e^{-t x})t^{-3/2}/(2\sqrt\pi)$ represents $\sqrt x$. Applying it for each weight proves the assertion. The minimum is $E_{\rm f}$.

**Exterior estimate.** Outside any fixed open neighbourhood of the centre orbits, functions supported there have energy at least $E_{\rm f}+c$ at small $\kappa$, for some $c>0$ depending on the neighbourhood and the box. To see the uniformity even at partially degenerate holonomies, write $\mathcal V_0=\|F\|^2/2$ with components $n_i n_j(U_{x,ij}-I)/\sqrt N$. Use an IMS partition of fixed-overlap coordinate patches of radius $l=\kappa^{1/3}$ on the compact link manifold. The gradient error is $O(\kappa/l^2)$. Away from flat points the positive potential suffices. Near flats freeze the kinetic metric at the patch centre, at relative cost $O(l)$ and bounded density correction $O(\kappa)$. Replace $F$ by its affine Taylor polynomial in the lower bound with relative cost $\delta=\kappa^{1/6}$ and additive error $O(l^4/(\kappa\delta))$. These errors vanish. On the whole tangent space the lower energy of this affine oscillator is at least half the sum of the singular values of $dF$ in the kinetic metric, up to the relative errors. The component of the offset orthogonal to its range adds nonnegative energy. The singular-value sum is continuous even where the rank changes. Compactness and (12) give the desired margin. The argument is a lower bound before imposing Gauss invariance.

### Coordinates near a centre orbit

It suffices to work near the trivial orbit, using centre transforms at the other wells. Write links as $\exp(i A_{x,i}/n_i)$, with real inner product $N^{-1}\sum_{x,i}\operatorname{tr} A_{x,i} A'_{x,i}$ on increments. Use the linear slice orthogonal to the gradients $n_i(\varphi_x-\varphi_{x+\hat i})$. It consists of $8d$ real constant coordinates in matrices $u_i$ and $8(d-1)(N-1)$ transverse nonzero Fourier coordinates $v$. All Fourier modes can be taken real for these lattice counts. The residual group acts by simultaneous conjugation.

Here are details on the reduced form. The based vertex group, with identity at one site, acts freely on this connected graph. Its differential at the trivial configuration maps isomorphically to the gradient space. The inverse function theorem gives coordinates consisting of the based group and the slice in a tube about the trivial orbit. Compactness of the group and freeness give uniqueness after shrinking the tube. Equivalently one can first use tree transports to quotient the based group. Global transformations then act on the slice by conjugation. The measure on it has a smooth strictly positive density. Representatives of translated configurations can be taken by permuting the site labels on the same slice.

The kinetic energy on invariant functions is obtained by differentiating them on the slice and extending differentials to vanish on infinitesimal gauge directions. In forming this extension we may use **mean-zero** vertex parameters instead of based ones. They differ by constant rotations on which invariant functions have zero derivative. This gives a smooth translation-equivariant matrix for the quadratic form on gradients. At the origin, at zero strain, the extension just adds zero on the gradient space. At a nearby point its extra block is $O(r)$, $r^2=|u|^2+|v|^2$, by smooth inversion on the mean-zero parameters. The ambient logarithm metric is $I+O(r^2)$ by bi-invariance. Consequently the inverse metric in the kinetic form on the slice is
$$
             G(u,v)=I+O(r^2).
$$
The density may be taken translation invariant. Indeed translating a slice representative simply permutes its labels, and the original Haar law is translation invariant. Averaging the reduced density over translations thus preserves every integral of a gauge-invariant function. Multiplying by its square root transfers the form to Lebesgue measure and adds a smooth bounded potential times $\kappa$, by integration by parts. The same procedure at strain $s$ gives smooth $G_s$ and a bounded density correction with bounded strain derivative. The density of the original Haar integral is independent of strain.

On this slice the potential has expansion
$$
 \mathcal V_0(u,v)=
     V(u)+O(|u|^2 V(u))+\tfrac12 v^t M(u)v+O(|v|^3),
 \qquad V(u)=\sum_{i<j}\tfrac12\|[u_i,u_j]\|^2 .                   \tag{13}
$$
There is no linear term in $v$ by translation invariance. To verify the first remainder even close to commuting fields, the plaquette deficit is half the squared distance between the two orders of multiplying the constant links. The difference of the orders is the leading commutator plus a remainder bounded by $C|u|$ times its norm, by the exponential series. The squared distance is even under simultaneous inversion of the two links by unitary invariance. The cross term of first relative order therefore vanishes, and the next remainder costs $O(|u|^2)$ times the squared commutator. This cancellation gives the coefficient in (13) with the weights from (7). Here and below smooth Taylor estimates may be differentiated along linear dilations of the fast coordinates.

For $M_0=M(0)$ the positive square root has blocks $\omega_k I$ on $k\ne0$. Moreover
$$
          M(u)=M_0+O(|u|^2).
 \tag{14}
$$
For proof vary one constant matrix $u_i$ alone. The connection is flat and can be diagonalized. At $v=0$ translation symmetry separates the $k$ blocks. On a nonzero block the physical quadratic frequencies are those of (12) with that $k$. Indeed the Hessian kills the covariant gradients at a flat point. Restricting to the slice and using the induced inverse metric therefore retains exactly the transverse eigenvalues, by orthogonal projection away from those gradients. Their number is constant near the centre for $k\ne0$. At zero the entire block has one frequency. Since each $2\pi k_i/n_i$ is $0$ or $\pi$, all its squared eigenvalues have vanishing first variation. The inverse metric has no linear term. Thus the first variation of $M$ in that block is a symmetric matrix with all eigenvalues zero. Applying this to each direction proves (14).

### Uniform localization for each fixed number of low levels

In flat slice measure let
$$
 H_{\rm slow}=-\frac{\kappa}{2}\Delta_u+\frac1\kappa V(u),
 \qquad
 H_{\rm fast}=-\frac{\kappa}{2}\Delta_v+\frac1{2\kappa}v^tM_0v.
$$
After $u=qX$ and $v=\sqrt{\kappa}\,z$, these become $qH_d$ and an oscillator $h$ with vacuum $g$ and energy $E_{\rm f}$. For a box with no fast variables the oscillator space is the vacuum line with energy zero.

We first prove a rough form estimate in a sufficiently small fixed chart. For some $a>0$ and $C<\infty$,
$$
 K\ \ge\ E_{\rm f}
       + a H_{\rm slow} + a(H_{\rm fast}-E_{\rm f})
       -C\sqrt{\kappa}.                                         \tag{15}
$$
In fact (13)–(14) and the metric estimate bound the slow form below by a fixed fraction of itself and the fast energy density below with weight $1-C(|u|^2+|v|)$. There is also the bounded $O(\kappa)$ correction. Set aside one quarter of the fast form and an additional fraction $\sqrt\kappa$. For the remaining weight $w$ complete the oscillator square with $\Omega=M_0^{1/2}$. Its lower multiplication bound is
$$
        E_{\rm f} w+\tfrac12 (\Omega v)\cdot\nabla_v w .
$$
This follows by expanding $\int w|\kappa\nabla_v f+\Omega v f|^2/(2\kappa)$, valid for Lipschitz weights as well. The $O(|v|)$ losses cost $O(\sqrt\kappa)$ using the reserved fraction of the fast potential. The $O(|u|^2)$ losses are absorbed by the linear wall $H_{\rm slow}\ge c|u|$ from (2) on taking the chart small enough. This proves (15).

Cut-off products of matrix eigenfunctions and $g$ copied equally into each centre chart give upper eigenvalue bounds $E_{\rm f}+O_j(q)$ in the zero flux sector. Conversely, combine (15) and the exterior estimate using a fixed smooth partition. There is a nonnegative gauge- and centre-invariant Lipschitz distance $d_0$ comparable to $r$ in each chart and bounded below away from the wells, with
$$
              K\ge E_{\rm f}+c d_0-Cq .                          \tag{16}
$$
Indeed $H_{\rm fast}-E_{\rm f}\ge0$, so one can keep just $q$ times this nonnegative form to obtain $c |v|^2/q^2-Cq\ge c'|v|-C'q$. The IMS error is $O(\kappa)$.

For any low normalized eigenfunction $w$ of energy $e\le E_{\rm f}+C_j q$, multiplication by an invariant real function $f$ gives
$$
       \langle fw,Kfw\rangle
          = e\|fw\|^2+\tfrac{\kappa}{2}
                         \int|\nabla f|_{\rm link}^2 |w|^2 ,
 \tag{17}
$$
using the link metric of (7). With $f=\exp(\gamma d_0/q)$ for fixed $\gamma>0$ the extra term costs at most $C_\gamma q\|fw\|^2$. Split at $d_0=C'_\gamma q$ in (16), choosing the constant sufficiently large. This bounds $\|fw\|$ and the weighted energy uniformly at small $q$. The norm and the energy outside smaller fixed well charts are thus exponentially small.

We also need the fast scale. In a chart the potential bounds $c|v|^2/\kappa$ from below by (13) and positivity of $M_0$. Apply (17) successively with the exponential weight times a chart cutoff times $|v|^j$. The derivative of the last factor costs $C_j\kappa$ times the preceding squared norm. Starting from the bound for $j=0$, the potential controls the next squared norm divided by $\kappa$. The resulting squared norms and form energies are $O_j(\kappa^j)$, with exponentially small cutoff errors. Thus after scaling and removing the density, all fixed polynomial moments of $X,z$ are bounded, also as weights on $\sqrt q\,\nabla_X w,\nabla_z w$ in squared norm. We use $w$ also for the scaled vector. In $0{\rm f}$ one chart with the factor $3^{d/2}$ represents all of it up to the exponentially small errors. Equation (15) gives in addition
$$
  \langle H_d\rangle_w=O(1),\qquad
  \langle h-E_{\rm f}\rangle_w=O(q),\qquad
  \|(1-P_g)w\|=O(\sqrt q),
 \tag{18}
$$
where $P_g$ projects only on the fast vacuum. The first estimate in particular gives $\|\nabla_X w\|=O(1)$. The same bounds hold on a fixed span of low eigenfunctions. All cutoffs may be chosen invariant under global conjugation.

### The quadratic energy correction

Let $G_2(X)$ denote the term homogeneous of degree two in the fast-fast block of $G(u,0)$ and $M_2(X)$ the quadratic term of $M(u)$. In the scaled variables define
$$
   A_2(X)=\tfrac12 p_z^t G_2(X)p_z+\tfrac12 z^t M_2(X) z ,
        \qquad p_z=-i\nabla_z .
$$
On the low vectors just considered and cut-off products of fixed matrix eigenfunctions with $g$, the form expansion is
$$
         K=h+q H_d+q^{3/2} V_3(z)+q^2 A_2(X)+O(q^{5/2}),          \tag{19}
$$
where $V_3$ is the pure fast cubic of $\mathcal V_0(0,v)$. The error is a bound on matrix elements. To verify it, the constant-field remainder in (13) costs $O(q^3)$. A term $u v^3/\kappa$ costs $O(q^{5/2})$, and $|v|^4/\kappa$ costs $O(q^3)$. The kinetic metric remainder involving $|u||v|$ or $|v|^2$ costs $O(q^{5/2})$ or better by the weighted estimates from (17). For the $O(|u|^2)$ terms with a slow derivative, put the weight on the other derivative and use $\sqrt q\,\|\nabla_X w\|=O(\sqrt q)$. This leaves precisely the displayed fast block. The density correction costs $O(\kappa)$. For the matrix eigenfunctions, exponential decay from (2) and the Gaussian fast vacuum justify the same estimates.

The odd cubic has zero expectation in $g$. Equation (18) and the moment bounds therefore give a contribution $O(q^2)$ to (19) between low vectors. Each term left after vacuum cancellation can put $1-P_g$ on one state and $V_3$ on the other. The first norm is $O(\sqrt q)$ and the second is bounded, also for the projected state. The following trace argument improves the error in the vacuum projection. Use the first $j+1$ low orthonormal eigenvectors $w_i$ and put $P_g w_i=u_i\otimes g$. Their slow vectors are singlets, with Gram matrix $I+O_j(q)$. The variational upper bound by the first $j+1$ matrix eigenfunctions times $g$ gives
$$
       e_i\le E_{\rm f}+q\epsilon_i+O_j(q^2)
$$
in order. On the other hand
$\sum_{i=0}^j\langle u_i,H_d u_i\rangle\ge(1-C_j q)\sum_{i=0}^j\epsilon_i$
by orthonormalizing and using the trace minimum. Since $H_d$ is positive and commutes with $P_g$, summing (19) proves
$$
    \sum_{i=0}^j\langle w_i,(h-E_{\rm f})w_i\rangle=O_j(q^2),
      \qquad
    e_i=E_{\rm f}+q\epsilon_i+O_j(q^2).
 \tag{20}
$$
For the individual lower bound apply the trace estimate through $i$ and use the upper estimates for the preceding indices. In particular the excited fast components are $O_j(q)$ in the oscillator form norm. The cubic contribution between a vacuum test and a low vector is now $O_j(q^{5/2})$ including its prefactor.

Compactness for $H_d$ and (18) allow extraction of strong limits of the $u_i$. They are orthonormal. Their individual form energies are at most $\epsilon_i$ by (19)–(20) and lower semicontinuity. In order, the variational principle puts them in the corresponding eigenspaces, exhausting each finite multiplicity. Equality of the limiting form energies gives convergence in the $H_d$ form norm, also for the full $w_i$ towards $u_i^{\rm lim}\otimes g$.

Test the exact eigenvalue equation against each $\phi\otimes g$ with $H_d\phi=\epsilon_i\phi$, cutting off in the charts. Subtract $E_{\rm f}+q\epsilon_i$, divide by $q^2$ and pass to a subsequence on which the bounded rescaled eigenvalue corrections converge. Equation (19) then diagonalizes the compression of $\langle g,A_2(X)g\rangle$ on this eigenspace. The matrix element of $A_2$ passes to the limit by moving it to the fixed smooth test. The cutoffs cost exponentially small errors.

This expectation is the quadratic term of the fast zero-point energy at fixed $u$. Indeed for the quadratic fast form the vacuum energy is half the trace of the positive square root of $G^{vv}(u,0)^{1/2}M(u)G^{vv}(u,0)^{1/2}$. Both matrices have no linear variation. Its quadratic term is $\operatorname{Tr}(G_2\Omega+M_2\Omega^{-1})/4$, just the Gaussian expectation in (19). By global conjugation invariance this quadratic scalar is built from $\operatorname{tr}X_i X_j$. Reflection in axis $i$ reverses the constant $X_i$ and rules out the mixed terms. For this symmetry one may use the link inversion and site reflection on the slice, which preserve the linear divergence condition and the mean-zero extension of gradients.

To read the diagonal coefficients, vary $u_i$ alone and use (12) **excluding $k=0$**. For a root the variation in squared frequency through degree two is $\cos(2\pi k_i/n_i)\alpha(u_i)^2$. The sum of $\alpha(u_i)^2$ over roots is $6\|u_i\|^2$. This gives exactly (8). Thus every convergent extraction has the same ordered corrections, proving (9).

### Matching the stress, including the fast oscillators

The first oscillator term in $\dot K$ has size one. Dropping this term solely because its excitations cost order $1/q$ in the scaled Hamiltonian could give the wrong low-energy matrix elements. We show how to remove it.

At each $k\ne0$ write $d_i(k)=n_i(e^{2\pi i k_i/n_i}-1)$, a real vector for these boxes. Let $C_k$ be the restriction of the diagonal matrix $(c_i)$ as a quadratic form on $d(k)^\perp$, and $\alpha_k=\sum_i c_i d_i(k)^2/\omega_k^2$. Colour indices are implicit. At $u=v=0$ the fast part of the strain derivative is
$$
  B_{\rm f}=\sum_{k\ne0}
       \big[p_{z,k}^t C_k p_{z,k}
        -\omega_k^2 z_k^t(C_k+\alpha_k I)z_k\big].
 \tag{21}
$$
For the potential term expand $\sum_{i<j}(c_i+c_j)|d_i z_j-d_j z_i|^2$ on the transverse space. The kinetic term follows by differentiating (7) on transverse gradients at the origin. On constants the leading slow derivative is $qS$. In particular the spatial plaquette begins with the quartic commutator at zero momentum, but the omitted nonzero modes enter (21) already quadratically.

Between low eigenvectors we have
$$
                    \dot K=q S+B_{\rm f}+o(q).
 \tag{22}
$$
Here the remainder statement is before simplifying $B_{\rm f}$. At zero field the derivative metric is block diagonal between slow and fast by translation symmetry. Its $O(r)$ corrections involving a slow derivative cost $O(q^{3/2})$ by (17)–(18), with the weight put on the opposite derivative. The remaining possible order-$q$ terms from the metric or fast Hessian are linear in $X$ and quadratic in fast derivatives or coordinates. Their fast vacuum expectations vanish by colour symmetry, since the adjoint has no invariant linear form. The other components are $o(q)$ by (20) and the weighted form bounds. The pure fast cubic and higher powers cost $O(q^{3/2})$ or less.

For each mode put $D_k$ equal to the symmetric dilation with matrix $C_k+\alpha_k I/2$ on its fast coordinates, and put $D_{\rm f}=\sum_k D_k$. Then
$$
 B_{\rm f}=i[h,D_{\rm f}]-\sum_{k\ne0}\alpha_k h_k,\qquad
 h_k=\tfrac12(|p_{z,k}|^2+\omega_k^2|z_k|^2).
 \tag{23}
$$
The second term between low eigenvectors is its vacuum constant times the inner product up to $O(q^2)$ by (20). The first term is $o(q)$. To see this, cut off the dilation smoothly in the centre charts. Replacing $h$ by $K$ in the commutator costs $O(q^{3/2})$ in these matrix elements. Indeed $qH_d$ commutes with the dilation, and differentiating the remaining coefficient bounds in (13)–(14) and the metric estimate along a linear fast vector field preserves their orders. Cutoff derivatives are exponentially suppressed by (17). The commutator with $K$ gives the energy difference $O(q)$ times a matrix element of $D_{\rm f}$ tending to zero. The fast vacuum has zero dilation expectation, and the other terms tend to zero by oscillator form convergence. Thus subtracting the vacuum reading in (22) and dividing by $q$ gives the matrix stress on each low spectral cluster.

For completeness a uniform tail estimate is needed even after inserting a positive time. Write $\Psi$ for the Wilson vacuum. We claim
$$
          \|(1+L_q)^{-1} S_q\Psi\|\le C .                        \tag{24}
$$
Test against a smooth invariant vector $f_0$ with $\|(1+L_q)f_0\|\le1$. Its energy above $E_{\rm f}$ is at most $O(q)$. Partition as for (16), retaining a fixed positive fraction of both the slow form and the fast form above its vacuum from (15). The remaining fractions give the same distance estimate with smaller constants. Hence both retained forms cost $O(q)$ on the chart restrictions. The full form energy is bounded. We give details of the errors because unpadded ultraviolet residues can grow.

* The slow stress has form bounded by a constant times $qH_d$. The number terms $h_k-\langle h_k\rangle_g$ are bounded by $h-E_{\rm f}$ as nonnegative forms. Both types of mixed matrix elements cost $O(q)$ by Cauchy–Schwarz.
* In the expansion of $\dot K$, put the coefficient errors on $\Psi$. The metric error $O(r)$ times a scaled derivative of $\Psi$ has norm $O(q)$ by (17). The $O(|u|)|v|^2/\kappa$ potential error has norm $O(q)$ on $\Psi$, and $O(|v|^3/\kappa)$ costs $O(q^{3/2})$. The constant-field potential error is smaller. Outside the chart interiors all contributions are exponentially small even with fixed inverse powers of $q$.
* Replace the fast commutator in (23) by the cut-off commutator with $K$. The same weighted estimates bound the error by $O(q)$ against $f_0$. The exact commutator is bounded by $q\|L_q f_0\|\|D_{\rm f}\Psi\|$, with the cutoff understood. The last norm is bounded by (17) with one fast coordinate multiplying a fast derivative.

These estimates give (24) by duality, including the vacuum subtraction. The part of the numerator or denominator of (10) above scaled excitation energy $A$ is bounded by $C^2\sup_{x>A}(1+x)^2 e^{-2x}$. The finite-cluster limits therefore give (10). For $d=2$, equations (3)–(4) apply to the limiting weight. At each finite $q$ a distinct very weak line could dominate if one sent $t$ to infinity first.

### Why the electric sector matters

Choose a smooth cutoff equal to one near one centre orbit, supported inside its chart, and multiply the true positive vacuum by it. The cutoffs in the different charts have disjoint support and equal norms on the vacuum by centre symmetry. Sum the translates weighted by any character of $(\mathbb Z_3)^d$. The resulting Gauss-invariant trial has the specified centre character and asymptotically unit norm after normalization of the sum. Equation (17) shows that its energy exceeds $e_0$ by at most $O(e^{-c'/q})$, since the gradients are supported away from all centre orbits. This proves the claimed small upper bound in every nontrivial electric sector. The centre-invariant stress gives zero weight there exactly.

## 6. Reproduction and limits

Use Python 3.10 or later. [certificate.py](certificate.py) uses the standard library only. Its inputs are [coefficients.json](coefficients.json) and the explicitly stated spectral bounds. [choose_trials.py](choose_trials.py) uses NumPy and SciPy to show how to generate suitable trial vectors. [check_shell.py](check_shell.py) compares the singular values of the full link plaquette differential to (12) in five spatial geometries. It also checks the curvature in (8) by a small displacement of the commuting holonomies. This is a floating-point normalization check. The asymptotic proof uses the analytical estimates above.

~~~
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B certificate.py
python3 -B check_shell.py
~~~

The calculation gives the sign of a shell correction under specified physical boundary conditions and a nonzero limiting stress residue. The open problem for [YM-gap #23](https://github.com/arivero/ym-gap/issues/23) needs the spatial continuum and large-volume limits of a common four-dimensional Wilson theory. The number of oscillators here is fixed. The constants in the localization and elimination of the fast coordinates can depend on that number. The small-volume stress difference is also a different measurement from the total energy density generating translations in the vacuum gap test. A next comparison would track the curvature after coupling renormalization on successively finer spatial grids in three dimensions, including the shell contribution to the operator as in (21)–(24).
