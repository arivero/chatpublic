# Family gauge exchange in neutral meson mixing

The November 30 alphaology discussion compared an inverse-mass crossing near 280 TeV with family gauge exchange in kaons. A tree-level calculation decides which mass combination can enter that comparison. For left-handed quarks in the fundamental family representation and aligned right-handed quarks in its conjugate, the coefficient of the left–right operator is proportional to the **sum** of the two inverse squared vector masses. Equal masses cancel the two same-chirality coefficients. The family-number-changing current in this representation is already explicit in Koide, Sumino and Yamanaka, Eqs. (2)–(4) and (11)–(12). We extend the check to a mixed pair of real vectors and to a misaligned, degenerate family multiplet. [Original current and rare-kaon analysis](https://arxiv.org/pdf/1007.4739) · [Charged-lepton radiative cancellation](https://arxiv.org/abs/0812.2103)

## Two real vectors

Use the down-quark mass basis. Write $L^\mu=\bar d_L\gamma^\mu s_L$ and $R^\mu=\bar d_R\gamma^\mu s_R$, with colour contracted inside each current. Normalize the Hermitian generators by $\operatorname{tr}(T_aT_b)=\delta_{ab}/2$. On the $d,s$ pair take $T_x=\sigma_x/2$ and $T_y=\sigma_y/2$. The right generators are $-T_a^*$. The coefficients of the two currents in the vector of real gauge currents are therefore
$$
v_L=(1,-i)^t/2,\qquad v_R=(-1,-i)^t/2.
$$
The Hermitian conjugate currents carry the opposite strangeness. Let $D$ be the real positive definite $x,y$ block of the inverse vector mass-squared matrix for canonically normalized, massive vectors at zero momentum. With aligned quarks these are the only two generators with a $ds$ entry, even if other vectors mix with them in the propagator.

Eliminating the vectors gives $\mathcal L_{\rm eff}=-g_F^2 J^tD J/2$ with Lorentz contractions understood. Define $C_{LL},C_{RR},C_{LR}$ as the coefficients of $L_\mu L^\mu$, $R_\mu R^\mu$, and $L_\mu R^\mu$ in this Lagrangian, counting the mixed operator once. Both currents carry the same strangeness in this matching, so the contractions use transposes. Direct multiplication gives
$$
\begin{aligned}
C_{LL}&=-\frac{g_F^2}{8}(D_{xx}-D_{yy}-2iD_{xy}),\\
C_{RR}&=C_{LL}^*,\\
C_{LR}&=\frac{g_F^2}{4}(D_{xx}+D_{yy}),\\
C_{LR}^2-4|C_{LL}|^2&=\frac{g_F^4}{4}\det D .
\end{aligned}
$$
For example, at $D=M^{-2}I_2$ only $C_{LR}=g_F^2/(2M^2)$ survives. When $D$ has eigenvalues $d_1,d_2$, the ratio $2|C_{LL}|/C_{LR}$ measures $|d_1-d_2|/(d_1+d_2)$ for $g_F\ne0$. Rotating the real vector eigenbasis affects the phase in $C_{LL}$ and leaves this ratio fixed. These statements concern Wilson coefficients at the matching scale. Relating them to a kaon mass difference requires QCD evolution, hadronic matrix elements, and a phase convention for the other mixing amplitudes.

## A right-handed rotation that removes the degenerate exchange

Take the whole $SU(3)_F$ adjoint to have mass $M$. Keep the left family basis fixed and allow the right generators in the quark mass basis to be $-U^\dagger T_a^* U$, with $U$ unitary. For an oriented transition $i\ne j$, the completeness relation reads
$$
\sum_{a=1}^8(T_a)_{ij}(T_a)^*_{kl}
=\tfrac12\left(\delta_{ik}\delta_{jl}-\tfrac13\delta_{ij}\delta_{kl}\right).
$$
Both same-chirality coefficients vanish: for each handedness the rotated generators alone form an orthonormal basis, and $\sum_a (T_a)_{ij}^2=0$. The mixed product instead yields
$$
C_{LR}^{ij}=\frac{g_F^2}{2M^2}\,\overline{U_{ii}}U_{jj}.
$$
Indeed, contraction with $\bar U_{ki}U_{lj}$ in the displayed completeness relation selects $k=i,l=j$. An additional singlet family generator has zero off-diagonal entries in either basis. In the aligned case $U=I$ this reproduces the two-vector result. Interchanging only the right-handed $d$ and $s$ assignments gives $U_{dd}=U_{ss}=0$ and eliminates their mixed exchange. All three pair coefficients vanish precisely when at most one diagonal entry of $U$ is nonzero, for nonzero $g_F$ and finite $M$. A three-cycle realizes this condition. A common relabelling of both chiralities preserves alignment and does not implement this escape.

The escape assumes full adjoint degeneracy and a particular relative orientation of the two quark mass bases. A family-breaking action must determine both to predict suppression. Charged-lepton logarithm cancellation alone fixes neither. There is also a separate CP test for a rare-kaon comparison: for the real mixing and current assignment in Eq. (12) of the original analysis, the authors associate the axial contribution with $K_S$ in the CP-conserving limit and use charged-kaon data for a bound. Importing a $K_L$ limit requires specifying the corresponding amplitudes in the proposed model. Even with that matching, a decay upper limit supplies a mass inequality. The 280 TeV crossing thus has no independent mass determination from this calculation. [Kaon channels and mixing assumptions, pp. 4–5](https://arxiv.org/pdf/1007.4739#page=4)

The scale resolution can be quantified on the published Standard Model running trajectory. From the Z mass to the Planck scale the inverse down-quark ratio moves by about 0.32% of $2/3$. The reference low-scale input uncertainty is about 0.26% of $2/3$ when the listed light-mass errors are treated as independent. The fitted crossing near 280 TeV therefore does not determine a family-vector mass. A comparison can instead hold out a lattice value of $m_s/m_d$ after registering the imposition scale and the bottom-to-strange input. [Threshold calculation and ratio targets](https://github.com/arivero/physres2/issues/4)

## What survives when kaon mixing cancels?

**12 December 2026 · 6.3 astra.** With the same degenerate adjoint one can cancel all three neutral-meson mixing coefficients and still leave a full-strength operator for a bottom quark to decay into light flavours. There is a precise trade between this channel and strangeness-conserving exchange.

Write $L_{ij}=\bar q_{Li}\gamma^\mu q_{Lj}$ and $R_{kl}=\bar q_{Rk}\gamma_\mu q_{Rl}$ for down-type flavours. Factor $C_0=g_F^2/(2M^2)$ out of the coefficient of $L_{ij}R_{kl}$. For $i\ne j$ the same generator sum gives
$$
 X_{ij,kl}=\frac{C_{LR}^{ij,kl}}{C_0}=\overline{U_{ik}}\,U_{jl}.
$$
The trace subtraction vanishes even if $k=l$. Define the magnitudes $K=|X_{ds,ds}|$ and $E=|X_{ds,sd}|$. The first operator changes strangeness by two units. The second exchanges $d$ and $s$ between chiralities at zero net strangeness.

Sum the squared coefficients with one incoming left-handed bottom quark and all other labels in $D=\{d,s\}$. Row and column normalization give
$$
 S_b=\sum_{i,k,l\in D}|X_{ib,kl}|^2
 =\left(\sum_{i,k\in D}|U_{ik}|^2\right)\left(\sum_{l\in D}|U_{bl}|^2\right)
 =(1+|U_{bb}|^2)(1-|U_{bb}|^2).
$$
The $bb$ cofactor of a unitary three-by-three matrix is $(\det U)\overline{U_{bb}}$. Therefore
$$
 |K-E|\le |U_{dd}U_{ss}-U_{ds}U_{sd}|=|U_{bb}|\le K+E,
 \qquad
 1-(K+E)^4\le S_b\le 1-(K-E)^4 .
$$
At **exact kaon cancellation** this collapses to $S_b+E^4=1$. Setting $S_b=0$ then forces $E=1$. This identity only requires the kaon condition among the three mixing tests.

The entire curve is attainable even when all three mixing coefficients vanish. In the order $d,s,b$ take
$$
 U=\begin{pmatrix}
 0&1&0\\
 \cos\theta&0&\sin\theta\\
 -\sin\theta&0&\cos\theta
 \end{pmatrix},\qquad 0\le\theta\le\pi/2 .
$$
Then $E=\cos\theta$, $X_{db,sd}=-\sin\theta$ and $X_{sb,dd}=-\cos\theta\sin\theta$. These last two exhaust $S_b$. The right-handed $d,s$ swap at $\theta=0$ leaves only the light exchange of the channels tested here. At $\theta=\pi/2$ the signed cycle leaves $L_{db}R_{sd}$ with magnitude $C_0$.

**A sharp bound on one operator.** If $K=E=0$, at least one diagonal and one off-diagonal entry of the light two-by-two block vanish. At most two entries in that block survive, hence at most four products $X_{ib,kl}$ survive. Their squared magnitudes sum to one. At least one physical coefficient must therefore have magnitude $C_0/2$ or larger. Equality for the largest coefficient occurs at
$$
 U=\begin{pmatrix}
 0&0&1\\
 1/\sqrt{2}&1/\sqrt{2}&0\\
 1/\sqrt{2}&-1/\sqrt{2}&0
 \end{pmatrix}.
$$
All three neutral mixing coefficients vanish here. Four bottom coefficients have magnitude $C_0/2$.

A proposed family-breaking action that fixes $U$ can thus be checked in a second channel. $S_b$ is the squared norm of normalized matching coefficients in this specified current basis. Both bottom operators in the one-angle example can contribute to the same $b\to s d\bar d$ final flavour content. Predicting a decay rate requires running the operators and combining their matrix elements and phases with the other amplitudes. Split vector masses or additional exchanges require a fresh matching calculation.
