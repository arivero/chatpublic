# Tensor geometry and supersymmetric kinks

Two devices have the same probabilities, the same divisors and the same tensor values. Run them twice and one returns the input while the other switches it. What information did the comparison discard? The answer will take us from an experiment with two channels to a count of supersymmetric kinks.

**Starting point.** We use linear algebra, Fourier modes and elementary quantum mechanics. A tensor leg is an index with its own vector space. Keep track of which legs can be changed independently. We recall the winding convention from Lecture 4 before using it. The field theory enters only after the shift and the arithmetic have been worked out.

## Can one step predict the next?

A particle prepared in channel $0$ passes through a device and reaches
one of two detectors, labelled $0$ and $1$. Each detector clicks half the
time. The same is true if we prepare channel $1$. A second device passes
all four tests with the same probabilities.

**Make a prediction.** Start in channel $0$ and send the particle through
two copies of the first device. Leave both paths open between them. Then
repeat with two copies of the second device. Must the two experiments
give the same probability of switching to channel $1$? Would the answer
change if we recorded which channel the particle took halfway through?

![A second pass through the same device](figures/exchange.svg)

### Two devices and one sign

The two channels can represent the short and long sides of a rectangular
orbit in Newton's impulse polygon. A full step exchanges the two side
shapes. We want to know whether a proposed half step, repeated twice,
produces that exchange. We keep only the two shape amplitudes in this
experiment.

Let $e_0,e_1$ be the channel basis. Define the exchange $X$, a phase
flip $Z$ and the integer matrix $H$ by

$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
H=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

The first device applies $A=H/(1-i)$ and the second applies
$B=HZ/(1-i)$. Both are unitary since $H^\dagger H=2I$,
$|1-i|^2=2$ and $Z^\dagger Z=I$. Every entry has squared modulus
$1/2$. In fact the two devices give exactly the same state on input
$e_0$, since $Ze_0=e_0$.

Now use $H^2=2I$, $HZH=2X$ and $(1-i)^2=-2i$. With identical channel
labels at the output of one device and the input of the next,

$$
A^2=iI,\qquad B^2=iXZ.
$$

The first experiment returns $ie_0$. The second gives $ie_1$. The
switch probabilities are **zero and one**. For the other input,
$B^2e_1=-ie_0$, so the second device exchanges the side labels with
an input-dependent phase. What happened between passes? The first
pass populated both paths. At the start of the second pass, $Z$ adds
$\pi$ to their relative phase, interchanging constructive and destructive
interference at the detectors.

An ideal projective measurement in the channel basis halfway through
leaves either $e_0$ or $e_1$ with equal probability. With the result
ignored, each experiment now gives

$$
\Pr(1)=\tfrac12\cdot\tfrac12+\tfrac12\cdot\tfrac12=\tfrac12 .
$$

### What survives an arithmetic comparison?

Place an input label on one diagonal of a square and an output label
on the other. For an integer matrix $C$ encode these repeated labels
in the four-index array

$$
T_C(a,a',b,b')=\delta_{aa'}\delta_{bb'}C_{ab}.
$$

Here $a$ labels the output and $b$ the input. Passing from $H$ to $HZ$
multiplies each entry by $(-1)^b$. Flatten the array into a matrix by
grouping any indices as rows and the rest as columns. The index $b$
lands on one side, so the change merely flips whole rows or whole
columns. Every minor keeps its absolute value. Thus the gcd of the
minors of each size, and hence every Smith factor, agrees. For any
number of independent copies the sign is a product of the individual
leg signs. The argument still works even if the flattening mixes
indices from different copies.

On the square with vertices $(\pm1,0),(0,\pm1)$ both integer arrays
also have the same value $4\log 2$ for every functional satisfying the basic geometric wire rules (a *preflat*) in
[Eto's tensor geometry, Theorem 7.8](https://hexagonmath.org/pdf/2612.04265v4#page=43).
Time composition sums amplitudes over a common intermediate label $j$,

$$
(M_2M_1)_{ab}=\sum_j (M_2)_{aj}(M_1)_{jb}.
$$

Here the letter $S$ denotes an invertible change of basis. It sends the two factors to $M_2S^{-1}$ and $SM_1$.
The two changes cancel. Inserting a sign on just one side of that pairing
changes the experiment. The [full exchange calculation](https://github.com/arivero/newtonlean/blob/531fe222fc9acd0b979d943f97117091b5f6eed8/research/action-arguments/261229gptcodexv1Arg017.md#L80-L155)
shows why the arithmetic of each separate device leaves that pairing
undetermined.

## A wire and a time step

Put two matrices on the board, $A_{ij}$ and $B_{k\ell}$. In an experiment
with two independent systems the amplitude has four free labels. In an
experiment with two successive operations we identify the output of the
first with the input of the second and sum over the intermediate state.

$$
(A\otimes B)_{ik,j\ell}=A_{ij}B_{k\ell},
\qquad (AB)_{i\ell}=\sum_j A_{ij}B_{j\ell}.
$$

The connection can also eliminate every path. Take $A=B=|0\rangle\langle1|$ on a two-level system.
Two copies carry $|11\rangle$ to $|00\rangle$. Two successive applications
give zero on every input. An invariant of a tensor product will need
additional information to tell us what happens when we connect the legs.

Start with a matrix between two sites, separated by a distance $w$.
These are points of an auxiliary Euclidean plane. Their separation
measures the cost assigned to sharing a label. The basic tensor, called
a *wire* of size $r$, is

$$
D_{AB}(r)=\sum_{j=1}^r e_j^A\otimes e_j^B .
$$

Over the complex numbers, dividing by $\sqrt r$ gives a maximally
entangled vector. We will keep the coefficients as written, because
division can change their arithmetic.

A **restriction** applies one linear map at each site. Maps need not
be invertible. A log value $H$ that cannot increase under restrictions
must agree on two tensors convertible in both directions. Over a field,
row and column operations take every matrix of rank $r$ to the wire of
size $r$, with possible unused coordinates. Projecting away those
coordinates is reversible by padding with zeros. Once we assign the
wire the value $w\log r$, every nonzero matrix has the value

$$
H(M)=w\log\operatorname{rank} M .
$$

Logarithms are natural. Independent copies multiply ranks, so their
values add. This two-site calculation is a first example of a
*geometric tensor functional*. On three sites we cannot make a joint
change of basis on two indices at different points. That is where the geometry will matter.

## Changing the allowed maps

For the rotation algebra let $UV=e^{2\pi i\theta}VU$ and $W_u=U^m V^n$.
Rotate $U$ by $e^{it}$ with $V$ fixed, so the generator satisfies
$\delta U=iU$. Rotating $V$ separately gives a second generator. The
two logarithmic derivatives $W_u^*\delta_j W_u/i$ give the column
$u=(m,n)^t$. Keep $u=(12,18)^t$ in view.

Over $\mathbb Q$ this column is equivalent to $(1,0)^t$. With integer
row operations we can subtract the first entry from the second, leave
the resulting six untouched, and clear the twelve with it. The result
up to a swap is $(6,0)^t$. Every integer linear combination of the
original entries is divisible by six. Thus no integer operation can
produce a one. The invariant is $g=\gcd(12,18)=6$. At the rational
angle $a/q$ in lowest terms, the original mode commutes with both
generators exactly when $q$ divides six.

### Why the multiplication table matters

Let $\mathsf M_N$ be the tensor of multiplication of $N\times N$ matrices. There are two sensible ways to ask whether a smaller multiplication fits inside it.

* Under independent maps on the two inputs and the output, $\mathsf M_d$ is a restriction of $\mathsf M_N$ exactly for $d\le N$. Use the upper-left block and discard the unused indices. Conversely the output flattening has rank $N^2$, since every matrix is a product with the identity.
* For a unital embedding of the **algebras**, $d$ must divide $N$. The images of the diagonal matrix units split the target space into $d$ summands. The off-diagonal units give isomorphisms between them. The dimensions must therefore agree. If $N=dr$, the map $X\mapsto X\otimes I_r$ supplies the embedding.

Try $d=2,N=3$. The corner carries all the products, yet its identity acts as zero on the last coordinate. The extra condition on a single element changes the order from size to divisibility. This is a simple example of why it is worth specifying the morphisms before calculating invariants.

### From many copies to a spectral point

At fixed sites, Strassen's spectral points $\Phi$ are normalized, monotone functions on tensors. They send direct sums to sums and independent products to products. If $T^{\otimes n}$ can be obtained from $k_n$ disjoint copies of $R^{\otimes n}$ by restriction, then

$$
\Phi(T)^n\le k_n \Phi(R)^n.
$$

If $\log k_n=o(n)$, taking roots leaves $\Phi(T)\le\Phi(R)$. Thus a single spectral point with the reverse strict inequality rules out the proposed conversion even in the many-copy limit. The word *spectrum* here refers to a family of monotone evaluations. At two sites rank does the job. The new problem is choosing compatible evaluations as the sites move. For background see [Li, *What is the asymptotic spectrum?*](https://www.cs.columbia.edu/~baitian/writing/asymptotic-spectrum/2026-12-16-diary-01.html).

### What the December approaches share

Why study the arithmetic of large tensors to understand integers?
On one column we can do the Euclidean algorithm. On a network of many
indices we may only act at the individual sites. Taking many independent
copies raises the possibility of a conversion that is efficient per
copy even when a single copy is awkward. Arithmetic tensor geometry
asks what costs survive such conversions while controlling errors
both in ordinary size and in divisibility.

Two December 2026 approaches to the extended Riemann hypothesis used
this idea. The 7 December announcement concerned the
[Lean development credited to Levent Alpöge, an anonymous collaborator
and Claude](https://math.mit.edu/~drew/alpoge-anon-claude/).
[OpenAI's release of 12 December](https://github.com/openai/math/blob/main/history.md#december-12-2026)
included *Arithmetic tensor geometry* and a manuscript on the extended
Riemann hypothesis for Dedekind zeta functions.
[Tokuhiro Eto's comparison of 23 December, Theorems III and IV](https://arxiv.org/pdf/2612.39031v1#page=6)
specifies the overlap.

A *preorder* records which conversions are allowed. A conversion can
be followed by another and every object can be left unchanged. On integral
tensors, the arithmetic preorder in the first development, with its
unrestricted growth class, coincides with the two-error preorder of
the OpenAI tensor manuscript. One error is small in real
size and the other divisible by a high power of two. There is also one
set of functional rules covering the first approach's geometric
measurements and the second's measurements at finite primes. The global
arguments need more. For a given functional an upper-bound form of the
second approach's arithmetic input implies the relevant estimate on
rational tensors for the first. Existence of a functional satisfying
that bound is a separate step. Our calculations below use the local
rules and exact linear maps. They require no verdict on the global proofs.

## Why addition brings in entropy

A direct sum offers a choice of two experiments. We preserve a flag
telling us which experiment was used by putting their spaces in
disjoint blocks **at every site**. For log values $x,y$ the geometric
rule for such a sum is

$$
L_W(x,y)=W\log(e^{x/W}+e^{y/W}).
$$

For two sites $W=w$. For three sites $W$ is half the perimeter of
their triangle, with the length of the containing segment in the
collinear case. For a matrix the formula just adds ranks. A three-site
diagonal of size $r$ similarly has value $W\log r$, since it offers $r$
flagged choices, each of value zero.

Take a unit equilateral triangle. Share a bit between two vertices and
give the third a fixed vector. This is a wire, of value $\log 2$.
Share the bit with all three vertices instead. Now we have a three-site
diagonal, of value $\tfrac32\log 2$. The numerical distinction comes
from which laboratories can read the flag.

There is an older route to the same addition law. A maximum satisfies
$\max(x,x)=x$ and so discards multiplicity. Give a binary mixture its
Shannon entropy $h(t)=-t\log t-(1-t)\log(1-t)$ and maximize

$$
t x+(1-t)y+W h(t),\qquad 0\le t\le1 .
$$

Setting the derivative to zero gives $t/(1-t)=e^{(x-y)/W}$. Substitution
gives exactly $L_W$. Equal alternatives now gain $W\log 2$, and the
limit $W\downarrow0$ restores the maximum. On positive weights
$X=e^x,Y=e^y$ the operation is $(X^{1/W}+Y^{1/W})^W$.

This is characteristic-one Witt addition in its real form. See
[Connes and Consani, 2009, Theorem 2.20](https://arxiv.org/abs/0911.3537)
and [Connes, 2010, §7](https://arxiv.org/abs/1009.1769).
The word *temperature* in this formula has a precise role as the
coefficient of entropy. Here it is fixed by the geometry of the sites.
There is no thermal bath in the calculation.

## Looking at one prime at a time

Fix a prime $p$. For nonzero rational $c$ let $v_p(c)$ count the
factors of $p$ in its numerator minus those in its denominator, and
put $|c|_p=p^{-v_p(c)}$. At this prime a map is integral if every
entry has $p$-adic absolute value at most one. Dividing by three is
allowed at two. Dividing by two is not.

A [finite-place functional](https://arxiv.org/pdf/2612.39031v1#page=31)
$P$ assigns the scalar $c$ the value $\lambda\log |c|_p$,
$\lambda>0$. It adds on products, obeys the block rule, and cannot
increase under integral maps. Use $s>0$ to vary the resolution by
dividing all distances by $s$ and multiplying the resulting log value
by $s$. Denote this value by $L_{p,s}$. This keeps the original wire
values fixed and multiplies the scalar contribution by $s$.

For a matrix, integral row and column operations with integral inverses
give a Smith diagonal with nonzero entries $d_i$. Its block value is

$$
L_{p,s}(M)=w\log\sum_i |d_i|_p^{\lambda s/w}.
$$

An entry divisible by $p$ still contributes at finite $s$. As
$s\to\infty$ only the unit entries survive. Their count is the rank
after reduction modulo $p$, with log value $-\infty$ at rank zero.
Thus a finite-prime measurement and a calculation in the residue field
are different steps.

### Check 5.1

Place $u=(12,18)^t$ at two sites of distance one and set $\lambda=1$.
Compute $L_{p,s}(u)$ and the value on two independent copies. Could we
tell whether the mode was reversed?

#### Solution

There is just one nonzero Smith entry, six. The value is $-s\log 2$
at two, $-s\log 3$ at three, and zero elsewhere. The two-copy column
has Smith entry $36$ and twice the log value. Reversal changes $u$ to
$-u$, an invertible integral sign change at every prime. These numbers
cannot detect the reversal. An oriented boundary will do that later.

## A three-site calculation on an angular ladder

Label $N=d+1$ successive modes by $0,\ldots,d$. The angular momentum
has entries $L_j=L_0+j a_d$ with positive action spacing $a_d$.
A rotation measures the integer gap on the matrix unit
$E_{ij}=|i\rangle\langle j|$. Differentiate rotation of the first
input in matrix multiplication and divide out the spacing.

$$
T_d(X,Y)=\frac{[L,X]}{a_d}Y,\qquad
T_d(E_{ij},E_{j\ell})=(i-j)E_{i\ell}.
$$

Mismatched middle labels give zero. Put the first input at $A$, the
second at $B$, and the output at $C$, on a unit equilateral triangle.
As a three-leg tensor the coefficients are

$$
T_d=\sum_{i,j,\ell}(i-j)\,
 e^A_{ij}\otimes e^B_{j\ell}\otimes e^C_{i\ell}.
$$

The first two bases pick out input components. The label $i$ is shared
between $A,C$, the label $j$ between $A,B$, and $\ell$ between $B,C$.
If every weight were one the three labels would be independent.
The value of that dense multiplication tensor is therefore
$H_*=3\log N$. The $\ell$ wire remains independent even with the gap
present.

### Four modes by hand

Set $d=3$. Reducing modulo two retains exactly the pairs with $i,j$
of opposite parity. Group the even levels $0,2$ and odd levels $1,3$.
We obtain two rectangles.

![When the even gaps disappear](figures/parity.svg)

One rectangle has $i$ even and $j$ odd. The other has $i$ odd and
$j$ even. The first input distinguishes them by the pair, the second
by $j$, the output by $i$. This last check is essential. It makes the
sum a block sum at all three sites, so the entropy rule applies.

Within each rectangle $i,j$ have two independent choices each and
$\ell$ has four. Each rectangle has value $\log 4+2\log 2$.
Adding the two equal blocks gains $\tfrac32\log 2$. The total is

$$
H_2=\tfrac{11}{2}\log 2,\qquad H_*=6\log 2 .
$$

Here $H_2$ is the geometric value of the reduced tensor. We still owe a
comparison with the rational winding tensor. The dense tensor included
the diagonal $i=j$, where the actual gap vanishes.

### Bounding what was already missing

On the $i$ space at $C$ take the quotient by the all-ones vector.
Any $N-1$ of the projected basis vectors form a basis, since their
only original relation after projection is that the sum of all $N$
is zero. For a fixed $j$, the surviving vectors are precisely those
with $i\ne j$. Site $A$ knows $j$. Within that block it can divide
by $i-j$ over $\mathbb Q$ and take the dual basis to the projected
vectors at $C$. Pairing a basis with its dual gives a wire of size
$N-1$, independent of $j$. The other two wires retain size $N$.

This restriction gives a lower bound. Conversely we can insert every
gap by a diagonal map at $A$ in the dense tensor. Together,

$$
H_*-\log\frac{N}{N-1}\le H_{\mathbb Q}(T_d)\le H_* .
$$

At four modes the loss on reduction is therefore at least
$\tfrac12\log 2-\log(4/3)>0$. For any even $N$ the same two rectangles
have side $N/2$. For odd $N$ their sides are $x=(N+1)/2$ and
$y=(N-1)/2$, interchanged between the rectangles. Each block gives
$\log(Nxy)$. In both cases the rational-to-residue loss satisfies

$$
H_{\mathbb Q}(T_d)-H_2\longrightarrow \tfrac12\log 2 .
$$

The [bounds on the two field values](https://github.com/arivero/chatpublic/blob/c054303b43d29b724959e5aa014d7dfed787870a/discussions/2026-12-14-connes-tensor-geometry/winding-and-restriction.md#L201-L266)
hold per independent copy because log values add.
Now keep just the $d$ edges of the first harmonic
$S=\sum_{j=0}^{d-1} E_{j+1,j}$. Every coefficient is one. The edge
label $j$ is available at all three sites, together with the independent
$\ell$ wire. The value is $\tfrac32\log d+\log N$ over both fields.
Thus the arithmetic loss in the full tensor says nothing by itself
about attenuation of that harmonic.

## Which limit is taken first?

Measure rotation by an angle $2\pi/q$, where $q$ is a power of two,
and set $\zeta=e^{2\pi i/q}$. A normalized finite difference replaces
each gap $h=i-j$ by

$$
[h]_\zeta=\frac{1-\zeta^h}{1-\zeta}.
$$

Over the complex numbers this tends to $h$ at fixed $h$. At the
prime two normalize $v_2(2)=1$. For $0<|h|<q$ the cyclotomic valuation is

$$
v_2([h]_\zeta)=\frac{2^{v_2(h)}-1}{\varphi(q)},\qquad \varphi(q)=q/2 .
$$

Indeed the primitive factors $1-\zeta^a$ for odd $a$ differ by units,
and their product is two. Apply this first to the order of $\zeta^h$
and then to the denominator. For example, when $q>6$ the gap six has
valuation $1/\varphi(q)$ after this replacement, compared with one
for the integer six itself.
Every odd gap is a unit. Every nonzero
even gap has positive valuation, however small the angle.

Compare the local log value of the finite-difference tensor to that
of a tensor with weight one at every off-diagonal entry and zero on
the diagonal. Call the latter value minus the former $G$. On a fixed
ladder with $q>d$ one has

$$
0\le G\le\lambda s\log 2\ \max_{0<|h|\le d} v_2([h]_\zeta).
$$

For the forward restriction insert the weights. For the reverse,
choose a weight of largest valuation and divide it by each individual
weight. The ratios are integral at two and leave just the chosen
common scalar.

If we shrink the angle first at fixed $s$, the loss tends to zero.
If we resolve divisibility first at a fixed angle, all the even gaps
disappear and we see the two rectangles again. To see why, project
onto the odd gaps for a lower bound. For an upper bound give the odd
and even parts separate flags and then erase the flags. Every even
coefficient contains the factor $1-\zeta$, so its entire block is
suppressed as $s$ grows. The all-ones quotient
for the reference tensor works over the integers, so for $N\ge3$ a
positive loss remains. As the ladder grows this second loss tends to
$\tfrac12\log 2$. The [joint limit estimate](https://github.com/arivero/chatpublic/blob/c054303b43d29b724959e5aa014d7dfed787870a/discussions/2026-12-14-connes-tensor-geometry/winding-and-restriction.md#L311-L424)
makes the comparison uniform in ladder size. The controlling ratio
is $\lambda s/\varphi(q)$. When the ratio tends to zero as $q$ grows, the loss
vanishes uniformly in ladder size. When the ratio and the ladder size
both grow without bound, the loss tends to $\tfrac12\log 2$. Physical time has yet to enter.

## Why fermion operators appear in a tensor proof

Suppose an index can be prepared at either end of a segment. How
should the cost change if we move its site partway along the segment?
The [interpolation in *Arithmetic tensor geometry*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1789-L1834)
uses a familiar Fock space construction.

On an exterior algebra let $L_i$ create label $i$ by wedging with
$e_i$, and let $D_j$ delete $j$ by contraction with $e_j^\vee$.
For any wedge $v$,

$$
D_j(e_i\wedge v)=\delta_{ij}v-e_i\wedge D_jv .
$$

Read the rearranged equation as two paths taking the old symbol
$j$ to the new symbol $i$.

$$
D_jL_i+L_iD_j=\delta_{ij}I .
$$

Start with $\ell$ occupied labels among $M$. The first path goes
through $\ell+1$ particles and the second through $\ell-1$. When
$i=j$ exactly one path survives on each occupation state, according
to whether the label was empty or filled. For $i\ne j$ the two routes
cancel. The auxiliary wire comes back unchanged.

The intermediate wire dimensions are $\binom M{\ell+1}$ and
$\binom M{\ell-1}$. Relative to the returned dimension $\binom M\ell$,
the first ratio is $(M-\ell)/(\ell+1)$ and the second is
$\ell/(M-\ell+1)$. Choosing the filling changes the two log costs in
opposite directions. Crucially, every matrix entry is $0$ or $\pm1$,
so the interpolation preserves divisibility of errors.

The [November geometry argument, Theorem 4.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L1-L35) also uses normally ordered free-fermion fields. In that proof the two orders factor a crossing of wires through two different intermediate spaces. Counting states below an energy cutoff bounds the ranks on two cuts. The [finite construction, §§3–4](https://lemmata.iol.berlin/crossing-decomposition) uses exterior powers so a mode can be occupied at most once. A factorial in the earlier bosonic calculation could vanish at a prime. The integral identity avoids that problem, as [Pokutta explains](https://www.pokutta.com/blog/machines-cite-machines/). The energy cutoff in this argument is a way of organizing a basis. The excitation energy of Lecture 4 required an actual choice of Hamiltonian.

We can already recover six from these operations. Take
$Q_u=12L_1+18L_2$ on the two-generator exterior algebra over
$\mathbb Z$. The consecutive differentials are

$$
\mathbb Z\xrightarrow{(12,18)^t}\mathbb Z^2
\xrightarrow{(-18,12)}\mathbb Z .
$$

Their product vanishes. The middle kernel is generated by $(2,3)^t$,
and the incoming image is six times that generator. Thus the middle
cohomology is $\mathbb Z/6$. Over $\mathbb C$ the complex is exact.
Its Euler characteristic is zero. To get a signed winding we must
supply another piece of structure.

## A boundary, a grading and a prime test

Represent $U$ by $e_j\mapsto e_{j+1}$ on the bilateral Fourier ladder,
with $V$ diagonal, and compress to $P_-$, the levels $j<0$. The
compressed $U$ loses the input at $-1$ and still reaches every
negative level. Its kernel has dimension one and its cokernel is zero.
Thus $\operatorname{ind}(P_-UP_-)=+1$ on the compressed space.
A finite square cutoff would introduce a second edge and cancel this
index. By using each generator in turn as the shift, the two
compressions of $W_{12,18}$ give indices $12$ and $18$.

A Fredholm operator has closed range and finite-dimensional kernel and cokernel. Put the input in even degree and the output in odd degree. The supersymmetry construction is particularly simple,
$$
\mathcal Q=\begin{pmatrix}0&0\\T&0\end{pmatrix},\qquad
\{\mathcal Q,\mathcal Q^\dagger\}=
\begin{pmatrix}T^\dagger T&0\\0&TT^\dagger\end{pmatrix}.
$$
The square of $\mathcal Q$ vanishes. At positive energy the two blocks have paired spectral subspaces by polar decomposition. Only the zero modes contribute to the difference. This construction uses a grading. A physical supersymmetry of a field theory will require its own dynamics.

For a Fredholm operator $T$, put $\ker T$ in the even sector and
$\ker T^\dagger$ in the odd sector. Write their dimensions as $a,b$.
The signed defect is $\chi=a-b$. Closing the two symbol indices in
the anticommutation relation with signs $\epsilon_i$ from this grading
gives

$$
\sum_i\epsilon_i(D_iL_i+L_iD_i)=\chi I .
$$

The pairing is essential. On an open tensor
$\delta_{ij}\epsilon_k\delta_{k\ell}$ a sign change on the $k$ leg
removes all signs. It works on every independent tensor power.
Identifying $k$ with a paired output prevents this arbitrary change
on just one end.

There is more information in the graded exterior powers. Each even
defect vector has exterior occupancy zero or one, contributing $1+z$.
Odd vectors use symmetric powers in the graded exterior algebra.
Their signed contribution is $1-z+z^2-\cdots$. Multiplying gives

$$
\mathcal I_T(z)=(1+z)^a(1+z)^{-b}=(1+z)^\chi .
$$

This counts an auxiliary graded construction. Its symmetric factors
do not assert multiple occupancy of a physical fermion mode.
The [complex-level derivation](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/graded-defect.md#L261-L362)
shows how paired states cancel before we count the defects.

![Reading primes from exterior powers](figures/exterior.svg)

### Check 5.2

Reduce the series for the two shifts modulo two and modulo three.
For each prime, at which first positive degree does either series have
a nonzero coefficient? How does this recover the common divisor?

#### Solution

For $\chi=p^v c$ with $p\nmid c$, the binomial theorem in
characteristic $p$ gives

$$
(1+z)^\chi=(1+z^{p^v})^c=1+c z^{p^v}+\cdots .
$$

The identity also works for negative $c$ by formal inversion.
At two the first degrees for $12,18$ are four and two.
At three they are three and nine. Taking the earlier degree in each
pair gives two and three. Every other prime sees degree one in at
least one series. Thus the product of the detected prime powers is six.

We now know what a comparison with a kink operator must exhibit.
A common integer is a first check. To match the graded systems we
also need a map that carries the operator and its adjoint, and an
account of which states that map keeps when the system is refined.

## From a gauge orbit to a kink

We can now ask whether the six missing inputs have a counterpart in a field theory. We need to say exactly where a field can take its values, what equation it obeys and what it means to compare the two operators.

### Six sheets from one character

On the gauge torus, rotate $U$ by $\alpha_1$ and $V$ by $\alpha_2$. The mode $(12,18)$ picks up the phase
$$
e^{i(12\alpha_1+18\alpha_2)}=e^{6i(2\alpha_1+3\alpha_2)}.
$$
The primitive angle $2\alpha_1+3\alpha_2$ has period $2\pi$. Keep this angle and call six times it $X$. Then $X$ lives on a circle of circumference $12\pi$, and the measured phase $e^{iX}$ has six preimages. For a general nonzero $u=g u_0$ with $u_0$ primitive, the period of $X$ is $2\pi g$. Identifying all points giving the same phase would erase the sheet label.

**The physical choice.** We will use the circle with its sheets as a target for a field. Space itself is the real line. The torus algebra supplies the character. It leaves us free to choose a potential. We start with the real direction of the supersymmetric sine-Gordon system, in units $\hbar=c=1$.

### Why there is exactly one missing input

Let $\phi$ be a real scalar with a Majorana partner. The function $w(\phi)=\mu v^2\sin(\phi/v)$ fixes both the potential $(w')^2/2$ and the Yukawa coupling through $w''$, with $\mu,v>0$. Complete the static energy square,
$$
E=\frac12\int_{\mathbb R}(\partial_x\phi-w'(\phi))^2dx+\Delta w .
$$
For an increasing kink between adjacent vacua $-\pi v/2$ and $\pi v/2$, the minimum is attained when $\phi'=w'(\phi)$. Fix the center at zero. A substitution gives
$$
\phi_K(x)=v\arcsin(\tanh(\mu x)).
$$
Linearizing this first-order equation gives $A=\partial_x+\mu\tanh(\mu x)$. In the supersymmetric model the two fluctuation operators factor as
$$
\begin{aligned}
A^\dagger A&=-\partial_x^2+\mu^2-2\mu^2\operatorname{sech}^2(\mu x),\\
AA^\dagger&=-\partial_x^2+\mu^2 .
\end{aligned}
$$
This is where the [field equations and the fermion coupling](https://arxiv.org/pdf/hep-th/0011027#page=18) enter. On a positive-energy eigenspace the partner map is $A$ divided by the square root of the energy. At zero this argument stops. The normalized kernel vector is
$$
\psi(x)=\sqrt{\mu/2}\operatorname{sech}(\mu x).
$$
It is proportional to the derivative of the kink because translating the center costs no energy. The adjoint kills the reciprocal of $\psi$, which grows at both ends. Consequently the signed defect is one. On a finite period the rotating solution of Lecture 4 had both zero modes. Changing the domain changed the answer.

### Finding a basis in which the kink is a shift

Matching two integers is weak evidence. Let us instead match the operators. Remove the free first-order factor by setting
$$
A_0=\partial_x+\mu,\qquad B=A_0^{-1}A.
$$
Here $A$ and $A_0$ act from $H^1(\mathbb R)$ to $L^2(\mathbb R)$. The free inverse integrates from $-\infty$ with kernel $e^{-\mu(x-t)}$ for $t<x$. Since $A-A_0$ is bounded, $B$ has a bounded extension to $L^2$. Introduce the cumulative probability
$$
F(x)=\int_{-\infty}^x\psi(t)^2\,dt=\frac{1+\tanh(\mu x)}2.
$$
Insert $A=A_0-\mu(1-\tanh(\mu x))$ into $B$. Using $\mu(1-\tanh(\mu x))=\psi(x)^2/F(x)$ gives
$$
Bf(x)=f(x)-\frac{\psi(x)}{F(x)}\int_{-\infty}^x\psi(t)f(t)\,dt .
$$
Now change coordinate to $y=F(x)$ and divide the wavefunction by $\psi(x)$. The map $Jf(y)=f(x)/\psi(x)$ is unitary since $dy=\psi(x)^2 dx$. The formula collapses to
$$
JBJ^{-1}=I-C,\qquad Ch(y)=\frac1y\int_0^y h(t)\,dt .
$$
The constant function is killed. What about the next vector? Since $C^\dagger h(y)=\int_y^1 h(t)\,dt/t$, applying $I-C^\dagger$ to $1$ gives $1+\log y$. Applying $I-C$ to this new vector returns $1$.

Iteration gives the [orthonormal Laguerre basis](https://arxiv.org/pdf/2206.03462#page=5) $L_j(-\log y)$, with $L_j(0)=1$. Indeed the polynomial identity $\int_0^s L_j(t)\,dt=L_j(s)-L_{j+1}(s)$ says that $I-C^\dagger$ raises the index by one. Pulling back, we get the [backward shift](https://acta.bibl.u-szeged.hu/14062/1/math_026_fasc_001_002_125-137.pdf#page=9)
$$
f_j(x)=\psi(x)L_j(-\log F(x)),\qquad Bf_0=0,\quad Bf_{j+1}=f_j .
$$
The free factor matters. The equality concerns $B$. The physical energy still contains $A_0^\dagger A_0$ in $A^\dagger A=B^\dagger A_0^\dagger A_0 B$ as quadratic forms.

## What exactly survives a refinement?

Write $h_k=e_{-1-k}$ in the filled sea and $S h_k=h_{k+1}$. The compression of $U^g$ is $(S^\dagger)^g$. Splitting $k=g\ell+j$ with $0\le j<g$ shows why this is $g$ backward shifts. Subtracting $g$ lowers $\ell$ and leaves $j$ alone. The layer $\ell=0$ is killed.

Use one kink fluctuation space per sheet. For its sheet basis $|a\rangle$, send
$$
h_{g\ell+j}\longmapsto
 f_\ell\otimes\frac1{\sqrt g}\sum_{a=0}^{g-1}e^{2\pi i ja/g}|a\rangle .
$$
This is unitary and carries the compressed shift to $B\otimes I_g$. It also carries the adjoint, so it identifies both grades of the normalized system.

![One winding, several sheets](figures/transfer.svg)

Now double the resolution, from six to twelve sheets. Each marked vacuum $a$ lifts to $a$ and $a+6$. To keep the old state and preserve its norm use $(|a\rangle+|a+6\rangle)/\sqrt2$. The Fourier label $j$ becomes $2j$. In the general subdivision by $r$ the same normalized sum over the $r$ lifts sends $j$ to $rj$. On the sea the embedding is $h_k\mapsto h_{rk}$. Doing this twice multiplies the subdivision factors.

**The index on the inherited states stays six.** Counting every new state gives twelve after doubling. On integer coefficients the unnormalized lift $A_{\mathrm{lift}}$ still has a left inverse, obtained by selecting one preimage. But a left inverse that treats every preimage equally must divide by $r$. At a prime dividing $r$ this particular inverse is unavailable.

Here is a test of what it takes to undo the refinement. Drop the normalization for a moment and write $A_{\mathrm{lift}}e_a=\sum_{b\equiv a\bmod g}e_b$, where $0\le b<rg$. The columns have disjoint support and squared norm $r$. We can undo the lift integrally by picking one preimage in each column. An inverse that treats every sheet equally has to use $A_{\mathrm{lift}}^\dagger/r$. It ceases to be integral at precisely the primes dividing $r$. For $g=6,r=2$ the lift still injects after reduction modulo two, even though its Gram matrix $2I$ becomes zero. The choice of an invariant pairing can expose arithmetic invisible in the open map.

There is an arithmetic way to see the same choice of data. Write the unnormalized Fourier matrix as $F_g=(\zeta_g^{aj})$ over the cyclotomic integers. Modulo a prime ideal above $p$, the root of unity has order $t=g/p^{v_p(g)}$. Rows now repeat every $t$ steps. The first $t$ rows and columns form a nonsingular Vandermonde matrix, so the residue rank is exactly $t$. From the two-site block law, at distance $w$ the limiting loss in log value is
$$
w\log g-w\log t=w\,v_p(g)\log p .
$$
For six sheets the ranks are three at two and two at three. The first step in this calculation was to retain a lattice of unnormalized characters. Hilbert-space normalization changes local scalar values. See the [refinement map and finite-prime calculation](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/supersymmetric-kink.md#refinement-with-a-marked-sector).

We have a precise correspondence between operators over a chosen list of sheets. We still have to check that the dynamics actually supplies one marked kink on each sheet.

## Which kinks does the winding count?

For $u=(12,18)$ the target circle has six sheets. Fix one starting
vacuum on that circle and send a kink to its next neighbour. Should
we expect six different particles in this experiment? To answer we
need dynamics and a precise choice of boundary conditions.

Add a $1+1$ dimensional $\mathcal N=(2,2)$ supersymmetric
Landau–Ginzburg theory. Its chiral multiplet contains a complex scalar
$Y=X+iY_2$ with $Y\sim Y+2\pi g$. Take $h=v^2/2>0$ and choose

$$
\mathcal W(Y)=\Lambda\cos Y,\qquad \Lambda=\mu h,\qquad \mu>0.
$$

The gauge character supplied the period. Choosing this holomorphic
superpotential supplies the scalar potential and the Yukawa coupling.
Space remains the real line. For static fields, completing the square gives

$$
E=\int_{\mathbb R}h\left|Y'-h^{-1}\overline{\mathcal W'(Y)}\right|^2dx
   +2\operatorname{Re}\Delta\mathcal W .
$$

Choose $\Delta\mathcal W=2\Lambda$. A kink saturating the Bogomolny
bound has classical energy $4\Lambda$. Along it,
$d\mathcal W/dx=h^{-1}|\mathcal W'|^2$, so $\mathcal W$ traverses
the real segment between the critical values. The interior of this
segment forces $Y_2=0$. Indeed, reality gives $\sin X\sinh Y_2=0$,
and at $X\in\pi\mathbb Z$ any nonzero $Y_2$ gives $|\cos Y|>1$.

Lift the path to the real axis and measure the primitive charge
$T=\Delta X/\pi$. For $T=1$ the solution is

$$
Y(x)=(2a+1)\pi+2\arctan e^{\mu(x-x_0)} .
$$

It runs from $(2a+1)\pi$ to $(2a+2)\pi$. Subtracting $(2a+3/2)\pi$
gives precisely the earlier real kink in units of $v$. Separation of variables in
$Y'=-\mu\sin Y$ leaves only the translation $x_0$ free. Thus one
fixed start gives one increasing branch. Allowing all $a$ modulo $g$
gives **$g$ distinct boundary sectors**. The decreasing branch from the
same start has $T=-1$ and the same central charge. Even at $g=1$,
where the two destinations coincide, the lifts distinguish the paths.

There is a useful warning in the linearization. At $x_0=0$ its real
and imaginary components give $A$ and $-A^*$ respectively, since
$\cos Y=\tanh(\mu x)$. Their Fredholm indices add to zero. To detect
the kink in the quantum theory we need an observable sensitive to
short supersymmetry multiplets.

## Extracting one kink from a thermal trace

The vacuum Witten index uses fermion parity to count unpaired
zero-energy states. A massive BPS kink in this theory has a short
doublet. The two states cancel in the ordinary graded trace.
[Cecotti, Fendley, Intriligator and Vafa, Eq. (2.8)](https://arxiv.org/pdf/hep-th/9204102#page=10)
insert the fermion number $F$. For fixed boundary data and a box of
length $L$ the CFIV observable is

$$
Q=\frac{i\beta}{L}\operatorname{Tr}\!\left(F e^{i\pi F}e^{-\beta H}\right).
$$

The phase allows fractional kink fermion number. A long multiplet
with charges $f,f+1,f+1,f+2$ has zero weighted sum. A short pair
$f,f+1$ contributes $-e^{i\pi f}$ before the prefactor and Boltzmann
weight. Its magnitude is one.

Take the large-box limit first. The positive momenta have density
$L/\pi$. For a kink of physical mass $M_K$, put $z=\beta M_K$ and
substitute $p=M_K\sinh t$. The common one-particle factor is

$$
\frac{\beta}{\pi}\int_0^\infty e^{-\beta\sqrt{p^2+M_K^2}}\,dp
=\frac{z}{\pi}\int_0^\infty e^{-z\cosh t}\cosh t\,dt
=\frac{zK_1(z)}{\pi}.
$$

The last integral defines the modified Bessel function $K_1(z)$.
This explains the normalization in
[CFIV Eq. (4.1)](https://arxiv.org/pdf/hep-th/9204102#page=20).
Multiparticle continua can still contribute at finite temperature.
For the lifted cosine theory the interacting input is
[CFIV §6.2, Eqs. (6.12)–(6.18) and footnote 12](https://arxiv.org/pdf/hep-th/9204102#page=32).
Weight each charge by $y^T$, where $y=e^{i\Theta}$. For a fixed start,
up to a common phase,

$$
Q(z;\Theta)=(y+y^{-1})\,\frac{zK_1(z)}{\pi}+o(zK_1(z))
\qquad (z\to\infty).
$$

The scattering description assumed in that analysis enters here.
Extract the $y^1$ coefficient, divide by the one-particle factor,
and take the infrared limit. This gives a unit contribution in the
marked direction. The finite-temperature trace itself varies with
$\beta$.

To pass to the cover, retain the lifted endpoints, exclude insertions
that change winding, and keep the sheet translations as a global
symmetry. With one left lift fixed, each smooth history lifts uniquely.
The local action is unchanged. Use the same fermionic boundary
convention on every translated branch.

## What happens at equal weights?

Label the even vacua by $X_b=2b\pi$ and let $P_g|a\rangle=|a+1\bmod g\rangle$.
From the odd start $a$, the increasing kink arrives at $b=a+1$ and
the decreasing kink at $b=a$. The normalized leading matrix is
$yP_g+y^{-1}I_g$. Selecting $T=1$ gives

$$
\det(yP_g)=(-1)^{g-1}y^g .
$$

Its winding is $g$. Here one power of $y$ measures a primitive step.
If we marked only complete target turns, just one increasing edge
would cross the chosen seam. The [operator comparison](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/supersymmetric-kink.md)
uses this choice of primitive charge.

Give the decreasing signal a relative weight $\rho\geq0$. This
changes the readout while leaving the field equations fixed. On
negative Fourier modes the compressed matrix becomes

$$
D_\rho=S^*\otimes P_g+\rho S\otimes I_g .
$$

Favouring the increasing branch gives index $+g$. Favouring the
decreasing branch gives $-g$. At equal weights the range ceases to
be closed, so **there is no Fredholm index at balance**.

![Weighting the two directions](figures/orientations.svg)

### Check 5.3

Verify all three outcomes for the six-sheet example. At equal weights
test the closed-range condition by cutting a formal kernel vector off
at $N$ levels.

#### Solution

Write the vector in levels $c_k\in\mathbb C^g$, $k\geq0$, with
$c_{-1}=0$. The kernel equation reads $P_g c_{k+1}=-\rho c_{k-1}$. Thus

$$
c_{2j+1}=0,\qquad c_{2j}=(-\rho P_g^{-1})^j c_0 .
$$

Every choice of $c_0$ works for $\rho<1$. Also
$\|D_\rho^*c\|\geq(1-\rho)\|c\|$, so the map is onto. For $\rho>1$
the adjoint recurrence replaces $\rho$ by $1/\rho$, and
$\|D_\rho c\|\geq(\rho-1)\|c\|$. The indices are $+6$ and $-6$.

At $\rho=1$ neither recurrence has a nonzero square-integrable
solution. Keep levels $0\leq k<N$ of the displayed sequence with
$\|c_0\|=1$ and normalize. Apply the full operator to this finite
vector. Only the last uncancelled shift survives,
with norm $1/\sqrt{\lceil N/2\rceil}$. The injective operator fails
to be bounded below and therefore has nonclosed range.

## A second zero mode can measure separation

Try to obtain two particles by doubling the spatial kernel in one
boundary sector. For two real $\mathcal N=(1,1)$ superfields put
$\vartheta=\phi/v$, $\eta=\chi/v$ and choose

$$
w=\mu v^2\sin\vartheta\,(1-\eta^2/2).
$$

The straight kink at $\eta=0$ gives $A\oplus A$. In $s=\mu x$ the
BPS equations are $\dot\vartheta=\cos\vartheta(1-\eta^2/2)$ and
$\dot\eta=-\eta\sin\vartheta$. Center the kink at $\vartheta(0)=0$.
Dividing the equations and integrating gives

$$
\eta e^{-\eta^2/4}=c e^{-c^2/4}\cos\vartheta,\qquad c=\eta(0),\quad |c|<\sqrt2 .
$$

Differentiating at $c=0$ gives the extra mode $\operatorname{sech}s$.
It moves the kink along a continuous family. As $c\to\pm\sqrt2$,
the profile spends an arbitrarily long interval near the intermediate
vacuum $(0,\pm\sqrt2)$. The kinetic distance from the straight kink
is at least $v\|\eta\|_{L^2(ds)}/\sqrt\mu$, which diverges at both
ends. In signed arclength the reduced space is a line. The leading
untwisted collective-coordinate Dirac operator has only constant zero
solutions there, none normalizable. The
[full moduli calculation](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/kink-moduli.md)
leaves the exact quantum spectrum open.

The shortest way to interpret the integer is to ask what changes when
we vary its label. Changing $a$ changes the vacuum at spatial infinity.
Changing $c$ moves two parts of one kink apart with both vacua fixed.
And changing $\rho$ can destroy the index without moving a single
vacuum. A winding prediction needs both a choice of boundary sectors
and an observable that can resolve them.

## What survives the comparison?

For $(12,18)$ there is now a three-way check. Integer row operations recover six. Two signed exterior series detect factors two and three even when the ordinary defect vanishes modulo a prime. On the cover, increasing kinks contribute one unit for each of six marked starts. At a finer resolution the inherited states keep the same index while the total number of sectors grows.

The maps connecting these counts carry the argument. They specify which labels are paired, which Fourier modes form the sea and which vacua can occur at the boundary. Removing a mark can change an experimental prediction even when the open tensor keeps every divisor.

### Further reading

- [*What the tensor of angular windings remembers*](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/winding-and-restriction.md) supplies the simultaneous limit estimates at three sites.
- [*Exterior operations on a winding defect*](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/graded-defect.md) constructs the graded tensor operation on the full complex before passing to zero modes.
- [*When a supersymmetric kink carries the winding index*](https://github.com/arivero/chatpublic/blob/f084e0c44197a12709480cc586b3b456d8cef7f5/discussions/2026-12-14-connes-tensor-geometry/supersymmetric-kink.md) gives the operator comparison, the Fourier matrix over the cyclotomic integers and the charge-resolved field calculation.
