# What the tensor of angular windings remembers

The [Kepler refinement question](https://github.com/arivero/navstokgap/issues/26)
supplies a finite ladder of angular momenta. The integer difference of two
levels is a winding number. Can the arithmetic of all these differences
constrain the observed first harmonic?

There is a positive arithmetic effect on the full multiplication tensor.
Place its three legs at the vertices of a unit equilateral triangle. The
loss in the logarithmic value on reducing modulo two tends to
$(\log 2)/2$ **per independent copy** as the ladder grows. At the same
placement the loss on the first harmonic is exactly zero for every ladder.
We prove both assertions, including a bound before taking the residue
limit. The phase of a transition also needs a Hamiltonian and a clock.

## What goes into a tensor value

At three sites $A,B,C$ write $b=|AB|$, $c=|AC|$, $a=|BC|$ and
$W=(a+b+c)/2$. For two sites $W$ is their separation. Use natural logs.
A restriction applies one linear map per site. Legs at a common site may
be grouped, and an unused coordinate can be projected away. Write
$D_{AB}(r)=\sum_{j=1}^r e_j\otimes e_j$ for a wire and $D_{ABC}(r)$
for the analogous diagonal with the same label at all three sites.

We use the following common part of the tensor formalisms. See
[Eto, Definition 5.12 and Lemma 5.14](https://arxiv.org/pdf/2612.39031v1#page=31)
and [Paper III, local rules](full/Connes_tensor_geometry_full.tex#L128-L164).

* A geometric functional $H$ over a field adds on tensor products and
  cannot increase under restrictions. Nonzero scalars have value zero.
  A wire has value $b\log r$ on $AB$, and a three-site diagonal has
  value $W\log r$.
* For a direct sum in disjoint blocks **at every site**, the value is
  $W\log(\exp(H_1/W)+\exp(H_2/W))$ when $W>0$. Thus on exponentiated values
  $x=\exp H_1$, $y=\exp H_2$ the operation is
  $(x^{1/W}+y^{1/W})^W$. This is the characteristic-one Witt addition
  of [Paper I](full/Connes_Strassen_full.tex#L96-L108). Folding the
  blocks maps their direct sum to the ordinary sum. The block value
  therefore bounds the value of the ordinary sum from above.
* At a finite prime $p$, the logarithmic functional $P$ has the same
  product and block rules. Use maps integral at a place $v$ above $p$ and
  the scalar value $\lambda\log |u|_v$, with $\lambda>0$ and $|p|_v=p^{-1}$.
  At inverse dilation $s>0$ set

$$
L_{p,s}(T)=sP(T\text{ at positions scaled by }1/s),\qquad
Z_{p,s}(T)=\exp(L_{p,s}(T)/W)\quad(W>0).
$$

Then $Z$ multiplies on grouped products, adds on block sums and assigns
$|u|_v^{\lambda s/W}$ to a scalar at these sites. A wire of length $b$
contributes $r^{b/W}$. Neither $s$ nor a distance between tensor sites
is elapsed physical time.

We evaluate any functionals with the stated rules. [Eto, Theorems III
and IV](https://arxiv.org/pdf/2612.39031v1#page=6) also compares arithmetic
preorders on integral tensors and the inputs to two global proofs.
The exact restrictions used here require neither the two-error preorder
nor an adelic product estimate. The rational and residue values below
are calculated separately over their respective fields.

## Divisibility needs a specified map

In the [rotation algebra test](https://github.com/arivero/chatpublic/issues/37#issuecomment-8195285703)
the label $u=(m,n)\ne0$ has content $g=\gcd(|m|,|n|)$. At reduced
angle $r/q$ the mode is central exactly when $q\mid g$. This uses the
same labelled mode across angles. Only the zero label is central at
every angle. The [companion note](torus-refinement.md#intersections-in-one-rotation-algebra)
also takes intersections inside a single algebra.

Regard the label as a two-site integer column of format $2\times1$.
Bézout gives an integral unimodular reduction to $(g,0)^t$. A second
nonzero column $u'$ is obtainable from $u$ by integral point maps
exactly when $g\mid g'$. Necessity follows entry by entry, and the
normal forms give sufficiency. At a single prime the test retains only
$v_p(g)\le v_p(g')$. For sites a distance $w$ apart,

$$
Z_{p,s}(u)=p^{-\lambda s v_p(g)/w}.
$$

Consequently one positive $s$ with known normalization at each prime
recovers the same denominator tests as the centrality experiment.
Over a field, arbitrary nonzero columns are interconvertible. The
integral lattice is doing work.

There is a different order for the multiplication tensors $\mathsf M_m$
of full matrix algebras. A restriction from $\mathsf M_n$ to
$\mathsf M_m$ exists exactly when $m\le n$. Project onto an $m$-index
corner on each leg. Conversely a one-leg flattening has rank $m^2$
and a restriction cannot raise rank. These maps work over the integers,
with necessity checked over the rationals. A **unital algebra embedding**
$M_m(\mathbb C)\to M_n(\mathbb C)$ exists exactly when $m\mid n$.
The images of the diagonal matrix units split the target space into
$m$ summands of equal dimension by the off-diagonal units. Repeated
blocks give the converse. A corner need not preserve the identity.

## A finite difference on the torus

Write $UV=\zeta VU$ with $\zeta=e^{2\pi i r/q}$ primitive of order
$q>1$. Take the commutators of $U^m V^n$ with the two generators.
After stripping off the monomial factors and choosing signs and order,
their scalar coefficients are

$$
K_\zeta=(1-\zeta^m,1-\zeta^n).
$$

For comparison, [Barrett and Gaunt, equations (40)–(42)](https://www.sciencedirect.com/science/article/pii/S0393044024002468)
express fuzzy torus commutators using symmetric quantum integers. The
quotient $(1-\zeta^k)/(1-\zeta)$ differs from that convention by a phase.
Here we keep the two oriented differences together as a one-site tensor.

The entries generate $(1-\zeta^g)$ in $\mathbb Z[\zeta]$. Indeed
$1-xy=(1-x)+x(1-y)$ and $1-x^{-1}=-x^{-1}(1-x)$ give one inclusion
by Bézout. Divisibility by $g$ gives the other. Put $R=q/\gcd(q,g)$,
the order of $\zeta^g$. Define $v_p$ on the chosen cyclotomic field by
$|u|_v=p^{-v_p(u)}$, and on a vector by the minimum valuation of its
entries. Then

$$
v_p(K_\zeta)=
\begin{cases}
+\infty & R=1,\\
1/\varphi(p^j) & R=p^j,\quad j\ge1,\\
0 & \text{otherwise}.
\end{cases}
$$

For $R>1$ the product of $1-\eta$ over primitive $R$th roots is
$\Phi_R(1)$, a prime for a power of that prime and one otherwise
([Conrad, formula (8)](https://kconrad.math.uconn.edu/math5211s13/handouts/cyclotomic.pdf#page=8)).
All these factors are associates by the same divisibility argument.
The product therefore gives the stated valuation after division by
the number $\varphi(R)$ of factors.
Extract a coordinate of least valuation. The full vector can be
reconstructed by integral ratios from that coordinate. Thus the exact
one-site value is $P(K_\zeta)=-\lambda v_p(K_\zeta)\log p$, with value
$-\infty$ in the central case.

Now take $\zeta_j=e^{2\pi i/p^j}$ and $u_p=v_p(g)$. As a complex
vector $K_{\zeta_j}/(1-\zeta_j)$ tends to $(m,n)$. But for $j>u_p$,

$$
v_p\left(\frac{K_{\zeta_j}}{1-\zeta_j}\right)
=\frac{p^{u_p}-1}{\varphi(p^j)}\longrightarrow0 .
$$

Taking the complex derivative first gives the integer column with
valuation $u_p$. Keeping the ramification factor $\varphi(p^j)$ in the
finite differences recovers $p^{u_p}-1$ exactly. The shrinking raw
valuation is a statement across normalized cyclotomic fields. It
asserts no convergence of these roots to one in the $p$-adic topology.
The parameter here is a rotation angle.

## The ladder and its two-site measurements

Let $d\ge1$, $N=d+1$, $0\le i,j,\ell\le d$. Take a fixed interval
$\Delta>0$ and $a_d=\Delta/d$. The angular momentum operator has
$L_j=L_0+ja_d$. In the lattice generated by the matrix units set

$$
T_d(X,Y)=[L,X]Y/a_d,\qquad
T_d=\sum_{i,j,\ell}(i-j)e^A_{ij}\otimes e^B_{j\ell}
                                  \otimes e^C_{i\ell}.
$$

The first two bases are dual input coordinates. Erasing the weight
$i-j$ and retaining all triples gives $\mathsf M_N$. Multiplying at $A$
by the diagonal weights is an integral restriction. Keeping only the
two endpoint modes gives $dT_1$. Its extra scalar costs
$\lambda s v_p(d)\log p$ in $L_{p,s}$, cancelled if one divides the
endpoint tensor by $d$. The full ladder already has coefficients $1$.

Group $B,C$ at one point a distance $w$ from $A$. Each nonzero row
$(i,j)$ of the flattening has $N$ equal entries $i-j$ in columns
disjoint from every other row. Subtract one column in each group from
the others. This leaves an integral diagonal list of gaps, with
$2(N-h)$ occurrences of $h$ for $1\le h\le d$ after signs are removed.
[Paper III, matrix formula](full/Connes_tensor_geometry_full.tex#L464-L486)
now gives

$$
Z_{p,s}(T_d\text{ grouped})=
2\sum_{h=1}^d (N-h) X^{v_p(h)},\qquad X=p^{-\lambda s/w}.
$$

The coefficients are determined by the curve in $s$. Their tail from
degree $k$ counts the nonzero ordered gaps divisible by $p^k$. For
$q=p^k$ and $m=\lfloor d/q\rfloor$ the count is
$2mN-qm(m+1)$. The value at $X=0$ counts gaps prime to $p$.
The logarithmic derivative with respect to $X$ at $1$ gives the mean
valuation. Under $n$ grouped copies the polynomial is raised to the
$n$th power, so the mean per copy stays fixed.

The diagonal list need not be the global Smith list. Separate prime
counts generally forget how to pair valuations on the same entry.
For example $\mathrm{diag}(2,3)$ and $\mathrm{diag}(1,6)$ are integrally
equivalent. The explicit ladder labels supply that pairing here.

## Three distinct sites

Write

$$
F_d=\sum_{i,j}(i-j)e^A_{ij}\otimes e^B_j\otimes e^C_i,\qquad
T_d=F_d\otimes D_{BC}(N).
$$

The dense tensor has three independent wires, one for each of $i,j,\ell$.
Its logarithmic value is $H_*=(a+b+c)\log N$ over either field and
also for $L_{p,s}$. We first bound the cost of the missing diagonal
over $\mathbb Q$.

### A rational restriction

$$
0\le H_*-H_{\mathbb Q}(T_d)
\le \min(b,c)\log\frac{N}{N-1}.
$$

The dense tensor gives the upper value. For the other direction,
project the $i$ space at $C$ modulo the line generated by the all-ones
vector. For each fixed $j$, the images $u_i$ for $i\ne j$ form a basis
of dimension $N-1$. Indeed the sole relation on the full list has all
coefficients one. In that block of $A$ send $e_{ij}$ to
$e_j\otimes u_i^\vee/(i-j)$, where $u_i^\vee$ is the dual basis vector
for this $j$. This is a single linear map at $A$ since its input carries
both indices. It extracts $D_{AB}(N)\otimes D_{AC}(N-1)$ from $F_d$.
The $\ell$ wire is untouched. Exchanging $B,C$ gives the other bound.
Dividing by the gaps here uses the rational field.

### The exact parity value

Put $x=\lceil N/2\rceil$, $y=\lfloor N/2\rfloor$. Reduction modulo two
keeps precisely the ordered pairs of opposite parity. The two orientations
occupy disjoint blocks at $A$ by the pair, at $B$ by $j$ and at $C$ by
$i$. Each block of $F_d$ is a product of two wires. The block law gives

$$
H_2=H_{\mathbb F_2}(\overline{T_d})=
a\log N+W\log\left(x^{c/W}y^{b/W}+y^{c/W}x^{b/W}\right).
$$

For even $N$ the dense deficit $H_*-H_2$ is $(b+c-W)\log 2$.
For the unit equilateral triangle the deficit for either parity is

$$
\delta_N=\frac{\log 2}{2}
-\log\left(1-\frac{\mathbf 1_{N\ \mathrm{odd}}}{N^2}\right).
$$

Combining the two independent calculations gives, for $N\ge3$,

$$
0<\delta_*=\tfrac12\log 2-\log(4/3)
\le \delta_N-\log\frac N{N-1}
\le H_{\mathbb Q}(T_d)-H_2\le\delta_N .
$$

Indeed the lower expression is $\tfrac12\log2-\log(1+1/N)$ for
odd $N$, and $\tfrac12\log2-\log(N/(N-1))$ for even $N$.
For $N=2$ both surviving weights are units and the difference is zero.
As $N$ grows the interval shrinks to $(\log2)/2$. For every $n\ge1$
the same bounds apply to the value difference on $T_d^{\otimes n}$
divided by $n$, since reduction commutes with products.

### A bound at finite scale

Let $O$ be the odd-gap part and write $T_d=O+2E$. Keeping the odd
coordinates is a projection at $A$. The weights there are units at two,
so $L_{2,s}(O)=H_2$ for every $s$. The tensor $E$ is a restriction of
the dense tensor by integral weights at $A$. Folding a direct sum gives

$$
e^{H_2/W}\le Z_{2,s}(T_d)
\le e^{H_2/W}+2^{-\lambda s/W}e^{H_*/W}.
$$

This proves convergence of $L_{2,s}$ to the residue value for this family.
In the unit equilateral case $W=3/2$ and for $N\ge3$,

$$
H_{\mathbb Q}(T_d)-L_{2,s}(T_d)
\ge\delta_*-\tfrac32\log\left(1+(81/32)^{1/3}2^{-2\lambda s/3}\right).
$$

Here $e^{\delta_N/W}\le(81/32)^{1/3}<3/2$. For $\lambda s\ge9$ the
subtracted term is less than $9/256<\delta_*$. This positive lower
bound also holds per copy for every tensor power. No passage from a
local arithmetic estimate to a bound on complex amplitudes has been used.

### Change the placement

Put $A$ between $B$ and $C$ so that $b+c=a=W$. A derangement
$i=\sigma(j)$ extracts a three-site diagonal of size $N$ from $F_d$
over $\mathbb Q$ by projecting and rescaling at $A$ and relabelling
at $C$. Its value $W\log N$ saturates the dense upper bound for
$F_d$, hence $H_{\mathbb Q}(T_d)=2W\log N$.

Over $\mathbb F_p$ the same argument works if the matched indices
are different modulo $p$. Group equal residues consecutively and
cyclically shift this ordered list by $\lfloor N/2\rfloor$. This
avoids every class if each has size at most $\lfloor N/2\rfloor$,
which holds for all odd primes and for two when $N$ is even. The
matched weights are then units, so the local value is dense at every
scale as well. At the midpoint with $p=2$ and odd $N$, the exact
parity formula gives $\exp(H_2/W)=N\sqrt{N^2-1}$ in place of $N^2$.
Thus even the limiting loss depends on the chosen geometry.

## Rotation differences and the order of limits

On the same ladder set $q=2^k>d$, $\zeta=e^{2\pi i/q}$,
$D=\mathrm{diag}(1,\zeta,\ldots,\zeta^d)$. The finite rotation gives
the tensor

$$
T_d^{(k)}(X,Y)=\frac{X-DXD^{-1}}{1-\zeta}\,Y.
$$

This replaces each gap $h=i-j$ by $[h]_\zeta=(1-\zeta^h)/(1-\zeta)$.
For fixed $d$ the complex coefficients tend to those of $T_d$.
The first harmonic has $[1]_\zeta=1$ throughout. This operation uses
the rotation action on matrix units. It requires no identification of
the rotation angle with elapsed time.

Choose any local functional at each level over $\mathbb Q(\zeta)$
at two, with the same $\lambda$, and write $L_{k,s}$ here for its
scaled logarithmic value. The estimates are uniform over those choices.
They do not require a common extension across fields. Let $R_d$ have
weight one off the diagonal and zero on it. At a unit equilateral
triangle define the loss

$$
G_{k,s}=L_{k,s}(R_d)-L_{k,s}(T_d^{(k)}).
$$

For $0<|h|\le d$, the cyclotomic formula gives

$$
v_2([h]_\zeta)=\frac{2^{v_2(h)}-1}{\varphi(q)}
\le\varepsilon_k=\frac{2^{\lfloor\log_2 d\rfloor}-1}{\varphi(q)}.
$$

Apply these integral weights at $A$ to $R_d$. In the reverse direction
choose a weight $\rho$ of maximum valuation. Applying the integral
ratios $\rho/[h]_\zeta$ at $A$ produces $\rho R_d$. Consequently

$$
0\le G_{k,s}\le\lambda s\varepsilon_k\log 2.
$$

At fixed $k$ every odd weight is a unit and every even weight is
divisible by $1-\zeta$. Projecting and folding as before gives

$$
0\le L_{k,s}(T_d^{(k)})-H_2
\le W\log\left(1+e^{\delta_N/W}2^{-\lambda s/(W\varphi(q))}\right).
$$

For $R_d$ the all-ones quotient in the rational restriction works
integrally. Any $N-1$ of those images form a lattice basis and there
are no weights to divide out. Thus
$H_*-\log(N/(N-1))\le L_{k,s}(R_d)\le H_*$. For every fixed $N\ge3$,

$$
\lim_{s\to\infty}\lim_{k\to\infty}G_{k,s}=0,\qquad
\liminf_{k\to\infty}\liminf_{s\to\infty}G_{k,s}\ge\delta_*>0.
$$

The second assertion uses lower limits because the reference values
need not have been identified. For fixed $N$ the same comparison
applies along sequences with $\lambda s/\varphi(q)$ tending to zero
or to infinity, respectively. All inequalities hold per independent
copy. The comparison varies the rotation mesh and the arithmetic
resolution independently.

### Uniformity when the ladder grows

The preceding comparison extends to a changing $N$ and even to $q\le d$,
when some gaps vanish exactly. Put $\tau=\lambda s/\varphi(q)$. The
upper bound on the loss uses a dyadic integer $B_0$ with $4\le B_0\le q$.

If $N\ge B_0$, divide the $i$ coordinates at $C$ into
$m=\lceil N/B_0\rceil$ consecutive blocks of length $B_0$, allowing a
short last block. In each block quotient by the sum of its basis vectors.
For a fixed $j$, discard the indices $i\equiv j\bmod B_0$. This removes
at most one vector per block. In any untouched block discard one more
vector. The remaining images form an integral basis of size $N-m$.
Every retained gap has $2^{v_2(h)}\le B_0/2$. Multiply the dual basis map
at $A$ by $\rho/[h]_\zeta$ for $\rho=[B_0/2]_\zeta$. These ratios are
integral at two. As in the rational restriction this extracts three wires
of sizes $N,N-m,N$, multiplied by $\rho$. Therefore

$$
0\le G_{k,s}\le\log\frac{N}{N-m}
    +\tau(B_0/2-1)\log 2
\le \frac4{B_0}+\frac{\tau B_0}2\log 2 .
$$

Indeed $m/N\le2/B_0\le1/2$. If $N<B_0$ the maximum valuation estimate
already gives the last bound. Taking the largest dyadic $B_0$ below or
equal to $\min(q,\tau^{-1/2})$ once that minimum is at least four yields

$$
G_{k,s}=O(\sqrt{\tau}+1/q)
$$

uniformly in $N\ge3$. When $\lambda s\ge1$ this is $O(\sqrt\tau)$.
The odd projection and even fold still work, including any zero
coefficients. In particular,

$$
\delta_N-\log\frac{N}{N-1}
-W\log\left(1+e^{\delta_N/W}2^{-\tau/W}\right)
\le G_{k,s}\le\delta_N .
$$

Thus $G_{k,s}\to0$ for $\tau\to0$ and $q\to\infty$, uniformly in
$N\ge3$. For $\tau\to\infty$ the lower limit is at least $\delta_*$
uniformly in $N\ge3$. If also $N\to\infty$, the two bounds squeeze
$G_{k,s}$ to $(\log 2)/2$. The choice of arithmetic resolution
relative to the rotation mesh survives a simultaneous refinement of
the ladder.

## Which tensor enters the observation?

Keep the first harmonic $S=\sum_{j=0}^{d-1} E_{j+1,j}$.
Projecting $A$ onto those $d$ edges leaves exactly
$D_{ABC}(d)\otimes D_{BC}(N)$ after relabelling. Its value
$W\log d+a\log N$ is unchanged at every prime and after reduction.
Contracting the first input with $S$ instead gives left multiplication
by $S$, a two-site map of rank $dN$ with all nonzero Smith entries one.
Repeated composition poses another question. For example $S^r$ has
rank $N-r$ for $1\le r\le d$ and $[L,S^r]/a_d=rS^r$.
The new factor $r$ comes from selecting a different harmonic.

For $U_d(t)$ diagonal with entries $\exp(-itE(ja_d)/a_d)$ the measured
correlation in [Navstokgap #26](https://github.com/arivero/navstokgap/issues/26)
is

$$
C_d(t)=\frac1d\operatorname{Tr}(S^\ast U_d^\ast S U_d)
=\frac1d\sum_{j=0}^{d-1}
\exp\left(it\,\frac{E((j+1)a_d)-E(ja_d)}{a_d}\right).
$$

Conjugating all labelled operators by the same mode rephasing leaves
the trace fixed. The phases of matched matrix units cancel in their
product, so the integer coefficients are the same in the transported
basis. This does not require arbitrary complex phases to be $p$-adic
units.

Fix a time $t_0>0$. Two smooth increasing dispersions on the same
interval with the same endpoints are

$$
E_0(u)=E_*+\nu u,\qquad
E_1(u)=E_0(u)+\frac{\pi}{t_0\Delta}u(u-\Delta),
\qquad \nu>\pi/t_0 .
$$

The first gives $|C_d(t_0)|=1$. The second adds
$\pi(2j+1-d)/d$ to the phase, so the sum of the $d$ roots of unity
gives $C_d(t_0)=0$ for every $d\ge2$. Both have the same winding tensor
and even the same total endpoint phase. These are comparison dispersions.
The [Kepler calculation](https://arivero.github.io/navstokgap/notes/kepler-winding-refinement.html)
uses its specified energy law.

The [two-shape exchange](https://github.com/arivero/newtonlean/blob/531fe222fc9acd0b979d943f97117091b5f6eed8/research/action-arguments/261229gptcodexv1Arg017.md#L130-L156)
illustrates the same need for a specified pairing. With
$J=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$ and
$Z=\mathrm{diag}(1,-1)$, the contractions $J^2=2I$ and $JZJ=2X$
give different motions, with $X$ the exchange. A tensor power carries
independent intermediate labels. Choosing a time composition requires
identifying them and fixing the internal phase convention.

The divisor tests are elementary once the integer labels are supplied.
The three-site result uses the geometric wire and block laws to make a
quantitative prediction that the two-site gap count alone does not give.
Applying that loss to an experiment would require an observation coupling
to the missing winding sectors, together with a dynamical inequality
linking it to the measured phase. The first harmonic supplies neither
that coupling nor a positive lower bound on the action unit.
