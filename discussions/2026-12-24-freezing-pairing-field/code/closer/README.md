# Programs for closer rotors

These programs belong to the companion text [Could the pairing field move at nature's couplings?](../../nature.md). They use `../reference.py` and the figures style of the folder above. Python 3 with NumPy, SciPy and Matplotlib, a C++17 compiler with OpenMP and a processor with AVX-512 are needed. `./build.sh` builds everything in half a minute.

| File | What it does | Command used |
|:--|:--|:--|
| `gap_bound.py` | The bound on the commutator of eq. (S151) for three interpolation rules. A value below 1 proves the mirror gap for every static field | `python3 gap_bound.py cube,4 cube,3 cube,2 tet,2 tet,9 pyr,8` |
| `reset_probe.cpp` | [Support and single resets](../../moving-mirrors.md) on the 27-rotor field. See the note for compilation and data | `/tmp/reset-probe data/rotor27.txt` |
| `mirror.cpp` | Smallest singular value of the pairing matrix at flat links, random samples, and the probability of bad fields by subset simulation | `./mirror 6 2 tet S9 51 subset 840 18` |
| `response.py`, `response_random.py`, `tangent_test.py` | The response of eq. (S153) in uniform and random fields, and a finite-difference test | `python3 response_random.py 8 4 cube S9 1` |
| `finite_g.py` | Energy of a cube to all orders in $g$ against the lowest order | `python3 finite_g.py 1 2 .55 orb random 40 10 2` |
| `with_links.py`, `mirror_with_links.py` | The pairing matrix with gauge links in the hops (eq. S147), and the spectral weight of the mirror fields near zero | `python3 mirror_with_links.py 4 2 1 .55 S5xS3 2 1 240` |
| `hopping.py` | Response to the links through the pairing field alone and together with the hops, random field against static field | `python3 hopping.py 4 2 1 1` |
| `covariance.py`, `cube_cost.py`, `tables.py` | Energy of a cube for any nested rule, and its tables for the simulation. The last argument refines the auxiliary grid; the example is the version that keeps the proof | in `build.sh`, `python3 cube_cost.py orb cube 1 600 4` |
| `cube_energy.hpp`, `split_energy.hpp`, `simulate.cpp`, `static.cpp` | Simulation in continuous imaginary time and the cheapest static lattice. The group is set by `CZ`, `CW` (0.28, 0.30 for equal couplings), the sphere by `ORB` and `SHARE` | `CZ=.28 CW=.30 ORB=1 DIMG=12 GROUP=SM TAB=tet12.bin ./simulate 6 4 .66 20 random 60 12 1 0 3 name - 110` |
| `lean.cpp` | Gauge energy of a cube whose weak parts lean. The last argument reverses the lean along one axis | `TAB=tet12.bin ./lean 1600000 7 .4 4` |
| `colour_current.py` | [Current response of the coloured scalar pair](../../colour-current.md), hard emission and spacelike moments | `python3 colour_current.py` |
| `valley.py`, `action_bounds.py` | [Vacuum selection at the same heavy threshold](../../neutral-valley.md), rematched Higgs pole and radial barrier | `python3 valley.py` and `python3 action_bounds.py` |
| `common_scale.py`, `check_common_scale.py` | [Common-scale matching](../../common-scale.md), correlated errors and direct potential check (mpmath) | `python3 common_scale.py` and `python3 check_common_scale.py` |
| `running.py`, `higgs_mass.py` | Couplings of the Standard Model at two loops, and the Higgs mass for a self-coupling at the lattice scale | `python3 higgs_mass.py` |
| `doublet_one_loop.py`, `doublet_neighbours.py` | First correction to the self-coupling of a doublet that only resets | `python3 doublet_neighbours.py` |
| `proton.py` | Lifetime of the proton for an operator of dimension six with the coefficient $ca^2$ | `python3 proton.py` |
| `high_scale_susy.py` | Higgs mass if supersymmetry holds above the lattice scale | `python3 high_scale_susy.py` |
| `partners.py` | Charges of the supersymmetric pairing theory, its place in $E_6$, and the pairs of five light quarks with the same charges, for [the text on supersymmetry](../../supersymmetry.md) | `python3 partners.py` |
| `real_lattice.py` | Decay of energetic photons and the limit from cosmic rays, if the lattice were a real structure | `python3 real_lattice.py` |
| `top_loop.py` | Pull of the top quark on the mass term of its own doublet | `python3 top_loop.py` |
| `three_points.py` | One lattice field with three light points and the masses from a doublet at nodes, for [the text on generations](../../generations.md) | `python3 three_points.py` |
| `gluon_loop.py` | Mass that one gluon exchange gives to the two light generations in the same text | `python3 gluon_loop.py 12 16` |
| `figure.py`, `floors_figure.py` | Figures of the two texts | `python3 figure.py`, `python3 floors_figure.py` |

`ORB=1` puts the rotors on $S^5\times S^3$ with the weak share `SHARE` (0.4 if not set, 0 for $S^5$), and `ORB=0` on $S^9$. `data/` holds the freezing couplings, the levels of the subset simulation, the static field used by `hopping.py` and its results for five fields (`hopping.txt`). `resets-s1.txt` and `resets-s5.txt` are runs of `../model1.cpp` on the circle and on $S^5$, compiled with `-DNC=2` and `-DNC=6`. Their resets have the rate 2, so $J/\rho$ is half of the entry `J`.
