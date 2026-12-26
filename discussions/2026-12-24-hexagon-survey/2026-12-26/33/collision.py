"""Reproduce the two spectra and certify the collision for the full parameter interval.

Python 3, standard library. All inequality decisions use outward integer intervals.
Only the printed decimal summaries use floating point.
"""
from fractions import Fraction as F
from math import comb, isqrt
from functools import lru_cache

UNIT = 10**45
K = 15
N = 320


class I:
    """Closed intervals with endpoints in units of 10^-45."""
    __slots__ = ("l", "r")

    def __init__(self, lower, upper):
        self.l, self.r = lower, upper

    def __neg__(self):
        return I(-self.r, -self.l)

    def __add__(self, x):
        if isinstance(x, int):
            return I(self.l+x*UNIT, self.r+x*UNIT)
        return I(self.l+x.l, self.r+x.r)

    __radd__ = __add__

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return (-self) + x

    def __mul__(self, x):
        if isinstance(x, int):
            a, b = self.l*x, self.r*x
            return I(min(a, b), max(a, b))
        p = self.l*x.l, self.l*x.r, self.r*x.l, self.r*x.r
        return I(min(p)//UNIT, -(-max(p)//UNIT))

    __rmul__ = __mul__

    def __truediv__(self, x):
        if isinstance(x, int):
            assert x > 0
            return I(self.l//x, -(-self.r//x))
        assert x.l*x.r > 0
        return self*I(UNIT**2//x.r, -(-UNIT**2//x.l))

    def __rtruediv__(self, x):
        return point(x)/self

    def sqrt(self):
        lo, hi = isqrt(self.l*UNIT), isqrt(self.r*UNIT)
        return I(lo, hi+(hi*hi != self.r*UNIT))

    def pad(self, radius):
        assert radius.r >= 0
        return I(self.l-radius.r, self.r+radius.r)

    def mid(self):
        return F(self.l+self.r, 2*UNIT)

    def includes(self, x):
        z = self-x
        return z.l <= 0 <= z.r

    def __repr__(self):
        return f"[{self.l/UNIT:.11g}, {self.r/UNIT:.11g}]"


def point(p, q=1):
    a = F(p, q)*UNIT
    return I(a.numerator//a.denominator, -(-a.numerator//a.denominator))


zero, one = point(0), point(1)


def mul(a, b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]


def inverse(a):
    b = [1/a[0]]
    for k in range(1, len(a)):
        b.append(-b[0]*sum(a[i]*b[k-i] for i in range(1, k+1)))
    return b


def shift(a, n):
    return [a[0]+n]+a[1:]


def tower(a):
    """C_j for a power series a or a constant. Return rows of Taylor coefficients."""
    terms = [[zero for _ in a] for _ in range(6)]
    R = [one]+[zero]*(len(a)-1)
    triple = [x*3 for x in a]
    for n in range(N):
        inv = inverse(shift(a, n))
        step = mul(inv, inv)
        term = mul(R, inv)
        for j in range(6):
            terms[j] = [x+2*y for x, y in zip(terms[j], term)]
            if j < 5:
                term = mul(term, step)
        ratio = mul(shift(a, 2*n+1), inverse(shift(triple, 2*n+1)))
        R = mul(R, mul(ratio, ratio))
    # C_0 tail telescopes up to an explicit O(N^-4) remainder.
    g = [x+2*y for x, y in zip(inverse(a), inverse(shift(triple, 2*N+1)))]
    terms[0] = [x+y for x, y in zip(terms[0], mul(R, g))]
    for j in range(6):
        error = point(7, N**4) if j == 0 else point(1, (j+1)*N**(2*j+2))
        terms[j] = [x.pad(error*5**k) for k, x in enumerate(terms[j])]
    return list(zip(*terms))


def jet():
    a = [point(2).sqrt()]
    for k in range(1, K+1):
        a.append(-a[-1]*(2*k-1)/k)
    return tower(a)


def determinant(A):
    """Laplace expansion of the interval determinant with shared minors."""
    @lru_cache(None)
    def sub(columns):
        row = len(A)-len(columns)
        if len(columns) == 1:
            return A[row][columns[0]]
        return sum((-1)**i*A[row][j]*sub(columns[:i]+columns[i+1:])
                   for i, j in enumerate(columns))
    return sub(tuple(range(len(A))))


def preconditioner(box):
    """Exact rational inverse and determinant of the midpoint."""
    n = len(box)
    a = [[u.mid() for u in row]+[F(i == k) for k in range(n)]
         for i, row in enumerate(box)]
    det = F(1)
    for j in range(n):
        piv = a[j][j]
        assert piv
        det *= piv
        a[j] = [x/piv for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    return [[point(x) for x in row[n:]] for row in a], point(det)


def poly(p, t):
    z = p[-1]
    for c in reversed(p[:-1]):
        z = c+t*z
    return z


def dd_rows(C, offsets, t, bounds=None):
    """Newton rows on x=1/2+t*offset, including confluent t=0."""
    H = [one]+[zero]*K
    bounds = bounds or [one]*6
    rows = []
    for k, z in enumerate(offsets):
        for l in range(1, K+1):
            H[l] = H[l]+z*H[l-1]
        # Cauchy on radius 1/5; |t*z|<=1/100. Successive ratios below 1/10.
        err = point(25*comb(K+1, k)*5**k, 9*20**(K+1-k))
        rows.append([poly([c[j]*H[i] for i, c in enumerate(C[k:])], t).pad(err*scale)
                     for j, scale in enumerate(bounds)])
    return rows


def confluent(C, reserve, offsets, t):
    n = len(offsets)+1
    box = [reserve[:n]]+[row[:n] for row in C[:n-1]]
    inv, det = preconditioner(box)
    rows = [reserve]+C
    pre = [[sum(x*y for x, y in zip(row, col)) for col in zip(*inv)] for row in rows]
    bound = [I(0, sum(max(abs(x.l), abs(x.r)) for x in col)) for col in zip(*inv)]
    return determinant([pre[0]]+dd_rows(pre[1:], offsets, t, bound))*det


def zeta(j):
    # Integral test for a decreasing positive summand.
    n = 2000
    s = sum(point(1, k**j) for k in range(1, n+1))
    return s+I(point(1, (j-1)*(n+1)**(j-1)).l, point(1, (j-1)*n**(j-1)).r)


def atan_inv(n):
    v = sum(point((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(36))
    return v.pad(point(1, 73*n**73))


def background():
    pi = 16*atan_inv(5)-4*atan_inv(239)
    alpha = 1+9/(10*pi*pi)
    assert (point(33, 20)-3*alpha/2).l > 0 and (one-5*alpha/6).l > 0
    return [2*zeta(2*j+3)+one/3-5*alpha/3*(1-point(1, 2**(2*j+3)))*zeta(2*j+4)
            for j in range(5)]


def collision(C, b, bg, t):
    assert t.l >= 0 and t.r <= UNIT
    z = point(2).sqrt()/200
    offsets = [-one/100, -z, zero, z, one/100]
    D = [confluent(C, b, offsets[:i]+offsets[i+1:], t) for i in range(5)]
    full = confluent(C, b, offsets, t)
    print("t", t, "minors", D, "full", full)
    assert min(d.l for d in D+[full]) > 0
    U = [dd_rows(C, [x], t)[0] for x in offsets]
    lam = [(b[0]-3*b[1])/(b[0]*a[1]-b[1]*a[0]) for a in U]
    assert all(v.l > 0 for v in lam)
    v = [d/l/k for d, l, k in zip(D, lam, [4, 2, 2, 2, 4])]
    P = sum(v[::2])
    assert P.includes(sum(v[1::2]))
    omega = [x/P for x in v]
    assert min(o.l for o in omega) > point(218, 1000).r
    tau = one/24
    Ctot = bg[0]+tau
    c = tau/Ctot*full/P
    print("weights", omega, "coefficient", c)
    assert c.l > point(604, 100000).r and c.r < point(665, 100000).l
    obs = []
    for parity in [0, 1]:
        f = [[l*a[j+1]+(1-l*a[1])*b[j+1]/b[1] for l,a in zip(lam, U)]
             for j in range(5)]
        obs.append([(bg[j]+tau*sum(omega[i]*f[j][i] for i in range(parity, 5, 2)))/Ctot
                    for j in range(5)])
    assert obs[0][0].includes(1) and obs[1][0].includes(1)
    assert all(obs[0][j].includes(obs[1][j]) for j in range(4))
    d4 = c*t*t*t*t/(20000**2)
    assert (obs[0][4]-obs[1][4]).includes(d4)
    print("plus moments", obs[0], "fourth difference", d4)
    return omega, c


def check():
    C, b, bg = jet(), tower([point(9, 5)])[0], background()
    print("Ctot", bg[0]+one/24)
    _, coefficient = collision(C, b, bg, zero)
    assert coefficient.l > point(634031, 10**8).r and coefficient.r < point(634033, 10**8).l
    _, end = collision(C, b, bg, one)
    assert end.l > point(634031, 10**8).r and end.r < point(634033, 10**8).l
    collision(C, b, bg, I(0, UNIT))
    a = C[0]
    lam = (b[0]-3*b[1])/(b[0]*a[1]-b[1]*a[0])
    gamma = one/(24*bg[0]+1)
    cusp = gamma*lam/point(2).sqrt()*(1-1/point(2).sqrt())
    print("Cusp coefficient", cusp)
    assert point(481887, 10**8).r < cusp.l < cusp.r < point(481888, 10**8).l


if __name__ == "__main__":
    check()
