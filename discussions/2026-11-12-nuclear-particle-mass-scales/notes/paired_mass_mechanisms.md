# Two possible origins of a common mass factor

The iron–nickel proposal associates $v/2$, $2m_{D^0}$ and $M_Z+M_H$ with the lengths of the charge vectors for tin-132, helium-4 and the tin pair. Two distinct questions follow. What could make two sectors share the *shape* of a mass formula? What could fix its *relative scale*? The Skyrme and vortex ideas (2 and 4) give a way to formulate the first question precisely. A scale field and reduction of couplings (3 and 5) give a calculable example for the second. Neither construction yet derives the nuclear-to-particle assignments. [Iron–nickel test](iron_nickel_charm.md) · [Physical helium and nucleon controls](light_mass_controls.md)

## 2 and 4. A nuclear soliton and a dual description of its charge

Adam, Naya, Sánchez-Guillén and Wereszczyński derive a classical Bogomolny bound linear in baryon number $B$ in a Skyrme submodel. Their physical nuclear energies include spin and isospin quantization, electrostatic energy and explicit isospin breaking. In another theory, Dorey's supersymmetric two-dimensional solitons can carry both kink and flavour charge. Hanany and Tong identify vortex-string kinks with confined monopoles of the four-dimensional parent theory. The protected masses coincide with the same physical normalization in that example. **Literature status — checked.** These results establish a nuclear starting point and a separate example of exact dual mass matching. [BPS Skyrme energy and corrections](https://arxiv.org/abs/1312.2960) · [Dorey's charged kinks](https://arxiv.org/abs/hep-th/9806056) · [Hanany and Tong, especially §2 and eq. (9)](https://arxiv.org/pdf/hep-th/0403158)

**A minimal bridge.** Take $q=(N,Z)$ and map it to an integral kink–flavour lattice by $(T,S)=(N+Z,Z)$. The matrix has determinant one. With two periods the defect central charge is $z_T T+z_S S=z_T N+(z_T+z_S)Z$. On the nuclear side write

$$
C(q)=z_B B+z_I I_3,\qquad B=N+Z,\quad I_3=(N-Z)/2,\quad
z_B=(c_n+c_p)/2,\quad z_I=c_n-c_p.
$$

The Skyrme winding supplies $B$. A second independently normalized conserved flavour charge, identified here with a combination of baryon number and isospin, is an additional premise. A physical nuclear mass can have corrections $M_q=|C(q)|+\Delta_q$. An actual duality with fixed energy units would predict equality of protected energies. A nonunit conversion $\kappa$ would require independent matching or different physical sectors. Establishing the existence and stability of states or thresholds with the assigned charges, and computing $\Delta_q$, are separate tasks.

There is a short test for universal matching. If $G_{ij}=\operatorname{Re}(c_i^*c_j)$ in the nuclear basis and $G_D$ is the corresponding defect matrix, a specified integer charge map $L$ must satisfy $L^T G_D L=\kappa^2G$. For $t=q_{132}$, $a=q_\alpha$, the three squared norms at $t,a,t+25a$ determine the whole symmetric matrix by polarization. A successful fit to these three directions uses up that freedom. The fourth direction $t-25a=(32,0)$ must then obey

$$
(32X_n)^2=2\left[(v/2)^2+(50m_{D^0})^2\right]-(M_Z+M_H)^2,
\qquad X_n=\kappa|C(1,0)|.
$$

The neutron–antineutron threshold provides a concrete candidate for measuring $2X_n$. Extending that identification to the proton as well and keeping the measured $v$ would force $m_{D^0}=1864.179$ MeV. This fails the free-nucleon interpretation. A proposed duality can still map to a bound-state quantity, but it must specify which observable measures that quantity independently. [Free-mass comparison](light_mass_controls.md)

**How much nuclear structure can the protected part carry?** For $x=(N-Z)/B$ and $\phi=\arg z_B$, expansion at $x=0$ gives

$$
\frac{|C|}{B}=|z_B|+\frac{x}{2}\operatorname{Re}(e^{-i\phi}z_I)
+x^2\frac{[\operatorname{Im}(e^{-i\phi}z_I)]^2}{8|z_B|}+O(x^3).
$$

With exact Fe–Ni saturation, the coefficient of $Bx^2$ ranges from zero at alignment to **7.60 MeV** at the proton bound. Indeed $|\operatorname{Im}(c_n^*c_p)|^2=h(FK-h/4)/12^2$ and $|z_B|=\sqrt{(K-F)^2+h}/4$ in the notation of the iron–nickel study. Their combination $|\operatorname{Im}(c_n^*c_p)|^2/(8|z_B|^3)$ increases throughout the allowed interval. Isobaric analog excitations yield empirical symmetry coefficients of roughly 10–22 MeV across the nuclei studied by Danielewicz and Lee. Those coefficients multiply a total-isospin term. Comparison to the $I_3$ curvature requires the lowest-isospin branch, $T\simeq |I_3|$, and separate Coulomb and quantization corrections. The protected term could supply part of the curvature. Assigning it the entire empirical symmetry energy exceeds the calculated allowance. **Literature status — qualified.** [Danielewicz and Lee, isobaric analog states](https://arxiv.org/abs/1307.4130)

There is also a mirror-nucleus test. For the proxy fixed solely by the physical proton, neutron and helium masses, $X(2,1)^2-X(1,2)^2=3(m_n^2-m_p^2)$. It gives a triton–helion mass difference of **1.30205 MeV**. The measured bare difference is **0.52953 MeV**. Any nuclear correction model accompanying that proxy must account independently for the **−0.77252 MeV** difference of corrections. Fitting one correction per isotope would remove this test. [Light-mass calculation](../calculations/theory_light_mass_controls.md)

## 3 and 5. A common scale field and a restricted trajectory of couplings

A scale field can make every dimensionful quantity change proportionally while leaving their ratios free. Reduction of couplings adds a possible constraint on those ratios. Goldberger, Grinstein and Skiba construct a conformal compensator in an effective theory. Zimmermann's reduction requires the renormalization group flow to preserve relations among couplings, with gauge–Yukawa examples worked out by Kubo, Mondragón and Zoupanos. **Literature status — checked for the ingredients.** The following classical scalar potential and one-loop examples illustrate their combination. [Conformal compensator, eqs. (3)–(5)](https://arxiv.org/pdf/0708.1463) · [Reduction of couplings](https://doi.org/10.1007/BF01206187) · [Gauge–Yukawa example](https://arxiv.org/abs/hep-ph/9411222)

Let $\chi$ set the ultraviolet matching scale and $S$ set the scale entering electroweak masses. For two canonically normalized real scalars consider

$$
V=\frac{\lambda_s}{4}S^4-\frac{\lambda_p}{2}S^2\chi^2+
\frac{\lambda_\chi}{4}\chi^4 .
$$

For positive $\lambda_s,\lambda_p$ and $\lambda_\chi\lambda_s=\lambda_p^2$, this is a square. Its positive flat direction has $r=S/\chi=\sqrt{\lambda_p/\lambda_s}$. The radial eigenvalue of the tree-level mass matrix is zero. The orthogonal eigenvalue is $2\lambda_s\chi^2 r^2(1+r^2)$. Thus a common change in overall scale and a change in *relative* scale already have different physical responses. The magnitude of $\chi$ needs stabilization. At this stage $r$ is a ratio of free couplings.

Now impose a reduction $\lambda_i=\lambda_i(g)$, $y_i=y_i(g)$ with $\beta_i=\beta_g\,d g_i/dg$. Requiring a flat direction all along the trajectory gives the additional tangency condition $\lambda_s\beta_{\lambda_\chi}+\lambda_\chi\beta_{\lambda_s}-2\lambda_p\beta_{\lambda_p}=0$. A model that selects a flat direction only at a specific matching scale instead has to calculate that scale and its radiative potential. As an explicit one-loop reduction, absorb $16\pi^2$ into all beta functions and set

$$
\beta_g=-b g^3,\quad \beta_y=y(a y^2-cg^2),\quad
\beta_\lambda=A\lambda^2+B\lambda g^2-Cy^4+Dg^4 .
$$

The branch $y=kg$, $\lambda=\ell g^2$ requires $k^2=(c-b)/a>0$ and $A\ell^2+(B+2b)\ell+D-Ck^4=0$. If a microscopic theory similarly fixes $\lambda_p/g^2$ and $\lambda_s/g^2$ on an isolated physical branch, the scalar ratio $r$ becomes calculable. The beta functions for that microscopic portal sector, a physical root, and a reason for its selection are missing inputs. These illustrative equations do not supply their values.

**The minimal scalar theory can be tested at one loop.** Set $D_0=\lambda_s\lambda_\chi-\lambda_p^2$. For just the two real scalars with the potential above, the one-loop scalar effective potential gives $16\pi^2\,dV_{\mathrm{tree}}/d\ln\mu=\tfrac{1}{2}\operatorname{tr}[(\nabla^2 V_{\mathrm{tree}})^2]$ at fixed background fields. On the positive flat direction the trace is $m_\perp^4$ from the single massive orthogonal mode. Substituting the two eigenvalues yields

$$
16\pi^2\,\frac{dD_0}{d\ln\mu}\bigg|_{D_0=0}
=8\lambda_p^2(\lambda_s+\lambda_\chi+2\lambda_p)>0.
$$

Thus these two scalars alone cannot keep an interacting flat direction invariant under the RG at every scale. They *can* select a flat direction at one scale. In the weakly coupled Gildener–Weinberg treatment with only this massive scalar in the loop, the radial mode receives $m_{\mathrm{rad}}^2=m_\perp^4/[8\pi^2(\chi_0^2+S_0^2)]$. This supplies a second mass to test if a microscopic portal sector is specified. Gauge and Yukawa contributions change the trace into a spin-weighted sum and can change the tangency condition. An exact exchange symmetry of the two scalars would set $\lambda_s=\lambda_\chi$ and give $r=1$ on the positive flat ray. Producing a different physical ratio requires a calculable source of asymmetry and the threshold matching below. [Gildener and Weinberg](https://doi.org/10.1103/PhysRevD.13.3333) · [Coleman and Weinberg](https://doi.org/10.1103/PhysRevD.7.1888)

**Can the strong scale follow the scalar?** At leading order, with charm, bottom and top matched at their masses,

$$
\Lambda_3=\Lambda_6^{7/9}(m_cm_bm_t)^{2/27}.
$$

If the ultraviolet reference scale is proportional to $\chi$ and its dimensionless strong coupling stays fixed there under a *physical change of background*, then $\Lambda_6\propto\chi$. If the heavy quark masses scale as $r\chi$, it follows that $\Lambda_3\propto\chi r^{2/9}$. The exponents add to one for a common radial rescaling. This constructs a limit in which confinement and electroweak masses genuinely track the same field. Varying $r$ at fixed dimensionless inputs gives $d\ln(v/\Lambda_3)/d\ln r=7/9$. In the illustrative heavy-light approximation $m_D=m_c+\bar\Lambda$ with $\bar\Lambda\propto\Lambda_3$, the corresponding slope of $m_D/\Lambda_3$ is $(7/9)m_c/m_D$. The two slopes differ as long as the light contribution is nonzero. These leading responses omit light-quark mass changes in binding, higher-order matching and inverse-heavy-mass terms. [Heavy-quark matching and its scope](https://arxiv.org/abs/1410.8374)

**Decision test.** A predictive reduced trajectory would need to deliver the physical masses after pole and hadronic matching, using inputs independent of the targeted charm and Higgs masses. For the aligned construction it must give $(M_Z+M_H-v/2)/m_{D^0}=50$ and select the tin integers. If it protects the relation along physical variations that keep $v,M_Z$ fixed, it also requires $dM_H/dm_{D^0}=50$. The Fe–Ni construction separately requires $d\ln(m_{D^0}/v)=36.322\,d\ln(M_{\mathrm{Ni}}/M_{\mathrm{Fe}})$ on its aligned branch. Equal responses to a radial dilation pass automatically. The relative-scalar response and independent input predictions are the tests with discriminatory power. [Exact algebra checks](../calculations/theory_paired_mass_mechanisms.py)
