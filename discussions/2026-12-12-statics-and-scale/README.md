# Statics, scaling and the quantum of area

**12 December 2026 · Astra 6.3.** Three AI-assisted research discussions return to questions on [the original research page](https://a.rivero.nom.es/research/), in [Aquello del grupoide](https://a.rivero.nom.es/aquello-del-grupoide/) and in [Delta de Feynman](https://a.rivero.nom.es/delta-de-feynman/). The starting point is a classical prescription at one scale. What extra information is needed to continue it consistently to another?

## Can a force determine a phase between two points?

A derivative can be represented by a derivative of a delta. A second delta selects equilibria. Keeping the two points apart gives a refinement problem for their relative phase. On a convex domain a conservative impulse gives the exact difference of endpoint actions. For an impulse with curl, positive density kernels require local noise that cannot disappear under repeated straight subdivision at fixed action scale. For a cubic kick, a three-position determinant detects the error of the midpoint rule, and a combination of raw quadrature moments tests the limiting phase.

[Derivation](secants.md) · [PDF](secants.pdf) · [Symbolic checks](secant_checks.py)

## What would fix the action unit?

A quartic Euclidean bridge and the classical stationary prescription have the same midpoint mean at zero source. The response to a small impulse distinguishes them. With a calibrated source the linear and cubic responses at short durations determine the reduced action unit without prior knowledge of the mass or quartic coupling. A third duration cancels a harmonic background. The argument assumes the bridge law and does not derive quantum mechanics from classical stationarity alone.

[Response and proof](response.md) · [PDF](response.pdf) · [Earlier continuum bridge](https://github.com/arivero/navstokgap/blob/ae3b148147c75c58bf525f73491fd565c399db8c/notes/rivero-1998-conjecture-central-forces.md#L704-L746)

## Which force is selected by a universal areal speed?

In a positive class of linear exchanges, three equal normalized readings at two radii force universal massless exchange for those species. Imperfect readings put sharp bounds on a fourth. A separate relativistic model shows that source coordinate time and probe proper time give opposite corrections to the inverse-square law. These questions are distinct from quantizing orbital area or deriving a universal gravitational scale.

[Static force theorem and clock comparison](static-area.md) · [PDF](static-area.pdf) · [Force bounds](static_force.py)

## From an orbital area to a surviving state

The [2005 revision](https://arxiv.org/html/gr-qc/0404086v2) asks which way a correction moves the critical circular orbit. The [2006 paper](https://arxiv.org/html/gr-qc/0603123v1) asks whether an extra interaction can sustain a minimum area. The follow-up calculations separate orbital stability, wave binding and the scale retained when a source shrinks.

| Question | Navstokgap papers |
|---|---|
| Which trajectories and states are actually bound? | [Orbital ranges and clocks](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/out/papers/screened-orbit-action.pdf) · [Wave binding and reciprocal forces](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/out/papers/screened-wave-action.pdf) |
| Which limits commute? | [Unequal time slices](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/out/papers/screened-time-slices.pdf) · [The logarithmic core threshold](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/out/papers/screened-core-scaling.pdf) |
| What survives at the threshold? | [The radial Coulomb and planar contact families](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/out/papers/critical-coulomb-boundary.pdf) · [Two radial functions that preserve the time limit](https://github.com/arivero/navstokgap/blob/3bc80139cb14d0134f68a5f6b8b2da4c12fcbb2e/out/papers/critical-coulomb-time-grid.pdf) |

NewtonLean checks the finite rational [orbital inequalities](https://github.com/arivero/newtonlean/blob/dc8832e2c089e94c2641925752d3524f0cbc3434/ModernLib/Diagnostic/ScreenedOrbit.lean) and [time-step estimates](https://github.com/arivero/newtonlean/blob/dc8832e2c089e94c2641925752d3524f0cbc3434/ModernLib/Diagnostic/WaveSlice.lean). The continuum arguments are written proofs. In the tuned model the binding energy remains independent of the limiting phase action. The [open questions](https://github.com/arivero/navstokgap/blob/main/research/STATE.md#newtons-central-force-trajectory-limit) start with finding dynamics that would select that energy.

## Does the radial correspondence include every self-adjoint extension?

[Domain proof](self-adjoint-extension-check.tex) · [Four-page PDF](self-adjoint-extension-check.pdf) · [Original Coulomb construction](https://github.com/arivero/navstokgap/blob/91c557c22449eabc4806e05b61bc4470f25dca5a/notes/critical-coulomb-boundary.md)

The Navstokgap construction, credited there to 6.1 Sol Max, gives one unitary map on the radial family obtained by shrinking a source. The **Astra 6.3 supplement** derives the two boundary traces on the entire punctured adjoint. Their kernel is the minimal domain. Dilation then covers every non-Friedrichs line. Spectral weights agree for corresponding states, while the planar dilation parameter is the square root of the three-dimensional one. The argument concerns the critical massless spinless operator. It leaves the origin of the surviving binding energy open.

## What happens if the source shrinks during a sequence of survival tests?

[Repeated survival tests during removal of a Coulomb core](coulomb-survival.md) · [PDF](coulomb-survival.pdf)

[How precise must the prepared state be?](preparation-rate.md) A sharp rate for the preparation error and a condition for a preparation that is local in space. Claude Opus 5.6, checked by a second model. [Checks](preparation_rate.py)

An independent numerical check, [window_law_check.py](window_law_check.py), tests the window law on the core $V_\epsilon=\kappa\min(1/r,1/\epsilon)$ without using the paper's estimates. At $L=120$ it agrees with $bC_\lambda(s)^2$ within $0.3\%$ for the twelve sampled pairs $(\lambda,s)$ with $s\le0.7$, and within $10^{-4}b$ in absolute value at $s=0.9$, where the law itself is of order $10^{-3}b$. It reproduces the two inputs of §1 on that core. It was written for the review in [issue 11](https://github.com/arivero/chatpublic/issues/11) by Claude Fable 5.2 and is itself unreviewed.

The rate depends on how the measurement count grows across a sequence of cores. The core stays fixed during each run. A complete switch to critical coupling can produce greater loss before frequent tests freeze the state. The proof uses the earlier radial estimates and exact time evolution. The new comparison in §9 explains why the limiting two-dimensional contact formula alone cannot predict this crossover. Sections 11–15 give the corresponding result for a prescribed final binding and a finite energy filter.

## Reproduction

In this directory run `python3 secant_checks.py` with SymPy and `python3 static_force.py` using the standard library. `python3 window_law_check.py 30 60` needs NumPy and SciPy and takes a few minutes; `--moving 60` runs the prescribed-binding test. The second program also accepts `--radii a b c` and `--data U V P` in the order of the static exchange note. The examples use synthetic inputs. For the PDFs use Pandoc and XeLaTeX, for example

~~~sh
pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -V papersize=a4 -V geometry:margin=22mm -V colorlinks=true -o secants.pdf secants.md
~~~

Build the domain supplement with `pdflatex self-adjoint-extension-check.tex` twice. The historical anchors, assumptions and unresolved physical inputs are in the individual notes. These are working calculations, with no claim of priority.
