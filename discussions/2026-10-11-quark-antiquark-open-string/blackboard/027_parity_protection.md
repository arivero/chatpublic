# 027 — Parity, conversion and a protected zero mass

**12 December 2026 · 6.3 astra · [Paper v0.24](../manuscript/parity_protection.tex)**

[026](026_anomaly_and_conversion.md) predicts three scalar pole vertices. With definite intrinsic parities, a scalar transition requires the emitted field's parity to equal the product of those of the two matter fields. If the two quark transitions emit the same parity multiplet, the singlet and octet have equal intrinsic parities. The scalar transition between them cannot emit a pseudoscalar pion. There is also no automorphism of the asymmetric bulk algebra that exchanges flavor inside a simple left $SU(6)$ with the independent right flavor ideal.

A parity-invariant alternative has both vector and axial conversion currents. Its two widths are identical for massless emission even though one pole measures a mass sum and the other measures a difference. A separate exact global symmetry can forbid all fermion bilinear masses. Neither symmetry is derived from the [contact spin interaction](024_spin_selection.md).

## Geometry and the price of retaining the eighteen

Use equal bulk actions for $SU(6)_L\times SU(6)_R$ and break to $H_V=S(U(3)_C\times U(3)_F)$ diagonally at the infrared end. Parity exchanges the two bulk groups. The 53 coordinates consist of 35 axial pseudoscalars, including the flavor octet and the complex nine $D_-$, and 18 real vector-broken scalars forming a second complex nine $D_+$. An unbroken full $SU(6)_V$ would remove this second nine and require complete representations of the larger group.

Write $u_L,u_R$ for the ultraviolet Wilson matrices modulo common right multiplication by $H_V$. The level $-3$ Wess–Zumino–Witten term of $U=u_Lu_R^\dagger$ is parity invariant since $U\to U^\dagger$ and the spacetime orientation reverses. It still gives physical level $+3$ on conjugate flavor. The additional pure vector displacements have $U=1$.

Use $x^0=c_{\rm light}t_{\rm phys}$ and $S/\hbar$ as in 026. For $u_{L,R}=\exp[i(\Pi_+\pm\Pi_-)/f]$ to linear order, a real axial or broken vector generator has residue $f$ with
$$
 f^2=\frac{4\ell}{g_5^2(z_1^2-z_0^2)},\qquad [g_5^2]={\rm length},\qquad
 F_\pi=\hbar c_{\rm light} f .
$$
Each side contributes equally to the two kinetic terms. A complex matrix unit has residue $\sqrt2 f$.

A complete linear eighteen of the doubled group with both the desired triplet and octet is unavailable. The six and fifteen and their conjugates lack a flavor octet, and a product nontrivial on both factors starts at 36. We retain the eighteen as nonlinear matter transforming under $H_V$.

Transport from the common infrared end to $z$ with $w_s(z)$ for each side $s=L,R$. Under a bulk transformation $w_s\mapsto g_s(z)w_s h^\dagger$ with common $h(x)\in H_V$. Define
$$
 B_{s,\mu}=w_s^\dagger(A_{s,\mu}+i\partial_\mu)w_s,\qquad
 V_\mu=(B_{L,\mu}+B_{R,\mu})/2,\qquad A_\mu=(B_{L,\mu}-B_{R,\mu})/2 .
$$
The block diagonal part $V_H$ is a connection and $V_D,A$ are homogeneous tensors. Use two spinors $\Psi_j\mapsto h\Psi_j h_F^\dagger$ with the opposite bulk masses $\pm\hbar/(\ell c_{\rm light})$ and full zero-mode conditions of [025](025_warped_flavor.md#a-full-representation-removes-the-light-mirror-tower). The radial derivative is covariant since $h$ is independent of $z$. With fifth kinetic operator $-\gamma^5\partial_z$ in mostly-minus signature choose
$$
 \Psi_1\mapsto\gamma^0\gamma^5\Psi_2,\qquad
 \Psi_2\mapsto-\gamma^0\gamma^5\Psi_1
$$
at the reflected point. This squares to one, preserves the radial kinetic term, reverses the signed masses and gives ordinary parity on the zero-mode Dirac field.

Use minimal coupling to $V_H$ and add to each four-dimensional Dirac kinetic operator
$$
 \gamma^\mu[V_{D,\mu}+s_j A_{D,\mu}+s_j\mathcal T(A_{\pi,\mu})],
 \qquad s_1=-1,\quad s_2=+1.
$$
The first two matrices act on the six rows. For the flavor octet source choose
$$
 \mathcal T(A_\pi)=\sqrt{2/3}\,A_\pi^a
 \big(|8,a\rangle\langle1|+|1\rangle\langle8,a|\big).
$$
This is the singlet–octet part of the previous anticommutator. The normalization, and setting diagonal axial terms to zero, are inputs permitted by the unbroken symmetry. With one axial insertion between distinct blocks and two block-preserving unbroken sources the fermion triangle has zero trace. The three-copy pion normalization still comes from the added anomalous sector.

The sign $s_j$ gives $\gamma^\mu\gamma^5$ on the zero modes. The same Dirichlet radial average gives $C_\rho=\rho/(\rho+1)$ for both off-diagonal currents and $\sqrt{2/3}\,C_\rho$ for the singlet–octet current. The electric profile and vector resonance test remain those of 025. The calculation uses Wilson lines along the interval and is local in four dimensions. A minimal local five-dimensional matter representation with these properties remains open.

## A pole test that distinguishes the two parities

Put $k^\mu=(p_i-p_f)^\mu/\hbar$, $M_i=m_i c_{\rm light}^2$. The axial current bracket is now
$$
 \gamma^\mu\gamma^5+\frac{(M_i+M_f)k^\mu}{\hbar c_{\rm light}\, k^2}\gamma^5 .
$$
Its divergence vanishes by the on-shell Dirac equations. Thus with $c_8=1$ for an off-diagonal octet entry, $c_1=1/\sqrt3$ for the singlet, the reduced scalar and pseudoscalar vertices in a fixed phase convention satisfy
$$
 \begin{aligned}
 g_{qr}^{+}&=\frac{C_\rho c_r}{\sqrt2 F_\pi}(M_q-M_r),&
 g_{qr}^{-}&=\frac{C_\rho c_r}{\sqrt2 F_\pi}(M_q+M_r),\qquad r=8,1,\\
 g_{18\pi}^{-}&=\sqrt{2/3}\,C_\rho\frac{M_1+M_8}{F_\pi}\\
 &=\frac{g_{q8}^{-}-g_{q8}^{+}}{\sqrt3}+g_{q1}^{-}-g_{q1}^{+}.
 \end{aligned}
$$
The pseudoscalar vertices multiply $i\gamma^5$. At equal nonzero masses they survive although the decays close. At zero emitted mass the scalar and pseudoscalar spin traces give $(M_q+M_r)^2$ and $(M_q-M_r)^2$. When $M_q>M_r$ this yields
$$
 \Gamma_r^+=\Gamma_r^-=
 \frac{C_\rho^2 S_r M_q^3}{32\pi F_\pi^2}
 \left(1-\frac{M_r^2}{M_q^2}\right)^3,\qquad (S_8,S_1)=(8/3,1/3).
$$
The partial widths have energy units with inverse times $\Gamma_r^\pm/\hbar$. Their sum recovers 026. At equal nonzero emitted rest energy $M_D$, if explicit breaking shifts only the phase space and spin traces at this order, the ratio becomes
$$
 \frac{\Gamma_r^-}{\Gamma_r^+}=
 \frac{(M_q+M_r)^2[(M_q-M_r)^2-M_D^2]}
      {(M_q-M_r)^2[(M_q+M_r)^2-M_D^2]} .
$$
The pseudoscalar has the extra threshold suppression for $M_r>0$. These predictions require both channels open, the specified equal source coefficients, small masses and momenta relative to the first resonance, and global color. Gauge-invariant hadronic production needs additional matching.

## Zero mass and anomalies

Impose a global axial $\mathbb Z_3$ by $\Psi_1\mapsto\omega\Psi_1,\ \Psi_2\mapsto\omega^{-1}\Psi_2$, $\omega=e^{2\pi i/3}$, with invariant Wilson fields. Parity conjugates the generator to its inverse. Each current remains invariant. The bilinear $\bar\chi_L\chi_R$ has charge one modulo three. Fermion-number-violating single-chirality bilinears are also charged. The new symmetry therefore forbids these masses if unbroken. A small coefficient of charge $-1$ on the Dirac bilinear plus its conjugate permits small masses and block splittings. Their ratios are independent inputs.

Take genuine rank-three bundles $C,F$ of $H_V$ with $c_1(C)+c_1(F)=0$, and an independent vector-number line $N$. Put $E=(C\oplus F)\otimes F^*$. The left-handed Weyls are $EN$ and its conjugate, both axial charge one. With $n=c_1(N)$,
$$
 \operatorname{ch}_2(EN)=3\operatorname{ch}_2(C)+9\operatorname{ch}_2(F)
               -6n\,c_1(F)+9n^2.
$$
The phase under the generator in a continuous background is given by twice the spin Dirac index of $EN$. On a closed spin four-manifold the integrated degree-four characters are integral. The gravitational contribution is $18\int\widehat A_4$. The index is therefore divisible by three even on $H_V$ bundles not lifting to separate special-unitary and trace factors. For a pure untwisted spin $\mathbb Z_3$ background the linear and cubic charge sums of the 36 Weyls are 36, passing the mod-three and mod-nine tests in [Hsieh, Eq. (1.2)](https://arxiv.org/pdf/1808.02881#page=3).

### Simultaneous backgrounds

An auxiliary continuous extension removes an ambiguity left by the separate checks. Embed the axial transformation in $U(1)_A$ with a singlet scalar of charge 3. Add four heavy Weyl pairs, each a bundle and its conjugate with axial charges $(-3,-3)$:
$$
 C N,\quad F N^{-1},\quad F,\quad F .
$$
Their mixed axial term is $-6$ times the sum of their $\operatorname{ch}_2$'s, exactly cancelling $2\operatorname{ch}_2(EN)$. The axial-squared times vector terms cancel within each pair. The linear and cubic axial sums are now $-36,-612$. Add neutral pairs of axial charges $(1,2)$ twice, $(0,3)$ six times and $(6,6)$ once. These supply $36,612$. Integral powers of the charge-three scalar or its conjugate give masses to all extra fields. Pairing the unequal-charge copies in opposite orders permits parity. The heavy spectrum is an existence test for the symmetry.

There is also no remaining degree-five spin bordism obstruction for $K=H_V\times U(1)_N\times U(1)_A$. Indeed $BH_V$ is the circle bundle over $BU(3)^2$ with Euler class $c_1(C)+c_1(F)$. The Gysin sequence gives the polynomial ring modulo that primitive relation. Thus $H^*(BK,\mathbb Z)$ is free in even degrees and zero in odd degrees. In the spin Atiyah–Hirzebruch spectral sequence only $H_4(BK,\mathbb Z_2)$ can contribute in total degree five. The outgoing $d_2$ is dual to $\mathrm{Sq}^2$ on the three degree-two generators, removing the duals of their squares. The incoming $d_2$ from integral degree six uses reduction and the dual of $\mathrm{Sq}^2$. The mixed products $xy$ of distinct degree-two generators go to $x^2y+xy^2$ and each second Chern class to $c_1c_2+c_3$ in its bundle. These five independent images modulo two lift integrally. Thus the remaining duals are hit. [Davighi, Gripaios and Lohitsiri, Eqs. (3.15) and (4.32)](https://arxiv.org/pdf/1910.11277#page=19)

Restriction to the charge-three stabilizer covers simultaneous spin $H_V$, vector-number and axial $\mathbb Z_3$ backgrounds. Further quotients identifying centers or fermion parity, non-spin and parity-twisted backgrounds and a microscopic string realization remain untested. Spontaneous breaking of the global symmetry would also invalidate the mass protection.

[Anomaly comparison](026_anomaly_and_conversion.md) · [Living manuscript](../manuscript/README.md)
