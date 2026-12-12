#!/usr/bin/env python3
"""Independent finite checks for the residue and oscillator calculations.

Run with Python 3.10+ and the standard library. All energies in checks of
twisted sectors are PER REAL direction (use a conjugate pair for a field).
"""

from fractions import Fraction as F
from math import comb, cos, cosh, exp, fsum, pi, sin, sinh, sqrt


def bernoulli(a):
    x = a % 1
    return x * (x - 1) + F(1, 6)


def fixed_locus(q, j, bundle):
    """Sum actual rotation characters, with p/N = 1/2."""
    def term(k):
        x = pi * k / q
        trace = {"spin": (-1)**k * cos(x), "scalar": 1.0,
                 "forms": cos(x)**2}[bundle]
        return trace * cos(2 * j * x) / (4 * sin(x)**2)
    return 0.5 * fsum(term(k) for k in range(1, q))


def normalize(values):
    q = len(values)
    w0 = values[0] / (q*q - 1)
    return [(v + w0) / (q*q) for v in values]


def scalar_green(q):
    """Inverse of the cyclic second difference off the constant mode.

    Solve 2u[j]-u[j-1]-u[j+1]=(q*delta[j,0]-1)/2.
    Reflection symmetry gives the first step, sum(u)=0 fixes the origin.
    """
    u = [F(0), -F(q-1, 4)]
    for _ in range(1, q - 1):
        u.append(2*u[-1] - u[-2] + F(1, 2))
    mean = sum(u) / q
    return [v - mean for v in u]


def spin_to_boson(w, j):
    """Invert the doubling relation on the complete orbit of j mod q."""
    q = len(w)
    k, scale, result = j, F(1), F(0)
    while True:
        result += scale * w[k]
        scale /= 2
        k = (2 * k) % q
        if k == j:
            return result / (1 - scale)


def check_characters():
    error, count = 0.0, 0
    for q in range(3, 62, 2):
        u = scalar_green(q)
        # Each possible eigenvalue of any positive lifted trace is one vertex.
        vertices = [v / (q*q-1) for v in u]
        assert max(vertices) == F(1, 24) and min(vertices) == -F(1, 48)
        assert [j for j, v in enumerate(vertices) if v == F(1, 24)] == [0]
        assert [j for j, v in enumerate(vertices) if v == -F(1, 48)] == [
            (q-1)//2, (q+1)//2]
        for twice_weight in range(1-q, q):
            m = (twice_weight + q*(twice_weight % 2))//2 % q
            weight = F(twice_weight, 2)
            correction = (weight**2 - F(1, 4) if twice_weight % 2
                          else weight**2 - q*abs(weight))
            limit = -F(1, 48) if twice_weight % 2 else F(1, 24)
            assert vertices[m] == limit + correction / (4*(q*q-1))
        # Average the two characters of the order-q spin lift.
        s = [sum(u[(j + shift) % q] for shift in ((q-1)//2, (q+1)//2))/2
             for j in range(q)]
        h = [(2*u[j] + u[j-1] + u[(j+1) % q]) / 4 for j in range(q)]
        for name, exact in (("spin", s), ("scalar", u), ("forms", h)):
            for j in range(q):
                error = max(error, abs(fixed_locus(q, j, name) - float(exact[j])))
        spin, scalar, forms = map(normalize, (s, u, h))
        for j in range(q):
            a = F(j, q)
            b = spin_to_boson(spin, j)
            assert b == -scalar[j] == -bernoulli(a)/4
            assert spin[j] == bernoulli(a + F(1, 2))/4
            assert b + spin[j] == -F(1, 16) + min(a, 1-a)/4
            assert forms[j] - scalar[j] == (-F(1, 8*(q+1)) if j == 0
                                             else F(1, 8*q*(q+1)))
            if (q, j) in [(3, 0), (3, 1), (5, 1), (5, 2)]:
                print(f"q={q}, j={j}  boson {b}  NS {b+spin[j]}  "
                      f"forms - scalar {forms[j]-scalar[j]}")
            count += 1
    assert error < 1e-10
    print(f"{count} channels, exact inversion. Largest direct sum error {error:.2e}")


def sphere_defect(q, j, spin, t):
    """Heat trace on the round sphere via actual angular multiplicities.

    Count weights m with exp(2 pi i m/q) * (-1)^spin = exp(2 pi i j/q).
    The k-th spin multiplet has j_spin=k+1/2 and eigenvalue (k+1)^2
    for D^2. Two signs cancel rank two. Use the UNSHIFTED scalar.
    Divide by 4 = 2 poles times 2 from N/p.
    """
    def contribution(k):
        top = 2*k + int(spin)
        multiplicity = sum((m + int(spin)*q - 2*j) % (2*q) == 0
                           for m in range(-top, top+1, 2))
        lam = (k+1)**2 if spin else k*(k+1)
        return (q*multiplicity - (top+1)) * exp(-t*lam)
    return fsum(contribution(k) for k in range(1+int(sqrt(60/t)))) / 4


def check_sphere():
    error = 0.0
    for q in (3, 5, 7, 9):
        for j in range(q):
            for spin in (False, True):
                # Cancel terms of orders t, t^2, t^3 and t^4 by extrapolation.
                values = [sphere_defect(q, j, spin, 0.002/2**k) for k in range(5)]
                for order in range(1, len(values)):
                    values = [(2**order*y-x)/(2**order-1)
                              for x, y in zip(values, values[1:])]
                target = fixed_locus(q, j, "spin" if spin else "scalar")
                error = max(error, abs(values[0]-target))
    assert error < 2e-9, error
    print(f"Sphere heat traces at q=3,5,7,9. Largest extrapolation error {error:.2e}")


def localized_trace(q, j, spin, u):
    """Gaussian normal integral with ALL rotations, including the identity."""
    def term(k):
        x = pi*k/q
        character = (-1)**k*cos(x) if spin else 1.0
        return character*cos(2*j*x) / (2*(cosh(u)-cos(2*x)))
    return fsum(term(k) for k in range(q))/q


def check_angular_modes():
    error = 0.0
    for q in (1, 3, 5, 9, 15):
        for j in range(q):
            for spin in (False, True):
                for u in (0.18, 0.75, 2.0):
                    # Independent direct sum of integer/half-integer modes.
                    a = j/q + 0.5*spin
                    modes = fsum(exp(-u*q*abs(n+a)) for n in range(-250, 251))
                    prefactor = 4*sinh(u/2) if spin else 2*sinh(u)
                    observed = prefactor * localized_trace(q, j, spin, u)
                    error = max(error, abs(modes-observed))
    assert error < 1e-11, error
    print(f"Localized angular traces. Largest absolute error {error:.2e}")


def projected_fermions(n, last):
    """Remove common bosons. Count NS odd parity and one Ramond chirality.

    Exponents are in half units, measured above the respective lowest levels.
    """
    def product(start):
        order = 2*last + 1
        coeff = [1] + [0]*order
        for freq in range(start, order + 1, 2):
            new = [0]*(order+1)
            for k in range(min(n, order//freq)+1):
                shift = k*freq
                for i in range(order+1-shift):
                    new[i+shift] += comb(n, k)*coeff[i]
            coeff = new
        return coeff
    ns = product(1)[1::2]
    ramond = [v * 2**(n//2-1) for v in product(2)[0::2]]
    return ns, ramond


def check_three_orders():
    """Positive mixtures. Unlike the twist table, use R=W/p with p=N/2."""
    def reading(q, weights):
        # Use the cyclic difference equation, independent of interpolation.
        g = scalar_green(q)
        return sum(2 * w * g[((k + q*(k % 2))//2) % q]
                   for k, w in weights.items()) / (q*q-1)

    def coord(q):
        return F(q-1, q+1)

    def gap(a, b, c):
        return (b-a)*(c-b)/(4*b)

    # Keys are twice the absolute normal weight.
    orders = (3, 5, 7)
    high = {2: F(5, 8), 3: F(3, 8)}
    low = {0: F(3, 8), 1: F(5, 8)}
    assert [reading(q, high) for q in orders] == [F(1, 192), 0, F(1, 192)]
    assert [reading(q, low) for q in orders] == [F(1, 192)]*3
    assert [reading(q, {210: F(1)}) for q in orders] == [F(1, 12)]*3
    count = 0
    for first in range(3, 22, 2):
        a = coord(first)
        allowed = list(range(0, 2*first+1, 2)) + list(range(1, first+1, 2))
        weights = {k: F(k+1, sum(i+1 for i in allowed)) for k in allowed}
        mass = sum(w for k, w in weights.items() if k >= 2)
        moment = sum(w*((k//2)*(k//2+1)//2) for k, w in weights.items())
        for last in range(first+4, 36, 2):
            c = coord(last)
            peaks = {2: 1-a*c, 3: a*c}
            top = reading(first, peaks)
            assert top == reading(last, peaks)
            for middle in range(first+2, last, 2):
                count += 1
                b = coord(middle)
                g = gap(a, b, c)
                assert g == top - reading(middle, peaks) > 0
                x, y, z = (reading(q, weights) for q in (first, middle, last))
                assert (c-b)*a*(x-y)+(b-a)*c*(z-y) == (b-a)*(c-b)*(c-a)*moment/4
                assert mass*g <= moment*g <= max(x-y, z-y)
    print(f"Sharp three-order tests: {count} triples. Orders 3, 5, 7 give gap 1/192.")


def check_levels():
    # Keep the heat calculation independent of the oscillator vacuum sums.
    for d in range(3, 65):
        n = d-2
        p = F(n, 2)
        spin = p*(F(1, 6)-F(1, 4))
        relative = spin - p/6
        assert spin == -n*bernoulli(F(0))/4
        assert relative == n*(bernoulli(F(1, 2))-bernoulli(F(0)))/2
        assert (spin == -1) == (d == 26)
        assert (relative == -1) == (d == 10)
    for n in range(2, 18, 2):
        ns, ramond = projected_fermions(n, 24)
        assert (ns == ramond) == (n == 8)
        if n == 8:
            print("Projected NS and Ramond fermions agree through level 24.")
            print("First five multiplicities without common bosons:", ns[:5])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all exact checks execute.")
    check_characters()
    check_sphere()
    check_angular_modes()
    check_three_orders()
    check_levels()
