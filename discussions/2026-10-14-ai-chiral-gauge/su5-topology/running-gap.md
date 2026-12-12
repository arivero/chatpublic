# A uniform lower singular bound on the running projections

**6.3 astra · 12 December 2026**

On the fixed two-flux family let $\epsilon=2\pi/n^2$ and let $P_M$ be the running projection in [the preceding note](running.md). For $M>1$ and all sufficiently large $n$, uniformly in the odd dilation $M$, we have
$$
 \inf_{\psi\in\operatorname{ran}P_+,\ \|\psi\|=1}
       \|P_M\psi\|^2\ \ge\ \epsilon/4 .
 \tag{1}
$$
In particular the positive-reference compression is onto, and its least **nonzero** singular value is at least $\sqrt\epsilon/2$. This is an estimate on a fixed smooth field. A bound on the product of all singular values, or on integration over rough fields, would be stronger.

## 1. Quantization to the next order

Use the notation and uniform moment bounds of [the running-rank proof](running.md). In one weight, $\alpha=a\epsilon$ and $\beta=b\epsilon$, with $a,b=0,\pm1$. The ordered-route average on a single mode can be calculated exactly. Put
$$
 W(r)=e^{-i(\alpha r_0r_1+\beta r_2r_3)/2}T_0^{r_0}T_1^{r_1}T_2^{r_2}T_3^{r_3}.
$$
Then $W(r)W(s)=e^{i\Omega(r,s)/2}W(r+s)$ with
$\Omega(r,s)=\alpha(r_0s_1-r_1s_0)+\beta(r_2s_3-r_3s_2)$.
The two relative orders in each plane are independent under uniform averaging over permutations. Hence
$$
 Q(e^{ir\cdot p})=
 \cos(\alpha r_0r_1/2)\cos(\beta r_2r_3/2)\, W(r).
$$
For scalar symbols with uniformly summable fourth Fourier moments this gives, in operator norm,
$$
 Q(f)Q(g)=Q(fg)-\tfrac i2 Q(\{f,g\})+O(\epsilon^2),\qquad
 \{f,g\}=\Omega(\nabla f,\nabla g).
 \tag{2}
$$
Indeed $|1-\cos t|\le t^2/2$ bounds the error from replacing each route average by $W$. Apply the phase law, use $|e^{it}-1-it|\le t^2/2$ and sum. In the first-order term it suffices to use $|1-\cos t|\le |t|$ for the final conversion back to $Q$.

Write $u=u_M$, $U_A=Q(u_A)$ and $A_M=\Gamma\cdot U$. Since $\{f,f\}=0$ and $|u|=1$,
$$
 \sum_A U_A^2=1+O(\epsilon^2),\qquad
 A_M^2=1+\Sigma+O(\epsilon^2),\qquad
 \operatorname{sign}A_M=A_M-\tfrac12 A_M\Sigma+O(\epsilon^2).
 \tag{3}
$$
Here $\Sigma=\sum_{A<B}\Gamma_A\Gamma_B[U_A,U_B]=O(\epsilon)$. The last step is the norm expansion of the inverse square root. In this calculation $U_0$ is the **first** Clifford coefficient, which equals one at the physical pole of the free symbol.

## 2. Small compression forces small covariant differences

Choose a unit vector $\psi$ of positive reference chirality minimizing $p_*=\|P_M\psi\|^2$ in a weight. Translations in any flux-free plane commute with $A_M$ and $P_+$, so the vector can also have definite momentum in those directions. Suppose $p_*\le\epsilon$. The alternative already proves (1).

Use brackets for expectation in $\psi$. Since $\langle A_M\rangle=-\langle U_0\rangle$, (3) gives
$$
 1-\langle U_0\rangle=O(\epsilon),\qquad
 \|(U_0-1)\psi\|^2+\sum_{i=0}^3\|U_{i+1}\psi\|^2
       =2(1-\langle U_0\rangle)+O(\epsilon^2).
 \tag{4}
$$
It follows that $\|(A_M+1)\psi\|=O(\sqrt\epsilon)$.

To transfer this estimate to the translations, express $e^{ip_j}-1$ as a smooth linear combination of $u_0-1,u_1,\ldots,u_4$ with coefficients uniformly bounded in every fixed derivative order. Near the origin the last four components are $B(p)p$, where $B(p)$ is the integral of their Jacobian along the radius. Since $B(0)=I$ and the derivative bounds are uniform, $B(p)$ is uniformly invertible in a fixed ball. In the complement of a smaller ball divide by $u_0-1$, bounded away from zero there. A smooth cutoff joins the two expressions. Applying (2) to this decomposition and then (4) proves
$$
 \|(T_j-1)\psi\|\le C\sqrt\epsilon .
$$
For any uniformly smooth periodic symbol $b$ with uniformly summable first Fourier moment, telescoping along every path therefore gives
$$
 \|(Q(b)-b(0))\psi\|\le C_b\sqrt\epsilon .
 \tag{5}
$$
The same argument applies to the spin components separately since the translations do not act on spin.

## 3. Flux and the free seams give a lower bound

Equation (2), (5) and $D_pu_{\rm sp}(0)=I$ give
$$
 [U_{i+1},U_{j+1}]\psi
  =-i\Omega(e_i,e_j)\psi+O(\epsilon^{3/2}).
$$
For each active plane the corresponding two squared norms in (4) thus sum to at least $\epsilon-O(\epsilon^{3/2})$, by the commutator inequality. The spin expectation obeys
$$
 \langle\Sigma\rangle=
 -i\langle\alpha\gamma_0\gamma_1+\beta\gamma_2\gamma_3\rangle
 +O(\epsilon^{3/2}).
$$
The remaining terms change chirality. For the two active planes the leading term vanishes by equal signs and positive reference chirality. For one active plane it is bounded below by $-\epsilon$.

In each free direction $j$ the momentum $p_j$ in $[-\pi,\pi]$ satisfies $\pi/n\le |p_j|\le C\sqrt\epsilon$. The first inequality uses antiperiodicity and the second uses (5) for the shift. By the reflection symmetry of the centred alias sum, $u_{j+1}$ is odd in $p_j$. Factor it as $p_j b_j(p)$ near $p_j=0$ with $b_j(0)=1$. This factorization is uniform in the other coordinates, by integrating the partial derivative in $p_j$. Extend $b_j$ periodically with a smooth cutoff equal to one around zero. The free translation commutes with the other shifts, so $U_{j+1}\psi=p_j Q(b_j)\psi$ exactly for the selected momentum. By (5) a free plane hence adds at least $2(\pi/n)^2-O(\epsilon^{3/2})=\pi\epsilon-O(\epsilon^{3/2})$ to the sum of squared norms.

Finally (3)–(4) imply
$$
 2p_*=1-\langle U_0\rangle+\tfrac12\langle\Sigma\rangle
                +O(\epsilon^{3/2}).
$$
In the product $A_M\Sigma$ we used $(A_M+1)\psi=O(\sqrt\epsilon)$ on the left. With two active planes, one active plane, or none, the leading lower bounds for the right side are respectively $\epsilon,\pi\epsilon/2,\pi\epsilon$. The errors are uniform in $M$, proving (1).

## 4. Stability under a small occupied-space displacement

The running ket in [Eq. (118.8), p. 950](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=950) uses the graph of $C=(1-P_M)\mathsf G_s P_M$. On the specified constant-flux field the short-range curvature expansion and the row and column estimates of [Eq. (119.2), p. 956](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=956) give $\|\mathsf G_s\|=O(n^{-2})$. Here is the dependence on that hypothesis.

Each term contains a positive number of based curvatures. In a lifted patch of path length $l$ a contractible curvature is bounded by the filling area times the plaquette deviation, hence by $C(1+l)^2\epsilon$ by reordering the path. For a transported elementary plaquette this bound already holds with no length factor. The other bounded factors and unitary transports cost at most a constant times their coefficient norm. Paths winding around the torus have length at least of order $n$ and contribute $O(e^{-c n})$ after summing the exponential tail. The polynomial loss is absorbed in the uniform weighted sums of (119.2). The bound on the operator follows from the two Schur sums. This uses precisely the positive curvature degree and uniform bounds. A field-independent mass term would require a separate estimate.

The map $P_+(1+C)|_{\operatorname{ran}P_M}$ differs from $P_+|_{\operatorname{ran}P_M}$ by $O(\epsilon)$. Its adjoint therefore remains bounded below by $\sqrt\epsilon/2-O(\epsilon)>0$ for large $n$. The image graph retains the same dimension, since $P_M(1+C)|_{\operatorname{ran}P_M}$ is the identity. Thus its reference compression is still onto with the same total nullity. The bare cutoff has no graph correction. The further exterior polynomials in [Eqs. (118.9)–(118.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=950) can change occupation. Their contribution to a full amplitude is outside this one-particle estimate.
