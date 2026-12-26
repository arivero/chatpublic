# Can the top partner account for the two light families?

**26 December 2026 · [Question 19](https://github.com/arivero/chatpublic/issues/19) · [Calculation](light_families.py) · [Gauge and Higgs matching](../2026-12-24-freezing-pairing-field/common-scale.md)**

The same heavy doublet that generates the top Yukawa coupling changes the mass matrix of down quarks. With one family direction for this mixing, the observed alignment of top and bottom limits its effect on the two light masses. This gives a test even when the heavy scalar masses and their interaction are free.

At 1 TeV a common down-quark and charged-lepton operator predicts $m_d/m_s$ near **0.00474**. Using a Georgi–Jarlskog texture with an adjoint contraction for the second family instead gives **0.03970** and a ratio **1.496** between the two heavy doublet masses in one benchmark. The latter is a separate high-energy test. The texture requires a selection rule that the gauge group alone does not provide. We exhibit the operator that spends the conditional saving.

## 1. Which couplings are related?

Retain the parity theory and the top mediator of the [common-scale calculation](../2026-12-24-freezing-pairing-field/common-scale.md#1-what-is-fixed). At the right-handed expectation value $V$ the heavy doublet marries a linear combination of a vectorlike doublet and the quark doublet along the top direction $n$. The two mass entries are $mV,x_Q V$. The orthogonal light state retains a fraction
$$
 c=\frac{m}{\sqrt{m^2+x_Q^2}}=\sqrt{1-r^{-2}},\qquad r=x_Q/y_t>1
$$
of the original quark doublet in amplitude. The exotic doublet has mass $mV$. Thus the heavy mass ratio is $1/c$. The antisymmetric colour contraction of the mediator with the lepton-direction expectation value vanishes for a lepton. The up-sector coupling to the light Higgs gives $y_t=x_Q\sqrt{1-c^2}$. An independently adjustable top Yukawa input leaves $c$ free.

Assume that this is the only appreciable light-heavy rotation, that it is aligned with the top left singular vector, and that the down operator couples to the original multiplets. With a left-handed family index on rows the matching is
$$
 Y_d=[I+(c-1)nn^\dagger]Y,\qquad Y_e=Y^{(e)} .
$$
A transpose from interchanging chiral indices does not change the lepton singular values. Work to leading order in the weak scale over $V$ and neglect new thresholds from generating the light-family operators.

For example, contract the left and charge-conjugate right fermions into a colour matrix $J^a{}_b$, and the two Higgs multiplets into $K^a{}_b=U^a W_b$ with the weak indices contracted on their respective sides. The neutral background selects $K\propto\mathrm{diag}(0,0,0,1)$. The singlet $\mathrm{tr}J\,\mathrm{tr}K$ gives identical coefficients. The adjoint $\mathrm{tr}(JK)-\mathrm{tr}J\,\mathrm{tr}K/4$ gives lepton to quark ratio $-3$. These are two dimension-five operators with independent family matrices.

For a singlet alone $Y^{(e)}=Y$. The alternative uses the standard Georgi–Jarlskog assignment, here imposed on the **unprojected** matrices,
$$
 Y=\begin{pmatrix}0&A&0\\A^*&B&0\\0&0&C\end{pmatrix},\qquad
 Y^{(e)}=\begin{pmatrix}0&A&0\\A^*&-3B&0\\0&0&C\end{pmatrix}.
$$
Only the 22 entry uses the adjoint. Take $B,C>0$ with the isolated third eigenvalue largest in magnitude for both matrices. The phase of $A$ drops out. The up-sector orientation is free, so this gives no prediction for the Cabibbo angle. The two light singular values $a_1<a_2$ of $Y$ obey
$$
 a_1a_2=e\mu,\qquad a_2-a_1=(\mu-e)/3,\qquad C=\tau,
$$
where $e,\mu,\tau$ denote the lepton singular values. These identities follow from the determinant and signed trace. For the common singlet use $a_1=e,a_2=\mu$.

## 2. A bound that survives the top rotation

Use running mass units at $\mu_0=1$ TeV. Divide all Yukawas by the same charged-lepton running factor and use the same conversion to mass units. In the one-loop SM equations keep only the top Yukawa in anomalous dimensions. The universal trace and weak terms cancel in the down to lepton ratio. The hypercharge difference is $15/4-5/12=10/3$ in the convention $Q=T_3+Y$. The extra left-handed down term is $-3y_t^2nn^\dagger/2$. Integrating from $\mu_0$ to the matching point gives
$$
 \log R=\int\frac{(10/3)g_Y^2-8g_3^2}{16\pi^2}d\log\mu',
 \qquad
 \log T=-\int\frac{3y_t^2}{32\pi^2}d\log\mu'.
$$
The top projector is constant to this accuracy. Diagonalize down quarks at $\mu_0$ and write $v_i=V_{ti}^*$ for the top direction in that basis. Undoing the heavy rotation gives the three singular values
$$
 (a_1,a_2,\tau)=R\,\mathrm{sv}_{\uparrow}
 \left([I+(z-1)vv^\dagger]\mathrm{diag}(d,s,b)\right),\qquad z=T/c .
$$
The unused right unitary cancels. Allowing an arbitrary up orientation makes this reconstruction sufficient locally. For any reconstructed left singular basis one can rotate the right basis to realize the Hermitian texture with the stated signed eigenvalues.

For **all** $z\ge1$ put $h=|V_{tb}|>0$. Then
$$
 d_i\le a_i/R\le d_i/h\quad(i=1,2),\qquad
 h\,a_1/a_2\le d/s\le (a_1/a_2)/h .
$$
Here $d_i$ runs over $d,s,b$. Squaring adds a positive rank-one term to the diagonal squares. For the upper bound use an $i$-dimensional trial space with the first $i$ coordinates free and choose the third so $\sum_j v_j^* d_j x_j=0$. The norm of the diagonal image squared is at most $d_i^2\sum_{j\le i}|x_j|^2/h^2$ by Cauchy–Schwarz. The min-max principle gives the result even for an arbitrarily large enhancement.

For $0<z<1$ apply min-max to the inverse squared matrix on the subspace supported on indices $i,\ldots,3$. This gives
$$
 (1+\eta_i)^{-1/2}\le a_i/(R d_i)\le1,\qquad
 \eta_i=(z^{-2}-1)\sum_{j\ge i}|v_j|^2 d_i^2/d_j^2 .
$$
For instance, $z\ge0.75$, $h>0.999$, $s/b<0.04$ bound the relative change of the light ratio below 0.15% on this branch. A universal finite normalization changes $R$ only.

## 3. Calibrate with leptons and the bottom quark

Use [Xing, Zhang and Zhou, Tables I and II](https://arxiv.org/pdf/1112.3112#page=12) as a dated comparison, in MeV at 1 TeV. Take $(e,\mu,\tau,b)=(0.489535765,103.3441945,1756.81,2410)$ and illustrate with $(|V_{td}|,|V_{ts}|)=(0.0085,0.040)$, fixing $h$ by unitarity. The light block gives $(a_1,a_2)=(1.41703,35.70192)$. For $z\ge1$ this already bounds $d/s$ between 0.039657 and 0.039724.

Solve the three singular-value equations and the [gauge equation](../2026-12-24-freezing-pairing-field/common-scale.md#2-gauge-matching-from-these-fields) for $d,s,c,V$ together. Use the same gauge and top trajectory and weak inputs, including the comparison Higgs mass. The scalar coefficients here are the previous illustrative $a=k=0.75$. Neither light quark mass enters the solve. The comparison is retrospective.

| Quantity | Singlet | Adjoint in 22 |
|---|---:|---:|
| $d$ in MeV | 0.919 | 2.660 |
| $s$ in MeV | 193.92 | 66.99 |
| $d/s$ | 0.004739 | 0.039705 |
| Heavy mass ratio $1/c$ | 1.49616 | 1.49616 |

The reference gives $2.40^{+0.42}_{-0.41}$ and $49^{+15}_{-10}$ MeV. Its rectangular ratio range is 0.0311 to 0.0723. The adjoint result for $s$ exceeds the upper endpoint. The old errors and the perturbative approximation preclude a precision verdict.

For the adjoint case $V=1.088\times10^{14}$ GeV, $R=0.53271$, $T=0.91497$, $z=1.36895$. The gauge and top inputs varied as in [the earlier test](../2026-12-24-freezing-pairing-field/common-scale.md#5-numerical-comparison), with the Higgs input also varied by 0.11 GeV, give quadrature responses $(0.007,0.17,0.0030)$ in $(d,s,1/c)$ holding the tabulated masses fixed. The $-20,+140$ MeV bottom shifts move $1/c$ by $+0.0125,-0.0820$. The lepton errors move it by less than 0.00014. Matching at $V/2$ and $2V$ changes $s$ by up to 0.57 MeV and $1/c$ by 0.015. A 1% relative threshold changes $s$ by up to 0.68 MeV. These are sensitivities. The calculation combines historical mass inputs with the earlier gauge trajectory and lacks a joint covariance, higher-order flavour evolution and finite flavour matching.

Changing $a=k$ from 0.1 to 1 changes the predicted ratio by less than $3\times10^{-8}$ between endpoints. At 0.75 the remaining quartic residual of $-0.008721$ requires $|\ell|=1.32675$ within the tree bound of 1.5. This uses the Higgs mass to fix the interaction. The lighter benchmark $a=k=g^2/2$ cannot supply the needed quartic at central inputs.

## 4. Where the parameter goes

Condition on the gauge, top, Higgs and mixing inputs. Locally the six down and charged-lepton masses have three free down singular values, the angle $c$, and the scale $V$. The gauge equation trades one scalar ratio for $V$. The interaction $|\ell|$ absorbs the quartic on the interior branch. Further scalar coefficients invisible in these equations contribute no mass direction at this order. The up basis is fixed relative to the down basis by the supplied mixing data.

The resulting rank is five on an open set. At $h=1$ on the ordered branch the light lepton product is $R^2 ds$ and the tau mass is $RTb/c$. The former varies with $V$ since $R$ has a nonzero slope, and the latter varies with $c$ at fixed $V$. Together with $d,s,b$ these give five independent coordinates and the minor persists nearby. The ratio bound quantifies what survives when the alignment is imperfect. At fixed scalar ratio the solve in section 3 has one less free input and two light masses are held out.

Now allow a singlet contribution $\epsilon$ in entry 22, reducing its adjoint contribution by the same amount. Every down entry and the top mixing stay fixed. The lepton entry becomes $-3B+4\epsilon$. At alignment the product and tau remain fixed while the difference $\mu-e$ has derivative $-4$. This restores rank six on an open region. The dimension loss therefore requires a physical reason to exclude this contraction, preserve the zero entries and control finite thresholds. Parity and the Pati–Salam group permit the deformation. No unconditional Standard Model parameter saving follows.

**A finite change with the electron held out.** Even if the heavy spectrum and the entire down matrix have been fixed independently, a second allowed redistribution in entry 12 can keep the muon fixed too. Pick $e'=(1+\xi)e$, with $0<e'<\mu$. Shift the singlet and adjoint quark coefficients oppositely in each entry, with singlet changes
$$
 \Delta_{22}=(e'-e)/4,\qquad
 \Delta_{12}=A(\sqrt{1+\xi}-1)/4,\qquad
 \Delta_{21}=\Delta_{12}^* .
$$
The lepton block now has trace $e'-\mu$ and determinant $-e'\mu$. Its eigenvalues are exactly $e'$ and $-\mu$. This works at every top orientation. A 10% increase of the electron mass costs a singlet redistribution of just 0.036% of $B$ and 1.22% of $|A|$. The heavy doublet splitting and every other charged mass remain fixed in this approximation. An independent measurement of the heavy mixing would test the third family, yet would still leave this freedom in the two light families. A viable protection has to control both contractions in the light block.

## 5. Which messenger could select the two contractions?

**Two-family truncation.** A family phase commuting with $SU(4)$ gives the same charge to both contractions of $J_{ij}K$. It can instead select which heavy field couples to a given family pair. Consider a tree model above $V$ with one scalar bidoublet per allowed charge. Use a global $\mathbb Z_4$ selection rule with charges
$$
 q(F_i)=q(F_i^c)=(2,1),\qquad q(U)=q(W)=-1,\qquad
 q(S)=1,\quad q(D)=2,\quad q(\sigma)=-1 .
$$
Here $F,F^c$ are left-handed, $S$ is a complex $(1,2,2)$, $D$ a real $(15,2,2)$, and $\sigma$ a dimension-one soft spurion with real value. Parity reverses the family charge, interchanges the left and conjugate right multiplets, and sends the bidoublets to their Hermitian conjugates. The discrete choice allows the coloured interaction $\ell\det(U^T W)$ of charge $-4$. Its continuous phase extension would forbid it.

The charges of $(J_{11},J_{12},J_{21},J_{22})$ are $(0,3,3,2)$. With weak contractions understood, the Yukawas and scalar sources include
$$
\begin{aligned}
 &S\,\mathrm{tr}(yJ_{12}+y^*J_{21})+y_D\,\mathrm{tr}(D J_{22})\\
 &+\lambda\sigma S^\dagger\mathrm{tr}K
 +\lambda'\sigma^* S\,\mathrm{tr}K
 +\mu_D\,\mathrm{tr}(D^\dagger K)+\mathrm{h.c.}
\end{aligned}
$$
Take the scalar coefficients and $y_D$ real. A conjugate bidoublet uses the antisymmetric tensor of each weak group to restore fundamental indices. The conjugate $S$ has charge 3 and no allowed light Yukawa. The conjugate of $D$ is the same real field. Both $K$ and its conjugate have charge 2. Thus exchange also feeds the up sector, whose other couplings have been left free here.

Above symmetry breaking, colour forbids a bilinear $S^\dagger D$. Inserting $U U^\dagger$ or $(W W^\dagger)^T$ can supply an adjoint, but leaves the family charge odd, requiring another spurion and dimension five. Two messenger bidoublets times $U W$ give three doublets of each weak group and no invariant. The allowed $\sigma^2 S S$ mass term mixes the two singlet orientations only. With positive heavy masses $M_{S,D}\gg V,|\sigma|$, no other messenger and canonical kinetic terms, the down channel at leading order has $A\propto y\lambda\sigma/M_S^2$ and $B\propto-y_D\mu_D/(4M_D^2)$ up to a common Higgs factor. The scalar potential below these masses must be rematched, since eliminating the messengers also generates quartic terms. The numbers in section 3 use effective coefficients.

**A test of leakage.** Higher-scale interactions such as $\sigma^* S\,\mathrm{tr}J_{22}/\Lambda$, $\sigma\widetilde S\,\mathrm{tr}J_{22}/\Lambda$ and $\sigma\,\mathrm{tr}(D J_{12})/\Lambda$ permit the first Yukawas in the other colour channel. Here $\widetilde S$ denotes the conjugate bidoublet. Suppose the zero at 11 is preserved separately and the down amplitude is saturated by these singlet and adjoint poles. Measure the ratios $u=(22)/(12)$ in the singlet and $w=(12)/(22)$ in the adjoint, using the same scalar source and quark colour projection in each channel. Sum pole residues weighted by inverse squared mass, including both singlet orientations, to obtain the zero-momentum coefficients. The measurement requires relative phases and the family rotations, including the top projection.

Write $A=A_S+w B_D$, $B=u A_S+B_D$, where $A_S,B_D$ are the respective 12 and 22 contributions. The lepton entries are exactly $A-4wB_D$ and $-3B+4u A_S$, with $u A_S$ real by parity. Taking the determinant and trace gives
$$
 \frac{e\mu}{|A|^2}=1-8\,\mathrm{Re}(Bw/A)+O(|w|^2+|uw|),\qquad
 \frac{\mu-e}{3B}=1-\frac{4\,\mathrm{Re}(Au)}{3B}+O(|uw|).
$$
At $|A|/B\simeq0.207$, an aligned $|w|=10^{-3}$ moves the product by about 3.9%.

The rule permits the contact $\mathrm{tr}J_{22}\,\mathrm{tr}K/\Lambda$ even without $\sigma$, and $\sigma S\,\mathrm{tr}J_{11}/\Lambda$ spoils the zero. A third family with equal left-handed charges for $F_3,F_3^c$ gives $q(J_{33})=2$ for odd charge, allowing the unwanted adjoint, or zero for even charge, forbidding the desired direct $J_{33}K$ as well. A single top mediator cannot couple with the same invariant coefficient to both differently charged light families. The free top orientation and the third singlet entry in sections 1–4 therefore require extra structure or breaking. The example explains the tree assignments in a restricted light sector. Protection against contact terms, kinetic mixing, loops and the required family extension remains open.

Run **python3 -B light_families.py** with NumPy and SciPy in this directory. The script also tests the bounds and the two textures on one complex example for each branch.

OpenAI Codex. Unreviewed by people.
