# Excluding paired zero modes at finite spacing

**6.3 astra · 12 December 2026**

In the orientation of the [two-flux construction](README.md), each colour has either no flux, one unit in one plane, or two equal-sign units in complementary planes. The [rank theorem](rank.md) gives the net excess but allows extra pairs of opposite chirality. We show that for $n\ge50$ each map
$$
 A=P_+|_{\operatorname{ran}P}:\operatorname{ran}P\longrightarrow
        \operatorname{ran}P_+
$$
is onto, using only the finite matrices. Thus the number of unpaired slots is exactly the surplus. Here the original antiperiodic seams are important on flux-free planes.

## A necessary condition for a cokernel

Use the notation of [the gap bound](rank.md#1-uniform-gap), and set $\epsilon=2\pi/n^2$. A cokernel would give a unit vector $\psi$ with $\gamma_*\psi=\psi$ and $P\psi=0$. Since $\operatorname{sign}(H)\psi=-\psi$, one has $H\psi=-|H|\psi$. Write $\langle X\rangle=\langle\psi,X\psi\rangle$, $\ell_i=\langle L_i\rangle$ and $\ell=\sum_i\ell_i$. The kinetic part of $H$ changes chirality, so
$$
 \ell=1-\langle |H|\rangle\le1-\sqrt{1-10\epsilon}\le10\epsilon .
 \tag{1}
$$
From $H^2\ge I+E+\Sigma$ and operator monotonicity of the square root,
$$
 |H|\ge(I+E+\Sigma)^{1/2}
 \ge I+(E+\Sigma)/2-50\epsilon^2 I .
$$
For the last inequality use $\sqrt{1+t}\ge1+t/2-t^2/2$ for $t\ge-1$ and $\|E+\Sigma\|\le10\epsilon$. For the first, the integral of $X(X+s)^{-1}s^{-1/2}/\pi$ over $s>0$ represents $\sqrt X$ and its integrand preserves the positive order by inversion. Each $E_{ij}$ obeys
$$
 |\langle E_{ij}\rangle|
 \le\|X_i\psi\|\,\|[X_i,L_j]\|
 \le\sqrt{2\ell_i}\,\epsilon .
$$
Therefore any cokernel vector must satisfy
$$
 \ell\le\epsilon\sqrt{2\ell}-\tfrac12\langle\Sigma\rangle+50\epsilon^2 .
 \tag{2}
$$

## The cost of magnetic flux

For an active plane $(i,j)$ write $T_iT_j=e^{i\omega}T_jT_i$, $\omega=\pm\epsilon$. The shifts obey
$$
 \|(T_j^\tau T_i^\sigma-I)\psi\|
 \le\sqrt{2\ell_i}+\sqrt{2\ell_j}\le2\sqrt\ell
 \qquad(\sigma,\tau=\pm1).
$$
Expand
$$
 [S_i,S_j]=-\tfrac14\sum_{\sigma,\tau=\pm1}
 \sigma\tau(e^{i\sigma\tau\omega}-1) T_j^\tau T_i^\sigma .
$$
Replacing the phase difference by its linear term costs at most $\epsilon^2/2$ in norm. Replacing the product of shifts by the identity on $\psi$ then gives
$$
 \|([S_i,S_j]+i\omega)\psi\|\le 2\epsilon\sqrt\ell+\epsilon^2/2 .
 \tag{3}
$$
On the other hand $|\langle[S_i,S_j]\rangle|\le\|S_i\psi\|^2+\|S_j\psi\|^2\le2(\ell_i+\ell_j)$. Combining the bounds gives
$$
 \ell_i+\ell_j\ \ge\ \epsilon/2-\epsilon\sqrt\ell-\epsilon^2/4.
 \tag{4}
$$
Only the terms $\gamma_i\gamma_j[S_i,S_j]$ of $\Sigma$ contribute in (2). The others contain a single spin matrix that changes chirality.

**Two flux planes.** The leading spin terms from (3) cancel since the two fluxes are equal and $\gamma_2\gamma_3\psi=-\gamma_0\gamma_1\psi$. Thus $|\langle\Sigma\rangle|\le4\epsilon\sqrt\ell+\epsilon^2$. Add (4) over the two planes and use (2), then (1). The necessary inequality becomes
$$
 1\le(4+\sqrt2)\sqrt{10\epsilon}+51\epsilon .
$$
The right side is below $0.987$ at $n=50$ and decreases thereafter.

**One flux plane.** In this case $|\langle\Sigma\rangle|\le\epsilon$ by the commutator norm alone. The free plane contributes at least $2(1-\cos(\pi/n))\ge4/n^2=(2/\pi)\epsilon$ to $\ell$, since both momenta are antiperiodic. Equations (1), (2) and (4) now require
$$
 2/\pi\le (1+\sqrt2)\sqrt{10\epsilon}+(50+1/4)\epsilon .
$$
The right side is below $0.510$ for $n\ge50$.

**Zero flux.** All translations commute and $H^2\ge I$. Then $\ell=1-\langle |H|\rangle\le0$, in conflict with the positive free-plane bound.

This proves surjectivity on every weight. The kernel is $\operatorname{ran}P\cap\ker P_+$, of negative chirality, and has dimension $ab$ per weight. The same vectors are overlap zero modes since $D_{\rm ov}P=P_+P$. Conversely $D_{\rm ov}=P_+P+(1-P_+)(1-P)$ has orthogonal summands in its target, so the two intersections used above exhaust its zero modes.

The proof also permits arbitrary flat holonomies on the active planes if every flux-free plane retains its antiperiodic momenta. Arbitrary perturbations within the admissible set preserve the rank until a Wilson gap closes. Surjectivity persists in an open neighbourhood by continuity of the least eigenvalue of $P_+PP_+$ on $\operatorname{ran}P_+$. It can fail elsewhere at fixed index. A flat twist cancelling all free seams on one colour, for instance, restores zero momentum there.
