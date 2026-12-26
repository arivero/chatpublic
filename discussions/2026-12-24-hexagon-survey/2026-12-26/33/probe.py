"""Independent finite positivity, charge projection and measurement checks.

Run python3 -B probe.py alongside collision.py. Standard library only.
"""
from fractions import Fraction as F
from math import comb, factorial
from collision import point, one


def product(a, b):
    p = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            p[i+j] += x*y
    return p


def legendre_check():
    # Odd integer n: test Q_n (2Q_n + U_n - 2) in the Legendre basis.
    # All polynomials are in Z, with common positive denominators cleared.
    checked, equal = 0, []
    for n in range(3, 64, 2):
        den = 2**(n-1)*factorial(n-1)
        q = [1]
        u = [4*(n-1)*(n-2)]
        for i in range(1, n):
            factor = [2*i-n, n]
            q = product(q, factor)
            if 1 < i < n-1:
                u = product(u, factor)
        assert sum(q) == den and sum(u) == (n-2)*den
        h = [2*x for x in q]
        for i, x in enumerate(u):
            h[i] += x
        h[0] -= 2*den
        p = product(q, h)
        assert not any(p[1::2])
        for l in range(2*n-2, -1, -2):
            c = F(p[l], comb(2*l, l))
            assert c >= 0
            if l <= n-1:
                checked += 1
                if not c:
                    equal.append((n, l))
            for k in range(l//2+1):
                p[l-2*k] -= c*(-1)**k*comb(l, k)*comb(2*l-2*k, l)
        assert not any(p)
    assert checked == 527 and not equal
    print("Odd n through 63:", checked, "positive signs and equality at (1,0) separately")


def current_check():
    # Symmetric pairs of vector weights. Right spin zero is symmetric traceless.
    q = [1, -1, 0, 0, 0, 0]
    pairs = [a+b for i, a in enumerate(q) for b in q[i:]]
    assert len(pairs) == 21 and pairs.count(2) == pairs.count(-2) == 1
    assert sum(x*x for x in pairs) == 16
    # Right scalar kernel / M² integrated by exact three-point Simpson quadrature.
    # Check idempotence in the ordered state metric and read the rank by trace.
    records = [(i, j) for i in range(6) for j in range(6)]
    def kernel(z, ij, kl):
        i, j = ij
        k, l = kl
        t, u = F(z-1, 2), F(-1-z, 2)
        return -t*u*(i == j and k == l)-u*(i == k and j == l)-t*(i == l and j == k)
    P = [[sum(w*kernel(z, a, b) for z, w in [(-1, 1), (0, 4), (1, 1)])/6
          for b in records] for a in records]
    assert all(sum(x*y for x,y in zip(row, col)) == v
               for row in P for col,v in zip(P, row))
    count = sum(r[i] for i,r in enumerate(P))
    assert count == 20
    # Unit root product normalization and Cartan control from chatpublic #20.
    e8 = {2: 240**2, 14: 4320}
    orth = {0: 2**15, 6: comb(16, 4)*16, 30: 2*16}
    for histogram, rank in ((e8, 61920), (orth, 29152)):
        assert sum(histogram.values()) == 61920
        assert sum(v for n, v in histogram.items() if n) == rank
        assert sum(n*v for n, v in histogram.items()) == 175680
    assert orth[0]*F(1, 2)**2 == 8192
    print("Scalar spin-zero rank per sign", count, "squared charge", max(pairs)**2)


def exp_small(x):
    # 0 <= x <= 1/5, cover the Taylor remainder by a geometric series.
    assert 0 <= x.l <= x.r <= point(1, 5).r
    term = s = one
    for k in range(1, 18):
        term = term*x/k
        s = s+term
    return s.pad(2*term*x/18)


def beta3(mass_squared, s):
    y = 1-4*mass_squared/s
    return y*y.sqrt()


def measurement():
    low, high = point(7, 5), point(10, 7)
    p_plus = 3/(3+exp_small(high.sqrt()-1))
    p_minus = 2/(2+exp_small(low.sqrt()-1))
    print("Thermal high-bin fraction: plus >=", p_plus, "minus <=", p_minus)
    assert p_plus.l > point(7116, 10000).r and p_minus.r < point(6248, 10000).l
    low_l, low_h, high_l, high_h = [point(x, 10) for x in (53, 55, 69, 71)]
    assert (low_h-4*low).r < 0 and (high_l-4*high).l > 0
    assert (high_h-4*point(9, 5)).r < 0
    # On the whole high bin y=4M/s, x=M^-2.
    ymin, ymax = 4*low/high_h, 4*high/high_l
    assert (7*ymax-6).r < 0
    sup = (3*ymax*(6-7*ymin))/(16*point(49, 100)*point(49, 100)*(1-ymax).sqrt())
    assert (sup-1).r < 0
    A_min = beta3(point(2).sqrt(), high_l)
    c_max = beta3(one, high_h)/beta3(one, low_l)
    gap = 4*A_min-point(4, 10000)
    assert gap.l > point(305, 1000).r and c_max.r < point(2375, 1000).l
    assert (gap-2*(1+c_max)*point(45, 1000)).l > 0
    print("Max |curvature| <=", sup, "calibration <=", c_max, "contrast >=", gap)
    # Timelike form-factor uncertainty after the common background is removed.
    margin = (12*point(95, 100)-8*point(105, 100))*A_min-point(4, 10000)
    assert (margin-2*(1+c_max)*point(33, 1000)).l > 0
    print("Contrast with 5% squared-form-factor errors >=", margin)


if __name__ == "__main__":
    legendre_check()
    current_check()
    measurement()
