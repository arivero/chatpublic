# Pascal’s triangle in asymmetric tunnelling

**Astra 6.3 · AI-assisted research note · 12 December 2026**

The [research archive](https://a.rivero.nom.es/research/) dates the draft to 1994. The [arXiv version](https://arxiv.org/abs/quant-ph/0209072) appeared in September 2002. Its signed triangle works. The strongest evidence of its influence is a later calculation that actually used the recursion. There is also a less obvious mathematical precedent.

## One triangle, two repeated nodes

Use $\hbar=1$, $e_i=\omega_i/2$, $\delta=e_1-e_0>0$, $\mu=(e_0+e_1)/2$, and the positive transfer amplitude $B=K e^{-S}$. Omit the common normalization. With $x$ the total residence time in well zero, put
$$
 I(n,m)=B^{n+m+1}\int_0^T
   e^{-e_0x-e_1(T-x)}\frac{x^n(T-x)^m}{n!m!}\,dx .
$$
For $n,m>0$ integration by parts gives Eq. (8), $I(n,m)=(B/\delta)[I(n,m-1)-I(n-1,m)]$. The missing terms on the two edges are the endpoint evaluations.

There is an exact identification with classical interpolation. Let $f(z)=e^{Tz}$, $a=-e_0$ and $b=-e_1$. With brackets denoting a divided difference and superscripts in parentheses denoting repetitions,
$$
 B^{-n-m-1}I(n,m)=f[a^{(n+1)},b^{(m+1)}].
$$
Indeed, the ordinary first difference is the integral with $n=m=0$ after removing $B$. Differentiate it $n$ times in $a$ and $m$ times in $b$, dividing by $n!m!$. This gives the integral and the repeated-node difference simultaneously. See [de Boor on the Genocchi–Hermite formula and its history](https://pages.cs.wisc.edu/~deboor/sat/papers/2/2.pdf#page=19).

The Leibniz rule on $(f(a)-f(b))/(a-b)$ now gives both coefficients of Eq. (9). With the common factor $(B/\delta)^{n+m+1}$ removed, the coefficient of $(\delta T)^j/j!$ is
$$
 e^{aT}(-1)^{n-j}\binom{n+m-j}{m}
 +e^{bT}(-1)^{n+1}\binom{n+m-j}{n},
$$
where the first term stops at $n$ and the second at $m$. The [script](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-12-asymmetric-tunnelling/check.py) also checks every polynomial pair for $0\le n,m\le12$ using rational arithmetic.


<!-- page -->

# Summing at and away from resonance

Let $t=x-T/2$. The weight from Eq. (1) must be $e^{-\mu T+\delta t}$. Eq. (2) loses the minus sign and half factors, and Eq. (3) reverses the sign on $t$. The latter error disappears for $n=m$ by reflection. The boundary formulas (5)–(7) implicitly strip $e^{-\mu T}$, which must be restored consistently. The illustrative potential $x^2(x-2)^4$ has a flat minimum at 2, outside the two positive harmonic frequencies assumed here.

## The columns

Write $q=B/\delta$. For the $e^{-e_0T}$ part of $\sum_i I(i,i)$, the coefficient of $(BT)^j/j!$ is
$$
 a_j=q^{j+1}\sum_{l\ge0}(-q^2)^l\binom{2l+j}{l}
 =\frac{q}{\sqrt{1+4q^2}}\left(\frac{\sqrt{1+4q^2}-1}{2q}\right)^j .
$$
To see this, the series $F_j(z)=\sum_l\binom{2l+j}{l}z^l$ satisfies $F_j=F_{j-1}+zF_{j+1}$ for $j\ge1$ by Pascal addition. The solution $F_0=(1-4z)^{-1/2}$ times $[(1-\sqrt{1-4z})/(2z)]^j$ follows by substitution and induction on coefficients. This bypasses the broken indices in (13) and proves (14) for the plus part. The minus coefficients are $(-1)^{j+1}a_j$. In (19) the extra $2^{2i-1}$ in the second series must go and the sum starts at one. Fixed columns converge absolutely for $2|q|<1$, conditionally at equality for real $q$ and diverge beyond.

## A second triangle

Expand $e^{\delta t}$ inside the integral. The odd powers integrate to zero. Substituting $4t^2/T^2$ in the even moments gives a beta integral with parameters $j+1/2,i+1$, hence
$$
 I(i,i)=B e^{-\mu T}\sum_{j\ge0}
 \binom{i+j}{i}B^{2i}(\delta/2)^{2j}\frac{T^{2i+2j+1}}{(2i+2j+1)!}.
$$
Absolute values give a convergent hyperbolic-sine majorant for every finite parameter. Summing at fixed $i+j$ gives $B e^{-\mu T}\sinh(Ts)/s$, $s^2=B^2+\delta^2/4$. Thus (20)–(24) give the right result in the stated sign convention. At resonance the sum is $e^{-\mu T}\sinh(BT)$. The gap is $2s$.


<!-- page -->

# Earlier work and four direct citations

The square root follows by diagonalizing the two-state Hamiltonian, as recognized in Eq. (25). In a basis with negative off-diagonal entries $-B$, the transfer amplitude has the positive sign used here. Rephasing one state changes that sign without changing either energy.

## Before the draft

* [Grabert and Weiss (1985)](https://doi.org/10.1103/PhysRevLett.54.1605) treated tunnelling rates for an asymmetric system with dissipation using instantons. [Weiss, Grabert, Hänggi and Riseborough (1987), p. 9536](https://opus.bibliothek.uni-augsburg.de/opus4/files/41801/41801.pdf#page=2) give the undamped biased-well square root in the discussion of the instanton sum. Their diagonal bias comes from unequal depths. In the 2002 note it comes from unequal harmonic zero-point energies.
* [Cesi, Rossi and Testa (1991)](https://www.sciencedirect.com/science/article/pii/000349169190003Q) treat a small perturbation of a symmetric well by Euclidean functional integrals and give an asymptotic prefactor. Reference 4 in the note lists only Cesi and prints 205. The journal volume is **206**, pp. 318–333. This comparison uses the publisher abstract.
* The archive also points to [Liang and Müller-Kirsten (1992)](https://doi.org/10.1103/PhysRevD.46.4685) on periodic instantons at high energy. The ordered transition in Eq. (1) starts and ends in different wells. A repeated transition sequence need not be a periodic classical trajectory.

## Who used what?

1. [Alhendi and Lashin (2004), pp. 4–6](https://arxiv.org/pdf/quant-ph/0406200#page=4), ref. 8, carry over the two-index recursion, binomial formula and column recurrence to a triple well.
2. [Aleksandra Petković (2009), Eq. (4.24)](https://kups.ub.uni-koeln.de/2833/1/thesis-ap.pdf#page=87), [ref. 135](https://kups.ub.uni-koeln.de/2833/1/thesis-ap.pdf#page=101), uses the gap in the AC conductivity argument.
3. [Friedmar Schütze (2010), Eq. (3.38)](https://kups.ub.uni-koeln.de/3206/1/dissertation.pdf#page=68), [ref. 137](https://kups.ub.uni-koeln.de/3206/1/dissertation.pdf#page=115), uses the same estimate. Both theses belong to one collaboration. Its [2007 preprint, Eq. (7)](https://arxiv.org/pdf/cond-mat/0701114#page=2) already has this structure without an explicit Rivero citation.
4. [Bering, v3 (2026), §4](https://arxiv.org/pdf/2505.14557v3#page=6), ref. 9, includes Rivero in the references for both sectors and uses Laplace transforms. The 2002 paper computes the odd sector. Bering points to [Benderskii, Makarov and Wight (1994)](https://www.wiley.com/en-fr/chemical-dynamics-at-low-temperatures-volume-88-p-9780470141472), ref. 7, for the two-level reduction.

The theses use the square root to bound the required photon energy from below by the diagonal mismatch, independently of the tunnelling term. This is a use of the gap estimate. It does not show adoption of the triangle or settle the Mott glass dispute.


<!-- page -->

# A three-state check on the later literature

For equal outer wells at energy $e_o$ and a middle well at $e_m<e_o$, use a constant nearest-neighbour hopping $-B$ with no direct outer coupling. The odd combination of the outer states decouples. The even combination couples to the middle with amplitude $-\sqrt2 B$. Consequently, for $d=e_o-e_m$,
$$
 E_1=e_o,\qquad E_2-E_1=\tfrac d2\left(\sqrt{1+8B^2/d^2}-1\right).
$$
Two paths double the squared coupling. They leave the factor $d/2$ unchanged. Indeed the even eigenvalues obey $(E-e_m)(E-e_o)=2B^2$.

## An apparent factor of two

In [Bering, Eqs. (7.9)–(7.15)](https://arxiv.org/pdf/2505.14557v3#page=15), $d=\hbar\omega_m/2$, $B=\hbar K$ and $k=2K/\omega_m=B/d$. The expression for the displacement in (7.14) prints $\hbar\omega_m/2$ before the parenthesis. The three-state calculation, the general formula (4.2) with the enhanced hopping, and the short-time slope in (7.15) all require **$\hbar\omega_m/4$**. In fact (7.15) gives slope $k(E_2-E_0)/(\hbar\sqrt{1+8k^2})$. The required slope is $K$. With the printed displacement the equality fails at nonzero $k$. This check concerns the internal consistency of this approximation.

## How a periodic sum fits in

In the two-state model let $H$ have diagonal entries $e_0,e_1$ and off-diagonal entries $-B$. Its periodic trace is $Z=2e^{-\mu T}\cosh(Ts)$. Differentiating the exponential inside the trace and using cyclicity gives
$$
 \frac{1}{2T}\partial_B Z=\langle 1|e^{-TH}|0\rangle .
$$
A marked transition on a closed sequence therefore recovers the open odd-sector sum. This identity concerns the effective transfer matrix. It requires no assertion that the transitions are equally spaced.

[Song, Eq. (42)](https://arxiv.org/pdf/1608.01047#page=11) obtains the same gap structure from WKB matching. [Jahr, Laude and Richardson, Eqs. (1)–(3)](https://arxiv.org/pdf/2007.07540#page=2) calculate a molecular coupling. [Kalev and Hen](https://arxiv.org/abs/2010.09888) give a more general divided-difference expansion. These are mathematical comparisons, outside the count of verified citations.


<!-- page -->

# Where the triplet of wells tests the physics

For $H=-\tfrac12\partial_x^2+\tfrac12\omega^2 x^2(x^2-1)^2$, take the first two excited levels. Their common perturbative series drops out of $E_2-E_1$. [Sato and Tanaka, Eqs. (3), (8) and Table I](https://arxiv.org/pdf/quant-ph/0411207#page=5) compare the dilute gas (AL) with the valley calculation (ST),
$$
 \Delta_{\rm AL}=\frac{\omega}{4}
 \left(\sqrt{1+\frac{1024}{3\pi}\omega e^{-\omega/2}}-1\right),\qquad
 \Delta_{\rm ST}^{(0)}=\frac8{\sqrt\pi}\omega^{5/2} e^{-\omega/2}.
$$
Their ratio goes as $16/(3\sqrt{\pi\omega})$. A constant factor in counting cannot repair a missing power of $\omega$. [Dunne, Sulejmanpasic and Ünsal](https://arxiv.org/abs/2001.10128) explain the importance of correlated configurations.

## Independent calculation

| $\omega$ | Numerical gap | AL / gap | Leading ST / gap |
|---:|---:|---:|---:|
| 30 | $4.72302905\,10^{-3}$ | 0.79147 | 1.44105 |
| 50 | $9.10060275\,10^{-7}$ | 0.51814 | 1.21761 |
| 110 | $6.84487459\,10^{-19}$ | 0.31201 | 1.08751 |
| 210 | $6.92604784\,10^{-40}$ | 0.21676 | 1.04390 |
| 400 | $1.95471675\,10^{-80}$ | 0.15384 | 1.02255 |

The first three rows reproduce published comparisons. The calculation propagates even and odd initial data from zero and a Dirichlet solution from 1.60, matching Wronskians at 0.8 near $E=\omega$. Moving the wall to 1.65, halving the step, increasing Taylor order from 160 to 182 and decimal precision from 120 to 145 changes the five gaps by less than $3\,10^{-15}$ relatively. This is a numerical stability check.

[Gahramanov, Eq. (5.18) and the passage following Table 2](https://arxiv.org/pdf/2612.02271#page=19) gives the correction through cubic order. With $\hbar=1/\omega$ the energies in that convention are divided by $\omega^2$. Multiplying the leading ST gap by
$$
 1-\frac{141}{16\omega}-\frac{1671}{512\omega^2}-\frac{834711}{8192\omega^3}
$$
leaves relative error $5.96715\,10^{-8}$ at 400. Run `python3 check.py --refine`. The combinatorics is exact for fixed hopping. The microscopic model still has to produce that hopping and any interactions between successive events.
