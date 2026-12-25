# Programs and data for the freezing of the pairing field

These programs belong to the [paper one level up](../README.md). They need Python 3 with NumPy, SciPy and Matplotlib, a C++17 compiler with OpenMP and a processor with AVX-512.

```
sh build.sh                                   # tables and programs, about 20 seconds
OPENBLAS_NUM_THREADS=2 python3 checks.py      # check values, about one minute
```

| File | What it does |
|:--|:--|
| `reference.py` | Energy of a rotor cube (S154) at lowest order with the exact covariance of the links, for the 24 generators of $SU(5)$. Also the printed fits of Table S3 |
| `closed_form.py` | The same energy averaged over $O(10)$ as a closed function of the 28 scalar products |
| `tables.py`, `points.npz`, `cube_energy.hpp` | Fast version for 16 cubes at once, with 24 weighted points or all 256 |
| `model1.cpp` | Rotors with resets and a nearest-neighbour coupling, on $S^9$ or with `-DNC=4` on $S^3$ |
| `model2.cpp` | The effective Hamiltonian (S156): cube energy, resets and overlap factors in continuous imaginary time |
| `mixed.cpp` | Resets and ordinary motion with a nearest-neighbour coupling |
| `classical.cpp`, `loose.cpp` | Averages over trial states, the cheapest frozen lattice, and one rotor in a frozen environment |
| `full_formula.py`, `frozen_pattern.py` | The cube energy beyond lowest order in random gauge fields |
| `overlap_loss.py` | The lost overlap of a reset (S155) at lowest order, compared with the printed fit |
| `mean_field.py` | Order of the transition against the share of ordinary motion |
| `split_energy.py`, `split_energy.hpp` | Cube energy for separate groups on the colour and the weak components, for the [companion text](../tower.md) |
| `floors.cpp`, `floors_classical.cpp` | Simulation and cheapest frozen lattice for each floor of the tower. The group is set by environment variables, see below |
| `weak_lean.cpp` | Colour and weak gauge energy of a cube of independent rotors against the lean of the weak part: `./weak_lean 160000 5` |
| `leaning_checks.py` | Leaning, even and static state with the lost overlap (S155), the true generators and all orders in the coupling. The commands are in the file |
| `static_energy.py` | Common directions of the static lattices, and their energy at the freezing coupling with the full formula: `python3 static_energy.py 12 14 14` |
| `tower_figure.py`, `leaning.py` | Figures of the companion text |
| `scales.py` | Figure with the energies of the [two pictures](../overview.md#two-pictures) |
| `families.py` | Masses and mixings of three families that share one pairing force with their mirrors, for [this text](../mirror-mixing.md): `python3 families.py`, ten seconds |
| `strings.py` | Algebra of the pairs, bracket of $E_7$, singular fibres and the levels of one site, for [this text](../strings.md): `python3 strings.py`, a few seconds |
| `site_states.py` | All states of one site as representations that belong to $E_6$, $E_7$ and $E_8$, the levels by spin and the number of anticommuting masses, for [the same text](../strings.md): `python3 site_states.py`, a few seconds |
| `fifteen_and_one.py` | Pairs of the gauge $\mathbf5$ in three generations, charges of the partners, $E_7$ under $SU(5)\times SU(3)$ and the condition in six dimensions, for [this text](../fifteen-and-one.md): `python3 fifteen_and_one.py`, less than a second |
| `closer/` | Programs and data for closer rotors and for the two later companion texts, with their own [description](closer/README.md) |
| `evaluate.py`, `figures.py`, `figure2.py` | Energies by integration over $g_0^2$, crossings, figures |

`data/` holds one line per run. In the files of `model2` the entry `br` is $\rho$ times the length of imaginary time. `E`, `V` and `rate` come with their errors, `a1`, `a2`, `a3` are the mean overlaps over edges, face diagonals and body diagonals, `S` and `chi` are the equal-time and static responses at the momenta $(0,0,0)$, $(\pi,0,0)$, $(\pi,\pi,0)$ and $(\pi,\pi,\pi)$. All energies are in units of $1/a$.

| File in `data/` | Runs |
|:--|:--|
| `model1.txt` | Nearest-neighbour model, random and aligned starts |
| `model2-fit.txt` | Printed fit for the cube energy, $4^3$ |
| `model2-moving.txt` | Moving state, direct formula: all 256 points (`mov`) and 24 points (`mov24`), $4^3$ to $10^3$, four reset rates |
| `model2-noloss.txt` | The same without loss of overlap |
| `model2-frozen.txt` | Aligned starts at three temperatures |
| `model2-starts.txt` | Five starts at $g_0=0.01$, and random starts beyond the crossing |
| `mixed.txt` | Resets and ordinary motion |
| `frozen-pattern.txt` | Cost of the frozen pattern against its spread |
| `frozen_lattice.bin` | The cheapest frozen lattice found, $4^3$ nodes, 32-bit floats |
| `floors.txt` | Runs of `floors.cpp`: five versions with equal couplings, and the Standard Model with the coupling ratios of nature |
| `resets-s3.txt` | Resets on $S^3$, alone and with ordinary motion |
| `leaning.txt` | Order of the weak part on $S^5\times S^3$ for four ratios of the couplings, with up to three lattice sizes, two starts and two temperatures. The first line names the columns |
| `static/` | The cheapest static lattices found at lowest order for ten versions, $4^3$ nodes, 32-bit floats |

`floors` reads the strengths `CZ` and `CW` of the two groups, the range of $X$ (`ORB=1` for $S^5\times S^3$ with two fifths of $X$ in the weak part, `ORB=0` for $S^9$), the number of generators `DIMG` for the lost overlap, and a label `GROUP`. The Standard Model with equal couplings is

```
CZ=.28 CW=.30 ORB=1 DIMG=12 GROUP=SM ./floors 4 2 .0412 20 random 1200 200 1 0 1 run -
```

The numbers after the program are the lattice size, the reset rate, the coupling, the length of imaginary time in resets, the start, the sweeps, the sweeps discarded and the seed. The start `weak` begins with a common weak part and random colour parts. A file name in the place of `-` receives a time series, with the orders of the colour and of the weak part in the sixth and seventh column. In the output `zw` precedes the equal-time responses of the colour and of the weak part and the two static ones.
