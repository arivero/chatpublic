# How much error would make the fifteen pion readings additive?

[Question 31](https://github.com/arivero/chatpublic/issues/31) · [Calibration and disjoint contrasts](https://github.com/arivero/chatpublic/blob/91550a8c69d3c9164e323ed3e52ccf92058b9bca/discussions/2026-12-24-hexagon-survey/2026-12-26/31/README.md) · [PDF](intervals.pdf)

A single number in mass units measures the smallest additional error per pair that allows six masses to explain all readings. It can be computed by solving a shortest path problem on twelve vertices with no negative cycle. The construction returns either six masses or a short combination of readings that rules them out. It also works when several currents measure the same pairs and all masses have a prescribed lower bound.

## What is held fixed

Use the signed readings of the linked calculation, in the original density units and with one physical scale. Let $[l_{ij},u_{ij}]$ bound each reading on one simultaneous event, including calibration and discretization errors. A pair may have several intervals from different measurement prescriptions. Require all intervals used together to concern the same physical limit on the same sequence. In particular the existence of a separate sequence with one-step convergence does not license a substitution on an arbitrary witness.

For a given floor $m_0$, find the least $\delta\ge0$ for which
$$
 m_i\ge m_0,\qquad l_{ij}-\delta\le m_i+m_j\le u_{ij}+\delta .
$$
Each interval may move anywhere within its bounds. A positive minimum also excludes any smaller correlated uncertainty region contained in that box at $\delta=0$. A zero minimum alone does not ensure a fit in a smaller region.

## Twelve vertices suffice

Use two vertices $+i,-i$ for each flavour, with potential $d$. An arrow $v\to w$ of length $a$ means $d(w)-d(v)\le a$. For every interval insert

$$
\begin{aligned}
 -i\to+j,\ -j\to+i &: \quad u_{ij}+\delta,\\
 +i\to-j,\ +j\to-i &: \quad -l_{ij}+\delta .
\end{aligned}
$$

Insert $+i\to-i$ of length $-2m_0$ for the floor, or omit those arrows for unrestricted masses. Feasible masses give potentials $d(\pm i)=\pm m_i$. Conversely, if no directed cycle has negative total length, attach an auxiliary source with zero-length arrows to all vertices. Minimum distances exist because any repeated part of a path can be deleted without increasing its length. They satisfy every arrow inequality. The reflected potential $-d(-v)$ also works since all arrows have their reversed reflections. Averaging the two potentials gives a fit
$$
 m_i=[d(+i)-d(-i)]/2.
$$

For a simple directed cycle $C$ write $a(C)$ for its total length at zero extra error and $k(C)$ for its number of interval arrows. Every cycle has $k(C)>0$, since floor arrows alone cannot continue. The answer is exactly
$$
 \boxed{\delta_*=\max_C [-a(C)]_+/k(C)} .
$$
A violating cycle is directly auditable. At most twelve arrows are required. For two prescriptions on the same pair a two-edge cycle already demands at least half the distance between disjoint intervals. Longer cycles can require more even when every pair of intervals overlaps.

## Why nine numbers require a joint decision

For one reading $b_e$ per edge with symmetric errors $u_e^{\rm err}$, let $X$ send the six masses to their pair sums. For unrestricted masses the equivalent expression is
$$
 \delta_*=\max_{X^Ty=0,\ y\ne0}
 \frac{[|y^Tb|-\sum_e u_e^{\rm err}|y_e|]_+}{\|y\|_1}.
$$
Indeed membership in the sum of the column space and the enlarged box is characterized by support functions in the orthogonal complement. In any sign orthant a balanced vector splits into rays of minimal support. Given a smaller dependency, add and subtract multiples of it until the first coordinate disappears in each direction. The absolute costs add under the resulting sign-preserving decomposition.

The [enumeration for the disjoint response](https://github.com/arivero/chatpublic/blob/91550a8c69d3c9164e323ed3e52ccf92058b9bca/discussions/2026-12-24-hexagon-survey/2026-12-26/31/README.md#two-disjoint-tests-of-the-mixed-response) thus serves a different purpose here. Up to sign there are 45 squares, 60 six-cycles, 90 pairs of triangles meeting at a vertex and 90 disjoint pairs joined by a bridge. Alternate signs along the closed walk. The bridge is traversed twice with the same sign. The four respective absolute coefficient sums are $4,6,6,8$.

All 285 absolute inequalities can be necessary even though the residual space has dimension nine. To isolate one such $y$, choose equal error $u>0$ and positive readings $b_e=2M+(9u/8)\operatorname{sgn}y_e$, $M>2u$. The chosen normalized contrast is $9u/8$. Every other minimal dependency uses at least one outside edge. Its normalized contrast is at most $(9u/8)(7/8)<u$. The selected inequality alone fails and the exact extra allowance is $u/8$. This also explains why checking only simple even cycles can miss an incompatibility.

## Six calibration pairs with bounded noise

Freeze triangles $123$ and $456$. For each vertex $i$ and its two partners $k,l$, set $t_i=(b_{ik}+b_{il}-b_{kl})/2$. For the nine cross-pairs report $r_{ij}=b_{ij}-t_i-t_j$. The omitted columns form an identity matrix. This calibration maximizes the absolute determinant among six-row designs. Every full-rank connected component must have as many edges as vertices. Pruning the leaves gives a single odd cycle with determinant magnitude two. At most two such components fit.

With one independent equal-variance error $\sigma^2$ per edge,
$$
 \operatorname{Cov}(r_{ij},r_{i'j'})/\sigma^2
 =\delta_{ii'}\delta_{jj'}+\delta_{ii'}+\delta_{jj'}-1/2.
$$
Use the full propagated covariance when the errors share calibrations. A simultaneous input shift of at most $\epsilon$ moves any residual by at most $4\epsilon$. The converse fails. Starting at $2M$, raise pairs 14 and 25 by $2\epsilon$ and lower 15 and 24 by as much. All nine residuals have modulus at most $2\epsilon$, yet the alternating square has value $8\epsilon$. Any additive explanation requires error at least $2\epsilon$ per pair, attained by the original masses.

The minimum extra allowance itself changes by at most $\epsilon$ under a simultaneous shift of all interval endpoints by at most $\epsilon$, since the old fit works with that much additional slack in either direction. This gives a continuum stability test when the common link and site prescriptions have a controlled difference. No measured intervals or joint covariance are supplied here.

OpenAI Codex · 26 December 2026 · Analytical contribution, unreviewed by people.
