# When a supersymmetric kink carries the winding index

A Fourier mode on the rotation algebra can move a filled fermion sea
through its boundary. A sine-Gordon kink has a normalizable zero mode
in one member of a supersymmetric pair. Can we identify the two
defects by a map that respects refinement? What would this predict
in an interacting field theory?

There is an exact identification after a specified free normalization
of the fluctuation operator. A probability coordinate and a finite
Fourier transform give a unitary map on both grades. It intertwines
the normalized differentials, their adjoints and one coherent family
of inclusions at **every** integer refinement. The transform has a
computable arithmetic cost. Its reduction at a prime loses precisely
the prime-power factor of the number of sectors.

The field model adds an assumption. Take the circle swept out by the
marked Fourier label, retain its covering degree, and use that circle
as the real direction of the target of an interacting supersymmetric
sine-Gordon theory. Its charge-resolved, reduced kink count realizes the
same integer. A fluctuation index, a sector count and a vacuum Witten
index have different definitions. We exhibit the required choices and
a [failure of unrestricted identification](kink-moduli.md).

## From a gauge orbit to a target circle

Use $UV=e^{2\pi i\theta}VU$ and $W_u=U^{u_1}V^{u_2}$ with
$u\ne0$. Gauge angles $\alpha$ in $\mathbb R^2/(2\pi\mathbb Z)^2$
multiply this mode by $\chi_u(\alpha)=\exp(iu\cdot\alpha)$. Write

$$
g=\gcd(|u_1|,|u_2|),\qquad u=g u_0 .
$$

Since $u_0$ is primitive, its character has connected kernel.
Quotient the gauge torus by the identity component of $\ker\chi_u$.
In the coordinate $X=g u_0\cdot\alpha$ on this quotient, $X$ has
period $2\pi g$ and $\chi_u=e^{iX}$. Thus there are $g$ sheets over
a prescribed value of the character. Quotienting by the full kernel
would lose them. This uses the ordinary gauge torus of $A_\theta$ and
works for every angle, including irrational angles.

Choose an integral row $b$ with $b\cdot u_0=1$.
One can take $b$ and $(-u_{0,2},u_{0,1})$ as the rows of an
$SL_2(\mathbb Z)$ change of labels. In that frame $W_u$ is $U^g$
up to phase. Absorb the scalar in the odd target of the two-term
complex. In the [filled sea](polarized-winding.md) use the negative
modes $e_{-1-k}$, $k\ge0$. The compression of $U^g$ is $(S^*)^g$,
where $S$ raises $k$. It kills the first $g$ basis vectors and is onto.
We put the source in even degree, so its Fredholm index is $+g$.
Reversing the orientation changes the sign.

## One interacting kink on the line

Use units $\hbar=c=1$. The real $1+1$ dimensional model has a scalar
$\phi$, its Majorana partner, kinetic terms of canonical normalization,
potential $\tfrac12(w')^2$ and Yukawa coupling determined by $w''$.
With $m,v>0$ take

$$
w(\phi)=mv^2\sin(\phi/v),\qquad
\phi_K(x)=v\arcsin(\tanh(mx)).
$$

The energy is the integral of $(\phi'-w')^2/2$ plus the difference
of $w$ at the endpoints. This increasing kink solves the first-order
Bogomolny (BPS) equation and has classical energy $2mv^2$.
The two partners follow from linearizing the equation and its
supersymmetry transformation. See
[Losev, Shifman and Vainshtein, (43)–(52)](https://arxiv.org/pdf/hep-th/0011027#page=18).
On the whole spatial line, complexifying the fluctuation spaces, put

$$
\begin{aligned}
A&=\partial_x-w''(\phi_K)=\partial_x+m\tanh(mx),\qquad
A_0=\partial_x+m,\\
A^*A&=-\partial_x^2+m^2-2m^2\operatorname{sech}^2(mx),\\
AA^*&=A_0A_0^*=-\partial_x^2+m^2 .
\end{aligned}
$$

The first-order domains are $H^1(\mathbb R)$, the second-order ones
$H^2(\mathbb R)$. The normalized vector
$\psi(x)=\sqrt{m/2}\operatorname{sech}(mx)$ spans $\ker A$.
The reciprocal grows at both ends, so $\ker A^*=0$. The free partner
is bounded below by $m^2$, which also gives surjectivity of $A$.

### An explicit intertwiner

On $H^1$ define $B=A_0^{-1}A$. The inverse is the integral from
$-\infty$ to $x$ with kernel $e^{-m(x-y)}$. Thus $B$ extends boundedly
to $L^2$, since $A-A_0$ is bounded. The choice of free factor and the
left endpoint matters. Define

$$
F(x)=\int_{-\infty}^x \psi(y)^2\,dy=\frac{1+\tanh(mx)}{2}.
$$

Then $m(1-\tanh(mx))=\psi(x)^2/F(x)$ and
$\psi(x)/F(x)=\sqrt{2m}\,e^{-mx}$. Substitution gives

$$
B f(x)=f(x)-\frac{\psi(x)}{F(x)}
                    \int_{-\infty}^x\psi(y)f(y)\,dy .                    \tag{1}
$$

The map $Jf(F(x))=f(x)/\psi(x)$ is unitary onto $L^2(0,1)$, since
$dF=\psi^2 dx$. The exact operator in the new coordinate is

$$
JBJ^{-1}=I-C,\qquad Cf(y)=\frac1y\int_0^y f(t)\,dt .
$$

This is a backward shift by
[Brown, Halmos and Shields, Theorem 4](https://acta.bibl.u-szeged.hu/14062/1/math_026_fasc_001_002_125-137.pdf#page=9).
For a direct check, let $L_j$ be the Laguerre polynomials with $L_j(0)=1$.
Use the orthonormal basis $L_j(-\log y)$ of
[Agler and McCarthy, (3.6), Theorem 3.7](https://arxiv.org/pdf/2206.03462#page=5).
Indeed $C^* f(y)=\int_y^1 f(t)\,dt/t$, and
$\int_0^x L_j(t)\,dt=L_j(x)-L_{j+1}(x)$.
Consequently

$$
f_j(x)=\psi(x)L_j(-\log F(x)),\qquad
B f_0=0,\quad B f_{j+1}=f_j,\quad B^* f_j=f_{j+1}.                     \tag{2}
$$

This identifies the whole bounded pair, including its grading.
$BB^*=I$ and $B^*B=I-|\psi\rangle\langle\psi|$. The physical operator
still has the free energy factor. In fact $A=A_0B$ on $H^1$ and
$B$ maps $H^1$ onto $H^1$ by the formulas for $B,B^*$.
Thus $A^*A=B^*A_0^*A_0B$ as quadratic forms. The image of the
positive sector carries the free second-order Hamiltonian. Nothing
in the shift law assigns that Hamiltonian to a torus mode.

Equation (1) is related to the known deletion of a bound state. Compare
[Cooper, Khare and Sukhatme, §7.1, the Pursey endpoint](https://arxiv.org/pdf/hep-th/9405029#page=75)
and the opposite endpoint in
[Odake and Sasaki, Proposition 2.4](https://arxiv.org/pdf/1307.0910#page=13).
In units $m=1$ the superpotential
$\tanh x+\operatorname{sech}^2 x/(c+\tanh x)$ in
[Alonso-Izquierdo, Mateos Guilarte and Plyushchay, (48)–(51)](https://arxiv.org/pdf/1212.0818#page=22)
gives $A_0$ at the endpoint $c=1$ and $A$ as $c\to\infty$.
Here we use the normalized intertwiner
$(A_0^*A_0)^{-1}A_0^* A$ in the cumulative probability coordinate to
fix an explicit basis for comparing **different** covers.

### Which zero modes are counted?

For the [finite rotating phase](polarized-winding.md#where-the-sine-gordon-equation-enters)
the derivative of the solution is periodic and never zero. Both this
function and its reciprocal are normalizable over a period, so the two
first-order partners have index difference zero on periodic domains.
See [Dunne and Feinberg, (20)](https://arxiv.org/pdf/hep-th/9706012#page=7).
In the limit of one centered transition on the line only one survives.
The change of domain is essential. In the increasing line solution
of the variational problem, $\psi_{\mathrm{rot}}(s)=4\arctan e^s$,
put $\phi/v=\psi_{\mathrm{rot}}/2-\pi/2$ and $s=mx$ to obtain $\phi_K$.
This identification fixes the shape only. The circle of gauge angles, a circle
in **target space**, and a finite **spatial** circle have separate roles.

In the real interacting model the Noether supercharges in a kink rest
sector of central charge $Z>0$ satisfy
$Q_1^2=M+Z$, $Q_2^2=M-Z$, $\{Q_1,Q_2\}=0$.
Here $M$ is the rest energy operator, and $Z$ is the physical central
charge, allowing for quantum corrections. On a regulated rest space
with translations removed one can use
$\Gamma=Q_1(M+Z)^{-1/2}$ as an involution grading $Q_2$.
If zero is isolated with finite multiplicity, the signed index is
$\operatorname{Tr}_{\ker Q_2}\Gamma$.
With their specified trace limit, the
[Losev–Shifman–Vainshtein index (27)](https://arxiv.org/pdf/hep-th/0011027#page=13)
is the **square** of this number. In particular squaring a sum
of signed counts need not equal adding their squares.

This grading has a different origin from fermion parity. An odd
Majorana zero mode can have a one-state irreducible realization in
which the parity operator does not act internally
[as in (54)–(57)](https://arxiv.org/pdf/hep-th/0011027#page=20).
If an actual parity acts in the chosen rest sector and reverses both
supercharges, it pairs the two $\Gamma$ signs on $\ker Q_2$ and the
signed count vanishes. No conclusion about a many-body Witten index
follows solely from (2).

## A charge-resolved count in an interacting field theory

We can also test the integer in a model whose reduced kink multiplicity
is known. Use the $N=(2,2)$ supersymmetric Landau–Ginzburg model of a
chiral field $Y=X+iY_2$ with $Y\sim Y+2\pi g$, flat kinetic coefficient
$h=v^2/2$ and holomorphic superpotential

$$
\mathcal W(Y)=\Lambda\cos Y,\qquad \Lambda=mh>0 .
$$

Space is still the line. The period is the **target** period obtained
from the gauge character. This choice imports an interacting dynamics.
The arithmetic tensor axioms do not choose it. In particular $g$ here
counts sheets, while the letter used for the coupling inside the cosine
in [Cecotti, Fendley, Intriligator and Vafa (CFIV), §6.2](https://arxiv.org/pdf/hep-th/9204102#page=32)
has been absorbed into the coordinate and metric. The holomorphic
second derivative gives the Yukawa interaction. With the convention

$$
E=\int_{\mathbb R}
 \left(h |Y'|^2+h^{-1}|\mathcal W'(Y)|^2\right)dx
$$

the BPS bound is $2|\Delta\mathcal W|$.

**Classical branch.** Choose $\Delta\mathcal W=2\Lambda$ and a
positive half-turn in the lift, $T=\Delta X/\pi=1$. The endpoints
are $(2a+1)\pi$ and $(2a+2)\pi$ with $a$ taken modulo $g$.
Completing the square gives $Y'=h^{-1}\overline{\mathcal W'(Y)}$.
Along each nonconstant solution $\mathcal W$ traverses a horizontal
line segment monotonically, since its derivative is
$h^{-1}|\mathcal W'|^2$. The preimage of $(-\Lambda,\Lambda)$ lies
entirely on the real axis. Indeed $\sin X\sinh Y_2=0$, and for
$X\in\pi\mathbb Z$ a nonreal point would have
$|\cos Y|>1$. The increasing solution is therefore

$$
Y(x)=(2a+1)\pi+2\arctan e^{m(x-x_0)} .
$$

There is one such solution per left vacuum up to translation.
The decreasing neighbour has $T=-1$. Even for $g=1$, when the
endpoints agree between the two choices, their lifts distinguish them.
A nonconstant BPS path between two distinct points with the same
critical value is impossible by monotonicity.

The real tangent fluctuation has precisely $A$ above, since
$\cos Y=\tanh(m(x-x_0))$. The imaginary fluctuation has
$\partial_x-m\tanh(m(x-x_0))=-A^*$. Hence the complete real
linearization at one such kink has Fredholm index **zero**.
The relevant field-theory count resolves a short multiplet.
Counting the whole linearization by its ordinary index would miss it.

**Interacting input and its normalization.** CFIV use a fermion-number
insertion in the graded trace. Their equations (6.11)–(6.13) give a
Fourier series in $y=e^{i\Theta}$ for the lifted endpoint difference
$T$. The angle $\Theta$ is a charge-counting variable, independent of
the deformation $\theta$ of the rotation algebra.
In their index convention the leading infrared term at $z=\beta M_K$
for kink mass $M_K$ is, up to a common sign,

$$
Q(z;\Theta)=(y+y^{-1})\,zK_1(z)/\pi+o(zK_1(z)).
$$

Here $K_1$ is the modified Bessel function. In the
[CFIV integral equations (6.16)–(6.18)](https://arxiv.org/pdf/hep-th/9204102#page=35)
the leading integrand has weight $2\cos\Theta\,e^{-z\cosh t}$.
Integrating $\cosh t\,e^{-z\cosh t}$ over the real rapidity line gives
$2K_1(z)$. The [interpretation in footnote 12 to (6.18)](https://arxiv.org/pdf/hep-th/9204102#page=36)
assigns the two terms to the two neighbouring vacua. Thus the
normalized one-kink coefficient in each marked direction has magnitude
one. For example, on fermion numbers $-1/2,1/2$ the insertion
$iF e^{i\pi F}$ has trace $-1$. We fix the common sign of the incidence
matrix to be positive, which leaves all determinant windings unchanged.
The formula uses the field-theoretic input in that work, including
the assumed scattering description in its thermodynamic Bethe ansatz.
The finite-temperature trace itself is not an integer.

The same count has a geometric check. In the
[vanishing-cycle description, §2, (2.4)](https://arxiv.org/pdf/hep-th/9211097#page=7)
the middle fibre over zero consists here of
$p_j=(j+1/2)\pi$ modulo $2\pi g$. The vanishing zero-cycle at $j\pi$
is $[p_j]-[p_{j-1}]$ up to orientation. Two neighbours share one
point per connecting arc. Critical points of equal critical value have
disjoint such cycles. At $g=1$ the two arcs must be separated by their
lift. This direct calculation avoids imposing a total ordering on
coincident critical values.

**Passing to the cover.** Keep the left vacuum and the lifted right
endpoint as boundary data. Assume ordinary smooth fields with no
winding-changing insertions and no quotient by sheet translations.
Each field history with these fixed data lifts uniquely once the
left lift is specified. The action, fermion operator and local measure
are pulled back unchanged, with the same fermionic boundary convention
in each translated sector. Thus the lifted one-kink coefficient applies
to each branch. Label the odd vacua by $a$ and even ones by $b$ with
$X_b=2b\pi$. Let $P_g|a\rangle=|a+1\bmod g\rangle$.
The corresponding leading incidence matrix, with the common phase
chosen as above, is

$$
yP_g+y^{-1}I_g .
$$

The marked $T=1$ part is $yP_g$. Its rank, the number of oriented
unit contributions summed over the distinct starts, and the winding
of $\det(yP_g)=(-1)^{g-1}y^g$ are all $g$. Equivalently the negative
Hardy compression of this **selected** symbol has index $g$ by direct
inspection. Taking the trace of the permutation would instead give
zero when $g>1$. A variable that counted only completed target turns
would mark only the edge across the seam and give determinant winding
one. The charge convention and the retained channels are essential.

This is a realization by a charge-resolved infrared coefficient in the
specified interacting theory. It does not assert $g$ states in a single
fixed-endpoint sector, equality of all spectra, or a grading of the
one-state Majorana representation. In the
[other interacting model](kink-moduli.md) a single spatial operator
of index $g$ instead leads to an open family of kinks and a non-Fredholm
collective-coordinate problem.

## Resolving the two orientations

One can test how much angular information was needed. Give the
decreasing branch a relative readout weight $\rho\in\mathbb C$,
retaining the leading infrared coefficient. This postprocessing
does not modify the field equations. The negative Hardy compression
of $yP_g+\rho y^{-1}I_g$ on the charge circle is

$$
\mathcal T_g(\rho)=S^*\otimes P_g+\rho S\otimes I_g .
$$

Here the shift acts on half-line Fourier indices of the counting
variable $y$. This is an operator made from sector data. Its
Fredholm index has the sharp alternatives

$$
\operatorname{ind}\mathcal T_g(\rho)=
\begin{cases}
g & |\rho|<1,\\
-g & |\rho|>1.
\end{cases}
\qquad
\mathcal T_g(\rho)\ \text{is not Fredholm for }|\rho|=1.
$$

This is a scalar [Toeplitz index calculation](https://ivv5hpp.uni-muenster.de/u/jeber_02/skripten/FA.pdf#page=100)
on each sector, with the opposite Hardy orientation to the usual
nonnegative modes. We include the direct proof.
On an eigenspace of $P_g$ with eigenvalue $\xi$, divide out the
phase $\xi$ to obtain $S^*+cS$ with $c=\rho/\xi$.
For $|c|<1$ this is $S^*(I+c S^2)$ with invertible second factor.
The kernel has coordinates $v_{2j}=(-c)^j v_0$, $v_{2j+1}=0$.
For $|c|>1$ take the adjoint and divide by $\bar c$. At equality
the formal kernel vector has constant modulus on the even sites.
Truncating it to $L$ consecutive even sites tending to infinity
and normalizing gives weakly null unit vectors with image norm
$\sqrt{2/L}$. This rules out Fredholmness.

Thus even retaining both branches with unequal weights gives a
stable index. In the equal-weight physical incidence matrix the
orientation-blind compression **loses** the Fredholm property.
This test concerns the leading matrix and its readout. It does not
predict a closing of the energy gap in the dynamical field theory.

There is also a sector test before taking the infrared limit.
In the lifted conventions of [CFIV, (6.12)–(6.13)](https://arxiv.org/pdf/hep-th/9204102#page=32)
let $q_l(z)$ denote the contribution at fixed net displacement $l$,
including all intermediate configurations. Use a regulator that
respects translations by $2\pi$ on the target and reflection about
a starting vacuum. In the common symmetric phase convention these
give the same coefficient for all starts and $q_{-l}=q_l$.
Extracting the two Fourier coefficients at $l=\pm1$ therefore gives
$q_1(z)(yP_g+\rho y^{-1}I_g)$ with the indicated readout weights.
When $q_1(z)\ne0$ the preceding result applies without discarding
multi-particle contributions in those sectors. The unit infrared term
ensures nonvanishing for sufficiently large $z$ under that expansion.

For the full unweighted odd-displacement symbol, the term at
$l=2j+1$ is $q_l(z)y^l P_g^{j+1}$. On the uniform sheet vector,
the two terms at $l$ and $-l$ cancel at $y=i$. Thus the full symbol
is also singular there whenever it is continuous with this symmetry.
For a direct proof of failure of Fredholmness take normalized Fourier
packets with modes $-1,\ldots,-L$ and phases aligned at $i$, times
the uniform vector. They tend weakly to zero. Their modulus squared
is the Fejér kernel centered at $i$, so multiplication by the symbol
and then orthogonal compression gives vectors of norm tending to zero.
This argument needs continuity and the stated charge convention,
not convergence of a scattering expansion at every temperature.

## Refinement with a marked sector

We now identify the operators before taking their indices.
Let $\mathcal H_-$ have the basis $h_k=e_{-1-k}$ and
$T_g=(S^*)^g$. Take one copy of the real tangent channel (2),
complexified, over each of the $g$ marked sectors. Order their basis
by the left vacuum. The unitary

$$
\begin{aligned}
\mathcal L_g:\mathcal H_-&\longrightarrow L^2(\mathbb R)\otimes\mathbb C^g,\\
h_{g\ell+j}&\longmapsto
 f_\ell\otimes\frac1{\sqrt g}\sum_{a=0}^{g-1}
       e^{2\pi i ja/g}|a\rangle,\qquad 0\le j<g
\end{aligned}
$$

is the product of the Laguerre identification and the sector Fourier
transform. For the latter compare the Bloch basis of the bosonic
[folded sine-Gordon theory, (2.6)–(2.10)](https://arxiv.org/pdf/hep-th/0004181#page=5).
It is a change of basis on a direct sum of sectors. Operational
interference between different asymptotic vacua would require an
additional preparation.

By (2), dropping $g$ places drops $\ell$ by one or kills the vector
at $\ell=0$. Hence

$$
\mathcal L_g T_g=(B\otimes I_g)\mathcal L_g,\qquad
\mathcal L_g T_g^*=(B^*\otimes I_g)\mathcal L_g .                     \tag{3}
$$

These are identities for the normalized first-order complex and its
adjoint. The same change on both grades intertwines the odd self-adjoint
supercharges. Composing the target identification on the odd grade
with $I\otimes P_g$ gives the convention with the outgoing vacuum
label. The compressed symbol $yP_g$ above is the backward shift times
this permutation. This comparison uses its unit infrared coefficients,
not the full temperature-dependent correlation matrix.

For a positive integer $r$ the inclusion
$A_\theta\to A_{\theta/r^2}$ raises both finer generators to the
$r$th power. In the adapted frame the inherited winding becomes
$rg$. On the target, reducing $X$ modulo $2\pi g$ maps the finer
circle of period $2\pi rg$ to the old one. The sector labels reduce
modulo $g$. Consider the two isometries

$$
J_r h_k=h_{rk},\qquad
L_{g,r}|a\rangle=\frac1{\sqrt r}\sum_{\substack{0\le b<rg\\b\equiv a\pmod g}}|b\rangle .
$$

Here $J_r$ is channel $r-1$ on negative modes in the
[compression construction](graded-defect.md#an-exact-refinement-of-the-compressed-supercharge).
Its range reduces $T_{rg}$, and $T_{rg}J_r=J_rT_g$.
One can even make the bilateral embedding exact on both generators.
On Fourier labels $e_n$ before compression, send $n$ to $rn+r-1$.
Use $V_\beta e_n=e^{i\beta-2\pi i n\theta}e_n$ and choose real lifts.
The choice
$\beta_r+2\pi\theta/r^2=(\beta+2\pi\theta)/r$
makes the finer $V_{\beta_r}^r$ agree with $V_\beta$ on that channel.
The rule composes under successive refinements. This matching of
boundary phases is optional for $U^g$.
The range of $L_{g,r}$ is invariant pointwise under the deck group
generated by $P_{rg}^g$. Moreover $P_{rg}L_{g,r}=L_{g,r}P_g$.
The sum in $L_{g,r}$ carries Fourier label $j$ to $rj$, so

$$
\boxed{\mathcal L_{rg}J_r=(I\otimes L_{g,r})\mathcal L_g.}              \tag{4}
$$

The same intertwining holds with both orientations, since $P_{rg}$
and its adjoint preserve the lifted sectors and restrict there to
$P_g$ and its adjoint. The index comparison for that readout requires
$|\rho|\ne1$.

The identifications compose because $J_s J_r=J_{sr}$ and
$L_{rg,s}L_{g,r}=L_{g,rs}$. Thus the index **on the inherited range**
stays $g$ at every depth. The entire fine space has index $rg$.
Averaging per sheet, restricting to invariant vectors and counting all
fine sectors are separate prescriptions. The equalities concern scale
inclusions. They do not identify elapsed times of different experiments.

The induced maps on the [graded exterior complexes](graded-defect.md)
intertwine the differentials by functoriality and the adjoints by
the reducing property. On the inherited complex with only positive
defect the signed exterior series stays $(1+z)^g$. On the whole finer
complex it becomes $(1+z)^{rg}$. In particular the first nonconstant
term modulo $p$ moves from degree $p^{v_p(g)}$ to $p^{v_p(rg)}$ when
all sectors are counted. There is no unqualified invariance under
independent tensor product, which multiplies Euler characteristics.

## What the sector Fourier transform costs at a prime

The unitary maps in (3) and (4) use complex normalizations.
To ask an integral question, mark the lattice on the individual
sectors and the lattice on the unnormalized characters. Write
$\zeta_g=e^{2\pi i/g}$ and $F_g=(\zeta_g^{aj})_{0\le a,j<g}$.
These are free lattices over $\mathbb Z[\zeta_g]$.
For the unnormalized sector lift $A_{g,r}=\sqrt r L_{g,r}$
and the label inclusion $i_r|j\rangle=|rj\rangle$,

$$
F_{rg}i_r=A_{g,r}F_g,\qquad F_g^*F_g=gI_g .
$$

Take compatible roots $\zeta_{rg}^r=\zeta_g$. The column inclusion is
split over the integers. The sector lift is also split if one can
select a single preimage on each fibre. A retraction invariant under
permutations by the deck group must instead use $1/r$ on every
preimage. The [graded transfer calculation](graded-defect.md#the-arithmetic-cost-of-keeping-a-marked-sector)
quantifies this further for exterior powers.

For completeness the diagonal invariant factors of $F_g$ are, up to units,

$$
D_0=1,\qquad D_j=\prod_{k=1}^j(1-\zeta_g^k)\qquad (1\le j<g).
$$

This factorization is known. See
[Künzer and Weber, Corollary 3.12 and Proposition 3.15](https://arxiv.org/pdf/math/0103125#page=20)
and [Ophir and de Shalit, Proposition 5(ii)](https://arxiv.org/pdf/1607.03670#page=8).
Replace the power basis by the monic polynomials
$\prod_{i<j}(t-\zeta_g^i)$. In the triangular evaluation matrix the
entry in row $a\ge j$ divided by its diagonal entry is the Gaussian
binomial $\prod_{i=0}^{j-1}(1-\zeta_g^{a-i})/(1-\zeta_g^{j-i})$.
It is integral by the polynomial Pascal recursion. The resulting
unipotent matrix and the basis change are invertible integrally. The
diagonal entries are the displayed products times units, and each
divides the next.

At a prime ideal over $p$, set $t=g/p^{v_p(g)}$. The reduction of
$\zeta_g$ has order $t$. Indeed the $p$-power part reduces to one
and the roots of $X^t-1$ remain distinct by separability. Thus
exactly $D_0,\dots,D_{t-1}$ are local units. Apply the
[two-site rule](winding-and-restriction.md#the-ladder-and-its-two-site-measurements)
at distance $w>0$ with $|p|_v=p^{-1}$ and $\lambda>0$.
The logarithmic local value at inverse dilation $s>0$ is

$$
L_{p,s}(F_g)=w\log\sum_{j=0}^{g-1}|D_j|_v^{\lambda s/w},\qquad
\lim_{s\to\infty}\big(w\log g-L_{p,s}(F_g)\big)
      =w\,v_p(g)\log p .                                         \tag{5}
$$

This uses the finite-place block law of
[Eto, Definition 5.12 and Lemma 5.14](https://arxiv.org/pdf/2612.39031v1#page=31).
The result holds per independent tensor copy. For example $g=6$
gives residue ranks three at two, two at three and six elsewhere.
For $g=1$ the loss is zero at all places. The unitary normalization
by $1/\sqrt g$ changes the scalar valuation, so the two marked
lattices are indispensable to (5).

There is an exact refinement law even at finite $s$. If $g=t p^a$
with $p\nmid t$, only the factors with $t\mid k$ in $D_j$ have
nonzero valuation. At $k=t b$ the factor is $1-\zeta_{p^a}^b$.
Thus every valuation for $F_{p^a}$ occurs $t$ times and
$L_{p,s}(F_g)=w\log t+L_{p,s}(F_{p^a})$. In particular the loss in
(5) before the limit is unchanged under $g\mapsto rg$ if $p\nmid r$.
For primes dividing $r$ the limiting extra loss is $w v_p(r)\log p$.

The same $g$ has now been obtained from a pair of angular windings,
a graded defect, the marked interacting soliton coefficients and
the sector character table. This identifies a common **index with
specified maps**. The grading, the choice of lifted boundary sectors,
and the coupling of the gauge character to a field target are inputs.
Ordinary open tensor values alone cannot specify those choices.
