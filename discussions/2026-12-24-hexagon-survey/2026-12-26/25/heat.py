"""Independent relative scalar and one-form determinants on Berger quotients.

Shell projection uses integer congruences, including the two ends of the
holomorphic rows. The continuous and discrete tail bounds exclude rounding;
the last table compares two heat cutoffs and arithmetic precisions.
"""
from functools import lru_cache
from fractions import Fraction as F
from math import gcd
from mpmath import mp
from invert import count
from round_lens import determinant, log_torsion


def character_count(p, q, m, j, s):
    return count(p, q, m, j, s)+(count(p, q, m, j, -s) if m else 0)


def ends(p, q, n, s):
    return sum((sign*t*n-s) % p == 0 for sign in (-1, 1) for t in (1, q))


def scalar_shell(p, q, l, s):
    return sum(character_count(p, q, l-2*j, j, s) for j in range(l//2+1))


def curl_shell(p, q, n, s):
    if n < 2:
        return 0
    return scalar_shell(p, q, n, s)+scalar_shell(p, q, n-2, s)-ends(p, q, n, s)


def hurwitz(p, q, s):
    # Independent interpolation of exact shell multiplicities in n mod p.
    vals = []
    for a in range(1, p+1):
        m0, m1, m2, m3 = (curl_shell(p, q, a+i*p, s) for i in range(4))
        c2 = F(m0-2*m1+m2, 2*p*p)
        c1 = F(m1-m0, p)-(2*a+p)*c2
        c0 = m0-c2*a*a-c1*a
        assert c2*(a+3*p)**2+c1*(a+3*p)+c0 == m3
        for d, c in enumerate((c0, c1, c2)):
            if not c:
                continue
            x = mp.mpf(a)/p
            h = mp.zeta(-d, x, derivative=1)-mp.log(p)*mp.zeta(-d, x)
            vals.append(-2*p**d*c.numerator*h/c.denominator)
    return mp.fsum(vals)


def cutoff(p, tau, target):
    delta = 2*mp.pi*min(1, tau)/p
    b = delta**2/8
    t0 = b/target
    cs = 3*min(1, tau**-2)/4
    c = (mp.sqrt(cs+tau**2/4)-tau/2)**2
    tail_c = (mp.sqrt(cs+tau**2/100)-tau/10)**2
    n = max(10, int(mp.ceil(mp.sqrt(target/(tail_c*t0)))))
    uv = 300*mp.sqrt(2)*12/c**2/b**2*(1+target)*mp.exp(-target)
    tail = 6*mp.exp(-tail_c*t0*n*n)/(tail_c*t0*(1-mp.exp(-tail_c*t0*(2*n+1))))
    skipped = 2*n**3*mp.exp(-target)/target
    uv4 = uv/b**2*(target**3+3*target**2+6*target+6)/(1+target)
    return t0, n, uv+tail+skipped, uv4+(tail+skipped)/t0**2


def heat(p, q, h, s, tau2, target):
    """First lens minus second, same p, s, tau at unit radius."""
    assert gcd(p, q) == gcd(p, h) == 1
    tau = mp.sqrt(tau2)
    beta = 1/mp.mpf(tau2)-1
    t0, n_stop, err, err4 = cutoff(p, tau, target)

    def e1(value):
        u = t0*value
        if u >= target:
            return 0, 0
        a = mp.e1(u)
        return a, ((1-u)*mp.exp(-u)+u*u*a)/(2*t0*t0)

    @lru_cache(maxsize=None)
    def kernels(z):
        root = mp.sqrt(tau2+z)
        s0, s4 = e1(z)
        a, b = e1((root+tau)**2)
        c, d = e1((root-tau)**2)
        return s0, a+c, 3*s4+b+d

    scalar, vector, spacetime = [], [], []
    for n in range(1, n_stop):
        l = n-1
        for j in range(l//2+1):
            m = l-2*j
            w = character_count(p, q, m, j, s)-character_count(p, h, m, j, s)
            if w:
                a, b, d = kernels(n*n-1+beta*m*m)
                scalar.append(-w*a)
                vector.append(-w*b)
                spacetime.append(-w*d)
        shift = ends(p, q, n, s)-ends(p, h, n, s)
        if shift:
            a, b = e1(mp.mpf(n*n)/tau2)
            vector.append(shift*a)
            spacetime.append(shift*b)
    return (mp.fsum(scalar), mp.fsum(vector), err, n_stop,
            mp.fsum(spacetime)/(32*mp.pi**2), err4/(8*mp.pi**2))


def run():
    mp.dps = 40
    print("Round count check via Hurwitz zeta")
    for p, q, s in [(1, 1, 0), (2, 1, 0), (5, 1, 0), (5, 2, 0),
                    (5, 2, 1), (21, 8, 0), (55, 21, 0)]:
        v = hurwitz(p, q, s)
        print(p, q, s, mp.nstr(v, 18))
        assert abs(v-determinant(p, q, s)[0]) < mp.mpf("1e-28")

    print("Relative heat checks. tau^2, s, shell cutoff, error, scalar, coexact, one loop")
    for tau2, s in [(1, 0), (1, 1), (0.5, 0), (2, 0), (0.5, 1), (2, 1)]:
        with mp.workdps(24):
            a, b, err0, _, x0, ex0 = heat(5, 2, 1, s, tau2, 48)
        u, v, err, n, x, ex = heat(5, 2, 1, s, tau2, 60)
        dt = log_torsion(5, 2, s, mp.sqrt(tau2))-log_torsion(5, 1, s, mp.sqrt(tau2))
        print(tau2, s, n, *(mp.nstr(x, 16) for x in (err, u, v, (v-u)/2)), flush=True)
        print('4D difference, truncation bound', mp.nstr(x, 15), mp.nstr(ex, 6), flush=True)
        assert abs(x-x0) <= ex+ex0+mp.mpf('1e-14')
        assert err < mp.mpf("1e-15")
        assert max(abs(u-a), abs(v-b)) < err+err0+mp.mpf("1e-17")
        assert abs(u-v/2-dt) < 2*err+mp.mpf("1e-28")
        if tau2 == 1:
            assert abs(v-determinant(5, 2, s)[0]+determinant(5, 1, s)[0]) < err


if __name__ == "__main__":
    run()
