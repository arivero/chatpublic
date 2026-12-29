# Winding, fermion charge and the cost of a root

A free chiral complex fermion on a circle has a useful polarization. Fill the modes of negative energy and measure subsequent excitations relative to that sea. A one-step translation of all modes puts one particle above the Fermi surface. Reversing the translation leaves one hole. For a general unitary of the rotation algebra this charge is an index, and a specified average of the excitation energy is a squared angular derivative.

We use this model to ask how accurately $r$ small operations can reproduce a translation of winding $g$. Identical steps admit an exact root with $m$ internal species precisely when $r\mid mg$. Even allowing arbitrarily many species and different steps, a bound on the sum of their squared derivatives of order $1/r$ leaves a **sharp positive limiting error**. The extremizing phase solves a rotating sine-Gordon equation. The periodic fluctuation index and the charge index have different boundary conditions.

## Two winding directions

Take $UV=e^{2\pi i\theta}VU$ and $W_p=U^{p_1}V^{p_2}$ for $p\in\mathbb Z^2$. Work with smooth unitaries $B=\sum_p W_p b_p$ in $M_m(A_\theta)$, so the matrix coefficients decay rapidly. Write $\operatorname{tr}_m=\operatorname{Tr}/m$ and $\tau_m(B)=\operatorname{tr}_m(b_0)$. Use radians for the [two gauge derivations](https://arxiv.org/pdf/hep-th/0101093#page=5), so $\delta_j W_p=i p_j W_p$. The factor $2\pi$ in the unit-period convention has been removed. Set

$$
\rho_p=\operatorname{tr}_m(b_p^*b_p),\qquad
\nu_j=-i m\tau_m(B^*\delta_j B),\qquad
G=\sum_p pp^{\mathsf T}\rho_p .
$$

Then $\sum_p\rho_p=1$ and $\nu/m=\sum_p p\rho_p$. For an integral row $a$, let $\delta_a=a_1\delta_1+a_2\delta_2$ and put

$$
w_a=-i\tau_m(B^*\delta_a B)=a\nu/m,\qquad
D_a=\|\delta_a B\|_{2,\tau_m}^2=aGa^{\mathsf T}.
$$

The sum of the two coordinate costs is the Dirichlet expression in [Definition 5.1 on harmonic unitaries](https://math.umd.edu/~jmr/Laplace.pdf#page=15), up to normalization. Its interpretation as an energy below uses a specific dispersion. An elementary bound that will matter even for growing $m$ is

$$
D_a\ \ge\ h(w_a),\qquad
h(x)=x^2+\{x\}(1-\{x\})\ \ge\ |x| .
$$

Indeed $h$ linearly interpolates the squares of consecutive integers and $ap$ is integral. Apply Jensen's inequality to the probabilities $\rho_p$.

## The sea and its Fredholm operator

First take $a=(1,0)$. On $\ell^2(\mathbb Z)\otimes\mathbb C^m$ use

$$
U|j\rangle=|j+1\rangle,\qquad
V_\beta|j\rangle=e^{i\beta-2\pi i j\theta}|j\rangle,\qquad P=1_{j<0}.
$$

The scalar formulas act on each species. Denote the represented unitary by $B_\beta$. Supply the one-particle energies $\Delta(j+1/2)$ with $\Delta>0$ and use the Fock space containing all relative charge sectors. The vacuum $\Omega$ fills $P$. The conventions for creation and the transformed density matrix are

$$
\widehat B_\beta c^\dagger(f)\widehat B_\beta^*=c^\dagger(B_\beta f),
\qquad P_{\widehat B_\beta\Omega}=B_\beta P B_\beta^* .
$$

The two off-diagonal blocks across $P$ are Hilbert–Schmidt. Indeed a shift by $\ell$ has at most $|\ell|$ crossing sites, and the smooth coefficients decay rapidly. Thus the [polarized CAR implementation criterion, §§3.2–3.3](https://arxiv.org/pdf/math-ph/9805010#page=5) gives a unitary implementer up to phase.

Write $T=P B_\beta P$ on $P\mathcal H$. Then

$$
1-T^*T=P B_\beta^*(1-P)B_\beta P,\qquad
1-TT^*=P B_\beta(1-P)B_\beta^*P .
$$

The traces of these positive operators count expected particles above the sea and holes below it, respectively. They are trace class. The compression is Fredholm, and pairing the nonzero singular spaces gives

$$
N_\beta=\operatorname{Tr}(1-T^*T)-\operatorname{Tr}(1-TT^*)
        =\operatorname{ind}T .
$$

This is the [relative-index construction for a Fermi sea](https://math.caltech.edu/SimonPapers/228.pdf#page=5) with sign fixed by $\operatorname{ind}(PUP)=+1$ for one species. The state has definite charge $N_\beta$. Indeed conjugation by the charge circle changes the implementer only by a phase since it implements the same CAR transformation. That phase is an integer character, whose weight equals the expectation computed above. A nonzero charge shift requires an external source or compensating system in a charge-conserving protocol.

The index is constant in $\beta$ by norm continuity. To evaluate it and the energy, write $B=\sum_\ell U^\ell b_\ell(V)$, grouping coefficients by their first label. The matrix from $k$ to $j=k+\ell$ is $b_\ell(e^{i\beta-2\pi i k\theta})$. After averaging uniformly over $\beta$ each crossing has weight per species $\sum_{p_1=\ell}\rho_p$. A positive shift gives $\ell$ particles, a negative shift $|\ell|$ holes, weighted by these probabilities. For either sign the sum of the **final** excitation energies at the crossing sites is

$$
\Delta\sum_{b=0}^{|\ell|-1}(b+1/2)=\frac{\Delta\ell^2}{2}.
$$

With $E_\beta(B)$ the expectation of the normal-ordered free Hamiltonian in $\widehat B_\beta\Omega$, rapid decay justifies all sums and gives

$$
\boxed{\displaystyle
N_\beta=\nu_1,\qquad
\frac1m\int_0^{2\pi} E_\beta(B)\,\frac{d\beta}{2\pi}
   =\frac{\Delta}{2} D_{(1,0)}.}
$$

The first equality holds at each $\beta$. At fixed charge $N_\beta=ms+t$, $0\le t<m$, the pointwise lower bound is $E_\beta\ge\Delta[(m-t)s^2+t(s+1)^2]/2$. This follows by filling the cheapest particle or hole modes and is attained by species shifts of $s$ and $s+1$.

At a finite lower cutoff on a filled band, a shift creates a compensating hole at the lower edge. A compression to a finite-dimensional space has index zero. The sea calculation keeps the upper edge fixed and measures excitations there after removing the lower cutoff. It does not give the total charge or the total energy of a closed finite band.

## The graded pair and the divisor

For a primitive row $a$, complete it to the first row of $M\in SL_2(\mathbb Z)$. Precompose the representation with the [monomial substitution](torus-refinement.md#intersections-in-one-rotation-algebra) with columns of $M$. The label changes by $p\mapsto Mp$ up to phases. The preceding formulas give charge $a\nu$ and mean energy per species $\Delta D_a/2$. In particular both components of $\nu$ are integers. The two coordinate measurements use two polarizations. They can be made on independent copies.

On the doubled compressed space use the grading $\Gamma=\operatorname{diag}(1,-1)$ and the odd map

$$
Q=\begin{pmatrix}0&T^*\\ T&0\end{pmatrix},\qquad
\operatorname{Str}(1-Q^2)=a\nu .
$$

Here $\operatorname{Str}X=\operatorname{Tr}(\Gamma X)$ for trace-class $X$. Since the two diagonal blocks of $Q^2$ agree up to unitary equivalence away from zero, for $s>0$

$$
\operatorname{Str}\big(e^{-sQ^2}-e^{-s}I\big)=(1-e^{-s})a\nu .
$$

The subtraction is essential. The graded tensor sum $Q_1\otimes1+\Gamma_1\otimes Q_2$ squares to $Q_1^2\otimes1+1\otimes Q_2^2$. Both factors are Fredholm with a gap off their kernels. The kernel of the sum is precisely the tensor of the kernels, so its graded dimension is the **product** of the indices. This statement uses kernels and requires no trace of the identity on the tensor product. The bounded odd map packages the two defect spaces. Its square is unrelated to the supplied free Hamiltonian unless a further dynamical identification is made.

For the actual CAR of independent copies, represent the odd fields by $c_1\otimes1$ and $\Pi_1\otimes c_2$ with $\Pi_i=(-1)^{\text{relative charge}_i}$. Implement the two operations by

$$
\widehat B_1\otimes\big(\Pi_2^{N_1}\widehat B_2\big).
$$

Conjugating $\Pi_1$ gives $(-1)^{N_1}\Pi_1$, canceled by the parity factor on the second field. Charges here add if only the total charge is read. They remain a pair if the two charges are resolved. See [the graded tensor comparison](graded-defect.md) for what an arithmetic tensor operation would additionally need to retain.

The values $a\nu$ for integral $a$ generate the ideal $\nu_1\mathbb Z+\nu_2\mathbb Z$. Its positive generator for $\nu\ne0$ is $\gcd(|\nu_1|,|\nu_2|)$, already attained by a primitive row. The zero vector gives the zero ideal. For any full-rank integer label inclusion $M$ with the corresponding change of angle the transformations are

$$
\nu\mapsto M\nu,\qquad G\mapsto MGM^{\mathsf T}.
$$

Thus a subdivision embedding both coarse generators as $b$th powers of finer ones multiplies the integral charge vector by $b$ and the derivative cost by $b^2$ in the new chart. Using the physically normalized derivations $\delta_j/b$ cancels those factors. The level spacing $\Delta$ is separate. A **sum** of $b$ identical species blocks multiplies total charge and energy by $b$, leaving the normalized winding and cost unchanged. For successive operations winding adds by the trace product rule. These are distinct ways a factor can enter the answer.

## Which roots exist?

Fix $u\ne0$, $g=\gcd(|u_1|,|u_2|)$ and a primitive row $a$ with $au=g$. Take a scalar multiple $A$ of $W_{u/g}$ such that $A^g=W_u$. Then $\delta_a A=iA$. The target on $m$ species is $A^g I_m$.

For an integer $r\ge2$ an exact unitary $r$th root exists in $M_m(A_\theta)$ if and only if $r\mid mg$. Necessity follows from $r\nu(B)=mu$. The same condition is necessary for operator norm error less than two by the logarithm homotopy. For sufficiency let $Y$ cycle the $m$ species with $A$ on the wrap, so $Y^m=A I_m$. Then $B=Y^{mg/r}$ works. Its wrap counts are $\lfloor g/r\rfloor$ and $\lceil g/r\rceil$ with mean $g/r$. Thus

$$
\min_{B^r=A^g I_m} D_a(B)=h(g/r)
$$

whenever the root exists, attaining the Jensen bound. The least multiplicity is $r/\gcd(r,g)$. For a primitive shift and $m=r$ the first step has cost $1/r$ per species and total excitation $\Delta/2$ averaged over $\beta$.

If $r\nmid mg$, the Fock states $\widehat B^r\Omega$ and $\widehat{A^g I_m}\Omega$ are orthogonal at each $\beta$ in the chosen polarization, since their charges differ. A small tracial error on the one-particle operation cannot undo this. Even the exact root with nonzero charge has zero vacuum overlap. A continuous path of implementable operations starting at the identity in the restricted-unitary topology stays in the zero-index component.

## A sharp energy constraint on approximate roots

Use the chosen polarization, abbreviate $\delta=\delta_a$, $D=D_a(B)$ and $w=w_a(B)=n/m$. For $C=B^r$ define

$$
W=C A^{-g},\quad
\varepsilon=\|C-A^g I_m\|_{2,\tau_m},\quad
k=rw-g,\quad
v(t)=4\sin^2(t/2).
$$

All scalar monomials act diagonally on the species. Write $\langle f\rangle=(2\pi)^{-1}\int_0^{2\pi} f(t)\,dt$ and

$$
I(\lambda)=\langle\sqrt{\lambda+v}\rangle,\qquad
J(\lambda)=\langle(\lambda+v)^{-1/2}\rangle,\qquad \lambda>0 .
$$

For every smooth unitary $B$ we have

$$
\boxed{\displaystyle
(\lambda+\varepsilon^2)\,[r^2(D-w^2)+k^2]\ \ge\ k^2 I(\lambda)^2 .}
\tag{1}
$$

To see this, $-i\tau_m(W^*\delta W)=k$. For every nonzero integer $b$, trace cyclicity gives $\tau_m(W^{b-1}\delta W)=\tau_m(\delta W^b)/b=0$. Hence

$$
-i\tau_m(W^*\delta W f(W))=k\langle f\rangle
$$

for any continuous circle function by uniform approximation. Apply Cauchy–Schwarz with $f(e^{it})=\sqrt{\lambda+v(t)}$. The squared norm of $f(W)$ is $\lambda+\varepsilon^2$. Finally

$$
\|\delta W\|_2^2
=\|\delta C\|_2^2+g^2-2grw
\le r^2D+g^2-2grw ,
$$

where the product rule and unitarity give $\|\delta C\|_2\le r\sqrt D$. This proves (1).

Define the decreasing function on $x\ge1$

$$
\mathcal F(x)=\sup_{\lambda>0}\{I(\lambda)^2/x-\lambda\}.
$$

For $k\ne0$, (1) gives $\varepsilon^2\ge\mathcal F(1+r^2(D-w^2)/k^2)$. In the charge-zero sector $n=0$, the **minimum squared error at cost at most $D$** is exactly

$$
\boxed{\displaystyle \mathcal F(1+r^2D/g^2).}
\tag{2}
$$

This is also the unrestricted minimum if $r\ge2mg$, since then every integer $n$ gives $|k|\ge g$. In particular it holds for one species and one unit of winding for all $r\ge2$. Taking $\lambda\downarrow0$ gives the simpler neutral bound $\varepsilon\sqrt{1+r^2D/g^2}\ge 4/\pi$.

**Extremizer.** The product $IJ=(I^2)'$ decreases strictly from infinity to one. Indeed its derivative is $(J^2-I\langle(\lambda+v)^{-3/2}\rangle)/2<0$ by strict Cauchy–Schwarz. For $D>0$ choose $IJ=1+r^2D/g^2$. Solve

$$
\psi'=-gJ\sqrt{\lambda+v(\psi)},\qquad \psi(0)=0,\qquad
f(e^{it})=\exp\big(i(gt+\psi(t))/r\big).
$$

The phase decreases by $2\pi g$ over $2\pi$, so $f$ is a smooth degree-zero loop. The spectral measure of $A$ under $\tau$ is Haar, as all nonconstant powers have zero trace. Thus $B=f(A) I_m$ has

$$
\varepsilon^2=\langle v(\psi)\rangle=I/J-\lambda,\qquad
D=\langle(g+\psi')^2\rangle/r^2=g^2(IJ-1)/r^2 .
$$

The change of variable to $\psi$ proves both equalities and gives (2). For $D=0$, $\mathcal F(1)=2$ by Jensen and $\lambda\to\infty$, attained by $B=I_m$. At large $x$, $x\mathcal F(x)\to16/\pi^2$ since $\lambda IJ\to0$ and $I(0)=4/\pi$. The simple bound is asymptotically sharp.

Keeping one such phase fixed while varying $r$ gives exactly compatible roots of the **same corrected endpoint** $e^{i(gt+\psi(t))}$, with constant $r^2D$. The corrected endpoint has degree zero. Requiring it to have degree $g$ would invalidate that construction.

## Arbitrary auxiliary multiplicities

There is a useful near-attainment statement for every charge $n$ in the measured direction. Let $d=rn-mg=mk\ne0$. Given $0<\varepsilon^2<2$, choose the unique $\lambda>0$ with $\varepsilon^2=I/J-\lambda$. This parametrizes the strictly decreasing error curve in (1) as $IJ$ runs from one to infinity. The lower bound on $D$ reads

$$
D\ge D_* = w^2+\frac{k^2}{r^2}(IJ-1).
$$

On the cyclic root $Y$ introduced above, take $B=f(Y)$ with

$$
\psi'=dJ\sqrt{\lambda+v(\psi)},\qquad \psi(0)=0,\qquad
f(e^{it})=\exp\big(i(mgt+\psi(t))/r\big).
$$

The phase change of $\psi$ is $2\pi d$, so $f$ has degree $n$. The trace distribution of $Y$ is Haar, since a power either shifts the species or reduces to a power of $A$. This gives the prescribed error. For $f(e^{it})=\sum_b c_b e^{ibt}$ the exact cost is

$$
w=\sum_b (b/m)|c_b|^2=n/m,\qquad
D=\sum_b h(b/m)|c_b|^2
  =D_*+\sum_b \{b/m\}(1-\{b/m\})|c_b|^2 .
$$

Indeed $Y^b$ has the two adjacent integer wrap counts bracketing $b/m$, including for negative $b$. Distinct powers have orthogonal derivative terms, by disjoint species entries or orthogonality of distinct powers of $A$. The part $\sum_b(b/m)^2|c_b|^2=\langle|f'|^2\rangle/m^2$ is $D_*$ by the preceding change of variable.

The excess is between zero and $1/4$. It vanishes when $m\mid n$ because $f$ then has period $2\pi/m$. The exact intermediate-cost optimum for general fractional $w$ is not asserted. For fixed $r,m,g,n$ the lower and upper bounds give the same leading coefficient at large budget $L$,

$$
\lim_{L\to\infty}\sqrt L\,\inf_{\substack{D\le L\\mw=n}}\varepsilon
 =\frac{4|rn-mg|}{\pi r m}.
$$

For $d=0$ the exact root already gives zero. Without a charge constraint replace $|rn-mg|$ by $\operatorname{dist}(mg,r\mathbb Z)$. Indeed (1) with $\lambda\downarrow0$ gives the uniform bound $(4/\pi)|k|/\sqrt{r^2 L+k^2}$ on $\varepsilon$, increasing in $|k|$, and a nearest charge attains the leading term.

## Refinement at a fixed budget

Allow different steps $C=B_r\cdots B_1$ with any common finite $m$, which may depend on $r$. Assume

$$
r\sum_{j=1}^r D_a(B_j)\le K^2
$$

for fixed $K$. This is a bound on the sum of **independent vacuum excitation tests** per species, multiplied by $2r/\Delta$. It is an extra physical assumption. It need not bound the work of a device following a single state through the steps.

The total winding per species $w_C$ satisfies $|w_C|\le\sum_j D_a(B_j)\le K^2/r$, and $\|\delta C\|_2^2\le K^2$. Apply the trace argument of (1) directly to $C A^{-g}$ with residual $w_C-g$. Uniformly over these choices,

$$
\liminf_{r\to\infty}\|C-A^g I_m\|_2^2
  \ \ge\ \mathcal F(1+K^2/g^2)>0 .
$$

Indeed the bound holds for every fixed $\lambda>0$ before optimizing the limit. Repeating the neutral extremizer of (2) with $D=K^2/r^2$ attains this value at all $r$. Thus even growing auxiliary multiplicity cannot improve the limiting curve at the stipulated cost. Exact cyclic roots with $g=1$ use $r^2D=r$.

**Why the average matters.** At any prescribed $\beta$ the excitation in just that sea can be zero while the tracial endpoint error is arbitrarily small. For $g=m=1$ and the first polarization, start with a neutral scalar approximant $\exp(iH(U))$ from (2), approximating its periodic real phase uniformly by a real trigonometric polynomial $H$. Replace $U$ in the positive powers by $S=U c(V)$ and $U^*$ in the negative powers by $S^*$, where $0\le c\le1$ is smooth, equals one off a small arc and vanishes at $e^{i\beta+2\pi i\theta}$. This cuts the link from $-1$ to $0$, so $S,S^*$ commute with $P$ at that $\beta$. The exponential of the modified self-adjoint polynomial preserves the vacuum up to phase.

Yet $\|S-U\|_2=\|c-1\|_{L^2(\mathbb T)}$ tends to zero with the arc width. Telescoping the fixed polynomial, using the integral formula for the difference of the two unitary exponentials and telescoping the $r$th powers preserves any requested tracial accuracy by taking the arc sufficiently small last. This does not control derivatives in the transverse direction. Charge and the sector obstruction remain exact at every $\beta$.

## Where the sine-Gordon equation enters

For $d\ne0$ rescale the independent variable to $s=|d|Jt$. The rotating phase satisfies

$$
\psi_s=\operatorname{sgn}(d)\sqrt{\lambda+4\sin^2(\psi/2)},
\qquad \psi_{ss}=\sin\psi .
$$

At $\lambda>0$ the nonvanishing periodic function $\chi=\psi_s$ solves $(-\partial_s^2+\cos\psi)\chi=0$. Hence this fluctuation operator is $L^*L$ with $L=\partial_s-\chi'/\chi$. On the circle the two kernels are spanned by $\chi$ and $1/\chi$ respectively, giving index zero. The charge index derived from the polarized sea can be nonzero on the same circle.

When $\lambda\downarrow0$ the length per turn $2\pi J$ diverges. Center a single increasing transition at $\psi=\pi$. Local ODE convergence gives $\psi(s)=4\arctan e^s$ on the line. Now $\chi=2\operatorname{sech}s$ is square-integrable and $1/\chi$ is not. This change of domain is indispensable to the [kink comparison](supersymmetric-kink.md). The variational equation alone supplies neither an interacting field theory nor a physical supersymmetry generator.
