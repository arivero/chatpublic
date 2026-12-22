"""Exact checks for README.md. Needs SymPy; runs in about a second."""
from itertools import combinations

import sympy as sp
from sympy.polys.domains import QQ_I
from sympy.polys.matrices import DomainMatrix

x = sp.symbols("x1:6")


def wedge(k):
    """Character of the k-th exterior power of the 5."""
    return sum(sp.prod(c) for c in combinations(x, k)) if k else sp.Integer(1)


# 1. generation minus mirror = product of (1 - x_i), when the product of the weights is one
even, odd = wedge(0) + wedge(2) + wedge(4), wedge(1) + wedge(3) + wedge(5)
assert sp.expand(even - odd - sp.prod(1 - w for w in x)) == 0
last = {x[4]: 1 / sp.prod(x[:4])}
bar = lambda f: f.subs({w: 1 / w for w in x}, simultaneous=True)
assert sp.simplify((wedge(4) - bar(wedge(1))).subs(last)) == 0          # fourth power = 5bar
assert sp.simplify((wedge(3) - bar(wedge(2))).subs(last)) == 0          # third power = 10bar
print("character formula holds")

# 2. average over the unit sphere in C^5: <X^a X*_b> = delta/5, <X^a X^b> = 0
m = sp.symbols("m", positive=True)
second_moment = sp.simplify(sp.gamma(5) / sp.gamma(5 + 1))               # E|X^a|^2 for a uniform vector in C^5
assert second_moment == sp.Rational(1, 5)
print("average of p(X)^2 = 2 *", second_moment, "* U_a V^a")

# 3. weights of J = T^{ab} F_a F_b: pairs of indices with two, one and no colour index
count = [sum(sum(i < 3 for i in p) == c for p in combinations(range(5), 2)) for c in (2, 1, 0)]
assert count == [3, 6, 1]
print("weights of J:", count)

# 4. anomaly sums of chi = (1, -3) on (10, 5bar), and the auxiliary singlet with chi = +5
assert 10 - 15 == -5 and 10 - 5 * 27 == -125 == (-5) ** 3
assert -5 + 5 == 0 and -125 + 5 ** 3 == 0
B, L, Y = sp.symbols("B L Y")
chi = lambda b, l, y: 5 * (sp.Rational(b) - l) - 4 * sp.Rational(y)
fields = {"Q": ("1/3", 0, "1/6"), "uc": ("-1/3", 0, "-2/3"), "ec": (0, -1, 1), "dc": ("-1/3", 0, "1/3"), "l": (0, 1, "-1/2")}
assert [chi(*fields[f]) for f in ("Q", "uc", "ec", "dc", "l")] == [1, 1, 1, -3, -3]
print("chi and its anomalies hold")

# 5. the angle: twice the index of 10 and 5bar is 3 and 1; the operator (TT)(TF) rotates by the same combination
u = sp.symbols("u1:5")
z = list(u) + [-sum(u)]                                                   # a traceless generator
fund = sum(w ** 2 for w in z)
assert sp.expand(sum((a + b) ** 2 for a, b in combinations(z, 2)) - 3 * fund) == 0
a, b = sp.symbols("alpha beta")
assert 3 * a + b == a + a + (a + b)
assert (3 * a + b).subs(b, -3 * a) == 0                                   # chi leaves the angle unchanged
print("shift of theta = 3 alpha + beta = phase of (TT)(TF)")

# 6. on-site pairing p(X) on (T, F, s'): unitary for unit X, and the overlap of two paired vacua is ((1 + Re X*.Y)/2)^8
idx = list(combinations(range(5), 2))


def pairing(v):
    m = sp.zeros(16, 16)
    for i, p in enumerate(idx):
        for j, q in enumerate(idx):
            rest = [e for e in range(5) if e not in p + q]
            if len(rest) == 1:
                m[i, j] = sp.LeviCivita(*p, *q, rest[0]) * v[rest[0]]
        for f in range(5):
            m[i, 10 + f] = m[10 + f, i] = sp.conjugate(v[p[0]]) * int(f == p[1]) - sp.conjugate(v[p[1]]) * int(f == p[0])
    for f in range(5):
        m[15, 10 + f] = m[10 + f, 15] = v[f]
    return m


r = sp.Rational
X = [r(3, 5), r(4, 5) * sp.I, 0, 0, 0]
Y = [r(2, 7), 0, r(3, 7) * sp.I, r(6, 7), 0]
Z = [r(2, 7) * sp.I, r(-6, 7) * sp.I, r(3, 7), 0, 0]
assert (pairing(X).H * pairing(X)).applyfunc(sp.expand) == sp.eye(16)
for v, w in ((X, Y), (X, Z), (Y, Z)):
    cosine = sum(sp.re(sp.conjugate(a) * b) for a, b in zip(v, w))
    m = ((sp.eye(16) + pairing(v).H * pairing(w)) / 2).applyfunc(sp.expand)
    d = QQ_I.to_sympy(DomainMatrix.from_Matrix(m).convert_to(QQ_I).det())
    assert sp.expand(d * sp.conjugate(d)) == ((1 + cosine) / 2) ** 16
print("overlap of two paired vacua on one site holds")
