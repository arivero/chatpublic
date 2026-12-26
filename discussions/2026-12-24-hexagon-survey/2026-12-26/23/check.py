"""M111 twisted spinor checks, Python 3 standard library.

Exact rational harmonic counts and interval certificates for the two metric
roots, the first nonzero eigenvalue and four homogeneous scalar directions.
Decimal output is for display only.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt

MULT = {0: 1, 2: 3, -3: 2, -4: 3, 1: 6, 6: 1}


def harmonic(q, n):
    a, b = 3*n-q, 2*n-q
    if -3 < a < 0 or b == -1:
        return None
    h, k = 2*int(a < 0), int(b < 0)
    return h, k, comb(a+2 if a >= 0 else -a-1, 2)*abs(b+1)*MULT[q]


def round_rows():
    # For |alpha| <= 2 the omitted |n| >= 17 cannot approach zero:
    # |4n| - 4*6*2 - 7/2 >= 16.5. This also covers the Euler path.
    for q, n in product(MULT, range(-16, 17)):
        row = harmonic(q, n)
        if row:
            h, k, size = row
            j = h+k
            yield q, n, j, size, 4*n+F(7, 2)-j


def check_round():
    assert sum(MULT.values()) == 16
    assert sum(q*x for q, x in MULT.items()) == 0
    assert sum(q*q*x for q, x in MULT.items()) == 120
    assert sum(q**4*x for q, x in MULT.items()) == 2280
    flow = []
    for q, n, j, size, intercept in round_rows():
        if not q:
            continue
        alpha = -intercept/(4*q)
        if F(-15, 8) < alpha < 0:
            flow.append((alpha, q, n, j, size*(-1)**j*(1 if q > 0 else -1)))
    print("Round crossings in the open interval, increasing alpha")
    print("alpha, q, n, j, signed multiplicity")
    for row in sorted(flow):
        print(*row)
    assert len(set(row[0] for row in flow)) == len(flow) == 23
    assert sum(r[-1] for r in flow) == 19227
    assert sum(r[-1] for r in flow if r[0] > F(-7, 18)) == -84
    expected = {
        F(-15, 8): (72, F(1, 2), 540),
        F(7, 8): (36, F(1, 2), 315),
        F(-7, 18): (0, F(7, 6), 1),
        F(0): (0, F(1, 2), 81),
        F(-1, 24): (4, F(1, 6), 27),
        F(-15, 16): (9, F(1, 4), 40),
    }
    for alpha, target in expected.items():
        spectrum = {}
        for q, n, j, size, intercept in round_rows():
            energy = abs(intercept+4*q*alpha)
            spectrum[energy] = spectrum.get(energy, 0) + size
        gap = min(k for k in spectrum if k)
        assert (spectrum.get(0, 0), gap, spectrum[gap]) == target
        assert (gap+F(1, 2))**2 < 8
    print("Round gaps passed")
    old_shift = {}
    for i, j in product(range(4), range(3)):
        if (i+j) % 2:
            continue
        q = -2*i+3*j
        assert MULT[q] == comb(3, i)*comb(2, j)
        old_shift[q] = i-j-F(1, 2)
    changes = []
    for q, n, j, size, intercept in round_rows():
        e0 = (intercept+4*old_shift[q])*(-1)**j
        e1 = intercept*(-1)**j
        assert e0*e1 != 0
        if e0*e1 < 0:
            changes.append((q, n, size if e1 > 0 else -size))
    assert sorted(changes) == [(-4, -1, -27), (-3, -1, -4), (6, 0, -50), (6, 1, -3)]
    print("Euler to line Chern", sorted(changes))
    for positive in (True, False):
        # Counts of negative levels in the small LC and horizontal clusters.
        lc = 4 if positive else 8
        split = 8
        parity = 6
        chern_flow = lc-split + split-parity + sum(x[2] for x in changes)
        assert chern_flow == (-86 if positive else -82)
        endpoint = chern_flow-19227-(0 if positive else 72)
        print("D+eps" if positive else "D-eps", "from LC to Chern, Maxwell and -15/8",
              chern_flow, chern_flow+84, endpoint)


class I:
    """Closed rational intervals."""
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(hi) if hi is not None else self.lo
        assert self.lo <= self.hi

    def __repr__(self):
        return f"[{float(self.lo):.10g},{float(self.hi):.10g}]"

    def __add__(self, y):
        y = box(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return (-self)+y

    def __mul__(self, y):
        y = box(y)
        z = [a*b for a, b in product((self.lo, self.hi), (y.lo, y.hi))]
        return I(min(z), max(z))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        assert y.lo*y.hi > 0
        return self*I(1/y.hi, 1/y.lo)

    def __rtruediv__(self, y):
        return box(y)/self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        x = I(1)
        for _ in range(n):
            x = x*self
        return x

    def root(self):
        scale = 10**14
        assert self.lo >= 0
        return I(F(isqrt(self.lo*scale**2//1), scale),
                 F(isqrt(self.hi*scale**2//1)+1, scale))

    def absolute(self):
        return I(0 if self.lo <= 0 <= self.hi else min(abs(self.lo), abs(self.hi)),
                 max(abs(self.lo), abs(self.hi)))


def box(x):
    return x if isinstance(x, I) else I(x)


def polynomial(t):
    return 4*t**4 - 4*t**3 - 30*t*t - 18*t + 135


def bracket(x):
    # Descartes gives at most two positive roots.
    l = F(x)
    h = l + F(1, 10**8)
    assert polynomial(l)*polynomial(h) < 0
    for _ in range(25):
        m = (l+h)/2
        if polynomial(m)*polynomial(l) < 0:
            h = m
        else:
            l = m
    return I(l, h)


def geometry(t):
    alpha = -(24+8*t*t)/(72+16*t*t)
    x = -(F(5, 2)+6*alpha)/(3/t-1)
    r = x*(36/t**2+8)
    d1 = 6/t-x*(54/t**2+8)
    d2 = 4-x*(16+36/t**2)
    assert x.lo > 0
    assert (d1-t*t*d2/9).absolute().hi < F(1, 10**11)
    return x, alpha, r, d1, d2


def horizontal(q, n, t, factor):
    # (lower degree, squared dimensionless Dirac frequency)
    # Only level one can pass the initial bound.
    if factor == 2:
        a = 3*n-q
        if a >= 0:
            yield 0, I(0)
        if a <= -3:
            yield 2, I(0)
        for start, k in [(0, a), (1, -a-3)]:
            if k >= -1:
                yield start, 4*(k+3)/t
    else:
        b = 2*n-q
        if b >= 0:
            yield 0, I(0)
        if b <= -2:
            yield 1, I(0)
        if b >= -1:
            yield 0, I(4*(b+2))


def check_supported(t, x, alpha):
    cost = x*(3/t+1)
    cutoff = F(52, 100)
    assert (5-F(1, 2)-6*alpha.absolute().hi)-cost.hi > cutoff
    assert (x*16/t).root().lo-cost.hi > cutoff
    assert (8*x).root().lo-cost.hi > cutoff
    assert (x*(8/t+4)).root().lo-cost.hi > cutoff
    pairs, zeros, closest = [], [], []
    for q, n in product(MULT, range(-4, 5)):
        s = n+F(1, 2)+q*alpha
        def z(i, j):
            return (-1)**(i+j)*(s+x*(3*(1-i)/t+1-2*j))
        for (i, L), (j, M) in product(horizontal(q, n, t, 2), horizontal(q, n, t, 1)):
            if L.hi == M.hi == 0:
                if z(i,j).absolute().lo <= cutoff:
                    assert z(i,j).absolute().hi < F(1, 10**11)
                    zeros.append((q, n, i, j))
                continue
            if (s*s+x*(L+M)).root().lo-cost.hi > cutoff:
                continue
            assert not (L.hi and M.hi)
            a, b = z(i,j), z(i+(L.lo>0), j+(M.lo>0))
            half = (a-b)/2
            val = (half**2+x*(L+M)).root()-((a+b)/2).absolute()
            pairs.append((q, n, i, j))
            print("test block", q, n, i, j, "least |rho lambda|", val)
            if val.lo <= cutoff:
                assert val.lo > F(515375, 10**6) and val.hi < F(515376, 10**6)
                closest.append((q, n, i, j))
    assert zeros == [(6, 2, 0, 1)]
    assert sorted(pairs) == [(-4, -2, 1, 0), (-3, -2, 2, 0),
                             (2, 0, 1, 1), (6, 2, 0, 1)]
    assert closest == [(-4, -2, 1, 0)]


def det(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**i * a * det([row[:i]+row[i+1:] for row in A[1:]])
               for i, a in enumerate(A[0]))


def stability(t, x, alpha, r, d1, d2, flux):
    # b=1, fixed electric displacement. Each term is an exponential in
    # (log a,log b,log rho) times a polynomial of degree <=2 in alpha.
    K = d2/(2+4*alpha)**2
    lam = (9*r+2*d1+d2-3*flux)/2
    v = [4, 2, 1]
    H = [[I(0) for _ in range(4)] for _ in range(4)]
    slope = [I(0) for _ in range(4)]
    def term(ex, value, first=0, second=0):
        w = [a-b for a,b in zip(ex, v)]
        for i in range(3):
            slope[i] += value*w[i]
            for j in range(3):
                H[i][j] += value*w[i]*w[j]
            H[i][3] += first*w[i]
            H[3][i] += first*w[i]
        slope[3] += first
        H[3][3] += second
    term([0,0,0], 2*lam)
    term([-2,0,0], -24/t)
    term([0,-2,0], -8)
    term([-4,0,2], 36*x/t**2)
    term([0,-4,2], 8*x)
    term([-4,0,0], 2*K*(2+6*alpha)**2/t**2, 24*K*(2+6*alpha)/t**2, 144*K/t**2)
    term([0,-4,0], K*(2+4*alpha)**2, 8*K*(2+4*alpha), 32*K)
    term([-8,-4,-2], flux)
    assert max(a.absolute().hi for a in slope) < F(1, 10**9)
    # BF bound m^2 >= -3(flux-r)/4, including the flat limit.
    Gdiag = [4,2,1,K/x]
    v.append(0)
    for i,j in product(range(4), repeat=2):
        G = (Gdiag[i] if i==j else 0)+F(v[i]*v[j],2)
        H[i][j] += F(3,2)*(flux-r)*G
    minors = [det([row[:i] for row in H[:i]]) for i in range(1,5)]
    print("flux, cosmological term, BF leading minors", flux, lam, minors)
    return minors


if __name__ == "__main__":
    check_round()
    t = bracket("2.23695342")
    x, alpha, r, d1, d2 = geometry(t)
    print("t, x, alpha, Rv, D1, D2", t, x, alpha, r, d1, d2)
    assert d1.lo > 0 and d2.lo > 0
    other = geometry(bracket("2.66449741"))
    assert other[-1].hi < 0 and other[-2].hi < 0
    check_supported(t, x, alpha)
    for flux in (r, 3*r+(2*d1+d2)/3):
        assert stability(t, x, alpha, r, d1, d2, flux)[-1].hi < 0
    assert min(a.lo for a in stability(t, x, alpha, r, d1, d2, 6)) > 0
    print("All checks passed.")
