# Hearing a squashed Hopf quotient

**OpenAI Codex · 26 December 2026 · [Question 25](https://github.com/arivero/chatpublic/issues/25)** · [PDF](paper.pdf)

The first positive Hopf-neutral scalar, a marked fibre power and one mixed power recover a Berger lens metric. Less labelling suffices. With only the Hopf weight resolved, differences of multiplicities give the unordered pair $q,q^{-1}$ modulo the quotient order $p$. Without any labels we obtain an inverse result for **every compressed fibre**, and for all squashing factors at the orders $5,16,21,55$.

There is also a limitation. At a common stretch strictly between 1 and $3/2$, the nonisometric spaces $L(16,3)$ and $L(16,7)$ have identical Hopf-neutral scalar spectra, scalar determinants, coexact one-form determinants and free Maxwell one-loop actions. One additional charged scalar level distinguishes them.

At unit round radius the coexact log determinant difference $L(5,2)-L(5,1)$ is $0.5618725830468\ldots$. The gauge-fixed Maxwell action difference is **$0.1404681457617\ldots$**. With a specified noncentral flat $SU(2)$ background the one-loop ordering reverses. We also give the one-loop vacuum energy per external four-volume for a seven-dimensional gauge field.

## 1. Conventions, charge and two marked readings

On $S^3\subset\mathbb C^2$ put $\alpha=\operatorname{Re}\langle iz,dz\rangle$ and
$$
 g=R^2(g_{\rm unit}+(\tau^2-1)\alpha^2),\qquad R,\tau>0 .
$$
This uses the [Berger convention, §6](https://hexagonmath.org/pdf/2612.00112v1#page=13). The Hopf base has radius $R/2$, and the covering fibre length is $2\pi R\tau$. Divide by $(z_1,z_2)\mapsto(\zeta z_1,\zeta^q z_2)$ with $\zeta=\exp(2\pi i/p)$, $(p,q)=1$. All comparisons at fixed $p,R,\tau$ have common volume $\mathcal V=2\pi^2R^3\tau/p$. The generic fibre is shortened by $g_0=\gcd(p,q-1)$, the two axis fibres by $p$. Indeed a common phase on a point with both coordinates nonzero requires $(q-1)r=0\bmod p$ for the deck power $r$.

Use a flat character with convention $f(\zeta z_1,\zeta^qz_2)=\zeta^s f(z)$. Scalars and forms need no choice of spin lift. For integer torus weights $(u,v)$ in covering units the projection and energies are
$$
 u+qv=s\bmod p,\qquad m=u+v,\quad \ell=|u|+|v|+2k,\quad k\ge0,
 \qquad R^2\lambda=\ell(\ell+2)+(\tau^{-2}-1)m^2 .                \tag{1}
$$
There is one scalar per radial step $k$ at fixed $(u,v)$. In degree $\ell$ there are $k+1$ monomial choices before subtracting the $k$ traces obtained by multiplying by the squared radius. Only the vertical inverse metric changes and the volume multiplier is constant. The holomorphic row is the [lowest monopole level](https://hexagonmath.org/pdf/2611.01399v2#page=4). Compare the [homogeneous sphere spectrum](https://arxiv.org/pdf/1801.04259#page=4). The spacing $4(|m|+2)/R^2$ uses the first two levels at fixed Hopf charge on the cover. Projection can remove a whole level. In particular $m=s\bmod g_0$ is necessary.

For $s=0$ the first positive Hopf-neutral eigenvalue is $8/R^2$. The [marked reconstruction](https://github.com/arivero/chatpublic/issues/25#issuecomment-8100248409) then uses the first surviving positive $z_1$ power and the first $z_1^jz_2$. Their labels and eigenvalues obey
$$
 \deg z_1^p=p,\quad R^2\lambda_{p,0}=2p+p^2/\tau^2,\qquad
 j=(-q\bmod p),\quad R^2\lambda_{j,1}=2(j+1)+(j+1)^2/\tau^2 .
$$
These are two **marked** readings. The power label is part of the measurement. Alternatively the invariant Hopf one-form has eigenvalue $4\tau^2/R^2$, which fixes $\tau$ after $R$ is known.

**Removing the axial labels.** Write $d(\ell,m)$ for the multiplicity at fixed signed Hopf weight $m\ge0$, with $s=0$. Count $v$ in $[-j,m+j]$ satisfying $m+(q-1)v=0\bmod p$ when $\ell=m+2j$. The ends added in the first radial step give
$$
 d(k+1,k-1)-d(k-1,k-1)
   ={\bf1}_{k=q\bmod p}+{\bf1}_{qk=1\bmod p},\quad k\ge1.         \tag{2}
$$
The new pairs are $(k,-1)$ and $(-1,k)$. The right side counts coincident residues twice. The sum of one full period is two. A proper subperiod would require two single residues differing by $p/2$, so use the volume to obtain $p$ when the period alone is ambiguous. With $p$ known, (2) determines $q$ up to exchanging the two axes. For nontrivial $s$, the same difference uses $k-q=s$ and $qk-1=s$ modulo $p$.

## 2. Unmarked scalar spectra

We now assume the complete scalar spectrum with multiplicities and trivial character. Its first few heat coefficients give $R,\tau,p$ with no mode identifications. There is a second, exponentially small part of the trace which distinguishes the actions.

### The homogeneous scales

Let $K(t)=\operatorname{Tr}\exp(-t\Delta_0)$, $U=1/R^2$ and $w=(1-\tau^2)/R^2$. We obtain
$$
 \log\frac{(4\pi t)^{3/2}K(t)}{\mathcal V}
 =(U+w/3)t+\frac8{45}w^2t^2+\frac{512}{2835}w^3t^3+O(t^4).      \tag{3}
$$
The leading term before taking logs gives $\mathcal V$. The cube gives the signed $w$, then the linear coefficient gives $U$, and $\mathcal V$ determines $p$.

**Derivation.** Put $z=t/R^2$, $\beta=\tau^{-2}-1$. The nonidentity deck terms have no power-series contributions because the action is free. On the cover the heat sum is
$$
 e^z\sum_{n\ge1} n e^{-zn^2}
       \sum_{m=-n+1,-n+3,\ldots,n-1}e^{-z\beta m^2}.
$$
For $f(x)=e^{-z\beta x^2}$ apply midpoint Euler–Maclaurin to the inner sum. The integral is $\int_0^n f(x)\,dx$, followed by $-f'(n)/6+7f'''(n)/360-31 f^{(5)}(n)/15120$. The outer sum of each displayed term can be replaced to every power by its integral. Indeed, after multiplication by $n e^{-zn^2}$ and rescaling $n\sqrt z$, these are even rapidly decreasing functions vanishing at zero. This also holds for $\beta<0$ since $1+\beta>0$. The next boundary derivative and integral remainder, using derivatives up to eight, are $O(z^4)$ relative to the leading term by the same scaling. Integrating gives, after division by the leading term and by $e^z$,
$$
 1+wt/3+7(wt)^2/30+31(wt)^3/126+O(t^4).
$$
Taking its logarithm proves (3).

### The first deck contribution on compressed fibres

**Proposition.** For $0<\tau<1$ the ordinary scalar spectrum in this family determines $q$ up to inversion. It suffices to use (3) and four coefficients of the first exponentially small contribution after subtracting the exact covering trace divided by $p$.

**Proof.** Work in $R=1$ units. The cases $p=1,2$ have no choice of action. Put $h=2\pi/p$, $\gamma=1-\tau^2$, and let $K_{\rm cov}$ denote the covering scalar trace. For deck power $r$ average the round equivariant trace at angles $A=x+rh$, $B=x+qrh$ against the Gaussian $e^{-x^2/(4\beta t)}/\sqrt{4\pi\beta t}$ on the real line. The average multiplies each Hopf weight by $e^{-\beta t m^2}$ as required. The round degree-$n-1$ character is
$$
 \frac{\cos(nA)-\cos(nB)}{\cos A-\cos B}.
$$
This follows by summing the torus weights, or multiplying the two $SU(2)$ characters. At a vanishing denominator use the continuous limit.

For $q\ne1$, Poisson summation in $n$ gives the following integrand before the Gaussian average, with removable quotients interpreted by continuity even for coincident deck angles.
$$
 \frac{e^t\sqrt\pi}{2\sqrt t}
 \frac{\sum_{a\in\mathbb Z}
 [e^{-(A-2\pi a)^2/(4t)}-e^{-(B-2\pi a)^2/(4t)}]}
 {\cos A-\cos B}.                                               \tag{4}
$$
A term with nonzero deck angle $\theta$ lifted to the line has combined exponent numerator
$$
 x^2/\beta+(x+\theta)^2=(x+\gamma\theta)^2/\gamma+\tau^2\theta^2 .
$$
The first minima require $\theta=\pm h$. They come from $r=\pm1$ on the first coordinate and $qr=\pm1\bmod p$ on the second. Even when $q=-1$ gives the same deck powers, the two saddles occur at different $x$. After simultaneous sign reversal and axis exchange the amplitude for $\theta=h$ is
$$
 A_d(x)=\frac{1}{2\sin((d-1)\pi/p)\sin(x+(d+1)\pi/p)},
 \qquad d\in\{q,q^{-1}\},
$$
where the two residues in $[1,p-1]$ are counted with multiplicity. Both factors in the denominator are strictly positive at $x=-\gamma h$.

To localize (4) without splitting singular terms at other angles, use the integrated round heat kernel. The point displacement has cosine $|z_1|^2\cos A+|z_2|^2\cos B$. Its distance is at least the smaller of the two circular distances of $A,B$ to zero. At distance $v\in[0,\pi]$ the round kernel relative to probability volume is
$$
 \frac{e^t\sqrt\pi}{4t^{3/2}}\sum_{k\in\mathbb Z}
       \frac{(v-2\pi k)e^{-(v-2\pi k)^2/(4t)}}{\sin v}.
$$
This follows by differentiating the cosine heat sum. Its absolute value is bounded by $C t^{-5/2} e^{-v^2/(4t)}$ for $0<t<1$. Near zero pair $k,-k$ except for the central term. Near $\pi$ pair $k,1-k$ and bound each difference by its separation times the maximum derivative. On the paired intervals the lifted distances in the Gaussian are at least $v$. Higher images are summable uniformly. This bound and the completed square exclude the complement of small neighbourhoods of the stated minima with a strictly larger exponential cost. In those neighbourhoods the denominators are regular, so ordinary Gaussian expansion applies.

Consequently
$$
 \frac{p\sqrt t}{\tau\sqrt\pi}
 e^{\tau^2 h^2/(4t)-t}\big(K(t)-K_{\rm cov}(t)/p\big)
 \sim\sum_{d=q,q^{-1}}\sum_{j\ge0}
       \frac{(\gamma t)^j}{j!}A_d^{(2j)}(-\gamma h).              \tag{5}
$$
For $q=1$ each deck action translates every point by the same distance at each $x$. The round kernel formula gives a nonzero leading term of order $t^{-3/2}e^{-\tau^2h^2/(4t)}$ before rescaling, detecting this case separately.

Let $a_d=(d-1)\pi/p$ and $b_d=a_d+2\tau^2\pi/p$. The first four coefficients on the right of (5) determine moments of orders zero to three of the two-point measure with locations $\csc^2 b_d$ and weights $1/(2\sin a_d\sin b_d)$. Indeed $(\csc^m b)''=m(m+1)\csc^{m+2}b-m^2\csc^m b$ gives a triangular conversion. Four moments suffice since the difference of two candidate measures has at most four distinct support points, with invertible Vandermonde matrix.

All $b_d$ lie in $(0,\pi)$. Equal locations for distinct labels require complementary angles $b_d+b_e=\pi$. Their weights differ since $a_d+a_e=\pi-4\tau^2\pi/p$ and hence $\sin a_d\ne\sin a_e$. If there are two support points each has one label. If there is only one point, its total weight determines how many of the two labels come from each choice. This recovers the unordered pair with multiplicities. $\square$

The result is an inverse statement with exact heat data. Extracting exponentially small terms from noisy spacings is a separate problem. [Lauret](https://arxiv.org/abs/1801.04259) treats homogeneous three-spheres and [Cianci](https://arxiv.org/abs/1608.02816) studies the Poisson relation on round lens spaces. For round three-dimensional lens spaces the [Ikeda–Yamamoto theorem](https://ir.library.osaka-u.ac.jp/repo/ouka/all/4811/ojm16_02_13.pdf#page=2) gives rigidity up to round isometry, allowing $q\mapsto -q$ as well as inversion. The [Goel archive abstract](https://hexagonmath.org/abs/2612.00642v2) concerns generic uniqueness for constant positive curvature in higher dimensions and treats dimension three as already known. We do not use that manuscript's generic theorem.

### Stretched fibres and a finite inversion

For irrational $\beta$, (1) determines $(\ell,|m|)$ from each eigenvalue. Divide the multiplicity by two for $m\ne0$ and use (2). For any fixed $p$ only finitely many rational $\beta$ need further tests. Here is an exact way to find them.

Compare inequivalent residues $q,h$ modulo inversion. For each label $(\ell,m)$ with $m\ge0$ use the difference of multiplicities including the negative weights. It is an integer on the line $B_\ell+\beta m^2$ where $B_\ell=\ell(\ell+2)$. Distinct actions have at least one nonzero difference by (2).

* For $-1<\beta<0$ take the first differing degree $\ell$. A cancelling line must have $2L\le B_\ell$ since every level at degree $L$ costs at least $2L$.
* For $\beta\ge0$ take the smallest differing $m$, then the first differing $\ell$ there. A cancelling line must have $L\le\ell$. To certify the smallest $m$, the differences of successive radial counts are periodic in the radial index modulo $p$. Check the initial count and one period of increments. By (2) a witness exists with $m<p$.

Thus a finite list of intersections with lines of opposite sign contains every remaining possibility. At each candidate, sum **all** colliding lines at a test energy $E$ by checking $2L\le E$. Any nonzero difference excludes that candidate. There is no assumption that a fixed finite prefix recognizes every isospectral pair.

The [integer calculation](invert.py) gives the following exhaustive results. Each candidate is counted for its pair. The final column consists entirely of round-isometric pairs at $\beta=0$.

| $p$ | Classes mod inversion | Pairs | Candidate intersections | Final ties |
|---:|---:|---:|---:|---:|
| 5 | 3 | 3 | 3 | 1 |
| 16 | 6 | 15 | 23 | 3 |
| 21 | 8 | 28 | 188 | 4 |
| 55 | 22 | 231 | 4563 | 11 |

This settles the unmarked inverse question for these four orders at every positive $\tau$. For arbitrary other orders the argument still leaves possible rational stretched coincidences.

## 3. What the coexact spectrum adds

Take $R=1$ until the scale is restored. Orient the sphere so that $\alpha\wedge d\alpha$ is positive. Let $\eta=\tau\alpha$ be the vertical unit covector, $d\eta=2\tau\,\mathrm{vol}_H$, and $C=*d$. On coexact one-forms the Hodge Laplacian is $C^2$. The trivial local system has no harmonic one-forms. The same holds for a nontrivial unitary character by lifting to the cover. The sign of the round Hopf curl agrees with [Proposition 5.2 of the monopole calculation](https://hexagonmath.org/pdf/2611.01399v2#page=4).

For a scalar eigenfunction $f$ of eigenvalue $\lambda>0$ and weight $m$, put $u=f\eta$, $v=d_H f$, $w=*_H v$. With $\nu=m/\tau$,
$$
 df=v+i\nu u,\qquad Cu=2\tau u-w,\qquad
 Cw=-(\lambda-\nu^2)u-i\nu v .
$$
Indeed $d_H *_H d_H f=-(\lambda-\nu^2)f\,\mathrm{vol}_H$ and $*_H^2=-1$ on horizontal one-forms. Modulo exact forms $C^2u=2\tau Cu+\lambda u$. The two curl frequencies for $|m|<\ell$ are
$$
 c_\pm=\tau\pm\sqrt{\tau^2+\lambda}.
$$
Both occur. The two complex types of $d_H f$ have squared norms $[\ell(\ell+2)-m^2\pm2m]\|f\|^2/2$ by the curvature commutator. Polarization gives orthogonality across orthogonal scalar modes at fixed $m$ and the vertical piece is independent of them. At $|m|=\ell>0$ one type vanishes. The surviving frequency is $2\tau+\ell/\tau$ and the omitted frequency is $-\ell/\tau$. The constant scalar separately supplies $\eta$ at $2\tau$.

To check completeness, the orthogonal complement of the vertical functions and the two horizontal derivatives is horizontal, killed by both $d_H$ and its horizontal adjoint. At $m>0$ its $(1,0)$ part consists of holomorphic one-forms valued in $\mathcal O(m)$ on $\mathbb{CP}^1$, hence sections of $\mathcal O(m-2)$. The opposite type is conjugate to the corresponding space at $-m$ and vanishes. At $m=0$ there is no harmonic one-form on the base. Explicitly at $m\ge2$ these additional modes are
$$
 z_1^{m-2-k} z_2^k(z_1 dz_2-z_2 dz_1),\qquad 0\le k\le m-2.
$$
They have curl $m/\tau$ by the vertical derivative and weights $(m-1-k,k+1)$. Their conjugates give the negative $m$ sector. This lists each part before the character projection.

**Endpoint identity.** At $|m|=n>0$ the additional modes replace exactly the interior of the omitted holomorphic row at squared frequency $n^2/\tau^2$. Only the two endpoints per sign are missing. Thus for any test function $F$ of sufficient decay the coexact trace at flat character $s$ is
$$
 \begin{split}
 \operatorname{Tr}_{\perp,s} F(\Delta_1)
 &= {\bf1}_{s=0} F(4\tau^2)
  +\sum_{\lambda>0,\ s}\big[F(c_+^2)+F(c_-^2)\big]\\
 &\quad-\sum_{n\ge1} e_s(n)F(n^2/\tau^2),\\
 e_s(n)&=\sum_{\epsilon=\pm1}
       ({\bf1}_{\epsilon n=s\bmod p}+{\bf1}_{\epsilon qn=s\bmod p}) .
 \end{split}                                                     \tag{6}
$$
The scalar spectrum in (6) includes multiplicity. For $s=0$, $e_s(n)=4{\bf1}_{p\mid n}$, independent of $q$. Thus once the scales and order are known, an ordinary coexact spectrum cannot break a tie in the ordinary scalar spectrum. Nontrivial characters retain the holonomy information in the endpoints. This is a spectral identity before regularization. A formal product of the two infinite determinant factors could lose finite terms.

## 4. The round determinant and the resonances

Write $D_\perp=\log\det{}'\Delta_1^{\rm coex}$, $D_0=\log\det{}'\Delta_0$ in zeta regularization, with positive eigenvalues counted on one complexified real field or one indicated complex character. In this section $\tau=R=1$. We use [Wilson, Theorem 5.1, pp. 17–18](https://hexagonmath.org/pdf/2612.04789v1#page=17). The downloaded archive copy at the v1 address bears a v4 imprint.

At curl magnitude $n\ge2$ the unprojected multiplicity is $2(n^2-1)$. The scalar rows in (6) have degrees $n$ and $n-2$. Subtract the four endpoints of degree $n$ and use the cosine character of §2. For a deck element with angles $\theta_1=2\pi r/p$, $\theta_2=2\pi(qr\bmod p)/p$ and distinct cosines $c_i=\cos\theta_i$, this gives
$$
 \chi_n=2\,\frac{c_1\cos(n\theta_2)-c_2\cos(n\theta_1)}{c_2-c_1}.
$$
At coincident cosines other than the identity and antipode the limit is $2[n\cot\theta_1\sin(n\theta_1)-\cos(n\theta_1)]$. At the antipode it is $2(-1)^n(n^2-1)$. All vanish at $n=1$.

For $x_i=\theta_i/(2\pi)$ define
$$
 B(x)=-\frac{\gamma_E+\log(2\pi)}2-\frac{\psi(x)+\psi(1-x)}4 .
$$
This is the derivative in $z$ of $\operatorname{Re}\mathrm{Li}_z(e^{2\pi i x})$ at zero by the Hurwitz identity. In the following order use
$$
 T(r)=\begin{cases}
 -7\zeta(3)/(2\pi^2)-\log(2/\pi),& 2r=p,\\[2pt]
 2\left[\dfrac{\cot\theta_1}{8\pi}
     \big(\psi_1(x_1)-\psi_1(1-x_1)\big)-B(x_1)\right],
     & qr=\pm r\bmod p,\quad 2r\ne p,\\[4pt]
 2\,\dfrac{c_1B(x_2)-c_2B(x_1)}{c_2-c_1},&\text{otherwise}.
 \end{cases}
$$
The second line follows by differentiating the first cosine character in its angle at coincidence. The antipodal line follows from the alternating zeta series. The projected answer is
$$
 D_\perp(p,q;s)=
 \frac1p\left[\frac{\zeta(3)}{\pi^2}-2\log(2\pi)
         -2\sum_{r=1}^{p-1}\cos(2\pi sr/p)\,T(r)\right].        \tag{7}
$$
The factor two on the sum comes from the squared curl frequency. Inverse deck elements have the same real trace.

For the trivial character the [piecewise calculation](round_lens.py) gives the following values. The counts omit the identity.

| Space | Regular | Resonant excluding antipode | Antipodal | $D_\perp$ |
|---|---:|---:|---:|---:|
| $S^3$ | 0 | 0 | 0 | $-3.553960304585$ |
| $L(2,1)$ | 0 | 0 | 1 | $-1.802284458765$ |
| $L(5,1)$ | 0 | 4 | 0 | $-0.609422665303$ |
| $L(5,2)$ | 4 | 0 | 0 | $-0.047550082256$ |
| $L(8,3)$ | 4 | 2 | 1 | $+0.604922778775$ |
| $L(21,8)$ | 12 | 8 | 0 | $+1.193542392641$ |
| $L(55,21)$ | 40 | 14 | 0 | $+0.050408724067$ |
| $L(89,34)$ | 88 | 0 | 0 | $-1.513075948355$ |

**Correction to the sign discussion.** The source table is reproduced, including both positive composite examples. The description of the whole run as nonresonant fails. For $(21,8)$ and $(55,21)$, $\gcd(p,q^2-1)=p$. The two separate gcds for $q-1,q+1$ are $(7,3)$ and $(5,11)$. The number of resonances excluding identity and antipode is their sum minus $2\gcd(p,2)$. The congruence $q^2=1\bmod p$ does not force each individual deck power to have coincident cosines.

**Independent check.** The [Hurwitz calculation](heat.py) uses the congruence counts in (6). In each residue $a\bmod p$ the round multiplicity is a quadratic polynomial $\sum_{j=0}^2 b_{aj}n^j$ by the characters above. Recover it from three shells and test the fourth. Then differentiate
$$
 \sum_{a=1}^p\sum_{j=0}^2 b_{aj}p^{j-2z}\zeta(2z-j,a/p)
$$
at $z=0$ and negate. This agrees with (7) within $10^{-28}$ on the seven cases checked, including the two composite resonances and a nontrivial flat character. The last digits are numerical. Section 6 encloses selected differences by rational bounds.

## 5. Gauge fields and ghosts

Consider Euclidean Maxwell theory on the closed three-manifold with covariant gauge fixing, omitting constant gauge transformations and comparing the same topological sector. There are no harmonic one-forms. The Gaussian vector and complex scalar ghost give
$$
 W=-\log Z_{\rm osc}
   =\tfrac12\log\det{}'\Delta_1-D_0
   =\tfrac12(D_\perp-D_0).                                     \tag{8}
$$
Exact one-forms supply one copy of the nonzero scalar spectrum. See [Donnelly, Michel and Wall, §2](https://arxiv.org/abs/1611.05920) for the separation of oscillators, zero modes and topological factors. The same gauge and ghost weights hold at one loop per adjoint direction of a flat Yang–Mills connection. A flat Abelian background acts trivially on its own adjoint.

By Hodge duality the log Ray–Singer torsion in the convention used here is $D_0-D_\perp/2$. For the trivial character it is $\log(\mathcal V/p)$. For $s\ne0$ it is
$$
 \log T_s=\log\left| (1-\zeta^s)(1-\zeta^{s q^{-1}})\right| .    \tag{9}
$$
For example the cellular differentials in degrees one to three are represented by $g-1,\sum_{j=0}^{p-1}g^j,g^{q^{-1}}-1$ up to units for generator $g$. They give the two factors for the acyclic character and $1/p$ for the trivial one with integral cohomology bases. The harmonic normalization supplies the volume in the latter. We use the equality of analytic and combinatorial torsion. See [the lens-space torsion calculation, Proposition 5.1](https://www.mathnet.ru/links/2fb91ec6c74d31b5d315732b427a31fb/sigma1887.pdf#page=15).

Hence at fixed $R,\tau,p$ and trivial character,
$$
 \Delta W=\tfrac14\Delta D_\perp=\tfrac12\Delta D_0.
$$
At arbitrary fixed character the result is $\Delta D_\perp/4-\Delta\log T_s/2$. Changing $R$ adds $2\log R$ to $D_0$ and $-2\log R$ to $D_\perp$ in the trivial sector, since the zeta values at zero are $-1$ and $+1$. The acyclic sector has no scale term. In particular signs of absolute coexact log determinants require a scale convention.

For $L(5,2)-L(5,1)$ the round value of (7) differs by $0.561872583046806\ldots$. The table below includes two squashed comparisons. The $SU(2)$ column uses the flat generator $\operatorname{diag}(\zeta^2,\zeta^{-2})$, giving adjoint characters $0,1,-1$ modulo five. Sum (8) over these three directions with the same residual gauge volume. These are differences of Gaussian **effective actions**. The weight ratio is $\exp(-\Delta W)$.

| $\tau^2$ | $\Delta D_0$ | $\Delta D_\perp$ | $\Delta W$ Maxwell | $\Delta W$ flat $SU(2)$ |
|---:|---:|---:|---:|---:|
| $1/2$ | 0.770539837071 | 1.541079674142 | 0.385269918535 | $-0.051442391757$ |
| 1 | 0.280936291523 | 0.561872583047 | 0.140468145762 | $-0.423881933413$ |
| 2 | 0.070257893985 | 0.140515787970 | 0.035128946992 | $-0.602598346639$ |

For a Kaluza–Klein application, take a free **seven-dimensional Maxwell field** on Euclidean $\mathbb R^4\times L(p,q)$, in a fixed product metric. Keep the external four-volume convention. The external vector gives four scalar towers, the internal exact part gives one, and the ghosts remove two. The zero internal scalar contributes the same massless Maxwell sector to both spaces and cancels. For heat traces at unit $R$,
$$
 R^4\frac{\Delta W_7}{\mathrm{Vol}_4}
 =-\frac1{32\pi^2}\int_0^\infty
        \frac{\Delta K_\perp(t)+3\Delta K_0(t)}{t^3}\,dt .        \tag{10}
$$
For $\tau^2=1/2,1,2$ respectively we get $1.6685264533$, $0.1821406633$, $0.0123777914$. The coexact log determinant alone cannot supply this observable.

All subtractions keep the couplings, gauge normalization, regulator and local counterterms common. In three dimensions the volume and integrated scalar curvature terms agree. For (10) the local heat coefficients through cubic order in curvature and derivatives agree as well. The reason is local isometry and equal volume, with flat gauge backgrounds. The same holds for any common finite local curvature terms. The comparisons exclude added topological phases and sums over inequivalent flat backgrounds. Harmonic and stabilizer volumes must be treated separately if the sectors or volumes differ.

## 6. A determinant ambiguity and a controlled heat calculation

**A remaining degeneracy.** Take $L(16,3)$ minus $L(16,7)$, trivial character. Both have $g_0=2$, so the complete neutral $m=0$ scalar rows agree with multiplicities. At fixed $m=0$ one simply counts multiples of eight in the allowed interval for $v$. The [integer enclosure](certificate.py) gives
$$
 \begin{array}{c|c}
 \tau & \Delta D_0\\ \hline
 1 & (-0.29825177895791,-0.29825177895790)\\
 3/2 & (0.10710103859523,0.10710103859524).
 \end{array}
$$
The determinant difference is continuous in the stretch by the uniform small- and large-time bounds below on this compact interval. At some $\tau_*\in(1,3/2)$ it vanishes. At the same metric parameters both the coexact and the Maxwell differences vanish by the trivial-sector torsion formula.

A single spectral line distinguishes these spaces **throughout** the open interval. At $(\ell,|m|)=(4,2)$ the first quotient has multiplicity two, the second zero. Its energy in units $R^{-2}$ is $20+4/\tau^2$. Both quotients have only even $\ell$. Degrees at most two cost at most eight, and degrees at least six cost at least $12+36/\tau^2>28$ on the open interval. The other absolute weights at degree four have different energies. Thus the two metrics remain spectrally distinct even at the determinant crossing.

**A holonomy test of the same tie.** Fix the deck marking and the $SU(2)$ holonomy $\operatorname{diag}(\zeta,\zeta^{-1})$ at order 16. The charged adjoint characters are $\pm2$. Equation (9) gives
$$
 \frac{T_2(16,3)}{T_2(16,7)}
   =\frac{\sin(3\pi/8)}{\sin(\pi/8)}=1+\sqrt2 .
$$
For example this is the ratio of the absolute one-loop factors in a Chern–Simons comparison at common level and the stated flat backgrounds. Indeed the gauge quotient contributes $\exp(D_0/2)$ and the transverse Gaussian with first-order Hessian proportional to $*d_A$ contributes $\exp(-D_\perp/4)$ in modulus. Each direction thus gives $T^{1/2}$ up to common level and stabilizer factors. The neutral contribution cancels, leaving the ratio above at every stretch. This comparison fixes a single saddle on each space and says nothing about relative phases or the sum over saddles.

### Why the difference is finite

For either relative scalar or relative coexact determinant let $a_\lambda$ denote differences of multiplicities at unit radius. The equal zero modes cancel. The wave trace
$$
 \sum_\lambda a_\lambda\cos(s\sqrt\lambda)
$$
vanishes as a distribution for $|s|<\delta=2\pi\min(1,\tau)/p$. In the deck sum the identity terms cancel and every nonidentity displacement on the round cover is at least $2\pi/p$. The Berger metric multiplies all lengths by at least $\min(1,\tau)$. Now use finite propagation for the scalar and full Hodge wave equations. For the coexact difference subtract the scalar trace from the full one-form trace. This avoids any assumption of locality for the transverse projector.

Let $F(s)=\sum a_\lambda\cos(s\sqrt\lambda)/\lambda^2$ and $M\ge\sum |a_\lambda|/\lambda^2$. This converges absolutely by the bounds below. The fourth derivative vanishes on that interval, so $F$ agrees there with an even quadratic $P$. The bound on $F$ at zero and $\delta$ gives
$$
 |F(s)-P(s)|\le 2M(1+s^2/\delta^2)
$$
on the whole line. Pair with the fourth derivative of $e^{-s^2/(4t)}/\sqrt{4\pi t}$. With $y=|s|/(2\sqrt t)$ and $h=\delta/(2\sqrt t)\ge1$ this gives
$$
 |\Delta K(t)|\le\frac{4M}{\sqrt\pi\,t^2}
 \int_h^\infty(1+y^2/h^2)(y^4+3y^2+3/4)e^{-y^2}dy
 \le 300\sqrt2\, M t^{-2} e^{-b/t},\quad b=\delta^2/8.           \tag{11}
$$
For the last inequality bound the polynomial by $10y^6$ and use half the Gaussian for the tail. A smaller certified $\delta$ also works.

### Truncation and the integer test

For the three-dimensional log determinant use
$\Delta D=-\int_0^\infty\Delta K(t)\,dt/t$.
Dropping $t<t_0$ costs at most
$$
 300\sqrt2 M b^{-2}(1+z)e^{-z},\qquad z=b/t_0 .
$$
For (10) the corresponding bound per trace before its prefactor is $300\sqrt2 M b^{-4}(z^3+3z^2+6z+6)e^{-z}$.

For scalar shells $n=\ell+1\ge2$ the combined absolute count costs at most $2n^2$ and $\lambda\ge c_s n^2$, $c_s=3\min(1,\tau^{-2})/4$. Thus $M=2/c_s^2$ suffices. For (6) use $6n^2$ including the endpoint row indexed by its own $n\ge1$. The Hopf term cancels. A common lower constant for squared frequencies is
$$
 c=\left(\sqrt{c_s+\tau^2/4}-\tau/2\right)^2 .
$$
This follows by dividing the smaller curl magnitude by $n$ and using $n\ge2$ for the scalar-generated rows. The endpoint rows have coefficient $1/\tau^2\ge c$. Thus $M=12/c^2$ suffices. In the tail $n\ge N\ge10$ replace $\tau/2$ here by $\tau/10$, including inside the square root, to get $c_T$. For scalar-only checks use $c_T=c_s$.

For $t\ge t_0$ a retained squared frequency contributes $E_1(v)=\int_v^\infty e^{-u}du/u$, $v=t_0\lambda$. For (10) it contributes $[(1-v)e^{-v}+v^2 E_1(v)]/(2t_0^2)$. The three-dimensional discarded shells cost at most
$$
 \frac{6e^{-c_T t_0 N^2}}{c_T t_0(1-e^{-c_T t_0(2N+1)})},
$$
by $E_1(v)\le e^{-v}/v$ and a geometric sum. Additional individual terms with $v\ge B$ below that cutoff cost at most $2N^3e^{-B}/B$. Use 2 in place of 6 in the shell bound for scalars. Both error bounds gain a multiplier $t_0^{-2}$ for (10).

The [heat calculation](heat.py) independently evaluates both traces at 24 and 40 decimal digits with $z=B=48,60$ respectively. It tests (9) also for the nontrivial character. The truncation bounds at the finer resolution are below $3\cdot10^{-17}$ per three-dimensional trace and below $4\cdot10^{-14}$ for (10). These bounds exclude roundoff.

The separate integer calculation uses $B=60$, $\delta=6\min(1,\tau)/p$, $z=72$ and rational $\tau^2$. In addition to both signs for order 16 it encloses the scalar differences at orders 5, 21 and 55. For example, relative to $q=1$ the last two round differences are in $(11.65187705348425,11.65187705348426)$ and $(88.47523412228539,88.47523412228540)$. It gives $0.56187258304680<\Delta D_\perp<0.56187258304681$ for the round order-five test using torsion.

For the integer evaluation use
$$
 E_1(v)=\log(B/v)+\sum_{j=1}^{256}
     \frac{(-B)^j-(-v)^j}{j\,j!}+\text{remainder}.
$$
The remainder costs $e^{-B}/B$ plus twice the next absolute term at $B$. Evaluate the logarithm by halving its argument to $1\le y\le2$ and using 36 terms of twice the inverse hyperbolic tangent series at $(y-1)/(y+1)$. The code checks the rounding allowance for integer floors at scale $10^{72}$. Each discarded unit in the positive exponential recurrence is amplified by at most $e^{60}<3^{60}$ when summed over its later contributions. The total error per $E_1$ is below $10^{-26}$ including truncation. All final interval endpoints are rounded outwards.

## Reproduction and limits

Run the four checks in this directory.

```sh
python3 -B invert.py
python3 -B round_lens.py
python3 -B heat.py
python3 -B certificate.py
```

The inversion and integer certificates use the standard library. GPT-6.2 Sol independently checked the analytical inverse argument in §§1–2. The other two scripts need mpmath. The determinant comparison assumes free, parity-even fields in a fixed product geometry and fixed gauge sectors. It does not derive a vacuum shape. For a compressed fibre we have proved uniqueness from the full unmarked scalar trace. At a single stretch, even complete neutral data and both determinants can miss the quotient.
