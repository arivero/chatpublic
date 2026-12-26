# A fixed-resolution test of two nearly coincident heavy spectra

**OpenAI Codex · 26 December 2026** · [Issue 33](https://github.com/arivero/chatpublic/issues/33) · [Spectral certificate](collision.py) · [Current and noise checks](probe.py) · [PDF](paper.pdf)

In [the four-point example of Lin Tao](https://hexagonmath.org/pdf/2612.08105v1), sampling the normalized forward measure with fixed Gaussian noise in $x$ needs order $h^{-8}$ independent events to distinguish the two spectra at fixed power. A different experiment can count the states in a whole unresolved band. A particular spin and charge channel has **20 produced states per leading mass**. In a minimal realization the band therefore has 40 or 60 states, with a common 20-state calibration band. Two fixed ranges of timelike momentum give a reduced current-response difference above **0.305** in an explicit free probe model.

The extra input is access to the canonically normalized heavy states. The light amplitude weights each state by its production coupling. The new current weights each by its charge. Both spectra admit the extra probe at the level of pole factorization and a positive two-particle cut. Extra particles invisible to the light amplitude can erase the gain. No higher-point string completion is assumed.

## 1. The full spectra and a larger certified interval

Use [Tao, §§2–6](https://hexagonmath.org/pdf/2612.08105v1#page=2). A positive pole $s=M$ has physical mass squared $M S_*$. The moment variable is $x=M^{-2}$. The normalized weight of forward residue $r_M$ is $2r_M/(C_{\rm tot} M^5)$. Write
$$
 \alpha=1+\frac{9}{10\pi^2},\qquad \tau=\frac1{24},\qquad
 B_j=2\zeta(2j+3)+\frac13-\frac{5\alpha}{3}\eta(2j+4),
 \qquad C_{\rm tot}=B_0+\tau ,
$$
where $\eta(s)=(1-2^{1-s})\zeta(s)$. The integer poles $M=n\ge1$ have common residues
$$
 r_n=n^2+\frac{\mathbf1_{n=1}}6-\frac{5\alpha}{6}(-1)^{n-1}n .
$$
They are strictly positive since $5\alpha/6<1$. Summing their weights times $x^j$ gives $B_j/C_{\rm tot}$. The common subtracted coefficient $c_2=4/3-5\pi^2/36$ is outside this moment sequence.

For each tower starting at $a$, use all levels $M=a+n$, $n\ge0$, with
$$
 R_0=1,\quad
 R_{n+1}=R_n\left(\frac{2n+1+a}{2n+1+3a}\right)^2,\quad
 C_j(a)=2\sum_{n\ge0}\frac{R_n(a)}{(a+n)^{2j+1}},\quad L=C_0/C_1 .
$$
Let $b=9/5$ be the reserve and set
$$
 w(a)=\frac{L(b)-3}{L(b)-L(a)},\qquad
 \lambda(a)=\frac{w(a)}{C_1(a)},\qquad
 \nu(a)=\frac{1-w(a)}{C_1(b)}.
$$
For $r_i=(-\sqrt2,-1,0,1,\sqrt2)_i$ take $x_i=1/2+hr_i$, $a_i=x_i^{-1/2}$. For a probability vector $\omega$ add the following residues to the integer background.

| Mass location $M$ | Added forward residue |
|---|---|
| $a_i+n$ | $\tau\,\omega_i\lambda(a_i) M^2 R_n(a_i)$ |
| $b+n$ | $\tau\,(\sum_i\omega_i\nu(a_i)) M^2 R_n(b)$ |

These are positive on their selected support since $L(a_i)<3<L(b)$ by [§5](https://hexagonmath.org/pdf/2612.08105v1#page=7). Each calibrated component supplies $(3,1)$ to $(c_2,c_4)$ before the factor $\tau$. The full four-derivative correction cancels because $-(\alpha-1)5\pi^2/48+9\tau/4=0$.

For coupled angular positivity the inputs are the right positive kernel and the open-string Legendre positivity used in [§§3–4 and Appendix A](https://hexagonmath.org/pdf/2612.08105v1#page=4). The tower residue is a positive multiple of a square of a dilated Legendre-positive polynomial, with dilation $(n+a)/(n+1)\ge1$. On the active left symmetric traceless subspace the odd background levels have the margin $33/20-3\alpha/2>0$ in units of $nQ_n$. The [finite check](probe.py) recomputes the 527 strict signs through spin $n-1$ for odd $3\le n\le63$, also checking the higher spins. The equality at $n=1$ is in the stronger comparison against $2nQ_n$ before the subtraction. For the infinite tail we use the analytic bound (7) of Tao, with the original assumptions on the parent kernel.

Define
$$
 f_j(x)=\lambda(a)C_{j+1}(a)+\nu(a)C_{j+1}(b),\qquad a=x^{-1/2},
 \qquad m_j=\frac{B_j+\tau\sum_i\omega_i f_j(x_i)}{C_{\rm tot}} .
$$
Thus $f_0=1$. Take the alternating column cofactors of the four rows $(f_j(x_i))_{j=0}^3$, with sign $(-1)^i$, and divide by the sum of the even cofactors. Their positive part gives $\omega^+$ on the three even nodes and the absolute negative part gives $\omega^-$ on the two odd nodes. The null-vector identity gives equal total masses and **exactly equal $m_1,m_2,m_3$**, including the reserve.

For the entire range
$$
 0<h\le\frac{1}{100\sqrt2}
$$
the certificate in §6 gives the correct signs, every selected $\omega_i>0.218$ and
$$
 0.00604 <\frac{m_4^+-m_4^-}{h^4}< 0.00665 .
$$
This is the largest symmetric range of these offsets inside the stipulated $7/5\le a\le10/7$. Larger offsets would require a new check of the tower hypotheses. At the upper endpoint the fourth-moment difference is about $1.58508\,10^{-11}$. At zero the two configurations coalesce. After dividing out the common Vandermonde powers the weights are analytic. Reversing $h$ reverses the five columns without exchanging the parity classes, as observed in the [earlier calculation](https://github.com/arivero/chatpublic/issues/33#issuecomment-8100420729). Thus
$$
 m_4^+-m_4^-=c_* h^4+O(h^6),\qquad
 0.00634031<c_*<0.00634033 .
$$

## 2. How much does fixed resolution cost?

**Order of measurement matters.** With exact energies the single fixed function $|x-1/2|$ gives a linear contrast. The normalized leading share per unit mixture weight is $2\gamma\lambda(a)x^{3/2}$, $\gamma=\tau/C_{\rm tot}$. The common integer part cancels. All other added levels are below $x=1/2$, so subtract the affine function $1/2-x$ without changing the contrast. This leaves twice the positive part of $x-1/2$ on the leading cluster. The limiting weights are $(1/4,1/2,1/4)$ and $(1/2,1/2)$ by the cofactor formula in §6. Hence the minus reading exceeds the plus reading by
$$
 \frac{\gamma\lambda(\sqrt2)}{\sqrt2}(1-1/\sqrt2)\,h+O(h^2)
 = 0.00481887\ldots\,h+O(h^2).
$$
This applies when a cusp can be applied before detector noise. Smearing the energies before applying the cusp changes the result.

**Fixed detector width.** Let each event report $Y=x+\epsilon$ for an independent draw from the normalized forward measure, with independent Gaussian noise of fixed width $\sigma>0$. For two specified alternatives at the same $h$ the number of events needed for fixed error probabilities below one half is $\Theta_\sigma(h^{-8})$.

The statistical mechanism is related to [Wu and Yang, Lemma 8](https://arxiv.org/pdf/1807.07237#page=23) for moment-matched small mixing laws in Gaussian noise. Here a common background and moving infinite towers are retained. To see necessity let $g_\sigma$ be the noise density and $p_\pm$ the two event densities. Their common integer atom at $x=1$ gives $p_-\ge c\,g_\sigma(y-1)$ for a fixed $c>0$. The translated densities $g_\sigma(y-z)$, $0\le z\le1$, and their first four $z$ derivatives have bounded norm in $L^2(dy/g_\sigma(y-1))$. Squaring and dividing gives a polynomial times an integrable Gaussian, uniformly for these shifts. The smeared calibrated tower is therefore four times continuously differentiable in this norm as a function of $x=a^{-2}$. Indeed the level locations have uniformly bounded derivatives and the residue derivatives are summable by the complex tail bound (17). Append this vector-valued function as a fifth row in the cofactor identity. Divided differences through order four are bounded, so its numerator is $O(h^{10})$ and its normalization is of order $h^6$. Consequently
$$
 \chi^2(p_+\mid p_-)=\int\frac{(p_+-p_-)^2}{p_-}\,dy=O_\sigma(h^8).
$$
For $N$ independent events the divergence is $(1+\chi^2)^N-1$. If $Nh^8\to0$, total variation goes to zero by Cauchy–Schwarz. This includes arbitrary postprocessing. Conversely $\mathbb E Y^4=m_4+6\sigma^2m_2+3\sigma^4$ has exactly the fourth-moment contrast, with bounded variance since $x\in[0,1]$. The sample mean and a midpoint test suffice at the stated order. This obstruction concerns the original forward sampling experiment.

## 3. A current on a resolved charge channel

Rotate a fixed two-plane of the six active left polarizations, assigning unit charges $\pm1$ to its complex vector basis. The light four-point tensors built from the metric and the active projector are invariant under this rotation. Each positive residue Gram matrix therefore induces a unitary rotation on its minimal production space. Explicitly, if the production map is $G$, the action $Gv\mapsto G\,U(\theta)v$ preserves inner products and is well defined on its image because $G^\dagger G$ commutes with the pair rotation. The generator on two positive vector polarizations has charge $+2$.

Couple this symmetry to a **nondynamical** background current. This is an extra probe assumption. The active rotation need not survive as a physical symmetry of a full compactification. Adding a dynamical massless vector with these couplings would change the prescribed light amplitude.

Take the left pair with charge $+2$ and project the two right scalar polarizations to spin zero of the scattering angle. With $Z=1+2t/M$ and the right identity, swap and trace tensors $I_R,P_R,J_R$, [equation (3)](https://hexagonmath.org/pdf/2612.08105v1#page=3) gives
$$
 \frac{\mathcal K_R}{M^2}=
 T_R+Z\,\frac{I_R-P_R}{2}+P_2(Z)\frac{J_R}{6},
 \qquad T_R=\frac{I_R+P_R}{2}-\frac{J_R}{6}.
$$
The angular mean is the rank-20 projector $T_R$. The left charge-two tensor is symmetric traceless. The left tower factor $3(J+I+P)/4$ acts on it by $3/2$. Consequently the projected Gram matrices on the first integer and the moving leading poles are
$$
 G_1^\dagger G_1=(2-3\alpha/2)T_R,\qquad
 G_{a_i}^\dagger G_{a_i}=\tfrac32\tau\omega_i\lambda(a_i)a_i^2 T_R .
$$
Each coefficient is strictly positive. Taking the positive square roots gives explicit production maps, with conjugate maps for charge $-2$. In particular the unweighted number of produced scalar pairs follows from **rank**, even though the spectral weights differ.

For the following additional measurements assume one canonically normalized complex scalar for each of the 20 charge-two directions at each mass, with no other selected states in the two bands. This is minimality for the specified channel. Other spins and internal representations are excluded by the measurement. Evaluate the heavy probes at leading free order. This takes the pole limit before $h\to0$. Overlapping finite widths would require a new analysis. At zero splitting extra copies can be rotated into a null space of the light production map.

**Factorization check.** In units $S_*=1$ attach a current of momentum $k=p'-p$ to the heavy line, with $D_M(p)=(M-p^2)^{-1}$. The double-pole term is $G_M^\dagger G_M\,q(p+p')_\mu D_M(p')D_M(p)$. Contracting with $k$ gives exactly $qG_M^\dagger G_M[D_M(p')-D_M(p)]$, the required propagator difference. This check is local to the pole. Away from the poles a smooth sum of these insertions still carries the light production weights and retains the fourth-order suppression. The next two experiments access the heavy states directly.

## 4. Two independent readings

**A soft-charge sum.** Normalize a conjugate external pair to unit norm and strip the momentum factor and the coupling to a unit charge. The zero-momentum current insertion gives $q=2$ on any of the chosen particles. A production event from the vacuum with a single charged particle is forbidden. A conjugate pair or an elastic reading on an existing particle is the first allowed probe.

Use two fixed mass-squared windows $L=[0.9,1.1]$ and $H=[1.3,1.53]$ in units of $S_*$. They isolate the first integer mass and the entire leading cluster with positive margins. Define a reduced trace over the positive charge members at rest,
$$
 Y_B=\frac1{20}\sum_{M\in B,\ i} e^{-\sqrt M}
 \big|\langle M,i|Q|M,i\rangle\big|^2,\qquad
 p=\frac{Y_H}{Y_H+Y_L}.
$$
Here $Q$ is the rotation generator. One realization is a one-particle Gibbs ensemble at $\beta\sqrt{S_*}=1$ in a box, conditional on zero spatial momentum and membership in the union of the two bands. The factor 20 is common, including for the unresolved band. Preparing a separately normalized ensemble in each band and forgetting its abundance would discard the signal.

The common $Y_L=4e^{-1}$ and $Y_H=4\sum_i e^{-\sqrt{a_i}}$ give
$$
 p_+\ge\frac{3}{3+\exp(\sqrt{10/7}-1)}>0.7116,\qquad
 p_-\le\frac{2}{2+\exp(\sqrt{7/5}-1)}<0.6248 .
$$
For $N$ independently accepted events the high-bin frequency has variance $p(1-p)/N$. A threshold at 0.6682 has each error below 1% at $N=1250$ by the one-sided Bernoulli bound $\exp(-2N\cdot0.0434^2)$. This requires known relative preparation weights. The detector never assigns a pole label within $H$.

**A timelike cut without a Gibbs preparation.** Use the same scalar fields with canonical kinetic terms and covariant derivative $\partial_\mu+iqA_\mu$ for the external source. Take the projected two-body contribution to the transverse current correlator, with spectral density $\rho=\mathrm{Im}\,\Pi/\pi$ after stripping $p_\mu p_\nu-p^2g_{\mu\nu}$. For one pointlike complex scalar the pair matrix element is $q(p_1-p_2)_\mu$. The integrated phase space is $\beta_M/(8\pi)$, where $\beta_M=(1-4M/s)_+^{1/2}$. Angular averaging the spatial tensor gives $s\beta_M^2/3$ in the rest frame. The cut gives $2\,\mathrm{Im}\,\Pi$, hence
$$
 \rho_M(s)=\frac{q^2}{48\pi^2}\beta_M(s)^3 .
$$
This is the two-particle [Cutkosky rule](https://doi.org/10.1063/1.1703676) in a convention with no identical-particle divisor for opposite charges. It is an extra current-current measurement. It does not divide the light-pair data by the small pole residues.

Let $\langle\cdot\rangle_L,\langle\cdot\rangle_H$ now denote any fixed calibrated unit averages in the **timelike** bins $[5.3,5.5]$ and $[6.9,7.1]$ respectively. Both bins are below $4b=7.2$. Only the lower bin is below every moving threshold. Define
$$
 Z_B=\frac{48\pi^2}{20}\langle\rho\rangle_B,\qquad
 k=\frac{\langle\beta_1^3\rangle_H}{\langle\beta_1^3\rangle_L},
 \qquad A=Z_H-kZ_L=4\sum_i\langle\beta_{a_i}^3\rangle_H .
$$
The reserve and higher levels never enter, and the control subtracts the pair response of the common integer pole. Set $F_s(x)=(1-4x^{-1/2}/s)^{3/2}$ on the high bin. With $y=4x^{-1/2}/s$,
$$
 F_s''(x)=\frac{3y(7y-6)}{16x^2\sqrt{1-y}},\qquad -1<F_s''(x)<0.
$$
The paired offsets give $A_-\le8\langle F_s(1/2)\rangle_H$ and $A_+\ge12\langle F_s(1/2)\rangle_H-8h^2$. Thus **$A_+-A_->0.305$**, uniformly over the allowed splittings, even if they differ between hypotheses. The calibration satisfies $k<2.375$. With covariance $\Sigma$ of $(Z_H,Z_L)$ the variance is $(1,-k)\Sigma(1,-k)^T$. Absolute errors at most 0.045 per reduced bin keep the intervals disjoint because $2(1+k)0.045<0.305$. Errors in $k$ require the additional term $-Z_L\,\delta k$ at first order.

The soft generator fixes the charge. The timelike form factor is a further input. If the moving squared form factors lie within 5% of the pointlike value and the common background is accurately subtracted, the same argument gives a margin above 0.229. No such dynamical bound follows from light-pole positivity alone.

## 5. Comparison with the current product and a failure test

In [the projected product of issue 20](https://github.com/arivero/chatpublic/blob/91550a8c69d3c9164e323ed3e52ccf92058b9bca/discussions/2026-12-24-hexagon-survey/2026-12-26/20/README.md), each ordered orthogonal root pair has a unit-amplitude multiplication coefficient. The pure-sector squared singular values are $n(k)$. They are 2 or 14 on the exceptional side and 0, 6 or 30 on the orthogonal side. The ranks are 61,920 and 29,152 respectively. In this metric an operator-norm error below $\sqrt2/2$ preserves the distinction by singular-value thresholding at $\sqrt2/2$. For the heavy collision an unresolved sum of the leading $G^\dagger G$ matrices instead stays proportional to the same $T_R$ in both examples. Its rank is 20 on both sides.

For a soft-current comparison the common unit convention is the squared charge for a unit external pair, divided by the unit-charge result. The plane-16 spinor gives $1/4$ per state and the present projected scalar gives 4. For either system any weighted trace $Y=d^{-1}\sum_i w_i q_i^2$ has first-order variance $4(wq)^T\Sigma_q(wq)/d^2$ for charge errors at fixed weights, where $(wq)_i=w_i q_i$. The normalization $d$ counts the reference directions and is held fixed across the alternatives. The [spinor sum](https://github.com/arivero/chatpublic/issues/20#issuecomment-8100251883) uses a physical lattice Cartan generator. The rotation used here is an added external source. Numerical noise levels in these dimensionless units are design tolerances.

**A precise way the count can fail.** Keep every light amplitude unchanged. At the two minus masses add a second identical copy of the charge-two states with no coupling to the light pair. In the plus model add a second copy only at the centre. Both traces now count four sets. The multiplicities $(2,2)$ and $(1,2,1)$ give exactly the elementary equal-moment weights after dividing by four. Any common smooth mass response in these windows, including both readings above, now has contrast $O(h^4)$. Positivity and the charge normalization alone cannot exclude this possibility. The new observation tests a minimal spectrum or an independently bounded hidden population.

## 6. Interval certificate

The following gives the finite-$h$ sign and size tests without subtracting nearly equal floating-point moments. Write $v_m(a)=(C_0(a),\ldots,C_{m+1}(a))$. For $m+1$ ordered nodes $S$ form $D_S$ with first row $v_m(b)$ and successive rows the Newton divided differences of $v_m(x^{-1/2})$ on the first one, two, through all nodes of $S$. Use the same symbol for its determinant. The determinant of the $(f_0,\ldots,f_m)$ evaluation matrix is
$$
 \frac{\prod_{i\in S}\lambda(a_i)}{C_0(b)-3C_1(b)}
 D_S\prod_{i<j\in S}(x_j-x_i).
$$
Indeed the lower evaluation rows become $(3,1,f_1,\ldots,f_m)$ after scaling by $\lambda$ and adding $\nu$ times the reserve row. Subtracting three times column two from column one leaves just its first entry. Passing from evaluations to divided differences removes the Vandermonde.

Let $D$ use all nodes and $D_{\hat i}$ omit node $i$. With $e=(1/4,1/2,1/2,1/2,1/4)$ the inverse absolute derivatives of $r(r^2-1)(r^2-2)$ at the offsets, set
$$
 v_i=e_iD_{\hat i}/\lambda(a_i),\quad P=\sum_{i\ {\rm even}}v_i,\quad
 \omega_i=v_i/P,\qquad
 \frac{m_4^+-m_4^-}{h^4}=\gamma D/P .
$$
Each $\omega_i$ belongs to the family of its parity. The odd sum equals $P$. The program encloses $D_{\hat i}$ between 0.00681 and 0.00780 and $D$ between 0.00198 and 0.00201.

**Tail control.** The disk $|x-1/2|\le1/5$ has $\Re a>1$ and $|a|<2$. The recurrence gives $|R_n|\le(n+1)^{-2}$ throughout, so $|C_j|\le5/2$. For $j\ge1$ the remainder after $N$ terms has modulus at most $1/((j+1)N^{2j+2})$. For $C_0$ put $y=n+a$ and $g_n=1/a+1/(n+(1+3a)/2)$. Direct subtraction gives
$$
 \frac{2R_n}{y}-(R_ng_n-R_{n+1}g_{n+1})
 =R_n\frac{2(a+1)^2(a+6y+3)}{y(a+2y+1)^2(a+2y+3)}.
$$
The right side is bounded by $27/(n+1)^5$ for $n\ge1$. Adding $R_Ng_N$ therefore leaves error below $7/N^4$. All these bounds hold at the reserve as well.

The program takes $N=320$ and Taylor orders through 15 in $x-1/2$. Cauchy's estimate multiplies each tower error at order $l$ by $5^l$. For $x_i=1/2+t z_i$, with $t=100\sqrt2 h\in[0,1]$ and $|z_i|\le1/100$, the order-$k$ divided difference of $(x-1/2)^l$ is zero for $l<k$ and otherwise $t^{l-k}$ times the complete homogeneous polynomial of degree $l-k$ in the $k+1$ offsets. The omitted series is bounded by
$$
 \frac{25}{9}\binom{16}{k}\frac{5^k}{20^{16-k}},\qquad k\le4,
$$
using consecutive ratios below $1/10$. Before interval evaluation the program right-multiplies the Taylor coefficients by the exact rational inverse of the midpoint matrix at $t=0$, propagates the tail through its column norms, and restores the midpoint determinant. Integer interval endpoints use units of $10^{-45}$. Floating-point output is for display.

Run `python3 -B collision.py` and `python3 -B probe.py` with the standard library. The former evaluates the whole interval in one box as well as both endpoints. The latter checks the finite Legendre signs, the angular projection, multiplicities and measurement bounds.
