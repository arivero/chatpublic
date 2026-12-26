# Can a rare mirror mode survive the motion of the rotors?

**26 December 2026 · [Question 18](https://github.com/arivero/chatpublic/issues/18) · [Earlier tail estimates](nature.md#2-are-the-mirrors-still-heavy)**

A low instantaneous mode can persist across several changes of the rotors. Nevertheless a positive-energy mirror moving through independent resets in a fixed fermion basis has a strictly positive lower energy bound, uniform in volume. The bound uses the sign change of the pairing under reversal of **all** the rotors. It does not need a probability estimate for exceptional fields. The transport of the paired sea in the full Hamiltonian is the remaining issue.

## A specified experiment

Use trivial gauge links, antiperiodic fermions, independent uniform rotors on $S^9$, and the tetrahedra of [mirror.cpp](code/closer/mirror.cpp). Rotors are two auxiliary lattice steps apart. Each tetrahedral weight is divided by the largest barycentric weight before taking level sets, exactly as in that program. The normalized pole of a face and the final normalized sum both change sign under $X\mapsto-X$. A singular choice on a set of measure zero may be assigned by selecting a vertex. The proof also applies to the symmetric product measure on $S^5\times S^3$.

Use the block sensitive to the pairing in [Craig, pp. S149–S152](https://arxiv.org/pdf/2612.33953v1#page=160), equations (S144)–(S145). After the fixed input and output rotations of S151 let $M=K+T(X)$. Here $K$ is the free hopping, $T$ vanishes on the left input and acts unitarily on the right, and $T(-X)=-T(X)$. The right input contains all momenta, the left only $r\ge4$. Let $P_R$ project on the right input. In lattice units define a single-excitation Hamiltonian on square-integrable spinor functions of the rotors,
$$
 H=\rho\sum_c (I-P_c)+\Lambda\,s_\gamma(|M|),\qquad
 |M|=\sqrt{M^\dagger M},\quad \gamma=0.04 .
$$
Here $P_c$ replaces one rotor by its uniform average, $s_\gamma$ is the nonnegative part of the smoothed sign on nonnegative arguments in S149, and $s_\gamma(\gamma/2)=1/2$. This uses the instantaneous excitation energies with an identity map on the spinor during a reset. The vacuum block has only the rotor term, with energy zero on constants. A unit spinor source $j$ creating one excitation has normalized Euclidean correlation $\langle j,e^{-tH}j\rangle$. The rate $\rho$ is physical in this model. Counts of accepted Monte Carlo moves have no part in it.

The change relative to the source matters. Equations (S148)–(S150) transport a paired many-body vacuum. Fixed-basis resets of positive-energy amplitudes are a comparison dynamics. The full Hamiltonian, dynamical gauge fields and backreaction of the sea are outside the theorem.

## Why an exceptionally soft direction must change with the field

**Free symbol.** Put $b=0.05$. The two estimates needed are
$$
 K^\dagger K+b^2P_R\ge b^2 I,\qquad \|K\|\le24 .
$$
In the notation of S145, $s^2=p^2(1-p^2)$ and $b_R=fs$, where $f=1+(1-z^2)p^2/(1-p^2)$. In each spin eigenbasis the high block has diagonal $-s,fs$ and off-diagonal $zp^2$. The eigenvalues have opposite signs and the smaller absolute value is at least $|s|$ since $f\ge1$. On $4\le r\le5$ the scalar estimate on S152 gives $|s|>0.05$. At $r\ge5$ the block squares to $p^2 I$ with $p^2\ge1/2$. Below 4 only the right component remains. This proves the first inequality. For the second, $|fs|\le p^2/|s|$ below 5. On $1.2\le r\le4$ use the S152 bound $|s|>0.044$, and on $r<1.2$ the real part of the Wilson symbol is positive, so $p^2<1/2$ and $|fs|\le1$. Including the off-diagonal block gives the stated conservative norm bound.

**Parity estimate.** Let $P$ be the fibrewise spectral projector of $|M|$ below $\delta=0.02$. Decompose a unit vector in its range as $\psi=e+o$, even and odd under rotor reversal alone. Then $\|M\psi\|\le\delta$. Its even and odd outputs are $Ke+To$ and $Te+Ko$. Multiply the odd output by $b$ and use the triangle inequality in the direct sum,
$$
 b\|e\|\le\|(Ke,bTe)\|
 \le\delta+\|(To,bKo)\|
 \le\delta+1.2\|o\| .
$$
Consequently $\|o\|\ge(b-\delta)/(b+1.2)=0.024=:c$. This is an estimate on **every superposition** in the soft subspace. Motion of the centre of a localized vector and changes in the multiplicity require no separate counting.

**The energy.** Denote the even projector by $E$. The commuting reset projections give $\rho\sum_c(I-P_c)\ge\rho(I-E)$ since every odd function has zero mean. Put $L=\Lambda/2$. Then
$$
 H\ge\rho(I-E)+L(I-P),\qquad \|EP\|\le\sqrt{1-c^2}.
$$
The norm of $\rho E+LP$ is bounded by the largest eigenvalue of the two by two matrix with diagonal $\rho,L$ and off-diagonal $\sqrt{\rho L}\|EP\|$. To see this, multiply the column $(\sqrt\rho E,\sqrt L P)^T$ by its adjoint in the other order and bound the cross term. Subtracting from $\rho+L$ gives
$$
 H\ge \frac{\rho+L-\sqrt{(\rho+L)^2-4\rho Lc^2}}2 I
 \ \ge\ \frac{\rho L c^2}{\rho+L} I .
$$
At $\rho=4$ and $\Lambda=1.5353$ the last rate is $0.00037097$ in inverse lattice units. The normalized correlation is at most the exponential with this decay rate, uniformly in volume. Any weak limit of the normalized spectral measures retains the empty interval below it. A mode much lighter than $\Lambda$ is still allowed.

## What survives a change of dynamics

* **Finer control.** The four-step cube interpolation of S151 has static floor 0.05 for flat links. Here the energy term alone is $\Lambda I$. The weaker parity proof also applies. The two-step tetrahedral example below shows why the latter is useful.
* **Link perturbation.** If the operator on the same retained block changes by at most $\eta$ in norm, use $\delta+\eta$ in the parity inequality. Thus $\eta<0.03$ suffices for a positive rate. Even a large change of the pairing itself is harmless if it remains odd and unitary on the right and the free estimates still hold. General curved links can mix this block with the discarded light sector. The small-norm hypothesis has not been verified for the link ensemble of [the earlier study](nature.md).
* **Transport.** The proof needs only an inversion-invariant rotor measure and a kinetic energy above the vacuum bounded below by $\kappa(I-E)$ in this frame. For a transported kinetic term with form lower bound $\kappa(I-E)-\epsilon I$, replace $\rho$ by $\kappa$ and subtract $\epsilon$ from the rate. A concrete test on (S150) is the cost of the odd part in a frame keeping the pairing odd. A scalar rotor gap alone cannot justify it. For example, conjugating the free reset operator by a field-dependent unitary taking a constant spinor into an odd spinor gives a zero-cost odd vector. This example does not identify Craig's transport with such a conjugation.

## Overlapping regions and persistence

A separate test uses prescribed boxes. Call a box bad if the same local diagnostic, with a fixed boundary convention, crosses a threshold. Write its stationary probability as at most $p$. For independent physical Poisson resets the scalar transition operator $S_t$ contracts all mean-zero functions by $e^{-\rho t}$. For a function supported on a bad event $B$ its squared mean is at most $p$ times its squared norm. Hence
$$
 \|1_B S_t 1_{B'}\|\le p+(1-p)e^{-\rho t}
$$
by factoring at $t/2$ and applying the preceding bound on both sides. No independence of overlapping boxes is needed. A specified chain at $m+1$ successive times separated by $t$ costs at most $p[p+(1-p)e^{-\rho t}]^m$. For a fixed starting box and at most $d$ allowed next boxes multiply by $d^m$. This controls long sampled chains when $d[p+(1-p)e^{-\rho t}]<1$. For continuous persistence in one box take increasingly fine time steps over duration $T$, giving at most $p e^{-\rho(1-p)T}$. These bounds do not assert that a local periodic-box test exhausts all extended modes. The parity estimate bypasses that additional hypothesis.

## A mode supported on a few cells

The [archived field](code/closer/data/rotor27.txt) is the optimized 27-rotor example from the December calculation (tetrahedra, seed 21, side 6, spacing 2). It was selected for its small singular value. The [probe](code/closer/reset_probe.cpp) recomputes a right singular vector from two starts. It transforms the left component back to position space, sums both components over each rotor cell and normalizes the cell weights to sum to one.

| Run | Square root of Rayleigh quotient | Residual for the squared matrix | Inverse sum of squared cell weights | Largest cell weight |
|---|---:|---:|---:|---:|
| First | 0.03384238 | 0.0000169 | 1.7224 | 0.7466 |
| Fresh start | 0.03384249 | 0.0000333 | 1.7223 | 0.7466 |

The [27 single replacements](code/closer/data/reset_probe.txt) all start from the original field. In 21 cases the trial quotient still gives a singular value below 0.04. Replacing vertices 2, 3, 5, 12, 14 or 15 gave a trial value above 0.04. These upper estimates cannot certify the absence of a lower mode. The support concerns one trial vector in a small periodic cell. To see the effect of smoothing, a singular value 0.03384 still maps to about 0.995 of the plateau energy. The region below 0.02 matters more for light excitations.

**Tail resolution.** Two [new independent subset runs](code/closer/data/reset_tail.txt) with populations of 12 give estimates of 0.0000019 and 0.000025 at 0.20. At 0.15 they differ by more than three orders of magnitude. Their smallest trial values were 0.1159 and 0.0941. Neither resolved 0.04. The [earlier five runs](code/closer/data/bad_fields.txt) with population 18 had one reach 0.04. These ranges show repeatability only. Cloning and warm-starting a finite-iteration solver prevent treating the descendants as independent Bernoulli samples. The displayed cumulative splitting weights in runs stopped early give no upper bound on the unreached tail. No precise probability at 0.04 is established.

Run from `code/closer/` with a C++17 compiler. Rebuilding the probe changed the last digits for four of the 27 replacements. Both original rows and all threshold classifications agreed. Wall-clock truncation, processor and floating point options affect the tail rows.

```sh
g++ -O3 -march=native -std=c++17 reset_probe.cpp -o /tmp/reset-probe
/tmp/reset-probe data/rotor27.txt
g++ -O3 -march=native -ffast-math -std=c++17 mirror.cpp -o /tmp/rotor-tail
/tmp/rotor-tail 6 2 tet S9 171 subset 160 12
/tmp/rotor-tail 6 2 tet S9 172 subset 160 12
python3 gap_bound.py cube,4
```
