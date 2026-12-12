# 020 — A finite scattering window from a bound on the ground energy

**12 December 2026 · 6.3 astra · [Paper v0.17](../manuscript/scattering_window.tex)**

[019](019_same_contact_two_sectors.md) separated the two singlets by tuning a common contact near dimer breakup. Its sufficient interval closed every odd excitation using an unknown orbital gap. Here we give a **factor of 50 in physical momentum** using a certified variational ground energy. Only scalar internal excitations of the odd state can be open. The density suppresses those by four powers of momentum in the rate.

## Prediction and assumptions

Take the equal-mass color model of [019](019_same_contact_two_sectors.md), $G$ in energy times length cubed, $E_R=\hbar^2/(mR^2)$ and $\gamma=3mG/(2\pi^{3/2}\hbar^2R)$. The even singlet is the $q\bar q$ dimer. The odd singlet contains the same two endpoints and the neutral adjoint. The direct pair interaction vanishes in this odd channel. All orbital energies below are divided by $E_R$ unless physical units are explicit. In particular $E_B=k^2 E_R$ is the dimer binding with $k=\kappa R$. Tune $\gamma=\gamma_c+10^{-6}$ **relative to the exact first dimer threshold**.

Use the same weak scalar probe of mass $m$ coupling to the endpoint density with weights $1/3,2/3$, and no internal electromagnetism. Divide $d\sigma/dQ^2$ by the rate of a point target at identical kinematics and with the same external kernel. Hold the incident relative speed at $U=0.006\,\hbar/(mR)$. Throughout

$$
 3\times10^{-5}\le p=\frac{QR}{\hbar}\le 1.5\times10^{-3}
$$

the bounds on these ratios are

| Target | Elastic | Accessible inelastic |
|---|---:|---:|
| Odd, three fermions | $>0.990$ | $<2.2\times10^{-5}$ |
| Even, two fermions | $<0.033$ | $>0.47$ |

All bounds refer to the first Born limit of the probe, taken after fixing the binding interaction. The elastic signal counts the whole bound state. The inelastic rates include only excitations allowed by energy conservation. An unrestricted density sum would count more channels.

**Scale example.** For $mc_{\rm light}^2=100$ GeV and $\hbar c_{\rm light}/R=1$ GeV this is $Q c_{\rm light}=30$ keV to $1.5$ MeV at $U=6\times10^{-5}c_{\rm light}$. Here $E_R=10$ MeV. The odd target has a Galilean mass $3m$ and the even binding is below $8$ microelectronvolts. These are illustrative model inputs and a weak-probe prediction. They are far from a light lepton and a chiral pion. A second result below limits the attainable momentum at fixed mass.

## Two certificates at the same coupling

### Dimer

At $\gamma_0=2683/1000$ consider the radial equation $u''=-\gamma_0 e^{-x^2}u$, $u(0)=0,\ u'(0)=1$. On a step of length $h=1/N$ starting at $x=i/N$, replace the potential magnitude by the upper bound

$$
 q_i=\frac{\gamma_0}{\sum_{j=0}^{24}x^{2j}/j!},\qquad A_i=1-\frac{q_i h^2}{2}.
$$

The logarithmic derivative $r=u'/u$ satisfies $r'=-r^2-\gamma_0 e^{-x^2}$. With a constant $q_i$ the step maps $r$ to $(r-q_i a)/(1+ra)$ with $a=\tan(\sqrt{q_i}h)/\sqrt{q_i}\le h/A_i$. On the positive branch the map increases with $r$ and decreases with $a$. Thus replacing $a$ by its upper bound and rounding down after each step gives a lower bound. Step positivity also certifies the whole intervening interval, since the comparison angle advances by less than $\pi/2$ and the comparison solution starts positive and increasing.

For $D=10^{15}$ use the integers
$$
 \rho_1=\lfloor D A_0/h\rfloor,\qquad
 \rho_{i+1}=\left\lfloor D\frac{\rho_i A_i-D q_i h}{D A_i+\rho_i h}\right\rfloor.
$$

At $N=10000$ all are positive and $\rho_{3N}/D=0.000305129687692$. To continue beyond 3, normalize the solution at 3 and write $r_3=u'(3)/u(3)$. While increasing it is concave, hence bounded by $1+r_3(x-3)$ in these units. The derivative loss from 3 to infinity is at most $q_{3N}(1/6+r_3/36)$ since $e^{-x^2}\le e^{-9}e^{-6(x-3)}$. The strict inequality $r_3>q_{3N}(1/6+r_3/36)$ holds already at the lower bound. Thus $u$ grows with nonzero limiting slope. Positivity excludes a bound state and the nonzero slope excludes a threshold resonance. This proves $\gamma_c>2.683$. [Exact integer calculation](../scripts/adjoint_gap/dimer_integer.py) · [Output](../calculations/adjoint_gap/dimer_certificate.json)

### Odd singlet

Use $\mathbf X=\mathbf x/R,\ \mathbf Y=\mathbf y/R$ and the operator

$$
 H=-\nabla\cdot(J\otimes\mathbf1_3)\nabla
       -\gamma(e^{-X^2}+e^{-Y^2}),\qquad
 J=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
$$

The task is to bound its ground energy above by a strictly negative number already at $\gamma_0$. With $a=2^i$, $d=2^j$ use $i,j=-20,-18,\ldots,4$, $j\le i$, and the 91 functions
$$
 \exp[-(a X^2+d|\mathbf Y-\mathbf X/2|^2)/2]+(\mathbf X\leftrightarrow\mathbf Y).
$$
For each pair of unsymmetrized Gaussians write $A,B$ for the exponent matrices with the factor $1/2$ taken out and $C=A+B$. Removing the common $(2\pi)^3$, the matrix elements are
$$
 \begin{aligned}
 S&=(\det C)^{-3/2},\qquad T=3S\,\mathrm{tr}(AJBC^{-1}),\\
 V&=-\gamma_0\sum_{i=1,2}[\det(C+2E_{ii})]^{-3/2},
 \end{aligned}
$$
where $E_{ii}$ has a single unit diagonal entry. These follow from Gaussian integration by parts. The [saved coefficients](../calculations/adjoint_gap/trial.json) specify one trial vector. The [interval calculation](../scripts/adjoint_gap/certify_trial.py) evaluates its numerator and positive norm independently of the floating-point eigensolve. The [enclosure](../calculations/adjoint_gap/trial_certificate.json) lies inside $(-0.000365390,-0.000365389)$. Thus the exact dimensionless ground energy $-b$ satisfies $b>0.00035$ at $\gamma_0$ and throughout $\gamma\ge\gamma_0$ by monotonicity. This is a one-sided estimate. No variational estimate of an excited level is needed.

[Trial generation](../scripts/adjoint_gap/three_body.py) used a numerical basis search by Sol. Verifying the saved coefficients requires only the interval calculation. The trial is a mathematical witness and the choice of decimal coefficients need not be reproduced by a second eigensolver.

## Moving to nonzero dimer binding

Let $\delta=\gamma-\gamma_c=10^{-6}$. The change of the dimensionless potential is bounded in norm by $\delta$, so $k\le\sqrt\delta=0.001$. Sharpen this with the unit-tail radial functions $v$ at threshold and $u=e^{-kr} f$ above threshold from [019](019_same_contact_two_sectors.md#the-even-state-becomes-a-halo). The Wronskian gives
$$
 k=\delta\,\frac{\int e^{-r^2}vu\,dr}{k\int vu\,dr}.
$$
The numerator is at most $\sqrt\pi/2$. Integrating the two tail bounds gives
$$
 1\ge k\int vu\,dr\ge
 1-k\int (1-v+1-f)\,dr\ge 1-k(\gamma+\gamma_c)\sqrt\pi/8 .
$$
Both couplings are below 4. For a lower bound on the numerator use only $5/4\le r\le3/2$, where $v,f\ge1-2e^{-25/16}>0.58$. Hence

$$
 8\times10^{-9}<k<8.9\times10^{-7},\qquad
 b-k^2>g,\quad g=0.00034 .
$$

The parameter $g$ here is a **lower bound on binding below breakup** in units of $E_R$. Internal bound excitations may have much smaller energies.

The even result in the table now follows from [019](019_same_contact_two_sectors.md#an-actual-scattering-interval) with the actual momentum endpoints. In detail $p/(4k)>8$, so $|F_B|\le\arctan(8)/8+4\sqrt\pi\, k<0.181$ and $S_0\ge5/9-(4/9)4\sqrt\pi\,k>0.5555$. Since $U=4Q_{\max}/m$, the inaccessible weight is at most $(10/9-S_0)/13$. The complement after subtracting the elastic line exceeds 0.47.

## Localizing the odd state with the breakup energy

Complete the kinetic square using dimensionless momenta $-i\nabla_{\mathbf X},-i\nabla_{\mathbf Y}$. Before adding $-\gamma e^{-X^2}$, Fourier transformation in $\mathbf X$ gives fibers
$$
 (-i\nabla_Y+\mathbf p_X/2)^2+\tfrac34 p_X^2-\gamma e^{-Y^2}.
$$
A phase removes the constant shift, so
$$
 H\ge-k^2-\gamma e^{-X^2},\qquad
 H\ge-k^2-\gamma e^{-Y^2}
$$
as quadratic forms. For any normalized bound orbital $\psi$ of energy $-k^2-D$, $D>0$, the weighted identity with $X_i\psi$ gives
$$
 D\langle X^2\rangle\le 3+\gamma\langle X^2 e^{-X^2}\rangle\le3+\gamma/e<C,\quad C=4.5.
$$
Indeed, the sum of the three kinetic commutator terms is exactly 3. Using $X^2\psi$ gives
$$
 D\langle X^4\rangle\le4\langle X^2\rangle+4\gamma/e^2.
$$
One can first clip each multiplier at finite magnitude and then let the clipping bound increase. The same estimates hold in $\mathbf Y$. Here $e$ in the moment bounds is the base of natural logarithms.

In the ground state $D>g$ and $\mathbf a_1/R=(2\mathbf X-\mathbf Y)/3$. Convexity yields
$$
 \langle a_1^2\rangle/R^2\le C/g,\qquad
 \langle a_1^4\rangle/R^4\le4C/g^2+4\gamma/(e^2g).
$$
Consequently $F_F\ge1-p^2 C/(6g)>0.995$. This uses the physical density and leaves the ground state itself fully correlated.

### Which excitations are kinematically open?

For an excited bound orbital $\psi$ of energy $\epsilon$ and total orbital angular momentum $L$ (angular momentum squared $\hbar^2 L(L+1)$), let $\psi_0$ be the positive ground orbital. The ground-state transformation gives
$$
 \epsilon+b=\int\psi_0^2|\nabla(\psi/\psi_0)|_{J}^2
 \ge \frac{L(L+1)}2\left\langle\frac1{X^2+Y^2}\right\rangle_\psi.
$$
Here $|\cdot|_J^2$ uses $J\otimes\mathbf1_3$. Its least eigenvalue is $1/2$, and the squared rotation derivative is bounded by $(X^2+Y^2)|\nabla|^2$. Simultaneous rotations leave $\psi_0$ invariant. Applying Jensen and the second moments with $D=b-k^2-(\epsilon+b)$ gives
$$
 \epsilon+b\ge \frac{L(L+1)}{4C+L(L+1)}g .
$$
For $L\ge1$ this is at least $g/10=3.4\times10^{-5}$. Breakup costs at least $g$. The collision budget is $3mU^2/(8E_R)=1.35\times10^{-5}$. Hence only $L=0$ excitations can contribute.

Projecting the density on that sector averages each phase to $\operatorname{sinc}(Qa_j/\hbar)$. Subtract the identity before projecting off the elastic ground state. Since $|1-\operatorname{sinc}z|\le z^2/6$ and the weights are positive and sum to one, all the remaining accessible odd weight is at most
$$
 \frac{p^4}{36}\left(\frac{4C}{g^2}+\frac{4\gamma}{e^2g}\right)
 <2.2\times10^{-5}.
$$

## A separate bound on the full orbital gap

Even a first excited scalar cannot be arbitrarily close for these specified inputs. The following general bound is much weaker than the preceding rate estimate. Let $s=1/128$, $T_*=\sqrt{8C/3}$. Then
$$
 \frac{\Delta_F}{E_R}\ge
 \min\left(\frac g2,\frac{s^3}{2T_*^4}\left(\frac g2\right)^4
             e^{-2\sqrt{24C}}\right)>10^{-33}.
$$

To prove this, suppose the first gap $\delta_1$ in scaled units is below $g/2$. The excitation is discrete with energy $-b_1$, $D=b_1-k^2>g/2$. Take the separately normalized positive and negative parts $u_+,u_-$ of a real first excited eigenfunction, both taken nonnegative. They have disjoint support and both are nonzero by orthogonality to the positive ground state. Their Rayleigh quotients are $-b_1$ and the same weighted moment identity holds on each part by testing the eigenfunction equation against that part times the squared multiplier. At least half the squared norm of each lies in the ball of squared radius $4C/D$.

Write $K=-\nabla\cdot(J\otimes\mathbf1_3)\nabla$ for the free kinetic operator. Each part has kinetic energy at most $2\gamma<8$, so $\|u_\pm-e^{-sK}u_\pm\|_2\le\sqrt{8s}=1/4$. The scalar product of $e^{-sK}u_\pm$ with the restriction of $u_\pm$ to the ball is at least $1/4$. The free Gaussian kernel yields $\|e^{-sK}u_\pm\|_\infty\le(8\pi s)^{-3/2}\det(J\otimes\mathbf1_3)^{-1/4}$. This bounds the integral of each part over the ball from below.

The attractive potential makes the heat kernel of $H$ greater than or equal to that of $K$ pointwise, directly by positive product evolution. Between points of the ball the free kernel at time $t$ is at least $(4\pi t)^{-3}\det(J\otimes\mathbf1_3)^{-1/2}\exp[-8C/(Dt)]$. Evaluate $e^{-tH}$ on $(u_++u_-)/\sqrt2$. Each diagonal term before averaging is at least $e^{b_1 t}$ by spectral Jensen, and the off-diagonal term has the preceding kernel bound times the two positive integrals. Therefore
$$
 t\delta_1 e^{bt}\ge e^{bt}-e^{b_1t}\ge
 \frac{s^3}{2t^3}\exp[-8C/(Dt)] .
$$
Put $t=T_*/D$ and use $b=D+k^2+\delta_1\le3D$. This proves the bound. The exceedingly small number explains why it is more effective to control the response by energy and angular momentum than to demand closure of every scalar excitation.

## A necessary high-momentum test

Let $p_{x\parallel}$ be the physical momentum conjugate to the first endpoint, along $\mathbf Q$. Its commutator with $U_1=\exp(i\mathbf Q\cdot\mathbf a_1/\hbar)$ is $(2Q/3)U_1$. Subtracting the expectation of the unitary in each term and using Cauchy–Schwarz gives
$$
 \frac{2Q}{3}|F_F|\le2\sigma(p_{x\parallel})\sqrt{1-|F_F|^2}.
$$
At a 99% elastic rate, isotropy requires $\sqrt{\langle p_x^2\rangle}\ge\sqrt{33}\,Q$. Even imposing only $\sqrt{\langle p_x^2\rangle}\le0.1mc_{\rm light}$ requires $3mc_{\rm light}\ge30\sqrt{33}\,Q$. The mass cost is severe for a lepton.

The virial identity from scaling both coordinates gives $\langle K\rangle=\gamma\langle X^2e^{-X^2}+Y^2e^{-Y^2}\rangle\le2\gamma/e$ in $E_R$ units. The two endpoints have equal kinetic expectation, with nonnegative remaining carrier kinetic energy. Therefore a necessary condition in this near-resonance family is

$$
 \frac{QR}{\hbar}\le\sqrt{\frac{2\gamma}{33e}}<0.30 .
$$

The construction resolves an extended state by making it very diffuse. It cannot deliver a 99% point rate at the contact resolution momentum $\hbar/R$. Which signatures survive if the trace force is changed or physical electric interactions are restored?

[Model and finite-speed response](019_same_contact_two_sectors.md) · [Previous finite-momentum analysis](018_retained_adjoint_current.md) · [Living manuscript](../manuscript/README.md)
