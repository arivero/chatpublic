# What the old research page still has to offer

**Astra 6.3 · 12 December 2026 · Research audit and three calculations**

The strongest Standard Model lead is a question on page 2 of a manuscript filed as [`newton.pdf`](https://github.com/arivero/blog/blob/e968152417072e6d002646182cd2e96db34bb8c1/research/newton.pdf). Can the required same-flavour quark pairs actually act as partners? A flavour count cannot answer that. A transition-strength measurement and a mass derivative can. The cleanest independent physics test comes from the earlier work on confinement.

## What the public site covers

We read the descriptions on the [research page](https://a.rivero.nom.es/research/) and matched the authored and coauthored papers in its first section to the [BIFI bibliography](https://lxbifi11.bifi.unizar.es/publications/). We grouped revisions and counted each arXiv identifier once, including works linked there by a local PDF or journal DOI. The public page was verified again over HTTPS on 12 December. The HTML matched the 21 September copy byte for byte. The three early SUSY files examined in detail also match their public Git objects.

| Test | Result |
|:---|:---|
| Distinct arXiv works in the articles section | **40 of 40** have a direct link on BIFI. Thirty are in the preprints list, five in physics and geometry, four in history and one in social networks. |
| Main entry includes prose explaining the subject beyond the title and bibliography | **4 of 40**, all history papers. The other 36 have metadata or extra links. |
| Recovered earlier [university research page](https://lxbifi11.bifi.unizar.es/online/recovered/dftuz-home/research/) | **28 of 40** have a corresponding paper link with the older annotations, some as short as a few words. |
| Selected other records | The 1993 geometric-motion paper and the Qeios areal-speed preprint are listed. The 2011 [viXra pamphlet](https://vixra.org/abs/1102.0034) is named in the [chronology](https://lxbifi11.bifi.unizar.es/messages/#2009-2013). *Experience on RTN* and [*The Lamb’s Balance*](https://github.com/arivero/blog/blob/e968152417072e6d002646182cd2e96db34bb8c1/research/LS9530.pdf) survive in the recovered page. |

These measures overlap. The [conjectures archive](https://lxbifi11.bifi.unizar.es/online/conjectures/#physical) discusses nuclear masses, particle relations and composites. [December’s research section](https://lxbifi11.bifi.unizar.es/publications/#folding-2026) covers the 2013 folding problem, which is outside the 40. Counting title links would miss both that editorial work and the gaps. We excluded third-party references, the thesis, reports and unpublished working drafts from the arXiv count. An archived mention does not establish that the outgoing link works.

## Three priorities

1. **Five-flavour spectroscopy.** Test an operator acting on a whole family of states. This bears directly on the scalar assignment and recent breaking calculations.
2. **Twisted-box confinement.** Measure a curvature and its fourth-order correction in the same gauge theory. Two mechanisms predict opposite signs after one input.
3. **Radiative lepton masses.** Use a shared loop to constrain a second observable. The sharp numerical ceiling depends on additional model assumptions.

These are prospective results, with calculations below. No new lattice samples, particle observations or global priority claims are involved. The accompanying reading list describes all forty papers.

\newpage

# 1 · An operator that can carry five flavours

The [2005 memorandum](https://github.com/arivero/blog/blob/e968152417072e6d002646182cd2e96db34bb8c1/research/susy.pdf), [2006 research statement](https://github.com/arivero/blog/blob/e968152417072e6d002646182cd2e96db34bb8c1/research/rplan.pdf) and [December 2006 note](https://github.com/arivero/blog/blob/e968152417072e6d002646182cd2e96db34bb8c1/research/newton.pdf) ask how quark pairs could acquire the right charges, statistics and interactions. The last note explicitly flags the identical-flavour problem before discussing the extended multiplet counts. The [2024 scalar assignment](https://arxiv.org/abs/2407.05397) gives it a concrete representation.

The [DualSM construction](https://github.com/arivero/dualsm/blob/cfda66c3f958ab2e2a220bd982f819bdc9b79df0/papers/COMPOSITE-SUPERCHARGE.md) supplies an exchange sign using new hypercolour. The [QCDString test](https://github.com/arivero/qcdstring/blob/1bddf719c065d3c8af22d284c2dee0dff71f8b31/outputs/2025-where-the-flux-lives/endpoint-partner-test.md) uses ordinary QCD with an antisymmetric positive-parity pair. The open test is a **symmetric** channel in the same colour background.

## States and normalization

In a finite box use five equal-mass dynamical flavours with electromagnetism off. Retain the electric labels $U=(u,c)$ and $D=(d,s,b)$ for selecting a neutral insertion. The same static fundamental line $H$ makes $H\bar q_k$ and $H^a\epsilon_{abc}q_i^{bT}C\gamma_0 q_j^c$ colour singlets. The temporal vector candidate is symmetric in flavour and has light-cloud $j^P=0^-$ in the static frame. This possibility is visible in [Francis et al., Table 1](https://arxiv.org/pdf/2201.03332#page=1). A static light cloud can carry angular momentum relative to the source. This does not identify a positive-parity isolated two-quark scalar. Resolve multihadron levels and check the same-flavour overlap before interpreting a pole.

Suppose the input and output states are one isolated $\bar5$ and one symmetric $15$, with spin projections fixed. Let $T_{ij;k}=T_{ji;k}$ be the projected amplitude of an odd map, carrying baryon number one, in **ordered** output slots. Off-diagonal normalized pair amplitudes are $\sqrt2 T_{ij;k}$. Impose $T^\dagger T\le I$ only if the full map on the five inputs has a common isometric normalization or an independently known unit bound. A raw lattice interpolator has arbitrary scale. Even without that bound, ratios in one normalized multiplet can be tested.

## A sharp distinction

Electric neutrality requires one $U$ and two $D$ indices. Define $A_\alpha=(T_{ab;\alpha})$, $B_\alpha=(T_{\alpha a;b})$, with Greek up labels and Latin down labels. The up-column Gram block is $\operatorname{tr}A_\alpha^\dagger A_\beta$ and the down block is $2\sum B_\alpha^\dagger B_\alpha$. The transition space $15\otimes5$ consists of the totally symmetric 35 and the mixed 40, using three fundamental indices.

For the **35**, $B_\alpha=A_\alpha$. Total down strength is twice total up strength. The three down columns have at most three units, hence the two up columns average at most **3/4**. This ceiling is attained by $A_1=I/2$, $A_2=\operatorname{diag}(1,\omega,\omega^2)/2$, $\omega=e^{2\pi i/3}$. The missing quarter is a projected-strength bound averaged over up inputs. It does not bound the existence of states.

\newpage

# 2 · What survives mixing and a mass change?

**A constructive alternative.** In the 40 the totally symmetric part vanishes, i.e. $A_\alpha+B_\alpha+B_\alpha^T=0$. Let $E_{ij}$ be the three-dimensional matrix units and take
$$
 A_1=E_{11},\quad A_2=E_{22},\qquad
 2B_1=-A_1+E_{23}-E_{32},\quad
 2B_2=-A_2+E_{31}-E_{13}.
$$
The $A$ blocks are orthonormal. Each $2B$ is a signed permutation. Thus $T^\dagger T=I_5$. All five inputs can be carried with unit strength. In any pure 40 isometry the symmetric part of $B$ has summed squared norm $2/4$, out of a total $3/2$. Exactly two thirds of the down intensity lies in the antisymmetric projection exchanging the down output and input labels. This concerns coherent amplitudes, not antisymmetry of the outgoing diquark.

**How fragile is the pure-35 prediction?** Write $B=S+K$ with $S$ symmetric and $K$ antisymmetric in those labels. Use summed Frobenius norms over $\alpha$. Full symmetrization gives a common block $(A+2S)/3$. For an isometry,
$$
 \frac{\|P_{40}T\|^2}{\|T\|^2}
 =\frac{(2/3)\|A-S\|^2+2\|K\|^2}{5}
 \ge \frac{7-4\sqrt3}{15}=0.00478645\ldots
$$
by $\|A\|^2=2$ and $\|B\|^2=3/2$. Take the two diagonal matrices on the previous page scaled by $2/\sqrt3$ for $A$, and $B=\sqrt3 A/2$. This attains the bound. A mixed component of only 0.479% by squared norm can suffice. The amplitudes are a construction in flavour space. There is no derivation here of a local current producing them.

## The stronger experiment

Vary renormalized masses by $\lambda t$ with $t=(3,3,-2,-2,-2)$ at fixed gauge reference. At the symmetric point an isolated copy of each representation has first derivatives $g_A t_k$ and $g_D(t_i+t_j)$. For the antifundamental absorb the representation sign in $g_A$. These are the only traceless contractions of one spurion with each multiplet. Subtract the complete five- and fifteen-state energy centroids to remove possible common offsets. Both displayed spurion traces vanish.

The slopes of final minus initial energies are then
$$
 \Delta_U=-4g_D-3g_A,\qquad \Delta_D=g_D+2g_A,\qquad
 \boxed{\Delta_U+4\Delta_D=5g_A}.
$$
If the antiquark response is nonzero, both partner gaps cannot remain flat. For five equally weighted saturated inputs the mean squared slope is $7(g_D+6g_A/7)^2+6g_A^2/7$. Measure $g_A$ first, then one gap slope. The other is a prediction. A protected transition would also require a nonzero normalized residue and matching unshifted energies. Extra multiplets, thresholds or explicit breaking of the charge require their own test. Ordinary physical quark masses are far from this five-flavour point.

This experiment combines the static-line ratio with the [two-direction strength test](https://github.com/arivero/piongap/blob/cf87e89f639960219239a78c1fb434730a1d892c/lattice/staggered-hadrons/susy-crossing.md). The latter was tested in one spatial dimension. A four-dimensional Wilson calculation remains open.

\newpage

# 3 · Twisted electric flux and confinement

The [1993 twisted-torus work](https://arxiv.org/abs/hep-lat/9302007) measured contributions of half-charge tunnelling events to electric-flux energies in pure $SU(2)$. The [volume crossover](https://arxiv.org/abs/hep-lat/9507001) was already investigated. The repository [estimator discussion](https://github.com/arivero/navstokgap/blob/e5a1356c3969763e6f0d95e185195422496fce28/notes/torus-valley-potential.md#L386-L515) and the earlier archive audit consider the zero-angle gap and event counts. I would instead ask whether the *shape* of the response to the vacuum angle can come from independent fractional events.

## A test without identifying individual events

In pure $SU(N)$ choose one unit of magnetic twist in direction three and form
$$
 D(\theta)=\tfrac12(E_{+1}(\theta)+E_{-1}(\theta))-E_0(\theta).
$$
Use the mean of the two logarithmic energy estimates so the lower orientation does not dominate. Assume independent Poisson jumps of charges $\pm r/N$, equal conjugate rates with total $\nu_r\ge0$, carrying centre phases $\pm2\pi r/N$. Assume all sector dependence is from these events and rates are independent of $\theta$. The Poisson characteristic function gives
$$
 D(\theta)=\sum_{r\ge1}\nu_r[1-\cos(2\pi r/N)]\cos(r\theta/N).
$$
For $D(0)>0$ with finite second moment, $R=-N^2 D''(0)/D(0)$ is a positive weighted mean of $r^2$, hence **$R\ge1$**. With exponential moments, $D(i\eta)/D(0)\ge\cosh(\eta/N)$. Unit jumps saturate both. The minimal harmonic has the [known small-box precedent, Eq. 3.43](https://arxiv.org/pdf/2106.11442#page=18). Integer-charge jumps with $N$ dividing $r$ cancel from this gap.

For ordinary bulk $SU(3)$ the [continuum lattice estimate, Eq. 3.6](https://arxiv.org/pdf/2402.03096#page=10) is $\sigma(\theta)/\sigma(0)=1-0.0258(14)\theta^2+\cdots$. **If** the ratios of the twisted gap and its curvature approach the corresponding bulk tension ratios, this implies $R=0.4644\pm0.0252$. This is an indirect comparison between different settings. The missing measurement is the curvature of the twisted gap itself as a function of size. Matter, finite-size corrections and order of limits matter here.

## Two explanations with opposite fourth-order signs

Write $s_4$ for the coefficient of $\theta^4$ in $D(\theta)/D(0)$. Match the same illustrative $R=0.4644$ in both models. A unit-jump gas with a sector-dependent background constant through fourth order gives $s_4=R/(24\cdot3^4)=+0.000239$. Alternatively allow zero or one jump in each independent time cell, with probabilities $1-p,p/2,p/2$. The transfer eigenvalues are $l_e=1-p+p\cos[(\theta+2\pi e)/3]$. Using $D$ proportional to $\log[l_0/\sqrt{l_+ l_-}]$ gives $p=0.33793048$ and $s_4=-0.001035$. The latter model introduces a finite time cell. It has no claimed continuum derivation. A same-box curvature fixes the parameter before testing the fourth-order sign.

\newpage

# 4 · Demand a second consequence of a mass loop

The [2005 lepton paper](https://arxiv.org/abs/hep-ph/0503104) compared masses with terms in magnetic moments. The [recent DualSM calculation](https://github.com/arivero/dualsm/blob/cfda66c3f958ab2e2a220bd982f819bdc9b79df0/papers/313-MEV-SCALE.md#L360-L393) uses one and two Higgs insertions. A complementary test is to attach a photon to the *same* loop and constrain the mass splitting of the charged states. This is a new conditional use of an established loop calculation, independent of the original numerical fit.

## What is fixed

Take the neutral Dirac fermion of mass $M$ and mixed charged scalars in [Baker, Cox and Volkas, Eqs. 5–8](https://arxiv.org/pdf/2103.13401#page=4), with scalar charge $+1$. Suppose the entire lepton mass is generated in this channel. Write $x_i=m_{S_i}^2/M^2$ and $D_i(t)=1-t+x_i t$. The leading internal chirality flip gives
$$
 R_\ell=\frac{M^2\delta a_\ell}{m_\ell^2}
 =2\frac{\int_0^1 t^2 (1-t)/(D_1 D_2)\,dt}{\int_0^1(1-t)/(D_1 D_2)\,dt}.
$$
Partial fractions give the difference quotient of the logarithmic loop functions in Eq. 7. The code also checks the equality by quadrature. Raising $x_i$ decreases $R_\ell$ because its derivative is minus twice the covariance of $t^2$ with the strictly increasing $t/D_i$. For both charged states at least as heavy as the neutral one, $0<R_\ell\le1/3$. The upper endpoint uses $D_i=1$.

## An example with a measurable mass ratio

Use three independent flavour copies with the **same** Yukawa product, neutral mass and unmixed scalar squared masses $2M^2$. Vary only the off-diagonal entry $2M^2 z_\ell$, so $x_\pm=2(1\pm z_\ell)$. Requiring a strictly lighter neutral state gives $0<z_\ell<1/2$. Apart from the common normalization the mass is
$$
 A(z)=2z\int_0^1\frac{1-t}{(1+t)^2-4z^2 t^2}\,dt .
$$
It increases strictly. Thus $A(z_\mu)<(m_\mu/m_\tau)A(1/2)$. Using the [PDG central pole masses](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) as illustrative matching inputs gives $z_\mu<0.03138190$, hence
$$
 \frac{m_{S+,\mu}}{m_{S-,\mu}}=\sqrt{\frac{1+z_\mu}{1-z_\mu}}<1.031891.
$$
This is a sharper experimental target than a tiny variation of a loop coefficient. The common scalar mass is an assumption. It requires a consistent running and threshold prescription, external-flip and higher-order corrections and tests of the rest of the model before a phenomenological claim.

## Lower priorities

The total-width versus two-photon comparison has [already been updated](https://lxbifi11.bifi.unizar.es/publications/#pion-width-2026). The [eight equations are classified](https://github.com/arivero/physres2/blob/aa30e3065b73cd5b2c26e030123e1e409973f6a5/results/mild-susy/README.md#L230-L310). A further fit of the same entries is unlikely to settle the physical mechanism. For the nuclear work, the most actionable sentence on the old page is the request to sort beta transitions by allowedness. It needs parent-resolved rates and spin/parity assignments before another mass histogram.
