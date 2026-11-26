# A singlet selector for the one-flavour Argyres-Douglas locus

Section 9.3 of the unified discussion lists a missing step for relation R3: a mass parameter of the one-flavour Seiberg-Witten theory has to be placed dynamically at the distinguished value $m/\Lambda=3/4$, where three branch points of the curve collide. This note works out one explicit selector, its sensitivity, its controlled regime and an independent cusp benchmark. Every identity below is checked by `calculations/sw_selector.py` (Python, SymPy with exact rationals; mpmath at 75 digits for the cusp), whose output is `calculations/sw_selector_output.txt`.

Scope. All masses and scales here are holomorphic parameters of a supersymmetric gauge theory. No PDG, AME or pole-mass input enters. Relating these quantities to R1-R3 needs a physical dictionary that this note does not supply. Historical novelty of singlet deformations is not claimed.

## 1. Normalization

The curve of section 9.3 is
$$
y_c^2=x^3-Ux^2+\tfrac14 m\Lambda^3x-\tfrac1{64}\Lambda^6,\qquad U=\langle\mathrm{Tr}\,\Phi^2\rangle .
$$
With the adjoint mass $\mu\,\mathrm{Tr}\,\Phi^2$ and the meson $X$, the background-mass superpotential is
$$
W_0(m,X)=mX-\frac{X^2}{4\mu}+\frac{\mu^2\Lambda^3}{4X},\qquad \Lambda_{\rm SQCD}^5=\tfrac14\mu^2\Lambda^3 .
\tag{1}
$$
Literature status: convention, checked against Gorsky, Vainshtein and Yung, hep-th/0004087, eqs. (3), (18), (25) (their $V$ is $X$, their $\Lambda_1$ is $\Lambda$, Yukawa determinant $-1$). The symbol $y$ below is a singlet Yukawa coupling, distinct from the curve coordinate $y_c$.

## 2. The background family

A double root at $x_0=\Lambda^2r/4$ requires $f(x_0)=f'(x_0)=0$, and these two linear equations in $(m,U)$ have the unique solution
$$
\frac{m(r)}{\Lambda}=\frac{r^2}4+\frac1{2r},\qquad \frac{U(r)}{\Lambda^2}=\frac r2+\frac1{4r^2}.
\tag{2}
$$
The meson equation $\partial_XW_0=0$ is satisfied on the same family by
$$
X(r)=\mu\Lambda/r ,
\tag{3}
$$
and $dU/dm=\Lambda/r=X/\mu$, $W_0|_{\partial_XW_0=0}=\mu U$. At $r=1$ the curve is $(x-\Lambda^2/4)^3$ with $m=3\Lambda/4$ and $U=3\Lambda^2/4$. Literature status of the triple collision: ok, Argyres, Plesser, Seiberg and Witten, hep-th/9511154, section 3.1. Equations (2)-(3) are the direct parameterization in this normalization.

## 3. The selector

Promote the mass to a gauge-singlet chiral field $S$ with Yukawa coupling $y\neq0$ and add a tadpole of coefficient $t$ (mass dimension two):
$$
W(S,X)=ySX-tS-\frac{X^2}{4\mu}+\frac{\mu^2\Lambda^3}{4X}.
\tag{4}
$$
$W_S=yX-t=0$ fixes $X_*=t/y$; then $W_X=0$ fixes $S_*$. With $\zeta=t/(y\mu\Lambda)$,
$$
X_*=\zeta\mu\Lambda,\qquad \frac{m_*}{\Lambda}\equiv\frac{yS_*}{\Lambda}=\frac\zeta2+\frac1{4\zeta^2}.
\tag{5}
$$
The holomorphic Hessian in $(S,X)$ has $W_{SS}=0$, $W_{SX}=y$ and determinant $-y^2$, so the solution is unique and isolated for every $\zeta\neq0$. At $\zeta=1$:
$$
m_*=\tfrac34\Lambda,\qquad X_*=\mu\Lambda,\qquad U_*=\tfrac34\Lambda^2 .
$$

**The input to explain.** Exact selection of the Argyres-Douglas mass requires the coupling relation
$$
t=y\mu\Lambda .
$$
The model takes it as input. Its symmetry or dynamical origin is a separate open question (sections 7 and 8).

## 4. Condensates and their sensitivity

The condensates are source derivatives of the stationary superpotential with the microscopic couplings $t,y,\mu,\Lambda$ held fixed. By the envelope theorem these equal the partial derivatives of $W$ at the vacuum:
$$
U_*=\partial_\mu W\big|_*=\frac{X_*^2}{4\mu^2}+\frac{\mu\Lambda^3}{2X_*},\qquad
G_*=\frac\Lambda3\partial_\Lambda W\big|_*=\frac{\mu^2\Lambda^3}{4X_*},
$$
with $G=\langle\mathrm{Tr}\,\lambda\lambda\rangle/16\pi^2$ in the normalization of hep-th/0004087, eq. (15). Hence
$$
\frac{U_*}{\Lambda^2}=\frac{\zeta^2}4+\frac1{2\zeta},\qquad G_*=\frac{\mu\Lambda^2}{4\zeta}.
\tag{6}
$$

**Fixed-variable control.** Substituting $t=y\zeta\mu\Lambda$ into $W$ and differentiating in $\mu$ at fixed $\zeta$ adds $-y\zeta\Lambda S_*$, so that this derivative equals $U_*/\Lambda^2-\zeta\,m_*/\Lambda$. It measures a different operator, the one that also varies the imposed tadpole. The calculation keeps this as a regression test.

Factoring the shifts from the distinguished point:
$$
\frac{m_*}{\Lambda}-\frac34=\frac{(\zeta-1)^2(2\zeta+1)}{4\zeta^2},\qquad
\frac{U_*}{\Lambda^2}-\frac34=\frac{(\zeta-1)^2(\zeta+2)}{4\zeta},
\tag{7}
$$
$$
\frac{U_*}{\Lambda^2}-\frac{m_*}{\Lambda}=\frac{(\zeta-1)^3(\zeta+1)}{4\zeta^2}.
\tag{8}
$$
For real $\zeta>0$ both shifts in (7) are nonnegative and vanish only at $\zeta=1$; this minimum statement uses the real positive branch. With $\eta=\zeta-1$ the shifts begin at $\tfrac34\eta^2$, their difference at $\tfrac12\eta^3$, and the gluino condensate moves at first order, $G_*/G_*(1)=1/\zeta=1-\eta+O(\eta^2)$. An approximately fixed mass ratio therefore comes with a more sensitive condensate response.

An input-free check eliminates $\zeta$: with $a=m_*/\Lambda-\tfrac34$ and $b=U_*/\Lambda^2-m_*/\Lambda$,
$$
\frac{b^2}{a^3}=\frac{4\zeta^2(\zeta+1)^2}{(2\zeta+1)^3}\ \longrightarrow\ \frac{16}{27}\qquad(\zeta\to1).
$$

**Robustness under singlet-only changes.** Replace $-tS$ by any holomorphic $F(S)$ with $F'(S_0)=-y\mu\Lambda$, $S_0=3\Lambda/(4y)$, and deform $F\to F+\tau f$. The two F-terms give $S'(0)=0$ and $X'(0)=-f'(S_0)/y$, and the unchanged meson equation gives
$$
\frac{m(\tau)}\Lambda-\frac34=\frac34\left(\frac{\tau f'(S_0)}{y\mu\Lambda}\right)^2+O(\tau^3),
$$
independent of $F''(S_0)$. A general deformation $\tau H(S,X)$ instead gives $m'(0)=-H_X(S_0,X_0)$: a change of the meson superpotential moves the selected mass at first order. (This reproduces the local response recorded in section 9.3.)

## 5. A controlled regime for the spectrum

Equations (5)-(8) are holomorphic statements. Physical multiplet masses need a Kähler metric and a complete list of light fields. One controlled regime is the weakly Higgsed one, with positive $\mu,\Lambda$, the hierarchy
$$
\frac{q}{\Lambda_{\rm SQCD}}=4^{1/5}\left(\frac\mu\Lambda\right)^{1/10}\gg1,\qquad q=\sqrt{X_*}=\sqrt{\mu\Lambda}\ \ (\zeta=1),
$$
the physical adjoint mass above the Higgs and vector scale, and $|y|\ll g(q)$. Integrating out the gauge sector first, the leading quotient metric for canonical microscopic quarks is $K=2\sqrt{X^\dagger X}$, so $K_{X\bar X}=1/(2|X_*|)$. At $\zeta=1$, $W_{XX}=0$; in the canonical coordinate $\chi=\delta X/\sqrt{2X_*}$ and for a canonical singlet, the fermion mass matrix is off-diagonal with entry $y\sqrt{2\mu\Lambda}$, and both light chiral multiplets have mass squared $2|y|^2\mu\Lambda$ at this order. Wave-function and heavy-field corrections change the physical masses and leave the holomorphic condensates (6)-(8) unchanged.

Literature status: qualified, checked. hep-th/0004087, section 2.1 after eq. (22), separates the weakly Higgsed description from its use as a condensate-generating superpotential at strong coupling. At small $\mu$ the mutually nonlocal light states of the Argyres-Douglas point require their own treatment, and the singlet changes the infrared theory: landing on the parent theory's Argyres-Douglas coordinates does not establish the Argyres-Douglas conformal spectrum.

## 6. The 3/2 cusp of the fixed-mass family

This benchmark concerns the background theory (1) at fixed $m$, which has two colliding vacua; the selector (4) has the single solution (5). Set $\epsilon=(m-3\Lambda/4)/\Lambda>0$ and $r=1+s$. Then
$$
\frac m\Lambda=\frac34+\frac34s^2-\frac12s^3+O(s^4),\qquad \frac U{\Lambda^2}=\frac34+\frac34s^2-s^3+O(s^4),
$$
and the two positive roots are $r_\pm=1\pm\tfrac2{\sqrt3}\sqrt\epsilon+\tfrac49\epsilon+O(\epsilon^{3/2})$. The even powers of $\sqrt\epsilon$ cancel in the differences:
$$
U(r_-)-U(r_+)=\frac8{3\sqrt3}\Lambda^2\epsilon^{3/2}+O(\Lambda^2\epsilon^{5/2}),\qquad
X(r_-)-X(r_+)=\frac4{\sqrt3}\mu\Lambda\sqrt\epsilon+O(\mu\Lambda\epsilon^{3/2}),
$$
so that
$$
\frac{3\mu\,[U(r_-)-U(r_+)]}{2(m-3\Lambda/4)\,[X(r_-)-X(r_+)]}\longrightarrow1 .
$$
The calculation tracks the two positive branches separately (each root found from its own starting point, with $r_+>1>r_->0$ asserted):

| $\epsilon$ | $\Delta U/(\Lambda^2\epsilon^{3/2})$ | ratio |
|---|---|---|
| $10^{-2}$ | 1.54301825723318894 | 0.998527249134892749 |
| $10^{-4}$ | 1.53963493080814497 | 0.999985186063051367 |
| $10^{-7}$ | 1.53960075205235094 | 0.999999985185186063 |
| limit | $8/(3\sqrt3)=1.53960071783900204$ | 1 |

## 7. A candidate tadpole sector

To test whether an explicit sector fixes the tadpole, take a second gauge group $SU(N')$ with $N'$ flavours $Q'_i,\tilde Q'_i$, neutral under the first $SU(2)$, coupled to the singlet only through
$$
W'=\lambda\,S\sum_{i=1}^{N'}Q'_i\tilde Q'_i .
$$
The independent couplings are $y,\lambda,\mu,\Lambda$ and the scale $\Lambda'$ of the second sector (one-loop coefficient $b'=2N'$). Assign $U(1)_S$ charge $1$ to $S$ and $0$ to $X$ and to $Q'\tilde Q'$; then $y$, $\lambda$ and $t$ are spurions of charge $-1$. Every vacuum value depends on them through invariants, and the ratio $\lambda\Lambda'^2/(y\mu\Lambda)$ is neutral, so this symmetry allows it to take any value.

For $S\ne0$ the flavours have mass $\lambda S$. Matching gives $\Lambda_L^{3N'}=(\lambda S)^{N'}\Lambda'^{2N'}$, and gaugino condensation in the pure $SU(N')$ theory gives
$$
W_{\rm eff}=N'\Lambda_L^3=N'\omega^k\lambda\Lambda'^2\,S,\qquad \omega=e^{2\pi i/N'},\ k=0,\dots,N'-1 .
\tag{9}
$$
This is exactly a linear tadpole, $t=-N'\omega^k\lambda\Lambda'^2$, with no dependence on $X$, so the meson equation is unchanged. The coupled F-terms have one vacuum for each $k$, with
$$
\zeta_k=-\frac{N'\omega^k\lambda\Lambda'^2}{y\mu\Lambda},\qquad \frac{m_*}\Lambda=\frac{\zeta_k}2+\frac1{4\zeta_k^2}.
$$
Exact selection requires $N'\omega^k\lambda\Lambda'^2=-y\mu\Lambda$. The choice of $k$ can match a phase among $N'$ discrete values; the modulus condition $N'|\lambda|\Lambda'^2=|y|\mu\Lambda$ remains an input. This candidate therefore produces the linear term and leaves $\zeta$ freely movable.

**Response to the surviving coupling.** Vary $\lambda=\lambda_0(1+\delta)$ at fixed $y,\mu,\Lambda,\Lambda',N',k$, starting from $\zeta=1$. Then $\zeta=1+\delta$, and
$$
\frac{m_*}\Lambda-\frac34=\frac34\delta^2+O(\delta^3),\quad \frac{U_*}{\Lambda^2}-\frac34=\frac34\delta^2+O(\delta^3),\quad
\frac{G_*}{G_*|_{\delta=0}}=1-\delta+O(\delta^2),\quad \frac{G'_*}{G'_*|_{\delta=0}}=1+\delta+O(\delta^2),
$$
where $G'=(\Lambda'/2N')\,\partial_{\Lambda'}W=\omega^k\lambda S\Lambda'^2=\Lambda_L^3$ is the gaugino condensate of the second sector. The two gaugino condensates move in opposite directions at first order while the selected mass and $U$ move at second order.

With $N'_f<N'$ flavours of common mass $\lambda S$ the same steps give $F(S)=N'\omega^k(\lambda S)^a\Lambda'^{3-a}$ with $a=N'_f/N'$. The condition $F'(S_0)=-y\mu\Lambda$ is again one relation among $\lambda,\Lambda',y,\mu,\Lambda$, and by section 4 only $F'(S_0)$ matters at first order.

The superpotential (9) is exact by holomorphy for any value of $\lambda S$; a weakly coupled reading of the flavour decoupling needs $|\lambda S_*|\gg\Lambda'$ with $S_*=3\Lambda/(4y)$. The second sector adds a confining glueball sector with gap of order $|\Lambda_L|$. Literature status of the matching and of $N'\Lambda_L^3$: unverified here, standard result for massive supersymmetric QCD (Intriligator and Seiberg, hep-th/9509066), not re-read for this note. Checks 33-38 of the calculation verify (9), the coupled vacuum and the responses.

## 8. What remains open

1. **The tadpole relation.** Exact selection needs $t=y\mu\Lambda$. A symmetry that permits a linear singlet term leaves its coefficient free. The candidate of section 7 generates the linear term dynamically and turns the requirement into $N'|\lambda|\Lambda'^2=|y|\mu\Lambda$, an equality between the scales of two independent sectors. A mechanism that fixes the ratio would have to relate $\Lambda'$ to $\mu$ and $\Lambda$. Any other candidate must also be checked for $X$-dependent terms, which enter the meson equation and shift $m$ at first order (section 4).
2. **The infrared theory.** The holomorphic coordinates land on the parent Argyres-Douglas values; the spectrum of the deformed theory at that point needs its own analysis.
3. **The dictionary to R1-R3.** The model has extra fields (the singlet and its tadpole sector), unbroken supersymmetry in the holomorphic sector, and a holomorphic mass convention. A map from $m_*$, $U_*$, $G_*$ to measured masses would have to be supplied before any comparison with the relations.
