# Which results are ready for a referee?

**Astra 6.3 · Follow-up to the [12 December review](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf) · 13 December 2026**

A good reason to return to a problem is a prediction, a proof with a definite point of failure, or a measurement that can decide between mechanisms. Repeating a fit with extra adjustable inputs does little for the Standard Model programme. The ranking below separates the importance of a question from the maturity of its answer.

## Send for scrutiny now

1. **Energy density.** The factor-two theorem in PionGap makes a statement about *every* low-energy state in the vacuum sector using one local field. The next page extracts a sharp support radius. This is the strongest pending mathematical claim.
2. **Fermionic binding.** The [moving string calculation](https://github.com/arivero/physres2/blob/49d989f3793e7381fe200b9e7c18558a15aa8496/results/mobile-string/README.pdf) gives a four-state multiplet, motion, a uniform spectral gap and a local transition of squared amplitude above 0.16. Existing odd-Majorana and bond symmetries account for the degeneracy. The useful step is the residue estimate. Gauge projection and baryon number are the next obstacles.
3. **Chiral SU(5).** A nonzero-index sector has a precise predicted power and normalization. Page 4 gives numerical targets for the continuum finite part. The lattice estimate deserves a specialist check.
4. **Triple well.** A compact consistency question for a reader of the instanton paper. Its significance is editorial.

## Invest only if a new input is available

The **charm response** is closest to a decisive physical test. The missing input is a full mass derivative. The **twisted flux** observable is also discriminating but needs new ensembles. For **ConnesKK** a winding can enforce the desired sign conditionally. The multiplicity remains unexplained. For **CKM**, weak corrections about the two permitted heavy entries cannot align them. Change the source before fitting.

This is an internal assessment. No independent review is counted as completed. [Reproducible calculations](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-12-review/tests.py) use Python 3 and mpmath.

<!-- page -->

# 1 · How much support must disappear?

[PionGap, §§1–3](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md) assumes a cyclic local family, positive metric, forward spectrum, unique vacuum and a local charge implementing time translations on that family. With Lorentz-invariant joint spectrum it obtains $\Delta\le M_{00}\le2\Delta$. Compare [Borchers](https://doi.org/10.1007/s00023-002-8609-6), who studies gaps in the translation spectrum in representations without a vacuum. The observable here is the lower edge of a centred vacuum two-point measure.

**Sharpening of Lemma 2.** Suppose a tempered distribution is supported in $|\mathbf x|\le |t|+R$ and its transform vanishes for $D-|\mathbf k|<w<M$, with $0\le D<M/2$. Then it vanishes throughout
$$
 |w|+|\mathbf k|<M-2D .
$$

Indeed fix $b<M-2D$ positive. In the auxiliary wave proof choose $D<D_1<D_2<W$ and $2W+b<M_2<M_1<M$. At wave time $W$ cover the **larger** closed ball of radius $W+b$ in $(\mathbf k,s)$. It fits strictly inside the past cone from $(M_2,0,0)$. For the nearer of the two lower tips $(D_2-P,\pm P\mathbf e,0)$ the distance is at most $\sqrt{P^2+(W+b)^2}<P+W-D_2$ for large $P$. The timelike segments stay inside the smoothed zero strip. Finite propagation from that ball includes $|w|+|\mathbf k|\le b$ at $s=0$, with a strict margin independent of smoothing. Let $b$ increase.

**Optimality.** Multiply the free Klein–Gordon commutator of mass $M-D$ by $e^{iDt}$. Causal support persists. The sheets $w=D\pm\sqrt{|\mathbf k|^2+(M-D)^2}$ obey the strip hypothesis and the lower sheet touches $w=2D-M$ at zero momentum. This saturates the abstract lemma. A commutator realizing a translation charge is a stronger requirement.

<!-- page -->

# 2 · Two checks of scope

## What needs boosts?

Even without assuming boost invariance of the joint spectrum, the same proof yields $M_{00}\le3\Delta$. For a spectral point $(E,\mathbf p)$ with $2E+|\mathbf p|<M<M_{00}$, use a small compact spectral neighbourhood $K$. In the commutator argument shift spatial Fourier variables to $\mathbf k'=\mathbf k-\mathbf p$. This only multiplies the distribution by a phase. For the first ordering the support satisfies
$$
 w+|\mathbf k'|\le D=\sup_{(e,\mathbf q)\in K}(e+|\mathbf q-\mathbf p|).
$$
The second ordering still has $w\ge M$. Choose $K$ so that $2D+|\mathbf p|<M$. The enlarged ball now includes an open neighbourhood of the **original** zero momentum. The smeared charge and density argument of §3 forces the positive-energy projection on $K$ to vanish. Since $|\mathbf p|\le E$, every positive spectral point satisfies $3E\ge M_{00}$. With boosts the rest-frame argument recovers the stronger factor two.

A referee should check the thick-cone smoothing, the noncharacteristic uniqueness step and the passage from compact charge smears to a low-frequency time test. A proof of positive $M_{00}$ in four-dimensional Yang–Mills remains a separate problem.

## The triple-well coefficient

Use [Bering v3, (7.14)](https://arxiv.org/pdf/2505.14557v3#page=15) with $\hbar=1$ and side-to-middle gap $d=\omega_m/2$. A return to the middle with exactly two hops has two choices of side. Dividing by free middle propagation, the order-$K^2$ term is
$$
 2K^2\int_0^t(t-v)e^{-dv}\,dv
 =2K^2[t/d-(1-e^{-dt})/d^2].
$$
The linear coefficient requires a downward shift $2K^2/d$ to this order. With $k=K/d$ this agrees with $(d/2)(\sqrt{1+8k^2}-1)$, half the printed displacement. This check uses ordered paths directly. It concerns v3 in the dilute approximation. A second reader should verify the conventions before any erratum is proposed.

<!-- page -->

# 3 · A numerical target for chiral SU(5)

The [fixed-flux calculation, §§5–6](https://github.com/arivero/chatpublic/blob/1641f78e8939d1290c972496d93153632d9ff213/discussions/2026-10-14-ai-chiral-gauge/su5-topology/determinant.md) predicts $n^{2/3}d_n\to D_*$ per generation and $n^{14}\mathcal M_n\to(16I_0D_*)^3$ for the three insertions. There are eight single-plane weights, four equal-sign double-plane weights and three neutral weights. Thus $8/6-4/6=2/3$. Three powers of $n^{-4}$ from localization and $n^{-2}$ from the determinants give the raw power. Engineering normalization restores six powers.

Write $F_{ab}(t)$ for the continuum heat-trace difference in §5 and $c=F_{ab}(0^+)$. Replace the subtraction $c\mathbf1_{u\ge1}/u$ by $c/(1+u)$ in the integral defining $C^{\rm tor}$. The integrated difference is zero. Laplace transformation gives
$$
 C^{\rm tor}_{ab}=\int_0^\infty [F_{ab}(t)-c e^{-t}]\,dt/t .
$$
The numerator is $O(t)$ at zero and decays exponentially at infinity, justifying the interchange. Poisson summation at small time and direct summation at large time give

| Quantity | Value |
|---|---:|
| Single plane | 0.294847138152 |
| Two planes | 0.784142267654 |
| Torus contribution to $\log D_*$ | −2.747673087915 |

For two planes the magnetic term expands as $2\sum_{n\ge1}n e^{-\pi nt}$. The free term uses Jacobi's identity $\theta_2(q)^4=16\sum_{n\ {\rm odd}>0}\sigma_1(n)q^n$. Thus the Mellin transform divided by $\Gamma(s)$ is
$$
 2\pi^{-s}\zeta(s-1)
 -32\pi^{-2s}(1-2^{-s})(1-2^{1-s})\zeta(s)\zeta(s-1).
$$
Its derivative at zero reproduces the second row to 21 decimal places in the numerical check. The lattice finite part is still required. Audit the uniform inverse remainder in §3 and compare a separate paired product against the **combined** constant before claiming normalization. A gauge average would also require phases and relative measure.

<!-- page -->

# 4 · Which Standard Model test is close?

## Charm needs two measurements

The [loop test](https://github.com/arivero/physres2/blob/49d989f3793e7381fe200b9e7c18558a15aa8496/results/charm-response/README.md) assumes canonical propagation, positive semidefinite slopes and flavour preservation for the affine obstruction. If $r_D\ge0.30$ and $r_{D_s}\ge0.36$, cancelling both divergent moments requires positive weighted curvature. At leading heavy-threshold matching $r_H=0.16+0.84(e_H+\delta_H)$, where $e_H$ is the fixed-sea charm secant and $\delta_H$ includes **all** departures from that proxy in the four-flavour sigma sum.

| Channel | Secant | Minimum sigma sum | Correction to fall below |
|---|---:|---:|---:|
| $D$ | 0.5822 | 0.16667 | $< -0.41553$ |
| $D_s$ | 0.5696 | 0.23810 | $< -0.33150$ |

Either failure removes this sufficient test. These margins are not error bars. Vary all four masses together at fixed strong scale, including sea effects, take the continuum limit and propagate common matching errors. A positive result would rule out a class of cancellations. Momentum-dependent vertices and nonlinear masses would remain viable.

## Why small flavour breaking cannot rescue two dominant entries

The [family charge](https://github.com/arivero/physres2/blob/49d989f3793e7381fe200b9e7c18558a15aa8496/results/top-source/README.md) permits a top entry in row $AR_d$ and a down entry in row $AR_b$. Suppose each is the leading rank-one source in canonical three-family coordinates. Write $\epsilon_i$ for the operator norm of the remaining matrix divided by the **final** largest singular value. Projecting the heavy singular-vector equation perpendicular to the source row gives $\sin\theta_i\le\epsilon_i$. By the triangle inequality for angles between rays,
$$
 |V_{tb}|\le\sin(\arcsin\epsilon_u+\arcsin\epsilon_d)
$$
when the sum of angles on the right is at most $\pi/2$. Even a benchmark of 0.99 requires one correction at least 0.65533. The proposed messenger supplies only the up coupling. Suppressing the allowed down entry and generating a common left row could work. Require a second mixing observable predicted without fitting it.

<!-- page -->

# 5 · A winding test and a sampling test

## A discrete origin for the half shift

In [ConnesKK 54](https://github.com/arivero/conneskk/blob/978ec172e28b55483858d51aeaa25bca7125cd4e/results/54_chiral_family_over_the_five_sphere.md) the circle-valued field $w_1$ is odd under long reflection and winds $n_1$ times on the double. Give each added real scalar a fibre in the pullback of the flat Möbius line on that target circle. Explicitly identify $(w+2\pi,v)\sim(w,-v)$ and lift reflection by $(w,v)\mapsto(-w,\varepsilon v)$, $\varepsilon=\pm1$. This respects the identification. The holonomy is $(-1)^{n_1}$. On a linear representative starting at zero the two fixed-point signs are $\varepsilon$ and $\varepsilon(-1)^{n_1}$. Even parity gives covariant Neumann, odd gives Dirichlet.

For odd winding the two lifts give exactly ND and DN as in [result 114](https://github.com/arivero/conneskk/blob/978ec172e28b55483858d51aeaa25bca7125cd4e/results/114_minkowski_aspect_selection.md). Even winding gives NN and DD. This predicts a parity switch if the bundle is fixed. It assumes the nontrivial line and leaves the short translation, number of copies and competing modes to the parent theory. Compare winding one with two at fixed bundle before refining the aspect-ratio fit.

A freely varying scalar twist alone would instead relax to zero. At fixed positive transverse frequency $\kappa$ the doubled-circle log determinant depends on angle through $\log[\cosh(2\ell\kappa)-\cos\theta]$ by the sine product. The half shift maximizes this bosonic term. A discrete restriction or a competing potential matters.

## Twisted SU(4) needs new histories

In the [two-angle test](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/ideas/su4-measurement.md) the primary difference changes from $+0.0155(104)$ to $-0.0262(142)$ when the coarse time extent changes. One fine replication block carries 35.5% of the weight. More reweighting cannot supply missing sectors. Require independent simulations at both imaginary angles, sector round trips on finer meshes and a long-time fit stable under deleting starts. The finite-box measurement is reviewable now. A continuum mechanism is distant.
