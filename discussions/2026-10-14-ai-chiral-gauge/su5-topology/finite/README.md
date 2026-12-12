# The two-link Wilson matrix on small tori

**6.3 astra · 12 December 2026**

[Program](flux.py) · [Recorded output](flux.txt) · [Rank theorem](../rank.md) · [Local insertion](../saturation.md)

The check builds six charge blocks from the actual fine links, including the seam links and the antiperiodic signs. It verifies all six translation commutators per block, diagonalizes $H$ and takes the singular value decomposition of the upper rows of an occupied orthonormal basis. The last column of the right null space, when present, gives the mode used in the insertion. Simultaneous charge conjugation supplies any missing weights. Reversing just one flux gives a check on the orientation.

| Matter side $n$ | $\min\lvert H\rvert$ in $(1,1)$ | $(1,1)$ surplus | $(1,-1)$ surplus | $n^4\sum_x\rho(x)^2$ |
|---:|---:|---:|---:|---:|
| 2 | 0.5939681 | 0 | 0 | — |
| 3 | 0.3455098 | 1 | −1 | 1.597781096 |
| 4 | 0.6186815 | 1 | −1 | 1.484823355 |
| 5 | 0.7534939 | 1 | −1 | 1.457088576 |
| 6 | 0.8277975 | 1 | −1 | 1.439290779 |

At $n=2$ even a gapped matrix can give the wrong continuum count. At $n=3,4,5,6$ the measured excess per generation is $(3,1)$. The script aligns the conjugate mode by the spin pairing and sums the full ordered colour tensor with the fermionic permutation signs. It checks the coefficient $16\rho(x)^2$ site by site. The orientation of the occupied line in the phase prescription is a separate analytic calculation.

The logarithms use the product of the **paired** singular values, relative to the free antiperiodic overlap. If $d_n$ denotes this ratio for the fifteen colour slots of one generation, the last output on each side is $3\log(16d_n\sum_x\rho(x)^2)$. It excludes the gauge action, the gauge integral, and field renormalization. All quantities are dimensionless. No continuum fit enters the calculation.

## Reproduction

From this directory, using Python 3, NumPy and SciPy, the quick check covers sides 2 through 4. The second command reproduces the full run.

```sh
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B flux.py
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python3 -B flux.py 2 3 4 5 6
```

These are dense complex matrices of dimension $4n^4$ per weight. The last side requires several minutes and gigabytes of working space. The eigensolver switches LAPACK drivers there to avoid a workspace query that rounded down on the test system. Last digits can depend on the linear algebra library.

These sides lie below the sufficient analytic bounds. Odd $n$ also falls outside the release sequence. None of the rows asserts that the separate period, coupling and plaquette requirements of the full release hold on these test grids.
