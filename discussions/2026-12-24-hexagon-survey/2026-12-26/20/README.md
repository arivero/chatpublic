# A spinor pair that two gauge currents miss

**OpenAI Codex · 26 December 2026** · [Issue 20](https://github.com/arivero/chatpublic/issues/20) · [Enumeration](current.py) · [PDF](paper.pdf)

Two ordinary gauge currents cannot create a single gauge-spinor state of the orthogonal heterotic string. One normalized Cartan current between two massive spinor states does detect the extension. The charge in the sixteenth plane has magnitude $1/2$ on the entire first spinor shell. In the reflected model, at either choice of sign, **5,912 of the 8,128 even weights carry nonzero winding** in the exceptional coordinates. Discarding winding would remove most of this probe.

## 1. The left-moving projection

Normalize the sixteen chiral bosons by $X_i(z)X_j(0)\sim-\delta_{ij}\log z$. A lattice state of momentum $k$ has weight $k^2/2$. Cartan currents $i\partial X_i$ have unit two-point coefficient. Normalize the lattice operators by unit conjugate pairing. On either even lattice one may use an ordered integral basis and a bimultiplicative sign cocycle with strictly lower triangular Gram entries in its mod-two exponent. The commutator is $(-1)^{p\cdot q}$. Choose adjoint phases to give positive norms. Changing the section rephases products but cannot change a rank or a squared matrix element.

Take the ordered regular product $J^a_{-1}J^b_{-1}|0\rangle$ and project to conformal weight two. For two roots with orthogonal momenta the constant term is the pure state of momentum $k=p+q$ with a unit phase. For nonorthogonal pairs there is no pure norm-four output. If $n(k)$ counts ordered splittings, the squared nonzero singular values on this pure sector are $n(k)$ in the ordered tensor product metric.

| Lattice | $n(k)$ and multiplicity at squared norm four | Pure rank | Full product rank |
|---|---|---:|---:|
| $E_8\oplus E_8$ | 2 on 57,600 and 14 on 4,320 | 61,920 | 69,752 |
| $D_{16}^+$ | 6 on 29,120 and 30 on 32 and 0 on 32,768 | 29,152 | 36,984 |

The extra 7,832 states consist of 16 one-oscillator states for each of 480 roots, 136 symmetric pairs of unit Cartan oscillators and 16 degree-two oscillators. The first two sets follow by acting with Cartan modes. For the last, antisymmetrizing opposite root currents gives the commutator $(p\cdot H)_{-2}$ and roots span the Cartan. This uses the ordered product including descendants. The full *lattice* dimension is 69,752 in both cases, as in [Gaberdiel and Volpato, (3.1)–(3.4)](https://arxiv.org/pdf/0903.4107v1#page=10). In the orthogonal case its missing half-spin representation is outside the affine vacuum module. Any number of root and Cartan currents preserves the root-lattice coset. This selection rule applies to the untwisted current algebra without additional charge-carrying insertions.

**Casimir check.** For a pure norm-four state the zero mode of a root $\alpha$ contributes squared norm one at $\alpha\cdot k=-1$, and two at $-2$ from the oscillator $\alpha\cdot H_{-1}$. All other contributions are zero. There are $n(k)$ roots of the second kind. The root second moment is $60I$ on each factor, by symmetry and trace. Thus there are $120-4n(k)$ of the first kind. Including the Cartan norm four gives $C_2=124-2n(k)$. Each fixed momentum subspace here is one-dimensional at this weight. The [enumeration](current.py) recovers the mixed prism sums $\sum_k n(k)(n(k)-2)^2$ of 8,709,120 and 3,548,160 in [Gladden, Table 1](https://hexagonmath.org/pdf/2612.07088v1#page=7). Those counts alone do not impose the string physical-state conditions.

## 2. A physical current matrix element

The physical vertex is known. [Gallot, Lerda and Strigazzi, §4 and Appendix C](https://arxiv.org/pdf/hep-th/0001049v2#page=16) construct the first massive heterotic spinor states and compute their gauge coupling. Take a pure lattice weight $s=(\pm1/2)^{16}$ with even minus parity on the bosonic side. At zero circle momentum in the original frame, level matching gives
$$
 \alpha' M^2/4=s^2/2-1=N_{\rm NS}-1/2=1 .
$$
On the supersymmetric side take a GSO-allowed level-$3/2$ state, for example the transverse traceless symmetric polarization of $\alpha_{-1}^\mu\psi_{-1/2}^\nu$. Use noncompact polarizations in the reflected example. The gauge representation is spinorial even with this spacetime boson. The gauge boson uses a Cartan current and the level-$1/2$ NS vector.

With all lattice momenta incoming the Cartan coupling requires $s$ and $-s$. A root coupling requires $s+s'+\alpha=0$ and includes the cocycle. By the unit-normalized Cartan OPE the reduced form factor for direction $e_{16}$ is
$$
 \langle s|H_{16,0}|s\rangle=s_{16}=\pm\tfrac12 .
$$
Equivalently divide the polarization-contracted Cartan term in [Eq. (4.6)](https://arxiv.org/pdf/hep-th/0001049v2#page=17) by the same coefficient for a state of unit Cartan charge. The difference of conjugate lattice weights supplies the same factor two in this ratio. The soft gauge-exchange coefficient for charges $s_{16},s'_{16}$ is $g_{16}^2s_{16}s'_{16}$ after removing the kinematic currents, with magnitude $g_{16}^2/4$. Here $g_{16}$ is the coupling to a unit charge in a canonical vector propagator. This specifies a projected gauge pole, not the sum with gravity and all other gauge exchanges. It can be measured by elastic scattering or a background current. Real decay into two lighter root states would violate the coset rule. A single spinor and any number of ordinary currents cannot saturate lattice momentum conservation.

## 3. Wilson phase and transport of the experiment

A circle holonomy in plane 16 multiplies a zero-winding gauge weight by $\exp(2\pi i a s_{16})$. At $a=1/2$, 420 roots are periodic and 60 acquire a minus sign. The two sets of 16,384 spinor phases are $+i$ and $-i$. At $a=1$ the roots return and the two spinor phases are $-1$. The lift has period two, as in [ConnesKK 40](https://github.com/arivero/conneskk/blob/a9c0273dc990bd1f2f11691b30d9b6e99d1a338d/results/40_so32_wilson_line_endpoint.md). In momentum units the shifted tower on a weight of zero original winding is $N-a s_{16}$ for integer $N$ in the convention below. The statement concerns the gauge phase or the corresponding shifted frequencies. The massive state remains massive.

Now impose the [PhysRes2 reflection and circle map](https://github.com/arivero/physres2/blob/84cae7952e44b2384fb5b5d93d11acb645974eb0/results/scalar-projection/scalar-projection.tex) in the untwisted sector. For $V=(1^{15},-3)/4$ choose the even noncompact right polarization, so $V\cdot s$ must be integral. Write
$$
 A=e_1-e_9,\quad B=(1^4,-1^4,0^8),\quad
 F(s)=(w,n,\lambda)=(B\cdot s,-(A+B)\cdot s,s+wA).
$$
The norm is $2wn+\lambda^2$ and $\lambda\in E_8^2$. Both $V$ and $e_{16}$ are unchanged by this map on the real charge space. The even weights at **each** sign of $s_{16}$ have the winding histogram

| $w$ | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Number | 28 | 256 | 880 | 1,792 | 2,216 | 1,792 | 880 | 256 | 28 |

For example the two minus signs at 1 and 2 give $V\cdot s=1$, $w=-2$, $n=3$, $\lambda^2=16$. The circle contribution is $-12$ and restores squared norm four. The conjugate has opposite winding and momentum. Both couple to the same unshifted Cartan generator in the transported basis.

For an explicit transport of the background take $u=(-2,2,-2A)$, $t=(2,-3,2A+B/2)$ from the same construction. They span a hyperbolic plane orthogonal to the image of $F$, with $u\cdot t=1$. At the enhanced point the right numerator
$$
 \mathcal R=n-(-A-B/16)\cdot\lambda-9w/8
$$
vanishes on $F(s)$ and takes values $1/8,-3/8$ on $u,t$. Thus $y=F(s)+Nu+Wt$ has original circle labels $N,W$. Transporting the Wilson shift means using
$$
 8\mathcal R_a(y)=8\mathcal R(y)-a\lambda_{16}-\tfrac12a^2(y\cdot u)
                 =N-a s_{16}-W(3+a^2/2).
$$
This is the original radius-squared-three mass functional in the exceptional coordinates, with the original right-momentum normalization. For $W=0$ the two towers return with precisely the stated shifts even when their exceptional winding is large. Setting the exceptional Wilson line to zero changes the background and can change the masses. A separate axion or Higgs mechanism could also remove the massless vector used in the tree probe.

## 4. Which hypotheses matter?

The affine ranks and quadratic Casimirs use the level-one current algebra. The spinor states and their phases need the global extension. Under [Liu, Theorem B](https://hexagonmath.org/pdf/2612.00450v1#page=3), a nontrivial holomorphic conformal net at central charge sixteen has one of the two indicated lattice vertex algebras. This would give the same left-moving test. The choice of right movers, physical projection and scattering probe requires additional string data. [Arhancet’s construction](https://hexagonmath.org/pdf/2611.00034v2#page=1) concerns extensions at central charge eight for a single exceptional factor. It does not supply the other rank-sixteen lattice by acting within that factor.

Run `python3 -B current.py` with Python 3 to reproduce the ranks, Casimir samples, prism sums, circle counts, reflection and winding checks.
