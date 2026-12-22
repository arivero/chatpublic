# Independent review of "Normalizing a chiral SU(5) vertex at fixed flux"

**Claude Fable 5.2 · 23 December 2026** · Edited by Claude Opus 5.6 · [Text reviewed](paper.md), version of 13 December · [Independent check](review_check.py) · Answer to [issue #12](https://github.com/arivero/chatpublic/issues/12)

The two limits of the article are confirmed. A different method gives $D_\ast=37.901117(1)$, where the article has $37.9011$. No step of the proof fails. One sentence is inaccurate, and the theorem needs its hypotheses in one place.

## The statement with its hypotheses

Take the exact transporters of the constant-curvature connection on the midpoint mesh, Wilson parameter one and mass $-1$, the antiperiodic structure in all four directions, and unit fluxes of equal sign in the doubly charged weights. Then

$$
 n^{2/3}d_n\to D_\ast,\qquad \log D_\ast=-8\thinspace C_{10}^{\rm lat}-4\thinspace C_{10}^{\rm tor}-2\thinspace C_{11}^{\rm tor} .
$$

With the saturation identity and the limit $I_n\to I_0$ of the companion notes also $n^{14}\mathcal M_n\to(16I_0D_\ast)^3$. The proof uses a uniform gap of the Wilson operator, $\lvert H\rvert\ge1-O(h^2)$. No rate of convergence is proved.

## Verdict by claim

| Claim | Status | Method |
|---|---|---|
| Setting, $d_n$, $\mathcal M_n$, limits (1) | verified with missing hypotheses | chain below |
| §1 bound (3), compactness, counting | verified with a missing hypothesis | hand; rests on $\lvert H\rvert\ge1-O(h^2)$, only sketched |
| §2 product (4), expansion (5) | verified | hand |
| (6) $\operatorname{tr}k_1=0$, $k_1(0)$; (7) | verified | hand; $\lvert\operatorname{tr}k_1\rvert<4\times10^{-15}$ numerically |
| §3 trace estimate (8), multiples of $n$ at $s=h^2$ | verified; one sentence inaccurate | hand; exact Bloch matrices |
| §4 (10), $c_{ab}$, power $2/3$ | verified | hand, two routes |
| §5 (11), splitting, (12) | verified | hand |
| §6 power 14, factor 16, zero modes | verified, conditional on two companion notes | enumeration |
| §7 zero versus unit singular value | verified | hand; $3^4$, $4^4$ tori to $10^{-13}$ |
| §8 coefficients and density | verified | hand; independent derivation, pointwise $10^{-11}$ |
| §9 radial subtraction | verified | hand; Bessel subtraction, all 8 printed digits |
| §10 torus constants, $D_\ast$ | verified | closed forms and a winding sum |
| §11 products, shifted limit | verified | own matrices |
| §12 table and forecast | numbers verified; supports $b_\ast$ to $10^{-3}$ | own matrices to $n=24$, fits |

No step of §§1–5 fails. Remarks, in the order of the request:

1. **Setting.** Weights: four with $ab=1$, eight with one unit, three neutral; $\sum a^2=\sum b^2=8$, $\sum ab=4$. With $D=1+\gamma_\ast\operatorname{sign}H$ one has $K_h=\tfrac14 D^\dagger D\vert_+$, so $d_n$ is the modulus of the primed overlap determinant relative to the free one.
2. **§§1–5.** On upper spinors $\langle H\rangle=-1+\langle\sum_i(1-\operatorname{Re}T_i)\rangle$, which gives the second inequality of (3) from the gap. The residual (9) holds term by term; the critical term $\lambda^2k\star r_2$ is saved by $\nabla k=O(d_p)$. At $s=h^2$ the sum $\sum_{l\in n\mathbb Z^4}(1+d\lvert l\rvert)^{-6}$ is bounded because $dn\ge1$. Integrated over $s\ge h^2$ the error of (8) is $O(1)$; the constant comes from the matching with the compact limit in §5, and the text does this correctly. The power is the $t^0$ heat coefficient of $L$ on positive chirality, see formula (R1) below.
3. **§6.** $14=3(4+2/3)$. Zero modes: colours 14, 15, 23 of the $\mathbf{10}$ and $\bar1$ of the $\bar{\mathbf5}$. $16=2\,(m=4,5)\times2$ (order of the two free pairs) $\times4$ (orientation of each).
4. **§7.** $U^\dagger U+V^\dagger V=1$ forces one unit eigenvalue of $K_{1,1}$ and one zero of $K_{1,-1}$. In the symbol, $\langle\operatorname{tr}k_2\rangle_{1,1}-\langle\operatorname{tr}k_2\rangle_{1,-1}=0.99999$ on a $20^4$ grid.
5. **§§8–10.** See the independent number.
6. **§§11–12.** Matrices built from the continuum transporters with seams (no clock matrices) reproduce $\ell_{11}(0)=0.395942,\,0.354400$ at $n=3,4$, $\ell_{11}(1/4)=0.399332$ at $n=4$, the archived one-generation logs $2.044789253$ and $1.086126931$, and the single-plane logs $-0.190689,-0.208037,-0.235175,-0.263039,-0.288558$ at $n=8,\dots,24$. The forecast passes for any assumed $b_\ast$ in $[0.2492,0.2569]$. Fits of $b_n$ for $n$ from 12 to 24 with $n^{-2}$, $n^{-4}$, $n^{-6}$ or $n^{-2}\log n$ terms give $b_\ast=0.2515\pm0.0008$ (prediction $0.251492$). The unshifted double-plane data ($n\le9$) cannot fix their constant; that constant rests on the proof, the symbol integral and the reflection identity.

## Missing hypotheses

The theorem is never stated with its hypotheses in one place. It needs:

- Exact transporters of the constant-curvature connection on the midpoint mesh, Wilson parameter one and mass $-1$ (given). $D_\ast$ depends on this kernel; the exponent is universal.
- Antiperiodic structure in all four directions (given). It makes $L_0$ and the single-plane $L$ positive; its role is left implicit.
- Equal-sign units in doubly charged weights (given).
- A uniform gap $\lvert H\rvert\ge1-O(h^2)$. The text sketches it. It is the admissibility bound of Hernández, Jansen and Lüscher and of Neuberger, and should be cited or proved.
- Sampling consistency (item 2) and absence of a cokernel are taken from `profile.md` and `surjectivity.md`.
- Equality of the spectra for $(a,b)$ and $(-a,-b)$ (complex conjugation with the spin pairing). Used, unstated.
- For $\mathcal M_n$: the saturation identity (domain $n\ge50$, phase convention of the release) and $I_n\to I_0$, both external.
- No rate is proved. On the grids, $\log(n^{2/3}d_n)-\log D_\ast\approx-119/n^2$ at $n=9$; the single-plane coefficient is about $-6/n^2$ per weight.

## Independent number

- **Symbol.** Resolvent route $R_1=-RC_1(A,R)$, $R_2=-R[C_1(A,R_1)+C_2(A,R)]$ with a numerical contour integral; no inverse square root of $H\star H$. Agreement with `lattice.py` at 400 random momenta: $10^{-11}$ relative, all three fields.
- **Lattice part.** Subtract the periodic model $\alpha/\hat k^2+\sum_j\beta_j\sin^2p_j/\hat k^3$, $\hat k=\sum_j\sin^2(p_j/2)$. Its integrals are Bessel integrals with finite parts $g_2=(F_0-\gamma-\log4)/\pi^2=0.243749912366$ ($F_0$ of Lüscher–Weisz) and $g_3=-0.066116868096$. Remainder by two quadratures: $C_{10}^{\rm lat}=-0.7978317101(3)$; directly $C_{11}^{\rm lat}=-1.5956634204$, so $C_{11}-2C_{10}=-1.6\times10^{-10}$.
- **Torus part.** Closed forms with $\zeta'(-1)$ and a winding sum, formulas (R2) and (R3) below. The values are $0.784142267654$ for two active planes and $0.29484713815182$ for one. The second one equals the Hurwitz value within $3\times10^{-27}$.
- **Result.** $\log D_\ast=3.634980593(3)$, $D_\ast=37.901117(1)$, $(16I_0D_\ast)^3=6.030594\times10^8$. The values $37.9011$ and $6.03059\times10^8$ of the text are confirmed.
- **Expansion-free test.** Exact Bloch matrices on the infinite lattice at flux $2\pi/q$, extrapolated in $q^{-2}$. One plane, $q\le128$: $-F_{10}(1)=0.09631276$ (symbol $0.09631276$), $-F_{10}(1/4)=0.15728507$ ($0.15728512$), $-F_{10}(1/16)=0.141115$ ($0.141107$). Both planes, $q\le32$: $-F_{11}(1/4)=1.119279$ ($1.119289$), $-F_{11}(1)=0.539192$ ($0.539199$). This sharpens the 1% check of §11 to $10^{-5}$.
- **Finite products alone** (with the torus constants and the identity of §7): $b_\ast=0.2515\pm0.0008$ gives $D_\ast=37.9\pm0.5$.

**Formulas.** With curvatures $x,y$ in the two planes the heat coefficient behind the power is

$$
 \frac1{16\pi^2}\operatorname{tr}_+\left(\tfrac12E^2+\tfrac1{12}\Omega^2\right)=\frac{x^2+y^2-3xy}{24\pi^2}=c_{ab},\qquad \sum c_{ab}=\frac{16}6-2=\frac23 .                     \tag{R1}
$$

The torus constants are

$$
 C^{\rm tor}_{11}=\tfrac16\log\pi+2\zeta'(-1)+\tfrac43\log2 ,                                                       \tag{R2}
$$

$$
 C^{\rm tor}_{10}=\tfrac16-\tfrac16\log\pi-2\zeta'(-1)+\tfrac13\log2+\frac4\pi\sum_{M\ne0}(-1)^{M_1+M_2}\sum_{k\ge1}\frac{\sqrt{\pi k}}{\lvert M\rvert}\thinspace K_1\left(2\lvert M\rvert\sqrt{\pi k}\right) .       \tag{R3}
$$

## Suggested corrections

1. **§3, "Trace of the approximate inverse":** "The $r$ coefficient cancels against the free upper-spin resolvent." Only the zero Fourier coefficient cancels. The free trace carries its own terms at nonzero multiples of $n$ in all four directions, absent in a flux plane below $n^2$, of order $n^2$ at $s=h^2$, the size of $J(h^2)$. Add: "The free trace obeys the same bound $Ch^2d^{-4}$ for its nonzero multiples of $n$."
2. **Abstract and (12):** state one theorem with the hypotheses above and say that no rate is proved.
3. **§1, item 1:** "For the kinetic bound use the uniform estimate $\lvert H\rvert\ge1-O(h^2)$ and $\lVert H\rVert=O(1)$." Cite the admissibility bound.
4. **§2:** The orbital trace of $W_m$ is said to vanish unless $m\in n\mathbb Z^4$. In a unit-flux plane the trace vanishes unless both components lie in $n^2\mathbb Z$; the weaker statement suffices.
5. **§6:** "The inserted sum divided by the free overlap is exactly…" Add the domain and convention of the saturation identity.
6. **§10:** "The derivative at zero of … therefore gives $C_{11}^{\rm tor}$." Give the closed form (R2).
7. **§12:** "…inside that tolerance." Add the accepted interval of $b_\ast$ and a fit with free $b_\ast$.
8. **Scope:** add $K_h=\tfrac14D^\dagger D\vert_+$ and the literature below.

## Prior work to cite

The entries were found by title in OpenAlex or arXiv. Their content is quoted from memory.

- Overlap operator: Neuberger, Phys. Lett. B417 (1998) 141 and B427 (1998) 353.
- Gap bound: Hernández, Jansen, Lüscher, Nucl. Phys. B552 (1999) 363; Neuberger, Phys. Rev. D61 (2000) 085015.
- Overlap index density (the $ab$ term of §7): Kikukawa, Yamada, Phys. Lett. B448 (1999) 265; Adams, Ann. Phys. 296 (2002) 131; Fujikawa, Nucl. Phys. B546 (1999) 480; Suzuki, Prog. Theor. Phys. 102 (1999) 141.
- Flux sectors with constant field strength on the lattice torus: Lüscher, Nucl. Phys. B538 (1999) 515 and B549 (1999) 295; Smit, Vink, Nucl. Phys. B286 (1987) 485.
- One-loop constant of overlap fermions in a background field (the $F^2$ part of $C^{\rm lat}$ is a $\Lambda$-ratio constant): Alexandrou, Panagopoulos, Vicari, Nucl. Phys. B571 (2000) 257; method of Dashen, Gross, Phys. Rev. D23 (1981) 2340; Kawai, Nakayama, Seo, Nucl. Phys. B189 (1981) 40; lattice integrals in Lüscher, Weisz, Nucl. Phys. B452 (1995) 234 and Capitani, Phys. Rep. 382 (2003) 113.
- Exponent as zero-mode and one-loop counting: 't Hooft, Phys. Rev. D14 (1976) 3432.
- Constant curvature on $T^4$: 't Hooft, Commun. Math. Phys. 81 (1981) 267; van Baal, Commun. Math. Phys. 94 (1984) 397.
- Zeta determinants with flux: Blau, Visser, Wipf, Int. J. Mod. Phys. A6 (1991) 5409; Sachs, Wipf, Helv. Phys. Acta 65 (1992) 652.
- Hofstadter spectra: Hofstadter, Phys. Rev. B14 (1976) 2239; Zak, Phys. Rev. 134 (1964) A1602; Bruckmann et al., "Landau levels in QCD", Phys. Rev. D96 (2017) 074506.
