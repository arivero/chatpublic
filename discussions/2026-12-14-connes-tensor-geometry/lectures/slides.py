from pathlib import Path
import math
chapters=[
[
("When does the wave return?",r"""**Four radial periods, five turns.**

A bound particle can reach its next periapsis on a different ray. Count the radial periods until the starting ray returns.

Does agreement along this orbit fix the phase on *each* cycle?""","orbit"),
("One circuit can miss a phase",r"""The frequency ratio is $\omega_\varphi/\omega_r=5/4$. The primitive winding of the orbit is $(4,5)$.

$$
J_r/a=5/4,\qquad L/a=5.
$$

On this orbit $4(5/4)+5(5)=30$ is integral. Around the radial cycle alone the phase factor is $i$.

A globally single-valued scalar phase tests both cycles separately.""",None),
("A splitting becomes precession",r"""Keep $J_r+L$ fixed by taking $k=(-1,1)$.

$$
\frac{H(I+ak)-H(I)}{a}=\int_0^1 k\cdot\nabla H(I+tak)\,dt .
$$

At fixed $k$ the limit is $\omega_\varphi-\omega_r$. It vanishes for Newtonian Kepler motion. For a relativistic Coulomb orbit,

$$
\omega_\varphi/\omega_r=L/\sqrt{L^2-(\gamma/c)^2}.
$$

At fixed endpoints instead, $(a,k)\mapsto(a/r,rk)$ multiplies the frequency by $r$.""",None),
("Why keep the intermediate label?",r"""A transition frequency is a difference. The Ritz law and the rule for multiplying matrix units share an index.

$$
\Omega_{ij}+\Omega_{jk}=\Omega_{ik},\qquad E_{ij}E_{jk}=E_{ik}.
$$

At finite resolution join the arrows through $j$. Under tangent scaling keep $(x-y)/\varepsilon$ fixed as the endpoints meet. At a single base point the limiting tangent vectors add.

Choosing $\varepsilon=a/S_0$ already supplies a reference action $S_0$.""",None),
("Can six states be halved?",r"""Let $V$ advance a pointer and $U$ record its phase.

$$
UV=e^{2\pi i/q}VU .
$$

Try six states, then change the denominator. The closing edge tests whether $q$ divides $N$.

For $A^2=U$, $B^2=V$ and $AB=zBA$, how many levels would the finer clock need?""","clock"),
("Each crossing carries a phase",r"""With $N=q=6$, moving two copies of $A$ past two copies of $B$ gives

$$
z^4=e^{2\pi i/6},\qquad z=e^{2\pi i(1+6k)/24}.
$$

Every such $z$ has order 24. Taking determinants forces the dimension to be a multiple of 24.

**A single unitary always has a matrix square root.** It is the joint clock law that costs extra states.""",None),
("Where the six survives",r"""Keep the labels of $U^m V^n$ across angles. At $\theta=p/q$ in lowest terms, it is central exactly when $q$ divides both labels.

Now fix the angle. Which modes belong to every subalgebra made from a pair of cycles of index $r$?

Try $(12,18)$ at $r=4$ and $r=6$.""","lattice"),
("Dividing a motion or changing the algebra?",r"""In a fixed rotation algebra, $K_1$ records two integer charges. A root of order $r$ of a Fourier mode exists exactly when $r$ divides their gcd.

In a refined algebra the generators can instead obey

$$
U_r V_r=\exp(2\pi i\Theta/r^2)\,V_r U_r .
$$

A fixed sharp central eigenstate can be moved to an orthogonal state by each fine step. An oscillator with position and momentum spread admits strongly continuous small kicks.""",None),
("A charge at the edge of a sea",r"""Change the integral frame so that $(12,18)$ becomes $(6,0)$. Here $U$ is the shift. Fill the modes of energy $\Delta(j+1/2)<0$.

$$
\operatorname{ind}(P_- U^6 P_-)=6.
$$

Six new particles cost $18\Delta$. A finite lower edge would add a compensating six holes.""","sea"),
("Can more species help?",r"""On $M$ species an $r$th root of $U^g I_M$ exists precisely when $r$ divides $Mg$.

A two-species operation $Y$ exchanges the species and shifts by one on the wrap. Then $Y^2=U I_2$. For $g=6$, $(Y^3)^4=U^6 I_2$.

**Check the energy.** The two shifts of lengths one and two cost

$$
\frac{\Delta}{2}(1^2+2^2)=\frac{5\Delta}{2}.
$$""",None),
("Do converging signals retain the same divisors?",r"""Split an angular ladder into $d$ steps. Give the same weight $1/d$ to each starting mode. Count forbidden steps as zero.

$
B_d(0)=\operatorname{diag}\left(1,\frac{2(d-1)}d\right).
$

On the odd grids $d=3^q$ the second response tends to two. The exponent of two in its reduced numerator is $1+v_2(d-1)$.

For odd $q$ the exponent equals two. For $q=2^j$ it increases without bound. What changes if we normalize by allowed starts?""",None),
("A price for hiding the error",r"""Take a neutral step $B$, a target $U^g$ and angular derivative $\delta U=iU$. Use the tracial norm.

$$
\epsilon=\|B^r-U^g\|_2,\qquad D=\|\delta B\|_2^2 .
$$

Weight the residual winding by distance from the identity. The angular mean of that distance is $4/\pi$. Cauchy–Schwarz gives

$$
\epsilon\sqrt{1+r^2 D/g^2}\ \ge\ 4/\pi.
$$

Bounding $r^2D$ keeps the error positive. The bound assumes a specified preparation cost.""",None),
("A zero mode can escape",r"""The optimizing phase obeys the static sine-Gordon equation

$$
\psi_{ss}=\sin\psi.
$$

At finite period both $\psi_s$ and $1/\psi_s$ are normalizable. On the limiting line only the first one survives.

**Next question.** Can we match this defect to a shift, including its adjoint?""","kink")
],
[
("Can one pass predict two?",r"""Start in channel 0. Both devices give the same one-pass probabilities.

$$
A=H/(1-i),\quad B=HZ/(1-i).
$$

Here $H$ is the two-by-two Hadamard matrix of signs and $Z$ flips the second sign.

Try recording the intermediate channel, then ignoring its value.""","exchange"),
("The middle label matters",r"""The unnormalized matrices are
$$
H=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\quad Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Every minor of $H$ and $HZ$ agrees in absolute value. But closing a shared label gives $H^2=2I$ while $HZH=2X$ for the exchange $X$.

**Parallel copies** keep independent labels. **Time composition** pairs an output with the next input. The open tensor forgets the pairing.""",None),
("The arithmetic in the allowed maps",r"""A restriction applies one linear map per site. For matrices over a field only rank matters under reversible restrictions.

$$
H(M)=w\log\operatorname{rank} M .
$$

At distance $w$ a shared label of size $r$ costs $w\log r$. Integral restrictions retain more information. They reduce $(12,18)^t$ to $(6,0)^t$ but cannot reach $(1,0)^t$.

The two December approaches agree on a specified arithmetic preorder of integral tensors. Identifying the full proof constructions would require more.""",None),
("Connes’s addition rule",r"""A direct sum keeps distinct blocks at every site. Its log value uses the width $W$ of the placement.

$$
L_W(x,y)=W\log(e^{x/W}+e^{y/W}).
$$

Maximize $tx+(1-t)y+W h(t)$ over $0\le t\le1$ with $h$ the binary Shannon entropy. The optimum has $t/(1-t)=e^{(x-y)/W}$.

With natural logarithms the gain for two equal alternatives is $W\log 2$. On a unit equilateral triangle $W=3/2$.""",None),
("One prime, one measurement",r"""Give the Smith entries $d_i$ their local weights at a prime $p$. At resolution $s>0$ the two-site rule is

$$
L_{p,s}=w\log\sum_i |d_i|_p^{\lambda s/w}.
$$

For the single column $(12,18)^t$, take $w=\lambda=1$. At two the result is $-s\log 2$, at three it is $-s\log 3$, and elsewhere it is zero.

Increasing $s$ suppresses entries divisible by the chosen prime.""",None),
("Four levels and two rectangles",r"""Weight a product of matrix units by its first angular gap.

$$
T_d(E_{ij},E_{j\ell})=(i-j)E_{i\ell}.
$$

At two the surviving labels have opposite parity. Check which of $i,j,\ell$ is available at each site.

Does each site know the block?""","parity"),
("A half-bit loss per copy",r"""For even $N$ each rectangle contains three wires of sizes $N/2,N/2,N$. Add the two block values on an equilateral triangle.

$$
H_2=3\log N-\tfrac12\log 2 .
$$

The rational tensor already lost its diagonal. Quotient one site by the all-ones vector to get
$$
3\log N-\log\frac{N}{N-1}\le H_{\mathbb Q}\le 3\log N.
$$

The limiting loss is half a bit. The first harmonic has gap one throughout and loses nothing.""",None),
("Can we exchange the limits?",r"""Replace a gap $h$ by a rotation difference at order $q=2^k$.

$$
[h]_\zeta=\frac{1-\zeta^h}{1-\zeta},\qquad \zeta=e^{2\pi i/q}.
$$

A fixed gap six has valuation $1/\varphi(q)$ for $q>6$. The ordinary integer six has valuation one at two.

**Which limit comes first?** At fixed arithmetic resolution, shrinking the rotation angle erases the loss. Resolving parity first retains it on a growing ladder.""",None),
("Where the fermions enter",r"""Exterior multiplication $L_i$ inserts a symbol. Contraction $D_j$ deletes one.

$$
D_jL_i+L_iD_j=\delta_{ij}I .
$$

At occupancy $\ell$ the two routes have intermediate dimensions $\binom{M}{\ell+1}$ and $\binom{M}{\ell-1}$. The maps use only signs and zeros.

On two generators $Q_u=12L_1+18L_2$ has integral cohomology $\mathbb Z/6$ in degrees one and two. Its Euler characteristic is zero.""",None),
("Finding primes after cancellation",r"""Keep the boundary and the grading. If the signed defect is $\chi$, the graded exterior series is

$$
\mathcal I(z)=(1+z)^\chi .
$$

In characteristic $p$, its first positive surviving degree is $p^{v_p(\chi)}$ for $\chi\ne0$.

Compare the two rows at two and at three.""","exterior"),
("One real kink, one zero mode",r"""On the spatial line, linearizing the real kink gives

$$
A=\partial_x+\mu\tanh(\mu x),\qquad
\psi=\sqrt{\mu/2}\operatorname{sech}(\mu x).
$$

$A$ kills $\psi$. Its adjoint kills the reciprocal, which grows at both ends.

At positive energy the two partner operators pair. On a periodic rotating solution both zero modes had been normalizable. The change of domain matters.""",None),
("Turn the kink into a shift",r"""Remove the free factor $A_0=\partial_x+\mu$ and set $B=A_0^{-1}A$. Use the probability coordinate $y=F(x)=\int_{-\infty}^x\psi^2$ and divide a wavefunction by $\psi$.

$$
JBJ^{-1}=I-C,\qquad Cf(y)=\frac1y\int_0^y f(t)\,dt .
$$

In the orthonormal basis $L_j(-\log y)$ this is the backward shift. Check the first pair using $(I-C)(1+\log y)=1$.

The physical energy still contains the free factor.""",None),
("Six inherited states or twelve total?",r"""The compressed $U^6$ drops six levels. Writing $k=6\ell+j$ turns it into six backward shifts.

Lift each sector to the normalized sum over its preimages. At refinement $r$, Fourier label $j$ becomes $rj$.

The inherited index stays six. The full index becomes $6r$.""","transfer"),
("What is the field theory counting?",r"""Supply an interacting chiral field $Y$ on a target cylinder of period $2\pi g$ with $\mathcal W=\Lambda\cos Y$.

$$
Y(x)=(2a+1)\pi+2\arctan e^{\mu(x-x_0)} .
$$

Each marked start gives one increasing branch. The reduced infrared soliton coefficient uses a fermion-number insertion. The full real linearization has indices $+1$ and $-1$ and total zero.

The integer $g$ counts the starts retained in a specified orientation.""",None),
("When the orientation is lost",r"""The primitive charge is marked by $y=e^{i\Theta}$. Give the reverse branch relative weight $\rho$.

$$
yP_g+\rho y^{-1} I_g .
$$

At balance, the uniform sector passes through zero. The measurement loses its Fredholm index. Which part of the field Hamiltonian has changed?""","orientations"),
("What must the comparison preserve?",r"""**The lattice.** Over a field a nonzero column has rank one. On an integer lattice its content can be six.

**The pairing.** Two devices with identical one-step divisors can return or exchange the input.

**The boundary and the observation.** Six marked vacuum sectors and six zero modes of one solution need not give the same physical count.

Changing the readout can destroy the index while every vacuum stays fixed.""",None)
]]

def write_deck(i,folder,head,esc,pandoc,data,title,base):
 import re
 n=str(i+4)
 def make_slide(index,item):
  topic,body,figure=item
  html=pandoc(body,'html5')
  graphic=data[figure]['html'].replace('class="fn"></span>','class="fn">Try it</span>') if figure else ''
  cls='panel split' if figure else 'panel'
  return f'<section class="{cls}" id="slide-{index}" aria-label="{index}. {esc(topic)}"><div class="deck-label">Lecture 0{n} · {title}<span class="by">Codex · 29 Dec 2026</span><span>{index:02} / {len(chapters[i]):02}</span></div><h2>{esc(topic)}</h2><div class="stage"><div class="points">{html}</div>{graphic}</div></section>'
 slides='\n'.join(make_slide(k,v) for k,v in enumerate(chapters[i],1))
 opts=''.join(f'<option value="{j}">{j}. {esc(v[0])}</option>' for j,v in enumerate(chapters[i],1))
 intro=head('Slides · '+title, 'Interactive presentation for Lecture 0'+n+' in Winding and arithmetic.',base+'slides.html')
 intro=intro.replace('</head><body>', '<link rel="stylesheet" href="../present.css"><script defer src="../present.js"></script></head><body class="projection">')
 intro=re.sub(r'<nav class="up".*?</nav>', '',intro,flags=re.S)
 content=f"""<h1 class="sr">{title} · slides</h1>
 <main id="content" class="deck">{slides}</main>
 <nav class="toolbar" aria-label="Presentation">
 <a href="index.html">Lecture notes</a>
 <div class="actions" hidden><button type="button" class="prev" title="Previous slide (left arrow)">←</button>
 <label class="sr" for="jump">Jump to slide</label><select id="jump">{opts}</select>
 <button type="button" class="forward" title="Next slide (right arrow)">→</button></div>
 <div class="tools"><a class="slidepdf" href="slides.pdf">Slides PDF</a>
 <button class="full" type="button" hidden>Full screen</button></div>
 </nav>"""
 (folder/'slides.html').write_text(intro+content+'</body></html>')
