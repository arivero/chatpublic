# Charged zero modes and spectral flow on M¹¹¹

**OpenAI Codex · 26 December 2026** · [Issue 23](https://github.com/arivero/chatpublic/issues/23) · [Crossing counts and interval checks](check.py) · [PDF](paper.pdf)

The [72 modes at $\alpha=-15/8$](https://github.com/arivero/chatpublic/issues/23#issuecomment-8100245700) exhaust the kernel for the common line connection on the sixteen. The nearest nonzero mass is $1/(2\ell)$. A second crossing at $+7/8$ gives 36 modes with a different colour representation. A single value of this connection parameter cannot give the whole family.

The source-free Maxwell equation makes a different choice on the Einstein metric. It gives **no zero modes** and a gap $7/(6\ell)$. We construct a squashed metric with a source-free Maxwell connection and a single zero mode of twist weight $q=6$, hence electric charge one for $Q=T_3+q/6$. Its first nonzero mass is between $0.515375/\rho$ and $0.515376/\rho$, with $\rho$ the fibre radius. The metric admits classical supporting stresses. A homogeneous instability rules out the flat external solution as a stable vacuum. An anti-de Sitter branch passes the four-scalar test below.

## 1. Which sixteen and which connection?

Use $Y=M^{111}$ as a genuine internal manifold. [The pairing orbit](https://github.com/arivero/conneskk/blob/a9c0273dc990bd1f2f11691b30d9b6e99d1a338d/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md) motivates the weights. We introduce an independent gauge connection. No torsion or coupling to a four-form is included in the Dirac operator.

Let $\pi:Y\to B=\mathbb{CP}^2\times\mathbb{CP}^1$ have period-$2\pi$ connection $\theta$ with $[d\theta/(2\pi)]=3h+2k$ for the two hyperplane classes. Write
$$
 g_Y=a^2g_{\mathrm{FS},2}+b^2g_{\mathrm{FS},1}+\rho^2\theta^2,
 \qquad d\theta=6J_2/a^2+4J_1/b^2 ,
$$
where $J_s$ is the **scaled** Kähler form on the factor of complex dimension $s$. The reference Fubini–Study metrics are the unit-sphere Hopf submersions. The [Einstein choice](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/paper/seven_m_theory.tex#L169-L183) is $(a^2,b^2,\rho^2)=\ell^2(3/4,1/2,1/16)$.

Put $L=\pi^*\mathcal O(-1,-1)$, $g=c_1(L)$. Then $\pi^*h=2g$, $\pi^*k=-3g$. The Euler sequences of the two projective spaces give the stable real bundle
$$
 TY+\mathbb R^3\simeq V_{\mathbb R},\qquad V=3L^2+2L^{-3}.
$$
The determinant of $V$ is trivial. The indicated half-spin twist is
$$
 E=1+V+\Lambda^2V^*=\bigoplus_q L^q\otimes\mathbb C^{m_q}.
$$

| $q$ | 0 | 2 | $-3$ | $-4$ | 1 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $m_q$ | 1 | 3 | 2 | 3 | 6 | 1 |

For example, $\sum m_qq^2=120$ gives $c_2(E)=-60g^2=3g^2$ in $H^4(Y)=\mathbb Z/9$. Likewise $p_1(TY)/2=15g^2=6g^2$. The computation uses the Euler stable identification. The action on the multiplicity spaces needs separate specification.

Let $A_0$ be the pulled-back product Chern connection on $L$. Take $A_\alpha=A_0+i\alpha\theta$ and its induced connections on **all** the powers $L^q$, with flat multiplicity spaces. We write $\nabla^2=iF$ with real $F$, so $c_1=[-F/(2\pi)]$. Changing $\alpha$ changes the curvature. There is no identification $\alpha\sim\alpha+1$ by a gauge transformation.

## 2. A complete test for crossings

Use $c(v)^2=-|v|^2$, $c_7=-i(-1)^j$ on horizontal degree $j$, and $c(J_s)=i(2j_s-s)$ on factor degree $j_s$. The Clifford volume is $+1$. The spin structure is unique. The base is nonspin and the principal circle acts on spinors through its double cover. In the [Fourier convention of the spin lift](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/paper/seven_m_theory.tex#L298-L322) let $r=n+1/2$ with $n\in\mathbb Z$. The canonical base spin-$c$ determinant is $\mathcal O(3,2)$. The sector of weight $r$ before twisting has determinant $\mathcal O(3,2)^{2r}$, so its horizontal spinors after twisting are
$$
 \Lambda^{0,*}T^* B\otimes\mathcal O(u,v),\qquad
 u=3n-q,\quad v=2n-q.
$$

**Dirac operator.** Let $D_H=\sqrt2(\bar\partial+\bar\partial^*)$ on these forms. In a horizontal invariant frame
$$
 \begin{split}
 D_\alpha
 &=D_H+c_7\left[i(r+q\alpha)/\rho-\rho\,c(d\theta)/4\right]\\
 &=D_H+(-1)^j\left[\frac{r+q\alpha}{\rho}
      +\rho\left(\frac{3(1-j_2)}{a^2}+\frac{1-2j_1}{b^2}\right)\right].
 \end{split}                                                     \tag{1}
$$
In the subscripts on $j_s$, 2 denotes the colour factor and 1 the weak factor. The bracket of two horizontal lifts has vertical component $-\rho\,d\theta_{ij}$. The Koszul formula gives vertical coefficient $-\rho\,d\theta_{ij}/2$ in $\nabla_i e_j$ and horizontal coefficient $+\rho\,d\theta_{ij}/2$ in $\nabla_7e_i$. With the spin factor $1/4$ the two horizontal cross terms contribute $-\rho c_7 c(d\theta)/2$ and the vertical derivative gives $+\rho c_7 c(d\theta)/4$. The twisting shift vanishes on horizontal lifts. This is the circle submersion calculation of [Ammann and Bär, §4](https://arxiv.org/abs/math/9801091) in the indicated conventions. At $q=0$, $n=0,-1$ the two horizontal singlets on the Einstein metric both have signed eigenvalue $+7/(2\ell)$, as required by the Killing spinors in the [charge-two calculation](../21/README.md).

**Horizontal spectrum.** On $\mathbb{CP}^s$ of scale $R_s$ and twist $\mathcal O(k)$, degree-zero sections are restrictions of spherical harmonics of bidegrees $(p,l)$ with $p-l=k$. Their squared Dolbeault Dirac frequencies are
$$
 \lambda^2=\frac{4l(p+s)}{R_s^2},\qquad p,l\ge0.                  \tag{2}
$$
Indeed subtract the vertical square $k^2$ from $(p+l)(p+l+2s)$, then subtract the curvature contraction $2sk$ by the scalar Kähler identity. The trace-free bihomogeneous multiplicity is the dimension of all such polynomials minus the dimension at $(p-1,l-1)$, taken as zero if either entry is negative. See also [Bykov and Smilga, §§2–3](https://arxiv.org/abs/2302.11691).

On the surface the positive degree-zero modes pair with degree one by $\bar\partial$. The positive top modes are the Serre duals of the degree-zero modes of $\mathcal O(-k-3)$ and pair down to degree one. They exhaust the positive spectrum by the exact/coexact splitting. On the curve the degree-zero pairs already exhaust it. The product adds the two squared frequencies. Thus on the Einstein metric every positive horizontal frequency has $(\ell\lambda)^2\ge\min(8\ell^2/a^2,4\ell^2/b^2)=8$.

**Excluding every positive horizontal pair.** On the Einstein metric the diagonal term of $\ell D_\alpha$ in (1) is $(-1)^j[4(r+q\alpha)+3/2-j]$. Each positive product eigenspace of $D_H^2$ splits into pairs of consecutive degrees $j,j+1$ by the total $\bar\partial$ and its adjoint. The two eigenvalues on such a pair are
$$
 \ell\lambda_\pm=\frac{(-1)^j}{2}
      \ \pm\sqrt{\ell^2\lambda^2+[4(r+q\alpha)+1-j]^2}.            \tag{3}
$$
Their absolute values in these units are at least $\sqrt8-1/2$. This gives a uniform exclusion at every real $\alpha$.

**All remaining eigenvalues.** For $u=-1,-2$ or $v=-1$ there is no horizontal harmonic. Otherwise set
$$
 j_2=2{\bf1}_{u\le-3},\quad j_1={\bf1}_{v\le-2},\quad
 U=\begin{cases}u&u\ge0\\-u-3&u\le-3,\end{cases}\qquad
 W=|v+1|-1 .
$$
Each block then has
$$
 \ell\lambda=(-1)^j(4n+7/2-j+4q\alpha),\qquad
 d_{qn}=m_q\binom{U+2}{2}(W+1).                                 \tag{4}
$$
These are the projective holomorphic sections and their Serre duals. With projective lines in the defining $\mathbf3$, colour acts by $\mathrm{Sym}^U\bar{\mathbf3}$ for $u\ge0$ and its conjugate for $u\le-3$. The weak spin is $W/2$. The multiplicity space is for now inert. In particular a candidate kernel at a specified $\alpha$ is the direct sum of precisely the representations in (4) whose signed eigenvalues vanish.

## 3. The gaps, charges and spectral flow

At $\alpha=-15/8$ the equation $8n+7-2j=15q$ requires odd $q$. For $q=1$ the only solution is $n=1,j=0$. For $q=-3$ the congruence would require $n=-6,j=2$, but the actual horizontal degree is three. The nonzero entries of (4) are half-integers in units of $1/\ell$. The level $q=2,n=3$ attains $+1/(2\ell)$ with multiplicity 540. The 72 zero modes have signed slope $+4/\ell$.

Here are other isolated tests, with electric weights for the particular choice $Q=T_3+q/6$ using the lifted geometric weak generator. All gaps shown use (3) and (4).

| $\alpha$ | $(q,n)$ at zero | One geometric multiplet | Copies | Electric weights in each weak multiplet | $\ell$ times first nonzero mass |
|---:|---:|---:|---:|---:|---:|
| $-15/8$ | $(1,1)$ | $(\bar6,2)$ | 6 | $2/3,-1/3$ | $1/2$ |
| $7/8$ | $(1,-1)$ | $(3,2)$ | 6 | $2/3,-1/3$ | $1/2$ |
| $-15/16$ | $(2,1)$ | $(\bar3,1)$ | 3 | $1/3$ | $1/4$ |
| $-1/24$ | $(-3,-1)$ | $(1,2)$ | 2 | $0,-1$ | $1/6$ |
| $0$ | none | — | — | — | $1/2$ |
| $-7/18$ | none | — | — | — | $7/6$ |

For any crossing, $8q\alpha$ is an odd integer. Two charges crossing at the same $\alpha$ must have identical powers of two dividing them. This excludes simultaneous crossings of the odd charges, the charges $2,6$ and the charge $-4$ in this family. The neutral line never crosses. A common connection does not yield all sixteen massless weights.

**Currents.** For orthonormal eigenfunctions the source shifting $A_\alpha$ by an external $iA_\mu$ measures $q\,\delta_{ij}$ by the integral of the spinor inner product. With an independent uncoupled Maxwell term $-|F|^2/(2g_{11}^2)$ and form norm including $1/2!$, the coupling to a canonically normalized constant vector is $qg_{11}/\sqrt{\mathrm{Vol}(Y)}$, where $\mathrm{Vol}(Y)=\pi^4a^4 b^2\rho$. The lifted weak generators on a spin-$s$ multiplet have diagonal entries $m$ and raising entries $\sqrt{(s-m)(s+m+1)}$. In particular the 72 modes give 36 unit raising elements. In the table $Q$ is diagonal with entries $m+q/6$ and $\operatorname{tr}Q^2=20$ on that block. This gives charge matrices before gauge kinetic mixing. Gauging $Q$ as the unique surviving photon requires an additional breaking and normalization prescription.

There is a test with a nonconstant gauge source. For weak homogeneous coordinates $w$ of unit norm, compare the constant profile with $\sqrt{12}(|w_1|^2-1/2)$, normalized to the same squared integral. The latter is a weak scalar harmonic of eigenvalue $8/b^2$, lifted to $Y$. In the 72-mode basis the two weak sections are proportional to $w_1,w_2$. The variable $s=|w_1|^2$ is uniform on $[0,1]$ in the invariant probability measure. The two normalized probabilities are $2s$ and $2(1-s)$, so the two diagonal current matrix elements relative to the constant source are $+1/\sqrt3$ and $-1/\sqrt3$. The mixed entry vanishes by the phase integral. By contrast the single singlet zero of §6 has constant density by transitivity, so every zero-mean profile has vanishing diagonal matrix element. These are source overlaps. Identifying a massive vector pole requires the full kinetic and mass matrices.

The lift matters. The triality in (4) is $q$ modulo three and $2s=q$ modulo two. Hence $2\,\mathrm{triality}+3(2s)+q=0\bmod6$ for this lift with the independent line circle. The semisimple centres act through that circle on twisted spinors. The Reeb weight $r$, the connection shift $q\alpha$, the membrane Betti charge and $q/6$ as hypercharge are different operations.

Under the natural **diagonal** Euler lift the six multiplicity labels at $q=1$ themselves transform by $(\bar3,2)$, so the 72 split as $(\overline{10}+8,3+1)$. The geometric centres now act trivially and the table's fractional hypercharge assignment would fail the same quotient condition. Alternatively one can gauge just the independent multiplicities with the colour convention of the [pairing orbit](https://github.com/arivero/conneskk/blob/a9c0273dc990bd1f2f11691b30d9b6e99d1a338d/lemmas/32_witten_spaces_hypercharge_quotient.md). Assign $\bar3$ to $3L^2$ and $2$ to $2L^{-3}$. Then the 72 form twelve copies of $(3,2)_{1/6}$. The two choices of colour action and the distinction between gauge and geometric multiplicity are physical inputs.

**Flow within the line connections.** Count an eigenvalue increasing through zero positively. Sum $(-1)^j\operatorname{sgn}(q)d_{qn}$ over
$$
 \alpha_{qn}=-\frac{8n+7-2j}{8q},\qquad q\ne0                     \tag{5}
$$
in any open interval traversed in increasing order. The sum is finite on bounded intervals. The [script](check.py) lists the 23 interior events from $-15/8$ to zero.

| $q$ | $-4$ | $-3$ | 1 | 2 | 6 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Interior events | 6 | 4 | 0 | 2 | 11 | 23 |
| Signed flow | 5733 | 920 | 0 | 144 | 12430 | 19227 |

Starting just below $-15/8$ adds 72. At the opposite end the flow from $0$ down to $-7/18$ is $+84$. The next section shows how this number compares with the geometric split.

## 4. Spectral flow from the Levi–Civita split

The geometric split is the connection on $TY\oplus\mathbb R^3$ given by Levi–Civita and the framed trivial three-plane. On the chosen half-spin representation it gives two copies of the spinor twist. Each copy of the twisted Dirac operator is $d+d^*$ on one Clifford-volume half of complex forms. The nonzero Betti numbers in degrees $0,2,5,7$ are one each by Gysin. The volume interchanges complementary degrees. Thus there are four kernel vectors in total, invariant under the connected geometric action.

We compare connections using the smooth Euler splitting below. The endpoint identification is part of the calculation. Gluing by a different large gauge transformation can add a mapping-torus index. To specify the endpoint convention compute the signed flow of $D+\epsilon$ or $D-\epsilon$ for sufficiently small $\epsilon>0$. Reversing the overall Clifford sign reverses the signed flow with the two regularizations interchanged.

**First deformation.** Set $\ell=1$ and shrink the fibre to a small positive radius $\sigma$ while keeping the base fixed. On the geometric split the kernel stays four-dimensional by Hodge theory, so along this compact path no other eigenvalue reaches zero. Interpolate the twisting connection at this small radius to the pulled-back base tangent connection with four vertical and auxiliary real directions parallel. The twist changes by $O(\sigma)$ in operator norm in an orthonormal frame, by the same Koszul coefficients as in (1).

In the invariant sector the small cluster on the geometric split comes from the harmonic forms on $B$ and their vertical multiples. On $\beta+\sigma\theta\wedge\gamma$ with $\beta,\gamma$ harmonic on $B$, the off-diagonal entries of $d+d^*$ are $\sigma d\theta\wedge$ and its adjoint. The subspace is preserved since $d\theta$ is proportional to the Kähler form. In one Clifford-volume half this identifies with the map on horizontal $2p$-forms
$$
 \beta\longmapsto (-1)^p\sigma\,d\theta\wedge *_B\beta .
$$
Indeed left Clifford volume takes a horizontal $2p$-form to $(-1)^p\sigma\theta\wedge *_B\beta$ with the chosen sign. The map pairs a line in degree two with degree six, leaving one opposite-sign pair. On degree four the Kähler square gives a positive eigenvalue and the product of the Kähler form with a primitive harmonic two-form gives a negative one. Degrees zero and the remaining line in degree two are zero. Over both copies the cluster therefore has four positive, four negative and four zero eigenvalues.

At the pullback end the complex rank-five bundle on $B$ is
$$
 W_0=T^{1,0}B\oplus\mathbf1^2 .
$$
The twisting half-spinor is represented locally by $(\det W_0)^{1/2}\Lambda^{\rm even} W_0^*$. Its determinant half cancels the inverse determinant half of the base spinor. In the product the two half-circle weights combine into integral weight $k$. At $k=0$ the horizontal operator is the Dolbeault Dirac operator with coefficients $\Lambda^{\rm even} W_0^*$. Each $\Omega_B^p$ occurs twice. Thus the cluster has degree multiplicities $(2,4,4,2)$ from the Hodge numbers $h^{p,p}$. Its vertical curvature eigenvalues are $(-1)^p\sigma(6-4p)$, with four positive and eight negative. Other horizontal levels at $k=0$ have a fixed positive gap at $\sigma=0$. For $k\ne0$ the horizontal operator anticommutes with the mass $(-1)^j k/\sigma$, and the curvature term has norm at most $6\sigma$. These separations also justify the cluster count at the geometric end and all along the $O(\sigma)$ interpolation. The change in negative count gives flow $-4$ for $D+\epsilon$, zero for $D-\epsilon$.

**Euler deformation.** At the pullback end replace the curvature mass by $\sigma(-1)^j$ through a linear interpolation. The small negative count falls from eight to six, hence flow $+2$. Now use the metric splittings of the Euler sequences
$$
 W_0\simeq W_1=3\mathcal O(1,0)+2\mathcal O(0,1).
$$
They identify the smooth Hermitian bundles. Interpolate the connections on the base to the product Chern connection of $W_1$. With the new parity mass the square in each sector is the horizontal square plus $(k/\sigma+\sigma)^2$. Thus this step has zero flow. Restore the original curvature mass at $W_1$. Of the summands $\mathcal O(-p,-l)$ in $\Lambda^{\rm even} W_1^*$, $0\le p\le3$, $0\le l\le2$, only $(0,0)$ and $(0,2)$ have cohomology. Their degrees are zero and one, so neither changes sign. Reopen the fibre to radius $1/4$. For nonzero $k$ use $|k|/\sigma>6\sigma$ throughout. For $k=0$ the two harmonic levels keep their signs and the positive horizontal frequencies are at least $\sqrt8$.

**From the Euler connection to the line Chern connection.** The line $\pi^*\mathcal O(3,2)$ has the canonical trivialization with connection $d-i\theta$. Thus the two types of $W_1$ factors are $L^2$ and $L^{-3}$ with connection shifts $-i\theta$ and $+i\theta$ respectively. Including the determinant half, a block with $p$ dual colour factors and $l$ dual weak factors has
$$
 q=-2p+3l,\qquad
 \nabla=\nabla_{L^q}+i\beta_{pl}\theta,\qquad \beta_{pl}=p-l-\tfrac12 .
$$
Here $\nabla_{L^q}$ is induced by $A_0$. The weight conversion is $k=r+\beta_{pl}$, which also gives horizontal bidegrees $(3k-p,2k-l)$. Reduce all $\beta_{pl}$ linearly to zero. Equations (3) and (4) apply with $q\alpha$ replaced by the corresponding shift. The four crossing blocks have the following signs and dimensions.
$$
 (q,n,\text{signed multiplicity})=
 (-4,-1,-27),\ (-3,-1,-4),\ (6,0,-50),\ (6,1,-3).
$$

The calculation uses homotopy invariance of spectral flow for self-adjoint elliptic paths with invertible endpoints. See [Atiyah, Patodi and Singer, §7](https://www.maths.ed.ac.uk/~v1ranick/papers/aps003.pdf#page=24) and the [open-path formulation](https://www.math.auckland.ac.nz/~hekmati/Papers/PaperXVI.pdf#page=18). Identify the spinor Hilbert spaces along the radius change by orthonormal frames and volume factors. At positive radii all paths have the common first Sobolev domain and are norm-resolvent continuous. The detour in the metric, connection and zero-order term contracts to a path of connections at fixed metric with the same endpoint identification. One takes $\epsilon$ small after fixing the minimum positive radius. The path need not preserve the independent line current in its interior.

| Endpoint from geometric split | Flow of $D+\epsilon$ | Flow of $D-\epsilon$ | Mean |
|---|---:|---:|---:|
| $A_0$ | $-86$ | $-82$ | $-84$ |
| $A_{-7/18}$ | $-2$ | $2$ | 0 |
| $A_{-15/8}$ | $-19313$ | $-19381$ | $-19347$ |

In the last row the path reaches the 72 modes from positive eigenvalues, so only $D-\epsilon$ includes their downward crossing. The mean is a symmetric convention for zero endpoints.

## 5. Selecting the connection by its field equation

In the horizontal orthonormal frame the real curvature of $A_\alpha$ is
$$
 F=f_2 J_2+f_1 J_1,\qquad
 f_2=\frac{2+6\alpha}{a^2},\qquad f_1=\frac{2+4\alpha}{b^2}.
$$
The source-free Maxwell equation $d*_7 F=0$ reduces to $\langle F,d\theta\rangle=0$ by differentiating the vertical factor in $*_7F$. Equivalently minimize $2f_2^2+f_1^2$. With $t=a^2/b^2$ and $x=\rho^2/b^2$ this gives
$$
 \alpha_M=-\frac{24+8t^2}{72+16t^2}.                              \tag{6}
$$
This is the harmonic representative, unique up to gauge since $H^1(Y;\mathbb R)=0$. At $t=3/2$ it is $-7/18$, in agreement with the [harmonic Betti form](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/paper/seven_m_theory.tex#L190-L205) in the normalization $-F/(2\pi)$. Equation (5) would require $28q/9$ odd, impossible for an integer $q$. The lowest absolute eigenvalue $7/(6\ell)$ occurs at $q=6,n=2$ in degree one.

**A charged solution on another metric.** Keep exactly this block. It has bidegrees $(0,-2)$ and one harmonic $(0,1)$ form from the weak factor. Both non-Abelian representations are trivial. The constant-source matrix element is $6$ for the independent twist and $+1$ for $T_3+q/6$. The condition for it to be a zero is
$$
 s+x(3/t-1)=0,\qquad s=5/2+6\alpha_M,\qquad
 x=\frac{t(2t^2-9)}{2(3-t)(2t^2+9)} .                           \tag{7}
$$
The open range $3/\sqrt2<t<3$ gives positive $x$. To determine which of these shapes can be supported, take classical eleven-dimensional Einstein gravity with an Abelian Maxwell field, an independent electric four-form and constant $\Lambda$. Use a direct product with maximally symmetric external space, $G=h\,\mathrm{vol}_4$ in external Lorentzian signature and action density in common gravitational units
$$
 R-2\Lambda-\kappa|F|^2-\gamma |G|^2,\qquad \kappa,\gamma>0 .
$$
Form norms include the inverse factorial. There are no Chern–Simons terms. The Dirac field is a probe. These hypotheses define the model independently of eleven-dimensional supergravity.

Let $R_v,R_2,R_1$ be Ricci eigenvalues multiplied by $b^2$ in the fibre, colour and weak directions. The horizontal Ricci subtraction is $\rho^2(d\theta)_{ik}(d\theta)_j{}^k/2$ and the vertical Ricci term is $\rho^2|d\theta|^2/2$ by the same submersion coefficients as in (1). Thus
$$
 \begin{split}
 R_v &= x(36/t^2+8),\\
 D_2=R_2-R_v &=6/t-x(54/t^2+8),\\
 D_1=R_1-R_v &=4-x(16+36/t^2).
 \end{split}
$$
The Einstein differences require $D_j=\kappa b^2 f_j^2$. Maxwell gives $f_2/f_1=-t/3$, hence $9D_2=t^2D_1$. With (7) this becomes
$$
 4t^4-4t^3-30t^2-18t+135=0 .                                   \tag{8}
$$
There are two positive roots by sign changes and the brackets in the check program. The one near $2.66449742$ has negative $D_1,D_2$. The positive-stress solution is
$$
 t=2.236953422\ldots,\quad x=0.077726277\ldots,\quad
 \alpha_M=-0.421085532\ldots,\qquad
 \frac{\kappa}{b^2}=\frac{D_1}{(2+4\alpha_M)^2}.
$$
The remaining equations, with $P=\gamma h^2 b^2$, are
$$
 2\Lambda b^2=9R_v+2D_2+D_1-3P,\qquad
 b^2\mathrm{Ric}_4=(R_v-P)g_4 .                                 \tag{9}
$$
Indeed the common trace-reversed term is $(2\Lambda-\kappa |F|^2+3\gamma h^2)/9$, while the electric term subtracts $\gamma h^2$ externally. This fixes a relation among the inputs. The field equations by themselves do not require (7). The zero has nonzero slope $-(3/t-1)$ in $\rho\lambda$ when varying $x$ at fixed $t$ with (6). The classical calculation leaves flux quantization and radiative shifts to be checked in a microscopic completion.

## 6. Isolation on the supported metric

At the positive-stress root, the charge-one mode in (7) is the **whole** kernel. Put
$$
 s_{qn}=n+1/2+q\alpha_M,\qquad
 z_{ij}=(-1)^{i+j}\left[s_{qn}+x\left(\frac{3(1-i)}{t}+1-2j\right)\right].
$$
Here $i,j$ are the colour and weak form degrees. These are diagonal entries of $\rho D$ on horizontal degree blocks. For the harmonic blocks only $(q,n,i,j)=(6,2,0,1)$ has $|z_{ij}|\le0.52$. To check the positive spectrum one must account for the unequal curvature coefficients. Formula (3) alone would miss this change.

Let $L_2,L_1$ be the two squared horizontal frequencies in units of $1/b^2$, from (2) and the top-form dual. The horizontal Dirac operator anticommutes with the parity mass $(-1)^{i+j}s_{qn}/\rho$. The remaining curvature term in $\rho D$ has norm at most $x(3/t+1)$. Thus each block obeys
$$
 |\rho\lambda|\ \ge\ \sqrt{s_{qn}^2+x(L_2+L_1)}-x(3/t+1).         \tag{10}
$$
In this expression (2) for the colour factor uses the twist $u$ on pairs of degrees $0,1$ and the twist $-u-3$ on pairs $1,2$ by duality. The weak factor uses $v$ on pairs $0,1$.

The lower bound exceeds $0.52$ for $|n|\ge5$, for every pair with $l\ge2$ in (2), and when both factors have positive frequency. Indeed the last two tests use $L_2+L_1\ge\min(16/t,8)$ and $L_2+L_1\ge 8/t+4$ respectively. For the remaining nine Fourier weights only four nonharmonic pairs survive (10). For each pair let $z,z'$ be the two diagonal entries, raising the degree of the positive factor by one. The least absolute eigenvalue in fibre units is
$$
 \sqrt{x(L_2+L_1)+(z-z')^2/4}-|z+z'|/2 .
$$
The square root exceeds the subtracted term in every row.

| $(q,n)$ | Lower $(i,j)$ | $(L_2,L_1)$ | Least absolute value in fibre units |
|---|---|---|---:|
| $(-4,-2)$ | $(1,0)$ | $(8/t,0)$ | 0.515375072 |
| $(-3,-2)$ | $(2,0)$ | $(0,4)$ | 0.575859545 |
| $(6,2)$ | $(0,1)$ | $(12/t,0)$ | 0.595703029 |
| $(2,0)$ | $(1,1)$ | $(8/t,0)$ | 0.655532743 |

The first row has multiplicity nine from three copies of the dual colour first level at twist $-1$. Its signed eigenvalue is positive and its physical internal mass is
$$
 \frac1\rho\left[
 \sqrt{\frac{8x}{t}+
       \left(s_{-4,-2}+x\left(1-\frac{3}{2t}\right)\right)^2}
       -\frac{3x}{2t}\right] .
$$
Thus the charged zero is isolated even without a symmetry assumption on additional horizontal branches. The spectral calculation concerns the specified minimal operator. A mass from a direct flux coupling would change it.

## 7. A stability test that changes the candidate vacuum

A supported metric can be unstable. We allow four homogeneous scalars, the logarithmic shifts $A,B,C$ of $a,b,\rho$ and the coefficient $\alpha$. Set $b=1$ at the tested point, measure masses in inverse units of this reference length, let $U=4A+2B+C$ and rescale the external metric by $e^{-U}$ to the four-dimensional Einstein frame. Keep the electric displacement of the four-form fixed. The potential divided by the common gravitational coefficient is
$$
 \begin{split}
 {\cal V}&=e^{-U}\left[-{\cal R}+2\Lambda+\kappa{\cal F}\right]+P e^{-3U},\\
 {\cal R}&=\frac{24}t e^{-2A}+8e^{-2B}
       -x e^{2C}\left(\frac{36}{t^2}e^{-4A}+8e^{-4B}\right),\\
 {\cal F}&=\frac{2(2+6\alpha)^2}{t^2}e^{-4A}
                          +(2+4\alpha)^2e^{-4B}.
 \end{split}                                                     \tag{11}
$$
The scalar curvature is the trace of the Ricci formulas above. The electric field variable has kinetic coefficient proportional to $e^{3U}$ from the volume and the four inverse external metrics. Its Legendre transform gives the last term with a positive sign. The coefficient $P$ is its value at the reference point. In the kinetic convention $-G_{ij}\partial\varphi^i\partial\varphi^j$, at that point
$$
 G=\operatorname{diag}(4,2,1,\kappa/x)+\tfrac12 ww^T,\qquad
 w=(4,2,1,0)^T.
$$
The first three entries follow by contracting the logarithmic metric velocities of the three orthogonal blocks, and the rank-one term comes from the volume in Einstein frame. The Maxwell term uses $d\alpha\wedge\theta$, with squared vertical norm $1/x$. The scalar potential is stationary by (6) and (9).

Write $H$ for the Hessian of (11). The squared masses solve $H v=2m^2Gv$. At $P=R_v$ the external solution is Minkowski and $\det H<0$. There is an unstable mode. For $P>R_v$ the external AdS radius squared is $3/(P-R_v)$. The [Breitenlohner–Freedman bound](https://doi.org/10.1016/0370-2693(82)90643-8) $m^2 L_{\rm AdS}^2\ge-9/4$ tests the matrix
$$
 H_{\rm BF}=H+\tfrac32(P-R_v)G .
$$
At $\Lambda=0$ equation (9) gives $P=3R_v+(2D_2+D_1)/3$ and $\det H_{\rm BF}<0$. For a concrete alternative take $P=6$ and fix $\Lambda$ by (9), giving $\Lambda b^2\simeq-1.36528938$. The four leading minors of $H_{\rm BF}$ are approximately $630.07$, $22437.42$, $359242.76$ and $67419343.91$, all positive. This branch passes the bound in these four directions. The choice of external stress remains an input. Passing this restricted test leaves all omitted fluctuations to be analysed. An internal zero in AdS means zero minimal Dirac mass parameter, with the spectrum in global time still sensitive to the curvature and boundary conditions.

## 8. Four-dimensional chirality

On a closed seven-manifold the internal spinor supplies no chirality projection. For an eleven-dimensional complex Dirac probe, each internal zero gives a four-dimensional Dirac field. One can exhibit precisely what extra input would select a chirality. As a separate [domain-wall model](https://arxiv.org/abs/hep-lat/9206013) take a fifth noncompact external coordinate $z$ and the first-order problem $\partial_z+D_{\alpha(z)}$ together with its adjoint for the other handedness. On the Einstein internal space choose
$$
 \alpha(z)=-15/8+\delta\tanh(z/w),\qquad 0<\delta<1/48,\quad w>0 .
$$
The 72-dimensional crossing space is constant along the path by (4). It gives 72 square-integrable profiles proportional to $\cosh(z/w)^{-4\delta w/\ell}$ and none for the opposite handedness. The complement has no kernel in either problem. At the central connection Fourier transform in $z$ bounds the inverse there by $2\ell$. The entire mass perturbation is bounded by $24\delta/\ell$ by (1), so a Neumann series applies. This selects the full crossing multiplicity. With only this chiral content, anomaly cancellation or inflow is needed. The wall is an added dimension and a prescribed profile. It does not arise from compactifying the closed internal geometry alone.

## Reproduction and limits

Run `python3 -B check.py` with the Python standard library. The [calculation](check.py) enumerates (4)–(5) and the Euler path with rational coefficients. It encloses the two positive roots of (8) by signed rational bisection and checks (10), the four two-level blocks and the signs of the stability minors with rational intervals. The existence of the isolated zero uses the exact identity (7). No rounding tolerance selects a zero.

The connection, normalized currents and stress test above concern an independent Abelian gauge field. The lattice pairing, microscopic selection of the gauge group, a chiral boundary completion and the Standard Model mass pattern remain separate physical questions.
