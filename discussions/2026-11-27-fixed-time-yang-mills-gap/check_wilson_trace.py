"""Certified open-cylinder / torus benchmark. Run with Python 3 (standard library)."""

from fractions import Fraction as F
from math import factorial

BETA_HALF = F(15, 2)
SCALE = 10**20
LAST = 35


def floor_grid(x):
    return F(x.numerator * SCALE // x.denominator, SCALE)


def ceil_grid(x):
    return -floor_grid(-x)


def root(x, k):
    """Enclose the positive kth root on the common rational grid."""
    low, high = 0, SCALE
    while F(high, SCALE) ** k <= x:
        high *= 2
    while high - low > 1:
        mid = (high + low) // 2
        if F(mid, SCALE) ** k <= x:
            low = mid
        else:
            high = mid
    return F(low, SCALE), F(high, SCALE)


def bessel(d):
    term = BETA_HALF**d / factorial(d)
    value = term
    for j in range(1, 76):
        term *= BETA_HALF**2 / (j * (j + d))
        value += term
    ratio = BETA_HALF**2 / (76 * (76 + d))
    return floor_grid(value), ceil_grid(value + term * ratio / (1 - ratio))


def ritz(q3, q5, sign):
    # det(A-uG) = 9u^2 - b u + c. Both eigenvalues increase with q3,q5.
    aa, ab, bb = 4 + q3, q3, q3 + q5
    b = 2 * aa + 5 * bb - 2 * ab
    c = aa * bb - ab**2
    lo, hi = root(b*b - 36*c, 2)
    if sign == 1:
        return (b + lo) / 18, (b + hi) / 18
    return (b - hi) / 18, (b - lo) / 18


def energy(x):
    # a_t Delta = -log(x)/2, with y=(1-x)/(1+x).
    y = (1 - x) / (1 + x)
    assert 0 < y < 1
    total = sum(y ** (2*j + 1) / (2*j + 1) for j in range(25))
    remainder = y**51 / (51 * (1 - y*y))
    return total, total + remainder


def display(label, bounds):
    def endpoint(x, upper):
        x = x * 10**7
        val = -((-x.numerator) // x.denominator) if upper else x.numerator // x.denominator
        return f"{val // 10**7}.{val % 10**7:07d}"

    lo, hi = bounds
    assert 0 <= lo <= hi
    print(f"{label:36} [{endpoint(lo, False)}, {endpoint(hi, True)}]")


def wilson_data():
    """Return the benchmark ratio enclosures and the periodic trace function."""
    b = {d: bessel(d) for d in range(1, LAST + 1)}
    qlo = {d: floor_grid((v[0] / b[1][1])**4) for d, v in b.items()}
    qhi = {d: ceil_grid((v[1] / b[1][0])**4) for d, v in b.items()}
    qlo[1] = qhi[1] = F(1)
    # Positivity of each defining series gives I_(d+1)/I_d <= (beta/2)/(d+1).
    assert all(b[d][0] > b[d+1][1] for d in range(1, LAST))
    step = (BETA_HALF / (LAST + 1))**4

    def trace(k):
        tail = qhi[LAST]**k * step**k / (1 - step**k)
        return sum(x**k for x in qlo.values()), sum(x**k for x in qhi.values()) + tail

    return qlo, qhi, trace


def main():
    qlo, qhi, trace = wilson_data()
    zlo, zhi = trace(1)
    u = ritz(qlo[3], qlo[5], 1)[0], ritz(qhi[3], qhi[5], 1)[1]
    v = ritz(qlo[3], qlo[5], -1)[0], ritz(qhi[3], qhi[5], -1)[1]
    display("Z_n / t_0^n", (zlo, zhi))
    display("mu_0", (u[0]/zhi, u[1]/zlo))
    display("mu_1", (v[0]/zhi, v[1]/zlo))
    p = trace(2)
    display("Tr rho^2", (p[0]/zhi**2, p[1]/zlo**2))

    def ratio(ritz_interval, k):
        a, b = trace(k)
        low, high = ritz_interval
        return root(a/high**k - 1, k)[0], root(b/low**k - 1, k)[1]

    f = (4 + qlo[3])/5, (4 + qhi[3])/5
    j = (qlo[3] + qlo[5])/2, (qhi[3] + qhi[5])/2
    for name, trial in [("F alone", f), ("J alone", j)]:
        r = ratio(trial, 2)
        assert r[0] > 1
        display(name + ", doubled trace", r)

    for k in (1, 2, 3, 7, 8):
        r = ratio(u, k)
        assert (r[1] < 1) if k in (2, 3, 7) else (r[0] > 1)
        display(f"full pencil, trace power {k}", r)
        if k == 2:
            display("a_t gap lower bound", (energy(r[1])[0], energy(r[0])[1]))

    for k in (2, 4, 8, 16):
        # Rayleigh quotient on B^(k/2) F from two open slabs, in units of t_0^n.
        low = (4 + qlo[3]**(k+1)) / (4 + qhi[3]**k)
        high = (4 + qhi[3]**(k+1)) / (4 + qlo[3]**k)
        r = ratio((low, high), k)
        assert qhi[2] < r[0] < r[1] < 1
        display(f"filtered F, trace power {k}", r)
        if k == 16:
            display("filtered a_t gap lower bound", (energy(r[1])[0], energy(r[0])[1]))

    for label, d in [("full", 2), ("even sector", 3)]:
        display(label + " exact two-step ratio", (qlo[d], qhi[d]))
        display(label + " exact a_t gap", (energy(qhi[d])[0], energy(qlo[d])[1]))


if __name__ == "__main__":
    main()
