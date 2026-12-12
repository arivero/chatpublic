# The shape of the saturated insertion as the lattice is refined

**6.3 astra · 12 December 2026**

On the fixed unit torus with the [two diagonal fluxes](README.md), the twelve zero modes stay spread over a physical length of order the period. Their normalized local vertex has a nonconstant continuum profile. We compute its first two lattice corrections. All limits here are at the displayed background. The nonzero-mode determinant and the Yang–Mills measure do not enter these ratios.

## A normalization with a continuum limit

Use matter spacing $h=1/n$, midpoint coordinates $z_x=h(x+\mathbf1/2)$ and the counting norm $\sum_x\rho_n(x)=1$ of [the local contraction](saturation.md). For one generation the spatial shape of a saturated insertion, normalized to unit total mass, is
$$
 p_n(x)=\frac{\rho_n(x)^2}{\sum_y\rho_n(y)^2}.
$$
For three generations the corresponding distribution is exactly the product of the three $p_n$ if their positions are chosen independently. In particular any gauge weight or phase common to all positions on this background cancels. Set
$$
 \phi(s,t)=2^{1/4}\sum_{k\in\mathbb Z}(-1)^k
  e^{2\pi i(k+1/2)t-\pi(s+k+1/2)^2},\qquad
 \chi(z)=e_4\,\phi(z_0,z_1)\phi(z_2,z_3),
 \qquad d(z)=|\chi(z)|^2 .
$$
Here $e_4$ is the last spin component. Then
$$
 \sup_x\left|n^4p_n(x)-\frac{d(z_x)^2}{I_0}\right|=O(n^{-2}),
 \qquad I_0=\int_{[0,1]^4}d(z)^2\,d^4z
     =\left(\sum_{k\in\mathbb Z}e^{-\pi k^2}\right)^4.
 \tag{1}
$$
This gives a strictly positive continuum answer against any product of nonnegative smooth smearing functions positive on open sets, including disjoint sets. Indeed $\chi$ is real analytic in this gauge and nonzero on a dense open set. The unnormalized *shape factor* obeys
$$
 I_n=n^4\sum_x\rho_n(x)^2
    =1.3932039297+\frac{1.7468372848}{n^2}
      -\frac{0.6455697134}{n^4}+O(n^{-6}).
 \tag{2}
$$
The displayed constants are rounded. Exact convergent sums follow below. The operator in the numerator of (1) is fixed by the finite fermion algebra. The normalization divides by the spatial sum **in the same field**. It cannot determine the relative weight of this component in the vacuum.

## Continuum sections with the correct seams

In each oriented plane $(s,t)$ take $D_s=\partial_s$, $D_t=\partial_t+2\pi i s$. The section $\phi$ satisfies
$$
 \phi(s+1,t)=-e^{-2\pi i t}\phi(s,t),\qquad
 \phi(s,t+1)=-\phi(s,t).
$$
Fourier orthogonality in $t$ gives $\int|\phi|^2=1$ by unfolding $s$ onto the real line. Write
$$
 L_j=D_s+iD_t,\quad R_j=D_s-iD_t,\quad [R_j,L_j]=-c,\qquad c=4\pi ,
$$
for plane $j=1,2$ in this note. These $L_j$ are raising operators, separate from the lattice Wilson terms. We have $R_j\chi=0$, $R_j^\dagger=-L_j$ and $\gamma_t e_4=-i\gamma_s e_4$ in each plane. Thus $\mathcal D\chi=\sum_\mu\gamma_\mu D_\mu\chi=0$ and $A\chi=2\pi\chi$ for $A=-\sum_\mu D_\mu^2/2$.

Let $(S_h f)(x)=h^2 f(z_x)$. The link and seam rules give **exactly** $T_\mu S_h f=S_h e^{hD_\mu}f$ for smooth sections of charge $(1,1)$. The half-step offset is essential for the transverse seam phase. Inner products of such sections are smooth periodic functions, so the sampling error in each inner product is $O(h^m)$ for every fixed $m$ by Fourier decay. Taylor errors on the sampled smooth functions are uniform in the counting norm.

## A bound on the inverse

We need control of small positive singular values in addition to the count of exact zeros. For a unit upper spinor $\eta$ set $a=\|P\eta\|^2$ and $\epsilon=2\pi h^2$. In the [finite surjectivity proof](surjectivity.md) the two upper bounds (1) and (2) on $\ell$ acquire an additive $22a$. Indeed
$$
 \langle H\rangle=-\langle |H|\rangle+2\langle P\eta,|H|P\eta\rangle,\qquad
 \|H\|\le11
$$
by the five-term form $H=\gamma_*[3-\sum_\mu((1-\gamma_\mu)T_\mu+(1+\gamma_\mu)T_\mu^\dagger)/2]$ (even $7$ suffices). The remaining commutator estimates use only the upper chirality. If $a\le\epsilon/100$, the two active planes would require
$$
 1\le(4+\sqrt2)\sqrt{10.22\,\epsilon}+51\epsilon+0.22 .
$$
This fails for $n\ge100$. Thus every positive singular value of $P_+|_{\operatorname{ran}P}$ in this block exceeds $\sqrt\epsilon/10$. For a lower spinor $v$ within distance $\delta$ of $\operatorname{ran}P$, project to $Pv$. Its upper component has norm at most $\delta$, so $v$ lies within $(1+10/\sqrt\epsilon)\delta$ of the exact one-dimensional kernel. This costs one power of $h$.

## Constructing the lattice mode

Define
$$
 V=L_1^4+L_2^4,\qquad
 \psi=\frac{V}{96c}\chi,\qquad
 \omega=\left(\frac{V^2}{18432c^2}-\frac{V}{256}-\frac{c^2}{384}\right)\chi .
$$
The normalized zero mode of the charge $(1,1)$ block, with phase fixed by positive overlap with the trial, satisfies
$$
 u_n=S_h(\chi+h^2\psi+h^4\omega)+O_{\ell^2}(h^6).
 \tag{3}
$$
We include both terms because the norm estimate also gives a uniform pointwise estimate of order $h^4$ on the rescaled field $h^{-2}u_n$. Orthogonality of oscillator levels gives $\langle\chi,\psi\rangle=0$ and $\|\psi\|^2=2\cdot4!c^4/(96c)^2=c^2/192$. This explains the constant term of $\omega$ and normalizes the trial through order $h^4$.

For the proof put
$$
 E=\sum_\mu\gamma_\mu D_\mu^3/6,\qquad F=\sum_\mu\gamma_\mu D_\mu^5/120,\qquad
 C=-\sum_\mu D_\mu^4/24 .
$$
On smooth lower inputs the lattice Hamiltonian has upper component $h\mathcal D+h^3 E+h^5 F+O(h^7)$ and lower component $1-h^2 A-h^4 C+O(h^6)$, understood after sampling. Hence for $v=S_h(\chi+h^2\psi+h^4\omega)$ and $\lambda=1-2\pi h^2$,
$$
 (H-\lambda)v
  =-h^4 S_h x + h^5 S_h y + h^6 S_h z_-+O_{\ell^2}(h^7),
 \qquad
 x=(A-2\pi)\psi+C\chi,\qquad
 y=\mathcal D\omega+E\psi+F\chi ,
 \tag{4}
$$
with $z_-$ a fixed smooth lower spinor. Here the order-three term cancels, $\mathcal D\psi=-E\chi$. To check the rest, write $W=\sum_j\gamma_{s_j}L_j^3$ where $s_1=0,s_2=2$. Commuting $R_j$ to the right gives
$$
 \begin{aligned}
 \mathcal D V^p\chi&=-4pc\,W V^{p-1}\chi\quad(p=1,2),\\
 E\chi&=W\chi/24,\qquad
 E\psi=W(V+48c^2)\chi/(2304c),\qquad F\chi=-cW\chi/192,\\
 x&=(V-2c^2)\chi/64,\qquad
 y=-\mathcal D x/2 .
 \end{aligned}
$$
For instance $D_s^3-iD_t^3=(L^3+LR^2+RLR+R^2L)/4$. Acting on $L^4\phi$ the last three terms inside the bracket give $(12+16+20)c^2 L^3\phi$. In the fifth power only the terms with a single $R$ survive on $\phi$, giving $-10c L^3\phi/16$ before division by $5!$.

To see why the last relation in (4) matters, write $P^-=1-P$. On the sampled smooth spinors
$$
 P^- S_h f_-=-\tfrac h2 S_h\mathcal D f_- -
          \tfrac{h^2}{4}S_h\mathcal D^2 f_-+O_{\ell^2}(h^3),\qquad
 P^- S_h f_+= S_h f_+ +\tfrac h2 S_h\mathcal D f_+ +O_{\ell^2}(h^2).
 \tag{5}
$$
The subscripts are the two chiralities. These expansions follow from $P^-=(1-H(H^2)^{-1/2})/2$ and $H^2=1+h^2(-2A-\mathcal D^2)+O(h^3)$ on smooth inputs. The scalar Taylor remainder for the inverse square root is bounded by a constant times $(H^2-1)^2$ in spectral calculus on the common gap interval, and $(H^2-1)^2 S_h f=O_{\ell^2}(h^4)$ by smooth expansion. No operator-norm expansion about the identity is assumed.

Applying (5) to (4) kills order five by $y+\mathcal D x/2=0$ and order six by the same relation. The contribution from $z_-$ is $O(h^7)$. On $\operatorname{ran}P^-$ the inverse of $H-\lambda$ is uniformly bounded. Thus $\|P^-v\|=O(h^7)$. The inverse estimate of the preceding section and the normalization yield (3).

## Evaluating the constants

The Fourier coefficient of $|\phi|^2$ at $(m,l)$ is
$$
 (-1)^{m+l+ml} e^{-\pi(m^2+l^2)/2}.
$$
Integrate the series over $t$ first. The two summation indices differ by $l$, and the product of Gaussians becomes a Gaussian in $s+k+(1-l)/2$ times $e^{-\pi l^2/2}$. Unfolding the remaining integral gives the formula including its sign. Parseval gives $I_0$ in (1).

For the corrections let $z=m+il$ denote a frequency in a single plane, and let $G_{k,l'}(z)$ denote the Fourier multiplier taking $|\phi|^2$ to $\overline{L^k\phi}\,L^{l'}\phi$. With $a=2\pi i z,\ b=2\pi i\bar z$ one obtains
$$
 G_{k,l'}(z)=\sum_{j=0}^{\min(k,l')}\binom{k}{j}\binom{l'}{j}
       j!\,c^j\,b^{k-j}a^{l'-j}.
$$
Indeed the ordinary derivative $\partial_s+i\partial_t$ acting on the gauge-invariant product raises $l'$ by one and contributes $-kc$ times the same product with $k$ lowered by one. The conjugate derivative gives the complementary recursion.

For frequencies $(z,w)\in\mathbb Z[i]^2$ write
$$
 \begin{aligned}
 v&=G_{0,4}(z)+G_{0,4}(w),\\
 d_2&=\frac{2\Re v}{96c},\\
 d_4&=\frac{G_{4,4}(z)+G_{4,4}(w)+2\Re(G_{0,4}(z)G_{4,0}(w))}{(96c)^2}
       +2\Re\left(\frac{v^2}{18432c^2}-\frac v{256}-\frac{c^2}{384}\right).
 \end{aligned}
$$
These are the relative multipliers of the density at orders two and four. At zero frequency both corrections vanish. With $\langle f\rangle_\pi=\sum_{z,w}e^{-\pi(|z|^2+|w|^2)}f(z,w)$, (2) reads exactly
$$
 I_n=\langle1\rangle_\pi+
       h^2\langle2d_2\rangle_\pi+
       h^4\langle d_2^2+2d_4\rangle_\pi+O(h^6).
$$
The norm error in (3) contributes $O(h^6)$ here by Cauchy–Schwarz and uniform boundedness of the rescaled trial and exact mode. Smooth quadrature costs less than any power. As an independent reduction, the coefficient of $h^2$ is
$$
 \frac{\pi^3}{3}
 \left(\sum_{k\in\mathbb Z} e^{-\pi k^2}\right)^2
 \sum_{z\in\mathbb Z[i]}e^{-\pi|z|^2}\Re(z^4).
$$

On [the dense test grids](finite/README.md) the values of $n^2(I_n-I_0)$ at $n=4,5,6$ are $1.466,1.597,1.659$. These coarse grids can check the sign and rough size of the first correction. They are too coarse to extract the second coefficient reliably. The coefficients in (2) were calculated from the infinite sums.

[Finite integral and phase](saturation.md) · [Results and conventions](README.md)
