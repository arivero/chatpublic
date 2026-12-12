# Lean proofs for angular Dirac residues

Lean 4.35.0, mathlib [56a00585](https://github.com/leanprover-community/mathlib4/commit/56a005855ea17e0b0958f73ec801ae140b0a1679). The toolchain and Lake manifest pin the dependencies. From this directory use

~~~sh
lake exe cache get
./verify.sh --external
~~~

The first command downloads the mathlib build cache for a fresh checkout. The default **./verify.sh** builds the library and checks every dependency report in [Audit.lean](Audit.lean) against the three permitted axioms. The optional **--external** step exports the named conclusions and their transitive dependencies once. It checks every requested theorem occurs in that file and supplies the same file to the Lean kernel, Nanoda and Lean4Lean. This path uses the 4.35.0 export tools, Python 3 and a temporary directory. The programs use different counting conventions. Counts of declarations include dependencies.

## Read the statements first

The main entry points in [AngularResidues.lean](AngularResidues.lean) refer to the complex Fourier sum. Every measurement is divided by the common factor $p=(d-2)/2$. An absolute weight is represented by a natural number $n$ and a flag specifying $n$ or $n+1/2$. In the invariant channel the opposite signs give the same reading.

| Result | Lean declaration in the Angular namespace | Scope |
|---|---|---|
| Scalar and spin sums | [channel_eq, kernel_angle, spin_angle, spin_channel_eq](AngularResidues/Fourier.lean) | The identity element contributes zero. A polynomial antidifference and root-of-unity orthogonality prove the discrete Green formula. |
| Inverse | [reconstruction](AngularResidues.lean), [spin_inverse](AngularResidues/Inverse.lean) | Every odd order and every character. The proof constructs a positive return time and works at any such time. |
| Twist energies | [scalar_energy, ns_energy](AngularResidues/Inverse.lean) | The quadratic scalar law and the piecewise linear spin-minus-scalar law at odd orders greater than one. |
| Sharp interval and unit arithmetic | [measured_bounds, critical_bounds, first_level, ground_pairing](AngularResidues/Measurements.lean) | The interval assumes positive normalized traces. The arithmetic assumes the displayed physical tests. |
| Three readings | [three_order_test, exact_test](AngularResidues.lean) | Arbitrary fixed finite mixtures with nonnegative real weights. At the smallest order $q$, require $n\le q$ for integers and $2n+1\le q$ for half-integers. |
| Sharpness | [sharp_design](AngularResidues.lean), [optimal_middle](AngularResidues/ThreeOrders.lean) | A two-component distribution attains the bound simultaneously at every intermediate odd order. The optimal continuous coordinate satisfies $b^2=ac$. |
| Aliasing | [finite_alias](AngularResidues/Measurements.lean) | Without a cutoff, arbitrarily high integer weights reduce to zero modulo every order in a finite set. |

The algebraic model starts at the determinant of a rotation in a normal two-plane. The analytic heat-kernel reduction, localized scaling limit, sphere spectrum, choice of free oscillator dynamics and physical state constraints remain in the written argument. The finite proofs do not establish priority, the Jacobi identity at all levels or a consistency condition for quantum gravity.
