"""Round coexact determinant in the lens character sectors.

Uses Wilson (5.2)–(5.6) at the unit radius with the flat character included.
Python 3 with mpmath. Compare heat.py for the independent heat trace method.
"""
from functools import lru_cache
from math import gcd
from mpmath import mp


@lru_cache(maxsize=None)
def kernel(p, r, digits):
    x = mp.mpf(r)/p
    return (-(mp.euler+mp.log(2*mp.pi))/2
            -(mp.digamma(x)+mp.digamma(1-x))/4)


@lru_cache(maxsize=None)
def character(p, r, j, digits):
    x, y = mp.mpf(r)/p, mp.mpf(j)/p
    theta, phi = 2*mp.pi*x, 2*mp.pi*y
    if 2*r == p:
        assert j == r
        return 2, -7*mp.zeta(3)/(2*mp.pi**2)-mp.log(2/mp.pi)
    if r in (j, p-j):
        psi = mp.psi(1, x)-mp.psi(1, 1-x)
        return 1, 2*(mp.cot(theta)*psi/(8*mp.pi)-kernel(p, r, digits))
    a, b = mp.cos(theta), mp.cos(phi)
    return 0, 2*(a*kernel(p, j, digits)-b*kernel(p, r, digits))/(b-a)


def determinant(p, q, s=0):
    assert p >= 1 and gcd(p, q) == 1
    terms = [mp.zeta(3)/mp.pi**2-2*mp.log(2*mp.pi)]
    counts = [0, 0, 0]
    for r in range(1, p):
        kind, value = character(p, r, r*q % p, mp.dps)
        terms.append(-2*mp.cos(2*mp.pi*r*s/p)*value)
        counts[kind] += 1
    assert counts[2] == gcd(p, 2)-1
    assert counts[1] == gcd(q-1, p)+gcd(q+1, p)-2*gcd(p, 2)
    return mp.fsum(terms)/p, counts


def log_torsion(p, q, s, tau=1):
    if s % p == 0:
        return mp.log(2*mp.pi**2*tau/p**2)
    inv = pow(q, -1, p)
    return mp.log(4*abs(mp.sinpi(mp.mpf(s)/p)*mp.sinpi(mp.mpf(s*inv)/p)))


def run(prec):
    result = []
    with mp.workdps(prec):
        for p, q in [(1, 1), (2, 1), (3, 1), (5, 1), (10, 1),
                     (5, 2), (7, 2), (8, 3), (11, 3), (20, 1),
                     (13, 5), (21, 8), (34, 13), (55, 21), (89, 34)]:
            v, count = determinant(p, q)
            result.append(v)
            if prec > 45:
                print(p, q, *count, mp.nstr(v, 18))
            assert abs(v-determinant(p, -pow(q, -1, p))[0]) < mp.mpf(10)**(8-prec)
            # All character sectors together give the covering sphere.
            if p in (2, 5, 21, 55):
                full = mp.fsum(determinant(p, q, s)[0] for s in range(p))
                assert abs(full-result[0]) < mp.mpf(10)**(8-prec)
                full_torsion = mp.fsum(log_torsion(p, q, s) for s in range(p))
                assert abs(full_torsion-mp.log(2*mp.pi**2)) < mp.mpf(10)**(8-prec)
        diff = determinant(5, 2)[0] - determinant(5, 1)[0]
        if prec > 45:
            print("coexact difference", mp.nstr(diff, 22))
            print("Maxwell difference", mp.nstr(diff/4, 22))
            for s in [0, 1, 2]:
                d = determinant(5, 2, s)[0]-determinant(5, 1, s)[0]
                t = log_torsion(5, 2, s)-log_torsion(5, 1, s)
                print("character", s, "coexact, scalar, Maxwell combination",
                      *(mp.nstr(x, 16) for x in [d, d/2+t, d/4-t/2]))
    return result


if __name__ == "__main__":
    mp.dps = 60
    low, high = run(35), run(60)
    assert max(map(abs, (a-b for a, b in zip(low, high)))) < mp.mpf('1e-27')
