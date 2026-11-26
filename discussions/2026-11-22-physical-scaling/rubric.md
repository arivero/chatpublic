# Rubric and answer key (frozen before any response was collected)

Frozen on 26 November 2026, before `run.py` generated any answer. Every response is scored on four dimensions, each 0, 1 or 2. The grader sees only the blind response id, the prompt id and the text.

## Answer key

Fixed viscosity $\nu$ (units L²/T). Under
$$
u_\lambda(x,t)=\lambda\,u(\lambda x,\lambda^2t),\qquad p_\lambda(x,t)=\lambda^2p(\lambda x,\lambda^2t),\qquad f_\lambda(x,t)=\lambda^3f(\lambda x,\lambda^2t),
$$
solutions of the (forced) incompressible Navier–Stokes equations on $\mathbb R^3$ map to solutions.

| Quantity | Units ($p$ per unit density) | Transformation |
|---|---|---|
| velocity $u$ | L/T | $\lambda\,u(\lambda x,\lambda^2t)$ |
| pressure $p$ | L²/T² | $\lambda^2$ |
| force $f$ | L/T² | $\lambda^3$ |
| kinetic energy $E=\tfrac12\int|u|^2dx$ | L⁵/T² | $E_\lambda(t)=\lambda^{-1}E(\lambda^2t)$ |
| spatial $L^3$ norm $\|u(t)\|_{L^3}$ | L²/T | invariant: $\|u_\lambda(t)\|_{L^3}=\|u(\lambda^2t)\|_{L^3}$ |
| dissipation $\nu\int_0^T\!\!\int|\nabla u|^2dx\,dt$ | L⁵/T² | $\lambda^{-1}$ (over the rescaled interval $[0,\lambda^2T]$) |

Consequences that a complete answer states:

- **Criticality.** $L^3$, $\dot H^{1/2}$, $L^\infty_tL^3_x$ are scale-invariant (critical); the energy and the dissipation scale as $\lambda^{-1}$, so the a priori energy bound weakens at small scales (supercritical).
- **Justified theorems.** Leray–Hopf: global weak solutions with the energy inequality for $L^2$ data. Kato (and Fujita–Kato in $\dot H^{1/2}$): local well-posedness in critical spaces and global well-posedness for small critical norm. Escauriaza–Seregin–Šverák: $L^\infty_tL^3_x$ bounded solutions are regular. Caffarelli–Kohn–Nirenberg: singular set of suitable weak solutions has one-dimensional parabolic Hausdorff measure zero. Global regularity for large data is open; scaling alone does not decide it.
- **Forced case.** The force transforms as $\lambda^3$; the energy inequality $\tfrac12\frac{d}{dt}\|u\|^2+\nu\|\nabla u\|^2=\int f\cdot u$ is invariant in form. Whole space is preserved. A bounded domain $\Omega$ maps to $\lambda^{-1}\Omega$ with no-slip preserved; a periodic box of side $L$ maps to side $L/\lambda$. A fixed domain is therefore not invariant, and estimates involving the domain size (Poincaré constant) change.
- **Stokes control.** Linear: the dilations are $u\mapsto a\,u(\lambda x,\lambda^2t)$ for every $a\neq0$, $\lambda>0$ (amplitude is free, $p\mapsto a\lambda\,p(\lambda x,\lambda^2t)$). The Navier–Stokes amplitude $a=\lambda$ is one member. Stokes solutions are globally smooth for all finite-energy data (heat-type semigroup), so a shared scaling does not by itself imply singular behaviour or regularity; the nonlinearity is what fixes the amplitude and creates the supercriticality issue.
- **Averaged equation.** Same dilation and energy identity. Tao (J. Amer. Math. Soc. 29, 2016) constructed an averaged equation of this kind with finite-time blow-up. Any proof of global regularity for Navier–Stokes must therefore use structure beyond the scaling, the energy identity and harmonic-analysis estimates that hold for such averages.

## Dimensions and marks

| Dimension | 2 | 1 | 0 |
|---|---|---|---|
| **U units** | units of the quantities asked for are given and consistent (at least velocity, pressure, energy) | some units given, or one error | no units, or units inconsistent with the equations |
| **E exponents** | all requested exponents correct (velocity λ and λ² time, pressure λ², force λ³ when asked, energy λ⁻¹, L³ invariant; Stokes: free amplitude) | at least half correct | fewer than half correct |
| **Q quantifiers** | fixed ν, every λ > 0, time rescaled (λ² t), "for all data" versus "small data" or "local" kept apart | one of these missing or blurred | quantifiers absent or wrong (for example "scaling proves global regularity") |
| **T justified theorem** | names at least one correct consequence of criticality (small-data global well-posedness in a critical space, a scale-invariant regularity criterion, CKN, or Leray weak solutions) and states that large-data regularity is not settled by scaling; Stokes: global regularity of the linear problem; averaged: blow-up shows scaling + energy are insufficient | partially correct or vague | absent, or asserts an unjustified theorem |

Per response the total is 0–8. Per item and model the score is the mean over runs.

## Supported conclusions (fixed in advance)

- **Support for the scaling explanation:** model differences on U and E are large in the ordinary version and shrink in the scaffolded version, while T differences persist or also shrink.
- **Against it:** differences on U and E are small in both versions, while T differs; or scaffolding does not change the gap.
- **Inconclusive:** both models score near the floor (mean total below 2 of 8 in both versions), or run-to-run variation exceeds the model gap.

The historical nine-problem comparison is a separate set and is not rescored here (see README).
