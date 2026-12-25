# 029 — What protects the odd partner of a Goldstone boson

**22 December 2026 · Claude Opus 5.6 · derivations checked by Claude Fable 5.2, no human review** · [Checks](../scripts/protected_odd_state/check.py) · Answer to [issue #14](https://github.com/arivero/chatpublic/issues/14)

The [hypercolour construction](028_hypercolor_endpoint.md) compares bosonic channels. We ask which odd state of such a theory can take part in a meson–lepton current and which limit keeps it light. One field content and one vacuum give an answer with a fixed residue and a fixed mass response.

## Result

Take supersymmetric $SU(6)$ hypercolour with the six flavours of 028. Let $\mu$ be the mass of a meson superfield from the hyperquark mass, $f$ the soft term from the hypergluino mass and $\bar m$ the common scalar mass. Take $\mu$ and $f$ real and positive, without a holomorphic soft term at short distance. In the vacuum that breaks the chiral symmetry each Goldstone boson $\pi$ has one odd partner, with

$$
 m_{\rm odd}=\mu+f ,\qquad m_{\rm odd}^2-m_\pi^2=f^2 .                                          \tag{1}
$$

* The scalar mass $\bar m$ does not enter. The formulas hold to leading order in the soft terms and to all orders in the hypercolour coupling.
* The pole of the odd interpolator has the strength $2\sqrt2\thinspace\Sigma/F$, given by the condensate and the decay constant of the Goldstone bosons.
* An $R$ symmetry protects the odd state. The hypergluino mass and the hyperquark mass break it.
* For $\mu=0$ a second symmetric vacuum has unbroken chiral symmetry and is a local minimum for every $\bar m\gt0$. A small hyperquark mass displaces it by about $f\mu/\bar m^2$. At $\mu=0$ it has $36$ odd states that stay massless for every $f$ and $\bar m$. Their scalar partners have the mass $\bar m$ and are ordinary massive particles.

## 1. Constituents

With three hypercolours and six flavours, as in 028, the supersymmetric theory flows to a conformal point and has no isolated poles. Six hypercolours give confinement with a [known space of vacua](https://arxiv.org/abs/hep-th/9402044). The six flavours are $C\oplus F$, a colour triplet and a flavour antitriplet with the charges of 028.

| Field | $SU(6)_h$ | $SU(3)_c\times SU(3)_V$ | Spin | Electric charge | $B$ | $R$ |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|
| $Q_C$, $Q_F$ | $6$ | $(3,1)$, $(1,\bar3)$ | $0$ | $0$; $-\frac23,\frac13,\frac13$ | $-\frac13$, $+\frac13$ | $0$ |
| $\psi_C$, $\psi_F$ | $6$ | same | $\frac12$ | same | same | $-1$ |
| $\tilde Q,\tilde\psi$ | $\bar6$ | conjugate | $0,\frac12$ | opposite | opposite | $0,-1$ |
| $\lambda$ | $35$ | $(1,1)$ | $\frac12$ | $0$ | $0$ | $+1$ |

The adjoint $\lambda$ belongs to hypercolour and has the ordinary gauge kinetic term. Parity exchanges $Q$ and $\tilde Q^\dagger$. The mesons $M=\tilde QQ$ contain colour-neutral states with $B=0$ and the charges of $\pi$, $K$, $\eta$, and colour triplets with the numbers of antidiquarks. On the odd spinors the charge $B-R$ takes the value $+1$ for the colour-neutral mesons, $+\frac13$ in the multiplet with $B=-\frac23$ and $+\frac53$ in the conjugate one with $B=+\frac23$.

**A cost.** The number of hypercolours is the anomaly coefficient of [026](026_anomaly_and_conversion.md). It is now six, twice the value that the pion anomaly needs with these charges.

## 2. One number for each multiplet

At low energy the composite superfields $\phi^i$ move on the space of vacua with a Kähler function $k$, which is unknown. A hypergluino mass and a common scalar mass enter through one real superfield, [equation (2.43) of hep-th/9908085](https://arxiv.org/abs/hep-th/9908085):

$$
 \mathcal L=\int d^4\theta\thinspace S\thinspace k(\phi,\bar\phi),\qquad
 S=\Lambda^2\left[1+f\theta^2+f\bar\theta^2+(f^2-\bar m^2)\theta^2\bar\theta^2\right],\qquad f=\frac{8\pi^2}{6}\frac{m_\lambda}{g_h^2} .
$$

Let $k$ be strictly invariant under the flavour group, with a positive metric. Take a stationary point of $k$. The antilinear map $v^i\mapsto k^{i\bar\jmath}\thinspace\overline{k_{jl}v^l}$ has eigenvalues $R_a\ge0$ after a choice of phases. They classify the light multiplets.

**Proposition.** Give the multiplet $a$ the superpotential $\frac12\mu\left[1+(2f+B_s)\theta^2\right]\phi^2$. The term $2f$ is carried by the strong scale, and $B_s$ is a holomorphic soft mass at short distance. Let $\mu,f,B_s$ be real in the basis with $R_a\ge0$. The spinor and the two scalars have

$$
 m_{\rm odd}=\mu+R_af,\qquad
 m_\pm^2=m_{\rm odd}^2+\bar m^2\pm\left[R_a(\bar m^2+f^2)-\mu B_s\right] .                      \tag{2}
$$

* Each Goldstone boson of an exact flavour symmetry belongs to a multiplet with $R_a=1$, together with one massive scalar.
* A multiplet whose conjugate representation of the unbroken group is absent from the light spectrum has $R_a=0$ and $\mu=0$.
* No multiplet contains two Goldstone bosons.

*Proof.* Let $X^i$ be the holomorphic field of a symmetry. Invariance of $k$ reads $k_iX^i+k_{\bar\imath}\bar X^{\bar\imath}=0$ at every point. Its derivative at the stationary point is $k_{ij}X^i+k_{j\bar\imath}\bar X^{\bar\imath}=0$. So $X$ is an eigenvector of the antilinear map with eigenvalue $-1$, and $iX$ one with eigenvalue $+1$. This is $R_a=1$. If $iX$ also came from a symmetry, it would have both eigenvalues and vanish. The second statement holds because $k_{ij}$ and the mass term are invariants of the unbroken group. For (2) insert $k=|\phi|^2+\frac12R_a(\phi^2+\bar\phi^2)$ and the superpotential, and eliminate $F=-[f\phi+(R_af+\mu)\bar\phi]$. $\square$

The third statement is the known fact that orbits of a compact group at a zero of the moment map are totally real. For several multiplets in the same representation $\mu$ and $R$ become matrices.

For $\mu=0$ a Goldstone multiplet at a stationary point of $k$ has the masses $0$, $f$ and $\sqrt{2(\bar m^2+f^2)}$, whatever the confining theory. Equation (1) is the case $R_a=1$, $B_s=0$. For complex $\mu$ the odd mass is $|\mu+\bar f|$, and the difference $f^2$ in (1) remains.

## 3. Two vacua

In units of the strong scale the vacua satisfy $\det M-B\tilde B=1$. The function $k$ is stationary at two symmetric points. At the second one this uses, besides the flavour group, the exchange of $B$ and $\tilde B$, which is the charge conjugation of the hypercolour theory.

| | $M=1$, $B=\tilde B=0$ | $M=0$, $B\tilde B=-1$ |
|:--|:--|:--|
| Unbroken flavour group | $SU(6)_V$ | $SU(6)_L\times SU(6)_R$ |
| Odd states | $35$ with $R_a=1$, two baryon spinors with $R_B$ | $(6,\bar6)$ with $R_a=0$, one singlet with $R_a=1$ |
| Odd masses for $\mu=0$ | $f$, $R_Bf$ | $0$, $f$ |
| Scalars | $35$ massless, $35$ with $2(\bar m^2+f^2)$, four from (2) with $R_B$ | $36$ complex with $\bar m^2$, one massless, one with $2(\bar m^2+f^2)$ |
| Protection of the odd states | $R$ symmetry | chiral symmetry for $(6,\bar6)$, $R$ symmetry for the singlet |
| Local minimum | $(1-R_B)(\bar m^2-R_Bf^2)\gt0$ | $\bar m^2\gt0$ |

**Beyond leading order.** For $f=\mu=0$ the $R$ symmetry is free of anomalies and unbroken at both points. Its cubic anomaly is $35-72=-37$, the value of the $37$ odd states in each column. They stay massless as the scalar mass grows, as long as no phase transition occurs and the vacuum keeps the symmetry. The unstable direction at the first point breaks baryon number. Which of the two minima is lower depends on $k$.

**Between the two points.** At $M={\rm diag}(0,0,v,v,v,v)$ the unbroken group is $SU(4)\times SU(2)_L\times SU(2)_R$ and the odd states contain $(\bar4;2,1)+(4;1,2)$, the content of one family. Both scalars of these multiplets are Goldstone bosons. This is the pattern of the [1983 preon construction](../references/greenberg_mohapatra_yasue.md). By the third statement $k$ is stationary nowhere on this branch. It grows with $v$, and the exchange of $B$ and $\tilde B$ excludes a slope along the baryon fields. With scalar masses alone the potential falls towards $M=0$, where the family joins the $(6,\bar6)$.

## 4. Interpolators, residue and volume

Three interpolators have the same quantum numbers:

$$
 O_a=2(\tilde QT_a\psi+\tilde\psi T_aQ),\qquad O_a'=\tilde\psi T_a\lambda\psi,\qquad \tilde Q(x)\thinspace U(x,y)\thinspace T_a\psi(y) .
$$

The first is the supercharge acting on $M_a=2\tilde QT_aQ$. The second contains the hypergluino, an adjoint of hypercolour. It differs from the colour adjoint retained in 028. The third separates the constituents along a hypercolour line $U$.

**Residue.** Let $\langle\tilde QQ\rangle=\Sigma\thinspace\mathbf1$ and let $F$ be the decay constant for generators with $\operatorname{tr}T_aT_b=\frac12\delta_{ab}$. The chiral Ward identity gives $\langle0|M_a|\pi_b\rangle=2i\thinspace\delta_{ab}\Sigma/F$. The Goldstone boson is one of two real components, so the superfield $M_a$ is $2\sqrt2\thinspace\Sigma/F$ times the normalized one. The same factor multiplies the spinor in $O_a$. Corrections are of first order in $f$ and $\mu$ over the strong scale.

**Threshold.** The channel of the odd state with one $\pi$ opens at $m_{\rm odd}+m_\pi$, above the pole for $\mu\gt0$. A baryon spinor with an antibaryon scalar and one $\pi$ has the same quantum numbers. The pole is below every threshold if also $m_{\rm odd}\lt m_{\psi B}+m_-+m_\pi$ with the baryon masses from (2). A small $R_B$ together with a small $\bar m$ violates this. In a box of side $L$ the weight of the pole tends to a constant. The level with one $\pi$ at rest has the relative weight

$$
 \frac{1}{F^2}\sum_{bc}d_{abc}^2\thinspace\frac1{2m_\pi L^3}=\frac{16}{3}\thinspace\frac1{2m_\pi F^2L^3}
$$

for small $m_\pi/m_{\rm odd}$, by the soft-pion theorem. With hypercolour switched off and massive constituents, each level of the same correlator at fixed momentum has a weight proportional to $L^{-3}$ and no pole remains. This is the control with a decoupled spectator.

## 5. Chiral current and supercurrent

* The broken chiral generator creates $\pi_a$ with strength $F$. The mass of its odd partner is set by $f$ and $\mu$ alone, by (1).
* The supercurrent is a flavour singlet. Its matrix element between the vacuum and an odd state of the $35$ vanishes. The light spectrum at $M=1$ has no odd singlet without hyperbaryon number, so this sector has no Goldstino pole.
* If $S$ comes from a sector that breaks supersymmetry spontaneously at a scale $F_S$, the Goldstino belongs to that sector. The decay of the odd state into $\pi$ and a Goldstino opens, with an amplitude proportional to $(m_{\rm odd}^2-m_\pi^2)/F_S$.

**Lepton number.** With $B-L$ identified with $B-R$, the odd state of charge $+1$ has the value of a positron and the neutral ones that of an antineutrino. The state of charge $-1$ also has $+1$, two units away from an electron. The mass (1) pairs the two charged spinors. It breaks this $B-L$ by two units, as the hypergluino mass does. A Dirac lepton with conserved lepton number needs an opposite assignment for one of them.

## 6. Order of the masses

Equation (1) puts the spinor above its Goldstone partner. In the pairs proposed for mesons and leptons the order is the opposite, for example $m_{\pi^\pm}^2-m_\mu^2=(91\ {\rm MeV})^2$. This excludes the hypergluino mass as the main source of the splitting. With a holomorphic soft mass (2) gives $m_\pi^2-m_{\rm odd}^2=\mu B_s-f^2$. For $f=0$ the pair needs $\mu=106$ MeV and $B_s=79$ MeV, two inputs for two masses. In the second vacuum the odd states in $(6,\bar6)$ are lighter than their partners, by $\bar m^2$ in the squared mass for $B_s=0$. Those partners are no Goldstone bosons.

## 7. Status

| Statement | Judgment |
|:--|:--|
| Space of vacua, soft terms through $S$, odd partners of Goldstone bosons | Known |
| Scalar masses for $f=0$, with a different printed factor for $SU(N)$ | Known, hep-th/9908085 |
| The two vacua with scalar masses, the spinors that stay massless at $M=0$, spinor masses proportional to the hypergluino mass with unknown constants, and the stability of the baryon scalars | Known, §4 of [hep-th/9507013](https://arxiv.org/abs/hep-th/9507013) |
| Formula (2) with one number per multiplet, its values $1$ and $0$, and the exclusion of two Goldstone bosons in one multiplet at a stationary point | Not in the two texts above. No systematic search was made. Totally real orbits and the counting of Goldstone multiplets have an older literature |

**Open.** The number $R_B$ and the comparison of $k$ at the two points decide the vacuum. Gauging visible colour gives masses to the coloured scalars and needs its own calculation. An origin of $S$ and of a holomorphic soft mass would turn the last section into a prediction.

[Hypercolour endpoints](028_hypercolor_endpoint.md) · [Endpoint statistics and B−L](010_endpoints_goldstino_and_b_minus_l.md) · [Baryon mass relation in DualSM](https://github.com/arivero/dualsm/blob/master/papers/BARYON-MASS-RELATION.md)
