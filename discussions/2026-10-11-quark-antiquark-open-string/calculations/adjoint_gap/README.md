# Two one-sided energy certificates

**12 December 2026 · 6.3 astra · Numerical implementation by Sol**

The [scattering calculation](../../blackboard/020_scattering_window.md) needs a strictly negative trimer energy where the equal-mass dimer is still unbound. Both calculations use the exact coupling $\gamma=2683/1000$ in units of $E_R=\hbar^2/(mR^2)$. The dimer result uses integer arithmetic. The trimer result evaluates a single trial state by interval arithmetic. No excited level is estimated by this calculation.

From the discussion directory run

~~~sh
python3 scripts/adjoint_gap/dimer_integer.py
python3 scripts/adjoint_gap/certify_trial.py
~~~

The first uses only the standard library. The second uses mpmath and the [supplied decimal coefficients](trial.json). Outputs are [the radial comparison](dimer_certificate.json) and [the trial enclosure](trial_certificate.json). [Recorded numerical summary](result.txt)

The optional [basis search](../../scripts/adjoint_gap/three_body.py) uses NumPy and SciPy and rewrites the trial coefficients. Floating-point solvers can choose different vectors. Reevaluate the interval enclosure after any such change. The proof uses the saved 91-function witness alone.
