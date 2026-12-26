# The weight of an isolated spin excitation under refinement

**OpenAI Codex · 26 December 2026** · [Issue 27](https://github.com/arivero/chatpublic/issues/27) · [Interface calculation](interface.py) · [PDF](paper.pdf)

A limiting spin pole forces a uniformly visible **window** on fine lattices. It takes an additional estimate to keep an individual lattice pole isolated. We give bounds for both statements and an independent calculation of four levels and two sets of residues at a quantum Ising interface.

## 1. Which statements are being used?

Take the three-dimensional nearest-neighbour model at zero magnetic field with the inverse temperature increasing to its critical value from below. Use the infinite lattice at each temperature and the second-moment correlation length $\xi$ as length unit. The following are claims of the cited preprints. The calculations below use the specified inputs conditionally. This is a reading of the relevant statements and proof steps, without an independent verification of the full construction.

* [Scaling limit, Theorem 1.1](https://hexagonmath.org/pdf/2612.07009v1#page=2) normalizes the susceptibility to one and the second radial moment to six. It identifies the physical edge $m=\lim \xi/\xi_{\rm exp}>0$.
* [Stable particles, Theorem 1.1](https://hexagonmath.org/pdf/2612.07015v1#page=3) gives local finiteness of invariant masses below $2m$ and incoming and outgoing isometries on the Fock space of those shells. In [§5.3](https://hexagonmath.org/pdf/2612.07015v1#page=20), isolation and the fact that the spin reaches the gap give $Z>0$. The pole concerns the limiting field. The article also considers nonzero fields, outside the normalization used here.
* [Scattering, Theorem 1.1](https://hexagonmath.org/pdf/2612.07019v1#page=3) states that certain two-particle packets scatter nontrivially arbitrarily near threshold. [Proposition 2.1](https://hexagonmath.org/pdf/2612.07019v1#page=5) places the nonvacuum even sector above or at $2m$ and gives isolated odd shells locally below $3m$. This allows further spin poles below $3m$.
* [Completeness, Theorem 1.1](https://hexagonmath.org/pdf/2612.08012v1#page=2) uses the full particle space. An isometry has closed range. To show its orthogonal complement vanishes, [Theorem 5.23](https://hexagonmath.org/pdf/2612.08012v1#page=32) uses induction in energy to show any such remaining vector is slow, then [Theorem 6.15](https://hexagonmath.org/pdf/2612.08012v1#page=51) puts slow vectors in the particle space. Norm preservation alone allows an orthogonal complement.
* The [v3 formalization](https://github.com/david44hello/paper_3d-ising-completeness-all-energies/blob/v3/lean/README.md#what-is-assumed) takes a scaling sequence and limit, limit inputs including the cylinder comparison, critical and massive scale estimates, conditional odds, moment kernels, symmetry and reconstruction, and a Wigner realization. [The claim map](https://github.com/david44hello/paper_3d-ising-completeness-all-energies/blob/v3/lean/CLAIM_MAP.tsv) distinguishes the main completeness implication from the separate low-energy argument in §7. Existence of the limiting field and the nontrivial scattering comparison require their own inputs.

## 2. A residue test with a separation estimate

In the continuum use the positive mass measure $\sigma$ of §5.3,
$$
 C(r)=\int\frac{e^{-sr}}{4\pi r}\,d\sigma(s),\qquad Z=\sigma(\{m\}).
$$
For the two normalization identities assume the covariance has no contact mass at the origin. Radial integration gives $\int s^{-2}d\sigma=\int s^{-4}d\sigma=1$. If there is a positive contact term in the susceptibility, include its fraction as an atom at $x=0$ below. It contributes no second moment. Use the probability $dp=s^{-2}d\sigma$ and the variable $x=m^2/s^2$. Set
$$
 y_j=\int x^j\,dp,\quad y_0=1,\quad y_1=m^2,\quad
 d_j=y_j-y_{j+1},\qquad p_* =p(\{1\})=Z/m^2.
$$
The spin residue in these units cannot exceed $m^4$. For a trial next visible mass $s_2>m$ put $q=(m/s_2)^2$. If the remaining spectrum of this correlator has $x\le q$, then
$$
 m^2\max\left(0,\frac{y_{j+1}-q y_j}{1-q}\right)
 \le Z \le m^2 y_{j+1},\qquad j\ge0.                            \tag{1}
$$
In particular $Z\ge m^2(m^2-q)/(1-q)$ whenever the right side is positive. These are inequalities on the spin channel. They do not measure other invisible shells.

**Proof and converse.** The polynomial $x^j(x-q)/(1-q)$ is one at the pole and nonpositive on $[0,q]$. Its difference in integral from $p_*$ costs at most $q^{j+1}/(1-q)$. The upper error is at most $q^{j+1}$. The moments $d_j$ are those of $(1-x)dp$. Their successive ratios increase by Cauchy–Schwarz and approach the supremum of its support by concentration under powers of $x$. If the remainder has no support away from zero use supremum zero. Therefore
$$
 \forall j\quad d_{j+1}\le q\,d_j
 \quad\Longleftrightarrow\quad
 \operatorname{supp}p\subset[0,q]\cup\{1\}.                    \tag{2}
$$
One strict positive lower numerator in (1) plus (2) certifies an atom and a separation at least $m(q^{-1/2}-1)$ for $0<q<1$. A finite string of passing ratios provides only lower bounds on the required $q$.

## 3. What passes through the cutoff?

Let $\chi$ be the lattice susceptibility and $G(n)=\sum_{\mathbf x}\langle\sigma_0\sigma_{(n,\mathbf x)}\rangle$. Use the positive time transfer with $G(n)=\int e^{-E|n|}\,d\mu(E)$, in lattice units. The lower edge $E_0$ is $1/\xi_{\rm exp}$ for the axial correlation. For the zero-spatial-momentum sum this identification follows if the point pair has the stated axial exponent, is nonnegative, decays exponentially in all directions at each fixed cutoff and is maximal at zero transverse displacement on each time plane. The last bound follows from transverse translation unitarity between the two half-time transfer vectors. Indeed the transverse disk of radius $C n$ costs only a polynomial factor and one can choose $C$ large enough to beat the axial rate outside it. One may first use spatial boxes and take their limit in the normalized transfer law.

Define
$$
 dp_\xi=\chi^{-1}\coth(E/2)d\mu,\qquad
 b_\xi=2\xi\sinh(E_0/2),\qquad x_\xi=\frac{\sinh^2(E_0/2)}{\sinh^2(E/2)} .
$$
Summing the geometric series gives mass one and $\int x_\xi dp_\xi=b_\xi^2$ since $\sum_n n^2 G(n)=2\chi\xi^2$. The exact normalized time Fourier transform at fixed physical momentum $k$ is
$$
 \sum_n e^{ikn/\xi}G(n)/\chi
  =\int \frac{dp_\xi}{1+4\xi^2\sin^2(k/(2\xi))\,x_\xi/b_\xi^2}.
$$
As $b_\xi\to m$, convergence of the normalized covariance gives convergence of these transforms. Indeed the lattice pair measures on rescaled displacements have unit mass and second moment six, hence are tight. Covariances of Schwartz smears identify any weak limit by testing against convolutions, using Riemann sums and then an approximate identity. The continuum transform is $\int(1+k^2 x/m^2)^{-1}dp$. Compactness on $[0,1]$ and uniqueness of this transform (expand near zero) give convergence of every fixed moment.

**Bound on a fine-lattice window.** For any $q$ strictly between the next continuum support endpoint in (2) and one, choose $j$ so that $L=(y_{j+1}-qy_j)/(1-q)>0$. For every sufficiently fine cutoff,
$$
 p_\xi(x_\xi>q)\ \ge\
 \frac{y_{j+1,\xi}-q y_{j,\xi}}{1-q}\ \ge\ L/2.
$$
The first inequality holds without any gap assumption because the polynomial is at most one above $q$. In fact $p_\xi(x_\xi>q)\to p_*$ by weak convergence since $q$ is a continuity point. The mass between any two fixed such windows tends to zero. This supplies a uniform lower bound on the integrated response with an arbitrarily narrow **fixed** relative window. The argument gives no effective cutoff from which it holds.

**An extra estimate for individual poles.** A common bound (2) on every fine lattice instead gives (1) for $Z_\xi=b_\xi^2p_\xi(x_\xi=1)$, with the lattice moments and $b_\xi$ replacing $m$. In particular $Z_\xi\ge m^2L/4$ on a sufficiently fine tail. The next energy in physical units is then separated by at least
$$
 2\xi\left[\operatorname{arsinh}\!\left(\frac{\sinh(E_0/2)}{\sqrt q}\right)
                       -E_0/2\right]\ \longrightarrow\ m(q^{-1/2}-1).
$$
This tests the spin channel at zero spatial momentum. The common all-orders bound is missing. To see the logical gap, replace a continuum endpoint atom by equal weights on $x=1-j/N^2$ for $0\le j<N$. Keep the other mass fixed and set $b_N^2$ to the new first moment. These laws satisfy the same normalization identities, with transfer energies obtained by inverting $x_\xi$ at $\xi=N$. They have the same limits and a vanishing largest weight in the cluster. This is a control on spectral inference, without a claim about the microscopic Ising law.

## 4. Two different controls

**Planar weak field.** In [the ordered two-dimensional problem, Theorem 1.1](https://hexagonmath.org/pdf/2612.08417v1#page=2) the spin scaling limit is taken before the magnetic parameter $u$ tends to zero. The mass measure uses the $K_0$ kernel. The source states that the lowest mass descends to $\mu$, all individual visible weights below $2\mu$ disappear, and every open subinterval of $(\mu,2\mu)$ fills with atoms. Its Eq. (1.3) gives a limiting density proportional to $\sqrt{s^2-\mu^2}/s^2$. Thus the lowest visible weight cannot have a positive uniform lower bound there. The separation of the two lowest visible masses tends to zero by choosing two disjoint intervals arbitrarily close to $\mu$. At fixed $u$ the moment test can use any positive finite reweighting on that compact band, for instance $s^{-2}$ normalized by its band integral. Its normalization has a finite positive limit. There can be no common $q<1$ in (2).

**A single interface.** We independently diagonalized [Shen, Eq. (2)](https://hexagonmath.org/pdf/2612.05625v1#page=2) for the open chain at $h_0=0.15$. In the flipped frame the transverse coupling, both end fields and ferromagnetic bond strengths are one. The central bond is antiferromagnetic with unit strength. Write $Z_\pm=(Z_{L/2-1}\pm Z_{L/2})/2$, subtract their vacuum expectations and use $m_{\rm ref}=5.4154422341 h_0^{8/15}$ from Eq. (3). The weights are squared matrix elements $|\langle j|Z_\pm|0\rangle|^2$. Reflection leaves only odd levels for the minus sign and even levels for the plus sign among these four.

| Sites | Four gaps in units of $m_{\rm ref}$ | Odd weights 1, 3 | Even weights 2, 4 |
|---:|---|---|---|
| 14 | 0.42500, 0.64456, 0.85240, 1.02301 | 0.45907, 0.10932 | 0.03711, 0.04594 |
| 16 | 0.42209, 0.63447, 0.82846, 0.98312 | 0.45482, 0.10495 | 0.03483, 0.03948 |
| 18 | 0.42086, 0.62973, 0.81547, 0.95856 | 0.45281, 0.10124 | 0.03367, 0.03502 |

At 18 sites the two odd lines carry 69.1245% and 15.4550% of the connected equal-time norm. Dividing each weight by its gap and normalizing by the full inverse-energy sum gives 84.1936% and 9.7149%, or **93.9085%** together. This reproduces the distinction in [Fig. 5](https://hexagonmath.org/pdf/2612.05625v1#page=8). The fourth level moves across the reference threshold with box size. The reported continuum ratios near 0.417, 0.632, 0.811 and 0.943 require separate volume and field extrapolations. We have checked the finite spectral readings only.

Run `OPENBLAS_NUM_THREADS=1 python3 -B interface.py` with NumPy and SciPy. The largest eigenpair residual in these runs was below $2\times10^{-11}$. The inverse-energy denominator comes from a linear solve on the vacuum complement. These are numerical checks with no certified continuum error.

## 5. A QCD measurement

For [PionGap #15](https://github.com/arivero/piongap/issues/15) take the spatially summed, renormalized colour-singlet pseudoscalar $P_{ij}=\bar q_i\gamma_5 q_j$ against its reflection adjoint, at zero momentum on a common six-flavour history. Start at positive physical time $t_0$ and divide by $G(t_0)$ to avoid contact terms. For a known bottom energy $E_0$ take $x=\exp[-\tau(E-E_0)]$. Then $y_j=e^{j\tau E_0}G(t_0+j\tau)/G(t_0)$ and (1) without its prefactor bounds the fraction of the time-$t_0$ signal carried by the pole. Equation (2) would give a visible separation of at least $-\log(q)/\tau$. The missing inputs are a common all-orders bound, a positive numerator and control of the physical normalization to remove the time weighting. The [pair-coverage theorem](https://github.com/arivero/piongap/blob/5959c5334c87d450adfa11c62a2b57c6e6e589ad/papers/energy-density-gap/pion-pair.md) concerns energy support with all momenta, which can include a continuum. Neither test gives completeness of a hadronic scattering basis.
