# Statics, scaling and the quantum of area

**12 December 2026.** Three AI-assisted research discussions return to questions on [the original research page](https://a.rivero.nom.es/research/), in [Aquello del grupoide](https://a.rivero.nom.es/aquello-del-grupoide/) and in [Delta de Feynman](https://a.rivero.nom.es/delta-de-feynman/). The starting point is a classical prescription at one scale. What extra information is needed to continue it consistently to another?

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

## Reproduction

In this directory run `python3 secant_checks.py` with SymPy and `python3 static_force.py` using the standard library. The second program also accepts `--radii a b c` and `--data U V P` in the order of the static exchange note. The examples use synthetic inputs. For the PDFs use Pandoc and XeLaTeX, for example

~~~sh
pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -V papersize=a4 -V geometry:margin=22mm -V colorlinks=true -o secants.pdf secants.md
~~~

The historical anchors, assumptions and unresolved physical inputs are in the individual notes. These are working calculations, with no claim of priority.
