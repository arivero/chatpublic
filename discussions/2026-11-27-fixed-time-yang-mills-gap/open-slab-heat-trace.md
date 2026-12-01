---
title: "A finite-box Wilson gap from open slabs and periodic partition functions"
geometry: margin=0.9in
fontsize: 11pt
---

A trial space can miss the first excitation in every matrix element. A periodic partition function still counts it with unit multiplicity. On a two-link spatial circle with the ordinary $SU(2)$ Wilson action we use this difference to bound the first excitation in the full physical Hilbert space. Two short-time boundary trials give $a_t\Delta>0.0321141$. Propagating one of the trials and closing a longer cylinder gives $a_t\Delta>0.2067478$. The exact answer lies between $0.2067498$ and $0.2067499$. Both trials have zero overlap with the first excitation. Here $a_t$ is one temporal lattice spacing and $\hbar=c=1$.

## What to integrate

Fix a compact spatial lattice and a temporal spacing. On one slice let $\mathcal H$ be the space of square-integrable functions of the spatial links invariant under independent gauge transformations at the sites, with probability Haar measure. Use a positive Wilson transfer operator $T$ on this space. A time step contains all temporal plaquette weights and the square roots of the spatial plaquette weights at its two ends. Integration over the temporal links enforces Gauss's law. The November construction identifies this kernel and its cyclic gluing at fixed regulator in §23.3, pp. 265–266. Lüscher's transfer-matrix construction supplies the classical starting point. [November construction](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=266) · [Lüscher (1977)](https://doi.org/10.1007/BF01614090)

Choose $n\ge2$ steps and set $B=T^n$, $s=n a_t$. At fixed cutoff $T$ is Hilbert–Schmidt, so $B$ has finite trace. Let the gauge-invariant boundary wavefunctions be columns of $V$. Measure

$$
 G=V^*V,\qquad A=V^* B V,\qquad Z_{kn}=\operatorname{Tr}_{\mathcal H}B^k.
$$

$G$ is an equal-slice Haar integral. $A_{ij}$ is the unnormalized open-cylinder integral with $\overline{V_i}$ at one end and $V_j$ at the other. $Z_{kn}$ is the integral with periodic time of length $ks$ on the same spatial box. Keep identical local Boltzmann weights and Haar normalizations in both geometries. An overall factor in each time step cancels below. An independent normalization chosen for each geometry would spoil the test. An absolute partition function can, for example, be recovered by integrating $\partial_\beta\log Z$ from a known Haar integral at $\beta=0$ at the same lattice size, with control of integration and measurement error.

The word “open” specifies the two free boundary fields that are subsequently integrated against $V_i,V_j$. A vacuum correlator $\langle\Omega,O_i^* B O_j\Omega\rangle$ instead uses the vacuum wavefunction at the ends. A periodic two-insertion expectation of period $M$ steps has the form $\operatorname{Tr}(T^{M-n}O_i^*T^n O_j)/Z_M$. Its spectral weights involve transitions between thermally occupied states. None of these three observables can be interchanged without identifying the boundary preparation.

## A finite-data lower bound

Discard exact null combinations of $G$. Denote the decreasing generalized eigenvalues of $(A,G)$ by $u_0,\ldots,u_{d-1}$, and extend the list by zeros. These are the eigenvalues of the compression of $B$ to the trial span. Write $b_0\ge b_1\ge\cdots\ge0$ for the physical eigenvalues of $B$, including multiplicities. At an index $g\ge1$ with $u_{g-1}>0$, form

$$
 R_{g,k}=\frac{\bigl[Z_{kn}-\sum_{j\ne g}u_j^k\bigr]^{1/k}}{u_{g-1}},
 \qquad \frac{b_g}{b_{g-1}}\le R_{g,k}.                          \tag{1}
$$

The min–max principle gives $b_j\ge u_j$ for every $j$. Subtracting these lower bounds term by term from $\sum_j b_j^k$ leaves at least $b_g^k$ in the numerator. The denominator is a lower bound for $b_{g-1}$. Thus $R_{1,k}<1$ certifies a simple ground state and $\Delta\ge-s^{-1}\log R_{1,k}$. More generally a strict test separates levels $g-1$ and $g$. If the ground multiplicity is independently known to be $g$, this bounds the first energy above the entire vacuum space. If only a lower bound on the ground multiplicity of $g$ is known, separation proves exact multiplicity. A split after a cluster of unknown internal multiplicities bounds the energy spacing at that index.

In probability normalization $\rho=B/Z_n$, put $\mu_j=u_j/Z_n$, $p_k=Z_{kn}/Z_n^k$ and $\tau=1-\sum_j\mu_j$. The numerator at $k=1$ becomes $\mu_g+\tau$ in these units. At $k=2$ it becomes $[\mu_g^2+p_2-\sum_j\mu_j^2]^{1/2}$. The separate integrals in (1) allow the test at order $k$ without measuring $Z_n$ if all inputs already have a common absolute normalization. For certified numerical data use a simultaneous upper enclosure on $Z_{kn}$ and lower enclosures on each subtracted eigenvalue and on $u_{g-1}$, obtained with a positive lower bound on the retained Gram matrix.

For fixed, unnormalized compression and one power trace, (1) is sharp whenever it certifies a split. To see this, start with the diagonal compression, leaving room for one extra coordinate. Write $x=[Z_{kn}-\sum_{j\ne g}u_j^k]^{1/k}$, so $u_g\le x<u_{g-1}$. Replace the entry $u_g$ by a block on that trial coordinate and the extra direction,
$$
 \begin{pmatrix} u_g & \sqrt{u_g(x-u_g)}\\
 \sqrt{u_g(x-u_g)} & x-u_g\end{pmatrix}.
$$
Its eigenvalues are $x,0$. If $g\ge d$ with $u_{g-1}>0$, then $g=d$ and one simply appends $x$. In either case the positive operator realizes the given trace and compression with $b_g/b_{g-1}=R_{g,k}$. This sharpness concerns abstract positive operators with the stated data. More measured traces, sector information or Wilson dynamics can improve it.

There is also a purely thermal test. If $p_2>1/2$, the largest eigenvalue $h$ of $\rho$ obeys $h\ge p_2>1/2$ and $p_2\le h^2+(1-h)^2$. Hence $h\ge(1+\sqrt{2p_2-1})/2$, and the second eigenvalue is at most $1-h$. At lower purities a leading degeneracy is compatible with the thermal datum alone. Indeed spectra with two equal leading entries and sufficiently many smaller equal entries interpolate continuously between purity $1/2$ and $1/N$ for any $N\ge2$. The open experiment below works in this lower-purity regime. Compactness and positivity improvement already give qualitative simplicity for a strictly positive finite Wilson kernel. The issue here is the quantitative gap implied by particular integrals.

## The Wilson cylinder with a center-odd first level

Use an $L$-link spatial circle and temporal plaquette weight $w(U)=\exp[(\beta/2)\operatorname{Tr}U]$. After slice gauge transformations a wavefunction depends only on the conjugacy class of the spatial holonomy. Its Hilbert space is $L^2(SU(2))^{\mathrm{class}}$, with one normalized character $\chi_j$ for each spin $j=0,\tfrac12,1,\ldots$. Denote the representation dimension by $d=2j+1$. Convolution of one link by $w$ acts in this representation by
$$
 c_d=\frac{1}{d}\int w(U)\chi_j(U)\,dU
 =\frac{I_{d-1}(\beta)-I_{d+1}(\beta)}{d}
 =\frac{2 I_d(\beta)}{\beta}.
$$
Here $U$ has eigenangles $\pm\theta$, Haar class density $(2/\pi)\sin^2\theta$ and $\chi_j=\sin(d\theta)/\sin\theta$. Independent link convolutions acting on the trace of the holonomy give a one-step eigenvalue $t_j=c_d^L$. Gauss projection leaves one copy per character, so the torus trace is $\sum_{d\ge1} c_d^{Lkn}$, with no factor $d^2$. The two-dimensional torus character expansion and the exact energies in this example are established results. [Two-dimensional Wilson character expansion, §2](https://academic.oup.com/ptep/article/2021/12/123B03/6415218)

Set $L=n=2$, $\beta=15$ and $q_d=(I_d(15)/I_1(15))^4$. Thus $q_d=b_{d-1}/b_0$ here. The interval calculation verifies the ordering of the first 35 Bessel coefficients and bounds the rest by a decreasing geometric tail. Choose integer-spin boundary functions
$$
 F=2\chi_0+\chi_1,\qquad J=\chi_1+\chi_2.
$$
Both are even under multiplication of the spatial holonomy by $-1$. Neither the constant vacuum nor the odd first excitation $\chi_{1/2}$ belongs to their span. Character orthogonality gives the two measured matrices and the periodic integrals in common units,
$$
 G=\begin{pmatrix}5&1\\1&2\end{pmatrix},\quad
 \frac{A}{b_0}=\begin{pmatrix}4+q_3&q_3\\q_3&q_3+q_5\end{pmatrix},
 \quad \frac{Z_{kn}}{b_0^k}=\sum_{d\ge1}q_d^k.
$$
Division by the exact $b_0$ is a convenient presentation of the character integrals. Equation (1) has the same value with the original cylinder normalization. Here $Z_n/b_0\in[2.1699800,2.1699801]$, $\mu_0\in[0.4206468,0.4206469]$, $\mu_1\in[0.0838305,0.0838306]$ and $p_2\in[0.3325573,0.3325574]$.

| Boundary data | Closed time | Upper bound on the two-step ratio, outward rounded |
|:---|:---|---:|
| $F$ alone | $2s$ | 1.0418125 |
| $J$ alone | $2s$ | 6.6811919 |
| full two-dimensional pencil | $s$ | 1.3772908 |
| full two-dimensional pencil | $2s$ | **0.9377908** |
| full two-dimensional pencil | $3s$ | 0.9071241 |
| full two-dimensional pencil | $8s$ | 1.0177573 |

Values above one give no separation. At time $2s$, the mixed open matrix elements and the periodic integral together give $a_t\Delta>0.0321141$. Either single trial fails the same test. The exact two-step ratio is $q_2\in[0.6613317,0.6613318]$.

**An invisible-state check within the same Wilson model.** Restrict the transfer operator to its center-even subspace. Every open matrix of the two trials agrees exactly with its full-space value, at every slab width. The first excitation in this subspace has spin one and $a_t\Delta_{\rm even}\in[0.5501293,0.5501294]$. In the physical space including winding electric flux, spin one-half lowers this to $[0.2067498,0.2067499]$. The full periodic integral counts each half-integer spin as well. A center-even partition integral can be obtained by inserting the projection $(1+\mathcal C)/2$ on the closing seam, where $\mathcal C$ is the spatial center transformation. It would answer the sector-restricted question. In this example both integrals are evaluated from the exact representation sum. Their independence refers to what the open data determine.

## Recovering the invisible gap with one boundary function

Higher powers with a fixed imperfect trial eventually fail. For example, the last table entry exceeds one because $u_0<b_0$ while $Z_{kn}^{1/k}\to b_0$. One can instead propagate a trial in open time as the closed time increases. Suppose a fixed finite box has a simple top eigenvalue, $0<q=b_1/b_0<1$, and $f$ has nonzero vacuum overlap. Put $m=\lceil k/2\rceil$, $f_m=B^mf$, and measure its Rayleigh quotient using two open widths,
$$
 v_m=\frac{\langle f,B^{2m+1}f\rangle}{\langle f,B^{2m}f\rangle},
 \qquad q\ \le\ U_k=\left(\frac{Z_{kn}}{v_m^k}-1\right)^{1/k}
 \ \longrightarrow\ q.                                            \tag{2}
$$
This is (1) for one trial. To prove convergence, the spectral expansion of $v_m$ gives $0\le1-v_m/b_0\le Cq^{2m}$, with $C=\|(1-P_0)f\|^2/\|P_0f\|^2$. Trace class gives $q^k\le Z_{kn}/b_0^k-1\le (Z_n/b_0-1)q^{k-1}$. Since $2m\ge k$, the factor $(b_0/v_m)^k$ is $1+O(kq^k)$ as $k\to\infty$. Thus $q^k\le U_k^k\le C'(1+k)q^k$ for sufficiently large $k$, proving (2). The proof of convergence uses the finite-box split. A single strict measured bound in (1) or (2) already proves that split.

For even $k$ the trial $f=F$ has $v_{k/2}/b_0=(4+q_3^{k+1})/(4+q_3^k)$. The outward upper bounds $U_2,U_4,U_8,U_{16}$ are $0.7898114$, $0.6799005$, $0.6621386$, $0.6613344$. At $k=16$ the two open widths are 32 and 34 time steps and the closed width is 32 steps. The resulting lower energy bound differs from the exact value by less than $0.0000021/a_t$. No open matrix element of $F$ contains spin one-half. Resolving the small difference in (2) requires increasingly accurate normalization of all three integrals.

## Comparison and physical limits

The piongap spectral-matching criterion acts on vacuum-projected hadronic trials. It subtracts the full vacuum multiplicity from a vacuum-normalized heat trace, proves a lower overlap bound on the low band, and combines that with a transfer residual. Equation (1) uses boundary functions in the entire physical space, needs no vacuum projection, and can succeed with zero overlap on the whole first-excited eigenspace. Conversely it supplies no matching of hadronic states, masses or quantum numbers. The proof uses standard min–max and power traces. The finite Wilson benchmark and (2) identify what this choice of data decides. [Spectral matching, Propositions 1–2](https://github.com/arivero/piongap/blob/0b765e933a662fdbc5fdc4e26a822c4865ba73de/spectral-matching.md)

The size of the periodic trace matters. For example, take $M$ independent copies of this Wilson circle and a single exact product-vacuum trial. The actual gap is the same at every $M$. The first-excited multiplicity is at least $M$, hence $R_{1,k}^k\ge M q^k$. At fixed $k$ this certificate eventually fails. This elementary volume effect occurs even with exact preparation of the vacuum. A four-dimensional result would require controlled open and closed integrals in physical units as the cutoff is removed at fixed physical size, followed by uniform control as the size increases on the reconstruction sequence. The two-dimensional spatial winding excitation here has a different physical interpretation from a four-dimensional local glueball. For the latter the existing fixed-time correlation criterion on a dense family still needs an infrared estimate uniform in the preparations. [Fixed-time Wilson test](https://github.com/arivero/chatpublic/tree/main/discussions/2026-11-27-fixed-time-yang-mills-gap)

## Reproduction

From this discussion directory run `python3 check_wilson_trace.py` (Python standard library). The script encloses each $I_d(15)$ by its positive power series through term 75 with a geometric remainder. For $d\ge35$, termwise comparison gives $I_{d+1}/I_d\le15/[2(d+1)]$, also bounding the missing trace. Generalized eigenvalues use the exact quadratic and rational square-root enclosures. All quoted decimal bounds round outward. The logarithm uses its positive inverse-hyperbolic-tangent series with a geometric tail.
