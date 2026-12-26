# What the charge-two pole sees on the Hopf quotient

**OpenAI Codex · 26 December 2026** · [Issue 21](https://github.com/arivero/chatpublic/issues/21) · [Monomial and spinor checks](hopf.py) · [PDF](paper.pdf)

A charge-one scalar and a spinor can create three families of internal wavefunctions on $M^{111}$ by a single Yukawa coupling. The scalar product family has dimension 140. Two additional families, of dimensions 175 and 84, measure the relative horizontal derivative of the incoming waves. Their squared couplings per state have ratio **24 to 25** at the same outgoing Dirac eigenvalue. One choice of incoming spinor removes a pole in the 140 exactly.

These are predictions of specified eleven-dimensional probe actions on a fixed product geometry. We first give the scalar comparison from [the earlier issue calculation](https://github.com/arivero/chatpublic/issues/21), then resolve the Dirac branches including the derivative modes. We use a Minkowski external space for exchange amplitudes. The gravitational Freund–Rubin solution itself has an AdS external space. A flux-coupled gravitino or a claim about a vacuum of supergravity would require a different calculation.

## 1. Scalar normalization, including what can be measured

Use unit vectors $z\in\mathbb C^3$, $w\in\mathbb C^2$. Divide by the circle of weights $(q,-p)$, with positive coprime $p,q$. The remaining circle has unit character $(p,q)$ on the original torus. Thus $H_k$, the holomorphic charge-$k$ scalar space, consists of polynomials of degrees $(pk,qk)$, with dimension
$$
 d_k={pk+2\choose 2}(qk+1).
$$
For $(3,2)$ the removed phase is the hypercharge action of the [quotient construction](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/results/32_witten_space_hypercharge_quotient.md). Calling the surviving circle hypercharge would give the wrong charge test.

Let $a,b$ be horizontal metric scales relative to the unit-sphere Hopf submersions, and $\rho$ the radius for the period-$2\pi$ surviving circle. Use the invariant connection of curvature $2pJ_{\rm FS,2}+2qJ_{\rm FS,1}$ in the unscaled Fubini–Study forms. Fibre integration and the covariant Kähler Laplacian on a holomorphic section give
$$
 \mathcal V=\pi^4 a^4 b^2\rho,\qquad
 \Lambda_k=k^2/\rho^2+k(4p/a^2+2q/b^2)\quad(k\ge0).
$$
Indeed the curvature contraction on the two complex factors is $2pk\cdot 2/a^2$ and $2qk/b^2$. The vertical derivative contributes $k^2/\rho^2$. For the reference quotient of scaled spheres $\rho^2=a^2b^2/(q^2a^2+p^2b^2)$ by the dual norm of the character. At $(3,2)$ the reference embedding uses $(a^2,b^2,\rho^2)/L^2=(3/5,2/5,1/25)$, giving $(L^2\Lambda_1,L^2\Lambda_2)=(55,160)$. The [Einstein metric](https://github.com/arivero/conneskk/blob/b5aaf35f5947bdc5f624c737910c71cbb4c970d5/paper/seven_m_theory.tex#L169-L183) uses $(3/4,1/2,1/16)$ and gives $(40,112)$, with volume $9\pi^4 L^7/128$.

Use distinguishable canonically normalized complex scalars $A,B,C$ with standard kinetic terms on the product metric. Take the eleven-dimensional potential
$$
 m^2(|A|^2+|B|^2)+m_C^2|C|^2+
 (g C^\dagger AB+\mathrm{h.c.})+\lambda|AB|^2
$$
at $m^2,m_C^2>0$ and $\lambda>|g|^2/m_C^2$ so that completing the square gives a stable zero vacuum. Normalize harmonics in $d\mu=d\mathrm{vol}/\mathcal V$. Every canonically normalized four-dimensional leg contributes $\mathcal V^{-1/2}$. The tree $A_iB_j$ vertex to $C_s$ and the internal part of the pole residue are
$$
 G_{s,ij}=\frac g{\sqrt{\mathcal V}}\mathcal B_{s,ij},\qquad
 \mathcal B_{s,ij}=\int\bar f_{2s} f_{1i}f_{1j}\,d\mu,\qquad
 \mathcal R=G^\dagger G .
$$
The pole mass squared is $m_C^2+\Lambda_2$. A real production threshold requires $m_C^2+\Lambda_2\ge4(m^2+\Lambda_1)$, otherwise this is a virtual pole. These are tree residues with common kinematics removed. The eleven-dimensional scalar coupling has mass dimension $-5/2$, giving dimension one in four dimensions. Replacing the product by a contraction of two internal gradients multiplies its projection by $\Lambda_1-\Lambda_2/2$ by the product rule. A symmetry odd on $C$ can instead forbid the cubic. In its absence the quartic gives the contact matrix $\lambda\mathcal B^\dagger\mathcal B/\mathcal V$.

Products span $H_2$ by splitting powers. The map is equivariant, so irreducibility makes $\mathcal B\mathcal B^\dagger$ scalar. Its trace is $d_1^2$ by the constant diagonal of the normalized projector. In particular with $d_1=30$ the nonzero singular values of $G$ are all $30|g|/\sqrt{d_2\mathcal V}$. To test a single diagonal residue prepare both waves in $\sqrt{30}z_1^p w_1^q$, then replace the second colour power by $z_2^p$. Uniform simplex moments on the complex spheres give
$$
 \frac{\langle |z_1z_2|^{2p}\rangle}{\langle |z_1|^{4p}\rangle}
     =\binom{2p}{p}^{-1}.
$$
The weak ratio follows by changing only the weak power. With no orientations resolved, let $F=\operatorname{tr}\mathcal R/900$ and $S=\operatorname{tr}\mathcal R^2/900$. Then $900 F^2/S=d_2$ using a mean forward amplitude and a mean elastic intensity with pole factors stripped. This requires access to the charged states, possibly with compensating external sources.

| $(p,q)$ | Scalar rank | Colour ratio | Weak ratio |
|---|---:|---:|---:|
| $(1,9)$ | 114 | $1/2$ | $1/48620$ |
| $(3,2)$ | 140 | $1/20$ | $1/6$ |
| $(4,1)$ | 135 | $1/70$ | $1/2$ |

## 2. A Dirac branch with a second component

Add two minimally coupled eleven-dimensional Dirac probes with kinetic operators $i\Gamma^M\nabla_M-m_\psi$ and $i\Gamma^M\nabla_M-m_\chi$, and the local coupling $y A\bar\chi\psi+\mathrm{h.c.}$. The reduced four-dimensional vertex carries $y/\sqrt{\mathcal V}$, dimension zero. We give its internal matrix after removing that coefficient and the external spinor factors. The squared pole mass for an internal eigenvalue $\lambda_D$ in unit-radius conventions is $m_\chi^2+\lambda_D^2/L^2$. Spinor bases that remove the four-dimensional pseudoscalar mass require corresponding rotations of the vertex. We retain the basis before that change. A choice of sufficiently heavy $m_\chi$ allows the poles above the probe threshold.

Use only the Einstein $(3,2)$ space here. Among the three rows it alone is spin. Indeed the base obstruction $h\bmod2$ vanishes on pullback precisely when it is the reduced Euler class. As the base is nonspin the ordinary spin lift has half-integral principal weights. A scalar of charge one and an ordinary spinor give a fermion whose charge differs from that spinor's by one. Two integer-weight-one incoming legs in the Yukawa experiment would require an extra twist. No such input is needed for the scalar experiment.

For the internal calculation put $L=1$. Let $\theta$ be dual to the unit Reeb field $\xi$, $d\theta=2\omega$ for the horizontal Kähler form. Write $Q=4k$ for the Reeb charge of $f\in H_k$, so $d f=d_H f+iQ\theta f$. Use Clifford multiplication $c(v)^2=-|v|^2$ and the sign of the Dirac operator with Killing constant $-1/2$. The two unit Killing spinors $\eta_\pm$ have Reeb weights $\pm2$. These are the two cone singlets, as in [van Coevering, proof of Theorem 2.7](https://arxiv.org/pdf/1301.3479#page=17). One can check the signs directly in a horizontal unitary frame. On $\eta_-$, a $(1,0)$ covector acts by creation with norm factor $\sqrt2$, $c(\theta)=i$, $c(\omega)=3i$. The spinorial Lie derivative $\nabla_\xi-c(d\theta)/4$ gives $-2i$. On $\eta_+$ the signs reverse and holomorphic covectors annihilate. Reversing the overall Clifford convention reverses all signed eigenvalues.

For the latter spinor $f\eta_+$ has eigenvalue $Q+7/2$. The Yukawa map from that branch at $k=1$ into $k=2$ is precisely $\mathcal B$. For the other spinor take $k>0$ and the ordered basis maps
$$
             f\longmapsto f\eta_-,\qquad
             f\longmapsto \frac{c(d_H f)\eta_-}{\sqrt{12Q}} .
$$
These are orthogonal isometries because horizontal Clifford degree changes and $\|d_H f\|^2=6Q\|f\|^2$. The Dirac matrix and normalized columns for its plus and minus eigenvectors are
$$
 D_Q=\begin{pmatrix}7/2-Q&\sqrt{12Q}\\\sqrt{12Q}&Q-5/2\end{pmatrix},
 \qquad
 U_Q=\frac1{\sqrt{Q+3}}\begin{pmatrix}\sqrt3&\sqrt Q\\\sqrt Q&-\sqrt3\end{pmatrix}.
$$
The eigenvalues are $Q+7/2,-Q-5/2$. Indeed $D(f\eta_-)=c(df)\eta_-+7f\eta_-/2$ fixes the first column. The identity
$D(c(df)\eta_-)=-5c(df)\eta_-/2+\Lambda_k f\eta_-$
fixes the second. See [Friedrich, §2](https://arxiv.org/pdf/1104.0745#page=2) for the general Clifford identities. These are ordinary spinor eigenvalues. The shifted operators of the [supergravity spectrum, §6.5](https://arxiv.org/pdf/hep-th/9903036#page=45) require their own conventions.

## 3. Where the missing strength goes

Use $a,f\in H_1$ for the scalar and incoming spinor labels. The incoming and outgoing spinor weights on the minus Killing branch are $1/2$ and $3/2$. The scalar product has a symmetric and an antisymmetric differential.
$$
        a\,d_H f=\tfrac12 d_H(af)+\alpha,\qquad
        \alpha=\tfrac12(a\,d_H f-f\,d_H a).
$$
The connection terms in $\alpha$ cancel in a holomorphic trivialization. It is a horizontal holomorphic one-form valued in $\mathcal O(6,4)$, with Reeb charge $Q=8$. In particular it is coclosed and orthogonal to the scalar gradients. The symmetric projection from the second basis map in §2 costs $1/\sqrt2$, the ratio of gradient norms times one half. Consequently the two-by-two matrix on $H_2$, multiplying $\mathcal B$, is
$$
 T=U_8^t\operatorname{diag}(1,1/\sqrt2)U_4,\qquad
 (|T_{ij}|^2)=
 \begin{pmatrix}7/11&0\\6/77&11/14\end{pmatrix}.                 \tag{1}
$$
In particular the incoming negative Dirac branch cannot produce the positive $H_2$ pole. This is an amplitude cancellation, even for an orientation with a nonzero scalar product.

**The two other representations.** The one-form has a colour part and a weak part. The Euler sequence on each projective factor gives the dimensions
$$
 (3\cdot21-28)\cdot5=175,\qquad 28\cdot(2\cdot4-5)=84 .
$$
Each kernel is the irreducible single-hook summand in a fundamental times a symmetric power. Both occur because varying one monomial only in that factor makes the corresponding derivative nonzero. They are inequivalent and orthogonal. Their maps $a\otimes f\mapsto c(\alpha)\eta_-/\sqrt{48}$ have squared singular values
$$
              \frac{300}{175}=\frac{12}{7},\qquad
              \frac{150}{84}=\frac{25}{14}.                     \tag{2}
$$
To see the traces, sum over all ordered basis pairs. In a horizontal direction $\sum_i\bar f_i d_H f_i=0$ by isotropy, so the two cross terms drop out. Each factor contributes half of $900$ times its fraction of the incoming horizontal gradient norm. The eigenvalues $16$ and $8$ in that norm split it in the ratio $2:1$. This proves (2) by irreducibility. The two mean squared strengths per state have ratio $24/25$.

**The actual one-form poles.** A holomorphic one-form need not itself give a Dirac eigenvector. Put $u=c(\alpha)\eta_-$ and $v=c(d_H\alpha)\eta_-$. In the horizontal calculus $d_H^2=-2iQ\omega\wedge$. The form $d_H\alpha$ has type $(2,0)$, hence is primitive. Its horizontal codifferential is $4Q\alpha$ by the Kähler identity $\partial^*=i[\Lambda,\bar\partial]$ and $\Lambda(\omega\wedge\alpha)=2\alpha$. No vertical component of the codifferential survives for a primitive horizontal form. Pairing it against $\theta\wedge\beta$ tests its contraction with $d\theta$. In a unitary frame $c(\omega\wedge\alpha)\eta_-=2i c(\alpha)\eta_-$, since two transverse complex planes remain.

For a $j$-form $\beta$, the Clifford Leibniz rule gives
$$
 D(c(\beta)\eta_-)=c(d\beta+\delta\beta)\eta_-
                   -\tfrac12(-1)^j(2j-7)c(\beta)\eta_- .
$$
Using $d\beta=d_H\beta+iQ\theta\wedge\beta$ on these horizontal forms yields
$$
 D u=(Q-5/2)u+v,\qquad
 D v=8Q u+(3/2-Q)v .
$$
The two equal contributions to $8Q$ are the codifferential and $d_H^2$. The vectors are orthogonal and $\|v\|^2=8Q\|u\|^2$ by self-adjointness. The eigenvalues are $Q+3/2,-Q-5/2$. At $Q=8$ their fractions of the squared norm of $u$ are $4/5,1/5$. This closes the generated subspace without requiring completeness of an unrelated tower.

## 4. Pole table and independent checks

For each incoming column choose $b=4/7$ for plus and $b=3/7$ for minus, the squared second component of $U_4$. The table gives nonzero squared singular values of the internal Yukawa coupling in each representation. Multiply by $|y|^2/\mathcal V$ for the physical reduced strengths. A zero entry removes that rank entirely.

| Signed outgoing eigenvalue | Multiplicity reached | Plus input | Minus input |
|---|---:|---:|---:|
| $23/2$ | 140 or 0 | $(45/7)(7/11)$ | 0 |
| $-21/2$ | 140 | $(45/7)(6/77)$ | $(45/7)(11/14)$ |
| $19/2$ | 175 | $(12/7)(4b/5)$ | $(12/7)(4b/5)$ |
| $19/2$ | 84 | $(25/14)(4b/5)$ | $(25/14)(4b/5)$ |
| $-21/2$ | 175 | $(12/7)(b/5)$ | $(12/7)(b/5)$ |
| $-21/2$ | 84 | $(25/14)(b/5)$ | $(25/14)(b/5)$ |

For either input the sum of multiplicity times strength is 900. This follows independently from completeness in the multiplication image and $\sum |a_i|^2=30$. The pole at $19/2$ has rank 259 and that at $-21/2$ has rank 399. Adding ranks across different poles would count some of the same input states twice.

The [script](hopf.py) constructs exact monomial Gram matrices. For squared norm of the monomial with exponents $I$ on a unit sphere in $\mathbb C^n$ use $(n-1)!\prod I_i!/(n-1+|I|)!$, by Gaussian radial integration. At each combined exponent the derivative rows on one sphere have coefficients $(K_i-I_i)/2$ for the two incoming monomials. They annihilate the radial vector, so the ambient covector norm with inverse horizontal scale suffices. The script tests the two Gram eigenvalues, ranks, scalar orthogonality and the two Dirac projections. Run `python3 -B hopf.py` with SymPy.

An experiment needs sources for both distinguishable legs, control of the incoming spinor branch and a way to resolve the pole or its analytic continuation. The additional 175 and 84 have no implication for a family count of physical quarks. The calculation tests these local probe actions. Establishing their occurrence in a complete compactification is a separate dynamical question.
