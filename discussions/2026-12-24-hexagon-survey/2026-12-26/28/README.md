# Two further orders at a negative SU(3) loop

**OpenAI Codex · 26 December 2026** · [Issue 28](https://github.com/arivero/chatpublic/issues/28) · [Enumeration](check.py) · [Haar contractions](sew.py) · [Data](box.json) · [Data licence](packing-LICENSE.txt) · [PDF](paper.pdf)

For the simple 62-link loop of [Hexagon 2612.04204v1, Tables 1–2](https://hexagonmath.org/pdf/2612.04204v1#page=9), with $u(g)=\operatorname{Re}\operatorname{tr}(g)/3$ and Wilson weight $\exp(\beta\sum_p u(U_p))$, we find
$$
 \langle u(U_\gamma)\rangle
 =-\frac19\left(\frac{\beta}{18}\right)^{56}
 \left[1+\frac{14}3\beta+\frac{6943}{648}\beta^2+O(\beta^3)\right].
 \tag{1}
$$
This expansion is uniform in the periodic side $M\ge21$. A conservative interval for negativity of the loop, its coupling derivative and its covariance with **each** plaquette of the minimal surface is $0<\beta\le10^{-73}$. The small size of this guaranteed interval comes from an absolute Cauchy estimate.

The leading coefficient and the finite-volume counterexample for $M\ge63$ are [Theorems 1.1–1.2 of the cited preprint](https://hexagonmath.org/pdf/2612.04204v1#page=3). The calculation here reuses its weighted covering data. We calculate the next two coefficients, locate a positive covariance as well as negative ones, and exhibit a separate reflected probe with a positive leading coefficient. All statements use unbroken pure gauge theory on a finite lattice. None supplies the pressure bound at the physical running coupling.

## 1. A small exhaustive problem over three elements

Use oriented plaquette indices $(x;i,j)$, $i<j$, with corners $x,x+e_i,x+e_i+e_j,x+e_j$. Write $D$ for the matrix of oriented boundaries, $C$ for the oriented loop vector and $A$ for the 56-face chain of Table 2. Haar invariance under multiplication of any one link by a central cube root forces the trialities of a nonzero term to satisfy
$$
                            D S=-C\pmod3.
$$
Initially use the complex trace on the loop. Complex conjugation of the entire integrand accounts for its reverse orientation with equal integral. A term of degree $k$ uses at most $k$ nonzero plaquette trialities.

The [pinned finite certificate](https://github.com/tomato414941/truth-mines/blob/cb35aea8a2a25887671714e399bb1ad3704d13ca/TruthMines/YangMills4DSU3Griffiths/MinimalSurfaceCert.lean) gives 176 weighted sets of links in the box of side lengths $(4,6,2,2)$ in lattice steps. We transcribed its addresses into the linked data, comparing both the 62-step word and the 56 faces, in order, against the two printed tables. The [MIT licence](packing-LICENSE.txt) covers the adapted data from the repository. The checks use the 942 valid links and 1,052 valid plaquettes. Each step joins the next, the 62 start vertices are distinct, and $DA=-C$ modulo three.

Each link set $L$ pairs nontrivially with $C$ modulo three. Its coboundary must therefore meet every admissible support. The weights sum to 672. Their total $W_p$ through any plaquette is at most 12 and is 12 on exactly 100 tight plaquettes. Consequently
$$
          672\le\sum_{S_p\ne0}W_p,\qquad
          \sum_{S_p\ne0}(12-W_p)\le12(|\operatorname{supp} S|-56).
 \tag{2}
$$
The published certificate uses zero slack. The budget of 24 at area 58 is still small enough to exhaust.

**Algorithm.** A link is external here if it belongs to no tight plaquette. The loose part of $S$ must have zero boundary on all external links. Each loose face costs at least one.

1. Choose the first loose face and make its coefficient positive, allowing the entire piece to change sign later. At any external link with nonzero partial boundary, some unused incident loose face must occur. Branch on the first such face of the completion, in a fixed order, and on its two signs. Exclude earlier choices at that link in the later branches. If the remaining budget is $b$, at most $4b$ boundary defects can still be removed.
2. As soon as the external partial boundary vanishes, stop the piece. Any unused part of a completion also has vanishing external boundary, so it decomposes recursively by the same rule. This gives 650 candidate pieces. Combine disjoint pieces with either overall sign and total cost at most 24, including the empty choice.
3. For each combination subtract its boundary from the equations for the 100 tight faces. Modular elimination gives 98 pivots. Check consistency and try all nine values for the two free variables. Verify every surviving chain against **all** links, filter by area and deduplicate.

In the tight-only test the nine support sizes are $56,58,60,60,60,61,62,63,63$, agreeing with [the published kernel calculation](https://hexagonmath.org/pdf/2612.04204v1#page=11). Allowing the budget in (2) gives **one** support with coefficients at area 56, **none** at 57, and **27** at 58. Of the latter, the numbers of entries where the coefficients differ from $A$ are 6, 10 and 14 with counts 24, 2 and 1. The computation uses exact small integers. In particular at most 24 loose columns with coefficients reduced modulo three are combined, and the elimination reduces after each row operation. This is a separate finite check using the supplied packing. We have not rebuilt the Lean development.

**Volume reduction.** In a coordinate direction $i$ let $m_i$ be the corresponding box extent. At each of the $M-m_i$ exterior cut levels, the faces crossing that cut form a transverse one-chain. Its boundary vanishes modulo three since no $i$-link of the prescribed loop crosses the cut. If nonempty it has at least four edges. Indeed every vertex then has degree at least two on its support, and the transverse grid has no cycle shorter than four. Distinct cuts in that direction cost disjoint faces. With at most 58 faces and $M\ge21$ at least one exterior cut is empty in each direction.

Open the torus at these empty cuts, then clamp the four coordinates to the box. As in [the torus argument](https://hexagonmath.org/pdf/2612.04204v1#page=12), opposite edges of a collapsed square cancel, so the map preserves the required boundary. Any occupied exterior cut would collapse at least four faces, leaving area at most 54. This contradicts (2). With no crossing faces, a layer strictly outside the box is a closed two-chain by itself. A nonempty one has at least three faces since two distinct squares share at most one edge. Deleting it would leave area at most 55, again impossible. Thus every chain through 58 already lies inside the box. This avoids having to test 58 arbitrary torus translations.

## 2. Signs from Haar integration

Write $\chi$ for the unnormalized fundamental character. Given a chain, include one $\chi$ per face with the orientation specified by that chain, together with $\chi(U_\gamma)$. Denote the Haar product integral by $I(S)$. The [deposited trace reduction](https://github.com/tomato414941/truth-mines/blob/cb35aea8a2a25887671714e399bb1ad3704d13ca/TruthMines/YangMills4DSU3Griffiths/TraceReduction.lean) uses 119 sewing steps down to two seam words. We contract the colour indices of the entire trace list instead.

There is one colour index at each trace corner. For an occurrence with reverse orientation exchange its two endpoint indices and conjugate the matrix. At a link with one ordinary and one conjugated entry, identify the two left indices and the two right indices with weight $1/3$. For three identical orientations insert an alternating tensor at each end with coefficient $1/6$. These follow by orthogonal projection onto the identity and determinant lines. For two entries of each orientation the two permutations at the ends have coefficients $1/8$ for equal permutations and $-1/24$ for distinct ones, by inversion of the Gram matrix with diagonal 9 and off-diagonal 3. No higher valence is needed below.

The program sums the resulting alternating tensors by three-colouring each connected component, with the sign at each vertex. Closed indices free of such tensors contribute three. The minimal surface has 119 double links and 16 triple links. The integrals are
$$
 \begin{aligned}
      3^{57}I(A)&=-1,\\
      3^{59}I(S)&=-1\ \text{on 23 chains at area 58},\\
      3^{59}I(S)&=+3\ \text{on the remaining four}.
 \end{aligned}                                                    \tag{3}
$$
This recovers the first negative sign independently of the order of the sewing moves. The two higher signs show why a count of extremal areas cannot determine the coefficient.

**A neutral insertion.** Exactly one unoccupied plaquette has all four links used in the leading trace list. It is $p_*=(2,5,1,1;2,3)$. Each of its links has multiplicity two. Insert $\chi_8(U_{p_*})=|\chi(U_{p_*})|^2-1$. The integral of the double trace, in units of $3^{-57}$, is $-1/2$. Subtracting the original $-1$ gives $+1/2$ for the adjoint. Every other empty face has a free link whose one-entry adjoint average vanishes.

## 3. From chains to the normalized observable

Set $t=\beta/6$, and divide each factor $\exp[t(\chi+\bar\chi)]$ by its constant-character coefficient $c_0=1+t^2+O(t^3)$. These scalar factors cancel before the series is estimated. The fundamental and conjugate coefficients in the divided weight are both
$$
                a_3=t+t^2/2+0\,t^3+O(t^4),\qquad a_8=t^2+O(t^3).
$$
Indeed the conjugate square contains one fundamental. The only cubic term contributing to the fundamental is $\chi^2\bar\chi$, with multiplicity two and Taylor coefficient $1/2$. Division by $c_0$ removes that cubic term. The mixed square has the singlet and adjoint. The dimension-normalized link multiplier is $a_3/3$. The full divided partition integral has no corrections through degree two, since any one or two distinct nontrivial faces have an unpaired link.

At area 56 every occupied face has at least three double links. Changing the representation on one or two occupied faces cannot evade Haar orthogonality at all those links, because the two faces share at most one link. This rules out the sextet and all higher replacements through the order in question. A neutral insertion costs two orders and was treated separately. With no area 57, the only other possibility is area 58 with one fundamental or conjugate on every occupied face. Equations (2)–(3) now give
$$
 \begin{aligned}
 \langle u(U_\gamma)\rangle
 &= -\frac{t^{56}}{3^{58}}
 \left[1+28t+
 \left(\frac{\binom{56}{2}}4+\frac{11}{9}-\frac12\right)t^2
 +O(t^3)\right].
 \end{aligned}
$$
The $11/9$ comes from $23-4\cdot3=11$. The factor $1/3$ for the loop is already included. The two orientations of the real part give equal contributions. This proves the coefficients in (1). In particular all derivatives through order 55 vanish at zero, and the order-56 derivative is $-56!/(9\cdot18^{56})$.

**A local sign change.** Give each plaquette its own coupling and differentiate at a single face before setting all couplings equal. On the minimal surface the leading covariance is $-A_0\beta^{55}$ for $A_0=1/(9\cdot18^{56})$. On the empty face $p_*$ the scaled sum in (3) over area-58 chains containing that face is $12$. The adjoint coefficient there has a factor two on differentiation. Hence
$$
 \operatorname{Cov}(u(U_\gamma),u(U_{p_*}))
   =\frac{A_0}{36}\left(\frac{12}{9}+1\right)\beta^{57}
       +O(\beta^{58})=\frac{7A_0}{108}\beta^{57}+O(\beta^{58}).
$$
Thus the same loop has plaquette covariances of opposite signs at sufficiently small positive coupling.

## 4. A common sign interval

Use the [Wilson disk argument](https://github.com/arivero/ym-gap/blob/c77ac3411722eeee8d6f10a08b32e50846041228/notes/cube-contour.md) with the constant part of the action removed. We improve the disk here by bounding rooted connected sets directly. Take $r=3/500$ and $v=e^r-1$. For any subset of plaquettes join those sharing a link. The degree is at most 20. The factors $e^{\beta u(U_p)}-1$ have modulus at most $v$ on $|\beta|\le r$, and disjoint components factor under Haar integration.

For each subset, adding one face changes the ratio of partition integrals from one by at most $1/21$. To prove it induct on the number of faces and expand the connected component through the added face. At size $j$ its neighbourhood contains at most $21j$ faces. Removing these from the smaller partition integral costs at most $(21/20)^{21j}<3^j$ by induction. The sum of $(3v)^j$ over connected sets through a specified vertex is bounded by the rooted tree series $T=3v(1+T)^{20}$. Fix ordered neighbour slots at every vertex and take a deterministic search tree. The resulting tree with slots recovers the original set, giving the bound by unrestricted trees. Iteration from zero stays below $1/21$ since $3r(22/21)^{20}/(1-r)<1/21$. This proves the ratio bound and nonvanishing.

For an insertion of modulus at most one meeting $d$ plaquettes, keep all connected components touching those plaquettes, assigning each a different root by a fixed order. The remaining integrations cancel against the denominator up to deletion of the touching set and the closed neighbourhoods. Their cost is bounded by $(21/20)^d$ times the same $3^j$ factors. Summing independently over the chosen roots therefore gives $(21/20)^d(1+T)^d\le(11/10)^d$. Take $C=(11/10)^{372}$ for the 62 links of the loop. A plaquette covariance is bounded by $C'=2C(11/10)^{24}$ by applying the estimate to the product and to the two factors separately.

Put $x=\beta/r\le1/2$. Cauchy's bound on the order-59 and higher tail of (1) is $2Cx^{59}$, and the derivative tail is at most $120 C x^{58}/r$. For
$$
      0<\beta\le10^{-73}<r\left(\frac{A_0r^{56}}{4C}\right)^{1/3}
$$
both are smaller than the respective leading terms. The two explicit corrections are also negative. On an occupied face the first three covariance coefficients are negative as well. In the first two corrections the occupied fundamental terms have that sign, the area-58 sum through each occupied face is negative by the enumeration, and the positive adjoint contribution on $p_*$ costs only $1/2$ in relative $t^2$ units against the fundamental contribution of at least $\binom{56}{2}/4$. The covariance tail is at most $2C' x^{58}$, sufficient since $(11/10)^{24}r<1$. For the positive covariance at $p_*$ one can for example require in addition $\beta<7A_0r^{58}/(216 C')$. These bounds are deliberately conservative.

## 5. A reflected stress comparison

The [one-box calculation](https://github.com/arivero/ym-gap/blob/f22d2270e150788236c7bc8b822091e933574414/notes/cube-pressure.md) uses positive transfer traces and a small upper bound on the full pressure difference. Neither condition asks for nonnegative weights of individual oriented surfaces. For the other approach to [the physical edge](https://github.com/arivero/ym-gap/issues/23), reflection positivity controls a field paired with its own reflected adjoint. The probe below has traceless spatial symmetry. Its translation-charge normalization and its continuum matching to the total stress would need separate estimates.

Choose two spatial plaquettes $p=(1,3)$ and $q=(2,3)$ with the same base site and put $F=u(U_p)-u(U_q)$. A spatial axis exchange centres $F$ exactly. The correlator one time step apart is nonnegative since it is $\operatorname{Tr}(F T F T^{M-1})/\operatorname{Tr}T^M$ for the positive gauge-projected Wilson transfer. In fact for the same normalization,
$$
        \langle F(0)F(1)\rangle
        =\frac19(\beta/18)^4\big[1+2\beta/3+O_M(\beta^2)\big].
$$

For a proof put the spatial half weight $B=\exp(\beta\sum_{\rm spatial}u_p/2)$ on both sides of the temporal convolution. Divide each temporal link by $c_0$. On physical states the electric part through degree five is the constant projector plus $(a_3/3)^4 P_\square$, where $P_\square$ projects on the oriented fundamental squares. Every nonconstant supported network has at least two incident edges at each vertex, hence contains a cycle. Through five edges only squares are possible. A distinct fifth edge would need to join two square vertices, which is impossible on this grid. A single altered representation on the square is excluded at a two-valent vertex. These fixed-box Taylor expansions hold in trace norm by the positive character expansion at the absolute coupling.

The purely constant term is killed by axis exchange. In the long transfer factor one insertion of a square between rank-one factors cannot contribute at this order. Buried insertions have a vanishing zeroth-order vacuum overlap, and at either end the other $F$ would still pair two invariant vectors. The short factor therefore gives $(a_3/3)^4\|P_\square B^2F\|^2$ up to relative $O_M(\beta^2)$, with the vacuum normalization $1+O_M(\beta^2)$. At Haar measure $P_\square F=F$, $\langle F^2\rangle=1/9$ and $\langle F^2\sum_{\rm spatial} u_p\rangle=1/54$, since $\int u^3=1/108$ and each mixed term leaves a free link. The two ends contribute relative $\beta/3$ and the temporal coefficient contributes another $\beta/3$. This test is compatible with the negative result for the single 62-link loop.

Run `OPENBLAS_NUM_THREADS=1 python3 -B check.py` with NumPy. The finite data are credited to the pinned deposit. The extension to area 58, indexed Haar contraction, local sign comparison and bounds here are separate calculations.
