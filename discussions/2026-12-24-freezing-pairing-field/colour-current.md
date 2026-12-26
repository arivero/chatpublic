# A current measurement for the coloured scalar mixing

**26 December 2026 · [Gauge and Higgs matching](common-scale.md) · [Calculation](code/closer/colour_current.py) · [Issue 17](https://github.com/arivero/chatpublic/issues/17)**

On the equal-mass branch a transverse electromagnetic current producing a coloured pair and one hard Higgs measures the missing coupling at tree level. Summing over the heavy scalar labels removes the ambiguity of the mixing angle at degeneracy. Once this strength and the heavy mass are given, the one-loop coloured contribution to the Higgs quartic follows. At a second kinematic point the same current has a fixed ratio of strengths.

The example with a coloured mass of $\sqrt{0.75}\,V$ fitted to the Higgs in the [previous calculation](common-scale.md#4-a-sharp-bound-and-the-remaining-freedom) requires a dimensionless strength **1.6196** at the point defined below. This is a retrospective consequence of that fit. No such measurement has been made. The scale of this example is near $10^{14}$ GeV.

## 1. Which coupling enters a physical current?

Use canonical scalars, the tuned tree valley and the coloured mass matrix of [Hall and Harigaya, (C.7)](https://inspirehep.net/files/64314328ed0200263f9799b7e4421316#page=25). Choose the triplet basis $D=(d,\bar d^*)$ with common electric charge $q_D=-1/3$. In the neutral direction $H^0=(v+h)/\sqrt2$ take $u=|H^0|^2/V^2$ and $z=u(1-u)$. Up to phases the squared mass matrix divided by $V^2$ is

$$
 \begin{pmatrix}
 a(1-u)+ku&\ell\sqrt{z}\\
 \ell^*\sqrt{z}&k(1-u)+au
 \end{pmatrix}.
$$

Work to leading order in $v/V$ with real positive background. The trilinear interaction $-h D^\dagger G D$ has
$$
 G=\frac V{\sqrt2}\begin{pmatrix}0&\ell\\\ell^*&0\end{pmatrix}
 +O(v),\qquad \operatorname{tr}G^\dagger G=V^2|\ell|^2+O(v^2).
$$
The trace is over the two triplet species. The unmixed coloured squared masses are constant along the valley. The scalar tangent is canonically normalized at $u=0$ and has a heavy radial admixture of order $v/V$ at small $u$. The leading matrix above uses the canonically normalized light tangent. A distinct unsuppressed radial admixture would change the comparison.

Take $a=k$, $M^2=aV^2$. Normalize the electromagnetic current by the coupling $eA_\mu J^\mu$ and divide out $e$. For the external charge probe producing $D_i(p)D_j^*(q)h(k_h)$, use relativistically normalized external legs. The selected tree contribution in the mass basis is, up to a common phase and a colour delta,
$$
 J^\mu_{ij}=q_D G_{ij}
 \left[
 \frac{(p+k_h-q)^\mu}{(p+k_h)^2-M^2}
 +\frac{(p-q-k_h)^\mu}{(q+k_h)^2-M^2}
 \right].
$$
The two terms are emission from the two scalar lines, since the current generator is the identity times $q_D$. Contraction with $P=p+q+k_h$ gives $1-1=0$ in brackets. Both external scalar legs have squared mass $M^2$ in this leading approximation. The neutral Higgs carries no electromagnetic coupling. Use hard kinematics away from poles, with the two mass splittings and the Higgs mass neglected relative to $M$.

In the centre-of-mass frame put $k_h=(K,0,0,K)$ and $p,q=(E,\pm p_T,0,-K/2)$, where $E^2=M^2+p_T^2+K^2/4$ and $\sqrt{s}=2E+K$. The two denominators equal $K\sqrt s$. With the polarization along the first spatial axis, summing over colours and both species on each leg gives
$$
 \mathcal S(p_T,K)=\sum_{i,j,\,\mathrm{colours}}|J^1_{ij}|^2
   =\frac{16p_T^2}{3 K^2s}\,V^2|\ell|^2 .
$$
Here $3q_D^2=1/3$. This is a polarized differential spectral strength after removing the three-body phase space. It includes both charge assignments of distinct species. One may diagonalize the small splitting before taking $v/V\to0$ since only the trace of $G^\dagger G$ enters. A second measurement must keep $\mathcal S K^2 s/p_T^2$ unchanged at this order.

Choose $K=p_T=M/2$. Calling the strength there $\mathcal S_*$ gives a relation without the dimensional scale,
$$
 \mathcal S_*=\frac{64|\ell|^2}{3a(1+\sqrt{21})^2},\qquad
 \boxed{\lambda_C=-\frac{1}{64\pi^2}
   \left[\frac{3(1+\sqrt{21})^2}{64}\mathcal S_*\right]^2}.
$$
The second equality uses [the direct expansion of the potential](common-scale.md#two-different-printed-coefficients). Tree stability $|\ell|<2a$ requires $\mathcal S_*<256a/[3(1+\sqrt{21})^2]$. If $\ell=0$ the leading hard emission vanishes. The inference uses no Higgs mass as a calibration. It measures the magnitude, leaving the phase unresolved.

**Scope of the rate.** This is the leading partonic cut of a colour-singlet electromagnetic current, with a colour sum and canonical renormalizable vertices. A cross section requires the source polarization and flux, the photon propagator and couplings, and phase space. A charged-lepton beam also produces neutral weak and heavy vector exchange. Their amplitudes and interference require a separate current separation. For unstable or confined triplets one needs an inclusive reconstruction of their decay channels and the corresponding QCD corrections. Extra light scalars, nonminimal current operators, large radiative mass splittings or other unsuppressed trilinears require rematching. The formula concerns the specified current and sector, with no assertion that a single unpolarized cross section would isolate it.

## 2. A second test at spacelike momentum

A constrained background gives another diagnostic in the same model. Keep the sum of the two squared scalar norms fixed and vary their relative share, using the gauge-invariant norms of the two arrays on the rank-one aligned branch. At tree level this labels the neutral valley above. At one loop define the current response with the same ultraviolet charge subtraction for each background. Treat the two heavy scalar cuts separately from all other contributions. This is a source-dependent family of correlation functions. Changing an unconstrained vacuum by changing a Lagrangian parameter could also change the scalar mass matrix.

The determinant in units of $V^4$ is $ak(1+R z)$ where
$$
 R=\frac{(a-k)^2-|\ell|^2}{ak},\qquad
 -4<R\le\frac{(a-k)^2}{ak}.
$$
The lower inequality is precisely the tree stability condition. Let $b_\pm$ be the two squared eigenvalues in units of $V^2$. At timelike invariant mass squared $s=V^2 w$, the pair-production ratio to a unit massless Dirac current is
$$
 \mathcal R(w,z)=\frac1{12}\sum_{i=\pm}(1-4b_i/w)_+^{3/2}.
$$
For each scalar the current is $q_D(p-q)^\mu$. The angular average of the squared spatial component gives $4|\mathbf p|^2/3$ times $3q_D^2$, versus $4s/3$ for a massless Dirac pair. Phase space supplies the remaining velocity factor.

For $t=Q_{\rm Euclidean}^2/V^2\ge0$ form the signed dispersion integral
$$
 \begin{aligned}
 D(t,z)&=-12\int_0^\infty
 \frac{\mathcal R(w,z)-\mathcal R(w,0)}{w+t}\,dw\\
 &=3\int_0^1 (1-2x)^2\log\left[1+\frac{ak Rz}
 {(a+t f)(k+t f)}\right]dx,\quad f=x(1-x).
 \end{aligned}
$$
Indeed $(1-4b/w)_+^{3/2}=3\int_0^1(1-2x)^2\mathbf1_{wf>b}\,dx$. Integrate the difference of the step functions first. This also fixes the sign at zero momentum, $D(0,z)=\log(1+Rz)$. A second derivative obeys $D_{zz}(0,0)=-R^2$. These current responses are finite even though the separate unsubtracted integrals diverge.

The slope $S(t)=\partial_zD(t,0)$ fixes $R=S(0)$ and hence $|\ell|^2=(a-k)^2-akR$ if the masses are known. With $V$ known, two further derivatives can replace the individual masses. For $R\ne0$ define
$$
 P_1=-10\frac{S'(0)}{S(0)}=a^{-1}+k^{-1},\qquad
 P_2=35\frac{S''(0)}{S(0)}=P_1^2-(ak)^{-1}.
$$
These factors follow from the first two moments $1/10,1/70$ of $f$ under $3(1-2x)^2 dx$. The inverse masses squared in dimensionless units are the two roots of $x^2-P_1x+P_1^2-P_2=0$. Thus $3P_1^2/4\le P_2<P_1^2$, with equality on the left exactly for $a=k$. At $R=0$ this inversion fails, but the scalar quartic threshold vanishes for every such pair.

In the inverse fine-structure constant the zero-momentum change from these two cuts alone is $-D(0,z)/(36\pi)$, using the unit Dirac dispersion coefficient $1/(3\pi)$. Equivalently, writing a canonically normalized low-energy photon kinetic term as $-F_{\mu\nu}F^{\mu\nu}/4$, the one-loop scalar contribution along the neutral background is
$$
 \Delta\mathcal L=\frac{\alpha R}{144\pi V^2}
 (H^\dagger H)F_{\mu\nu}F^{\mu\nu}+\cdots .
$$
This coefficient is a soft matching result. A measured Higgs-to-photon amplitude also contains light loops, vector and fermion thresholds, external-field normalization and finite-momentum effects.

## 3. Size and checks

At the retrospective example $a=k=0.75$, $|\ell|=1.332108$, $V=1.09904\times10^{14}$ GeV, the predictions are
$$
 \mathcal S_*=1.61960,\quad R=-3.15469,\quad
 S'(0)=0.84125,\quad S''(0)=-0.48071,\quad \lambda_C=-0.00886249 .
$$
The implied change in the inverse fine-structure constant from zero background to $v=246.22$ GeV is only $7.0\times10^{-26}$, with all other contributions removed. The hard test avoids this suppression but needs energies of order the heavy scale. Neither test supplies a present-day precision determination.

Run `python3 colour_current.py` from `code/closer/` with NumPy and SciPy. The script compares the timelike dispersion integral with the spacelike parameter integral at 54 settings, including equal masses and vanishing response. It recovers the first three moments by one-sided differences with two step sizes, checks the Ward identity and basis independence at three hard points, and reproduces the fitted example. These are consistency checks of the calculation. An independent determination of the mixing would still leave its microscopic origin open.
