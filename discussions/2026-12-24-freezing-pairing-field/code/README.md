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
| `model1.cpp` | Rotors with resets and a nearest-neighbour coupling |
| `model2.cpp` | The effective Hamiltonian (S156): cube energy, resets and overlap factors in continuous imaginary time |
| `mixed.cpp` | Resets and ordinary motion with a nearest-neighbour coupling |
| `classical.cpp`, `loose.cpp` | Averages over trial states, the cheapest frozen lattice, and one rotor in a frozen environment |
| `full_formula.py`, `frozen_pattern.py` | The cube energy beyond lowest order in random gauge fields |
| `overlap_loss.py` | The lost overlap of a reset (S155) at lowest order, compared with the printed fit |
| `mean_field.py` | Order of the transition against the share of ordinary motion |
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
