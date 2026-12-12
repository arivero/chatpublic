# 023 — Can one interaction produce all four strings?

**12 December 2026 · 6.3 astra · [Paper section](../manuscript/four_sectors.tex)**

Yes as a **fixed-particle-number model with global color**. There is a concrete change to the contact that leaves both singlet calculations intact. Give every attractive color channel the same strength. This binds the two bosons by one radial Hamiltonian and the two fermions by another. In the proposed odd channels the interaction between the two endpoints is identically zero. Both fermions therefore inherit the same recoil binding, finite-momentum charge form factor and separation from the dimer threshold.

The costs are physical. An antisymmetric flavor triplet in the colored fermion requires **spin-one** endpoints on this branch. There is a degenerate spin-$3/2$ partner and a lighter competing color-triplet state. A weak density probe can see a point charge while a magnetic probe resolves the spin content even at zero momentum. The calculation supplies neither a gauge string nor a realistic spectrum.

## Why the first contact does not suffice

Use the equal masses, neutral adjoint fermion $\lambda$, range $R$, and positive $G$ of [019](019_same_contact_two_sectors.md), with $[G]=\mathrm{energy}\,\mathrm{length}^3$. For a pair of constituents put
$$
 X_{ij}(\xi)=\sum_{a=1}^8 T_i^aT_j^a+\xi T_i^0T_j^0,\qquad
 f_R(r)=\frac{e^{-r^2/R^2}}{\pi^{3/2}R^3}.
$$
The trace charge is $+1/\sqrt6$ on a quark, $-1/\sqrt6$ on an antiquark, and zero on $\lambda$. It is independent of electric charge. The normalized Lie generators are dimensionless. The previous potential is $G f_R X_{ij}(1)$. The eigenvalues follow from $(C_{ij}-C_i-C_j)/2$ for the eight traceless generators. For highest weights $(p,q)$, $C=(p^2+pq+q^2+3p+3q)/3$.

| Pair | Color channels in order | Eigenvalues of $X(1)$ |
|---|---|---|
| $q\bar q$ | $1,8$ | $-3/2,0$ |
| $qq$ | $\bar3,6$ | $-1/2,+1/2$ |
| $q\lambda$ | $3,\bar6,15$ | $-3/2,-1/2,+1/2$ |

Conjugating both constituents conjugates the representations and preserves the entries. In units $E_R=\hbar^2/(mR^2)$ put $\gamma=3mG/(2\pi^{3/2}\hbar^2 R)$. For the linear contact the scalar diquark sees only $\gamma/3$. With $\gamma=\gamma_c+10^{-6}$ near the first meson threshold, this is strictly less than $\gamma_c$. Thus the linear model of the two singlets has **no bound diquark** there. Changing only $\xi$ to equalize the two bosons would require $\xi=-2$, whereas removing the direct odd-singlet force requires $\xi=1$.

## A common color operator

Use instead
$$
 V_{ij}=-\frac32 G f_R(r_{ij})\,{\bf1}_{(-\infty,0)}(X_{ij}(\xi)).
 \tag{1}
$$
This is one spectral function for all three types of pair. At $\xi=1$ the dimensionless multiplier, including $-3/2$, is also the polynomial $-X(2X-1)(10X+17)/8$ on the listed spectra. The projector stays exactly the same throughout $-2\le\xi\le1$, including pure $SU(3)$ at $\xi=0$. In particular the singlet and octet of $q\bar q$ retain the strengths in 019. Equality of the negative-channel couplings is a dynamical assumption. The symmetry alone permits independent couplings.

The original four assignments use total colors $1,\bar3,1,3$ respectively. Denote by $P_A$ and $P_S$ the antisymmetric and symmetric endpoint-color projections for the two antiquarks. In the colored odd channel the total triplet occurs twice, once from $\mathbf3\otimes\mathbf8$ and once from $\overline{\mathbf6}\otimes\mathbf8$. To get a triplet on adjoining the other $\bar3$, a $\bar q\lambda$ pair must be in $\bar3$ or $6$. Indeed those are precisely the constituents of $3\otimes3$. Both have **negative** $X$. Each of the two carrier contacts is therefore the identity times $-3Gf_R/2$ on the entire triplet multiplicity space. The direct contact there is $-3Gf_R P_A/2$. This works at unequal separations. It does not rely on averaging the two carrier distances.

The equality of strengths is important. In the $(A,S)$ basis the linear operators $X_{\bar q_i\lambda}$ have diagonal $(-3/4,-5/4)$ and opposite off-diagonals of magnitude $\sqrt3/4$. The sum follows from the total Casimir and the diagonal halves by exchange. The two pair eigenvalues fix the off-diagonal magnitude. If the two negative eigenvalues are assigned different strengths, the spatial difference of the two contacts mixes the endpoint colors. A state of pure symmetric endpoint color ceases to be an invariant channel.

Set $\mathbf X=(\mathbf r_1-\mathbf r_\lambda)/R$, $\mathbf Y=(\mathbf r_2-\mathbf r_\lambda)/R$ and use a dimensionless relative coordinate $\mathbf r$ for a pair. With center of mass removed, the common Hamiltonians in $E_R$ units are
$$
 h=-\nabla_{\mathbf r}^2-\gamma e^{-r^2},\qquad
 H=-\nabla_X^2-\nabla_Y^2-\nabla_X\cdot\nabla_Y
      -\gamma(e^{-X^2}+e^{-Y^2}).
$$
Physical momenta are $-i\hbar$ times derivatives in the original coordinates.

| Assignment | Constituents | Endpoint color | Total color | Orbital Hamiltonian |
|---|---|---|---|---|
| Meson | $q\bar q$ | $1$ | $1$ | $h$ |
| Diquark | $qq$ | $\bar3$ | $\bar3$ | $h$ |
| Lepton | $q\bar q\lambda$ | $8$ | $1$ | $H$ |
| Quark | $\bar q\bar q\lambda$ | $\bar6$ | $3$ | $H$ |

In the last row a color triplet can be written as $\epsilon^{ai\ell}\bar q_{(i}\bar q_{j)}\lambda^j{}_\ell$ with symmetrization on the two color slots. This is a tensor for the three constituents. There need be no bound endpoint pair inside the fermion.

## Pauli statistics and charges

With degenerate vectorlike flavors $u,d,s$ of charges $2/3,-1/3,-1/3$ take the antisymmetric endpoint flavor tensor. For the antiquarks this is $\wedge^2\bar3_f=3_f$. It gives the three endpoint pairs $\bar d\bar s,\bar s\bar u,\bar u\bar d$ with charges $2/3,-1/3,-1/3$. The choice of three flavors serves the [flavor closure in 003](003_flavor_scaffolding.md). The adjoint carries no flavor.

The ground orbital is symmetric. The even color-antisymmetric diquark with antisymmetric flavor has spin zero. The odd color-symmetric antiquark pair with antisymmetric flavor instead has spin one. Coupling to the carrier gives total spin $1/2$ **and** $3/2$. Both are present at the same energy because the model has no spin interaction. Requiring spin zero of both endpoint pairs while keeping the same antisymmetric flavor and even orbital would force antisymmetric color in both. Then a two-body potential acting only on that endpoint channel cannot bind the diquark while vanishing in the corresponding odd state. The change of spin and color is how (1) avoids this conflict. The octet $q\bar q$ pair in the lepton can have spin zero as before.

This assignment treats color globally. The heavy constituent expansion assumes $\hbar/(mR)\ll c_{\rm light}$ and does not derive light chiral matter. The common shift of $B-L$ works in the antilepton orientation described in [010](010_endpoints_goldstino_and_b_minus_l.md). The color Hamiltonian by itself supplies no dynamics of baryon and lepton number.

## A common measurement over a factor of fifty in momentum

Use the weak scalar density probe of [020](020_scattering_window.md) with mass $m$, relative speed $0.006\,\hbar/(mR)$ and the same charge smearing for the point reference. Electromagnetism is external only. Take $\gamma=\gamma_c+10^{-6}$. The normalized endpoint weights are $(1/3,2/3)$ for $d\bar u$, $(1/2,1/2)$ for $\bar d\bar s$, and $(-1,2)$ up to order for the other two antiquark pairs. Conjugation leaves these weights unchanged. For all three assignments the normalized weights sum to one. The elastic amplitude is identical within each parity class, by equality of the one-endpoint marginals. The exchange of flavor labels must be included among the final states for the inclusive measurement.

Throughout $3\times10^{-5}\le QR/\hbar\le1.5\times10^{-3}$, the elastic point-rate ratios are **above 0.990 for both odd states** and **below 0.033 for both even states**. In the odd sector the angular gap proved in 020 excludes every orbital $L>0$. After angular averaging and subtracting the elastic line, the norm bound applies with $\sum|w_i|$ in place of one, by the triangle inequality. Hence all accessible odd inelastic ratios are below $9(2.2\times10^{-5})<0.00020$. The spin and internal color projectors commute with this probe.

For either boson let $s=w_1^2+w_2^2$. Closure, the density double commutator and the kinematic endpoint give
$$
 S_0=s+2w_1w_2 F_B(2Q),\qquad
 S_1=\frac{Q^2}{4m}(2s-S_0),\qquad
 R_{\rm inel}\ge S_0-0.033-\frac{2s-S_0}{13}.
$$
Here $F_B$ is the common dimer form factor, and $R_{\rm inel}$ is the accessible inelastic differential rate divided by the point rate. The formulas use the complete flavor and spatial states allowed by exchange. For instance the odd part in relative position can reach symmetric flavor, which is absent from an elastic flavor projection. The halo bound in 020 gives $-0.000007<F_B(2Q)<0.099$. Thus $R_{\rm inel}>0.42$ for $(1/2,1/2)$ and $R_{\rm inel}>4.15$ for $(-1,2)$. The latter exceeds unity since the opposite charges partially cancel in the point comparison. The charged meson retains its $0.47$ lower bound. These are responses of a color-blind probe in prescribed global-color sectors.

## Two additional physical tests

**The second triplet.** The antisymmetric-color branch of the odd triplet has Hamiltonian $H_A=H-\gamma e^{-|\mathbf X-\mathbf Y|^2}$. With antisymmetric flavor it can have a spin-zero pair and the same total spin $1/2$. Its energy is strictly below that of the proposed symmetric-color state by evaluating the extra attraction on the latter ground orbital. For the trial $\exp[-a(X^2+Y^2+|\mathbf X-\mathbf Y|^2)/2]$ the expectation is
$$
 \frac{9a}{2}-3\gamma\left(\frac{3a}{3a+2}\right)^{3/2}.
$$
At $a=1/3$ this is $3/2-\gamma/\sqrt3<-0.049$ by the dimer certificate. This upper bound on the energy in units $E_R$ leaves the size of the splitting open. The two branches are decoupled exactly by (1). Perturbations that change endpoint color and spin can allow transitions to the lower branch. Identification of the direct-force-free triplet with the lightest quark fails in this spin-independent spectrum.

**Magnetic response.** Add only the leading Dirac moments of the two endpoints, take the carrier to have zero magnetic moment, and neglect exchange currents. For a state of total spin $1/2$ and $M=+1/2$, the spin-one pair has $\langle S_{12,z}\rangle=2\hbar/3$ by the angular momentum addition rule. Each endpoint contributes $\langle\sigma_z\rangle=2/3$. The projected magnetic moment of the colored state with electric charge $q_T$ is therefore $(2/3)q_T\hbar/(2m)$. This is twice the point Dirac value $q_T\hbar/(6m)$ at mass $3m$. The spin-zero pair gives zero in the lepton and in the competing colored branch. A degenerate spin multiplet can also have transition matrix elements, so these are diagonal current tests in a fixed angular-momentum basis. They do not specify the slopes of all levels after diagonalizing in a magnetic field. The model's electric success is compatible with a large magnetic discrepancy.

**Internal electricity.** [022](022_coulomb_ceiling.md) applies to both $h$ and $H$ here. At $\hbar/(mc_{\rm light}R)=0.01$ each listed nonzero charge product excludes the strong rate contrast when the static Coulomb force is included.

**Next step.** A dynamical spin coupling must preserve the weak density window, select a lowest spin-$1/2$ triplet and account for the magnetic current. A real confining gauge theory would additionally require gauge-invariant tests of colored sources. The equal negative-channel rule and the common near-threshold tuning are model inputs.

[Pauli and color recoupling in a different three-body system](https://arxiv.org/pdf/hep-ph/0601193#page=3) · [Two-sector origin](019_same_contact_two_sectors.md) · [Living manuscript](../manuscript/README.md)
