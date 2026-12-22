"""Odd states of softly broken supersymmetric hypercolour with equal numbers of colours and flavours. Checks of blackboard/029.

1. masses of a multiplet for given R, chiral source mu, gaugino source f, scalar mass mb and holomorphic soft mass B
2. R = 1 for Goldstone directions and R = 0 for complex representations, for random invariant Kahler functions with N = 3
3. strict growth of the Kahler function along the branch with one family of doubly protected states
4. anomalies, electric charges and colour index
"""
import numpy as np
import sympy as sp
from scipy.linalg import expm

# 1. S = 1 + f th^2 + f thb^2 + (f^2 - mb^2) th^4 times phib phi + R (phi^2 + phib^2)/2, and W = mu (1 + (2f + B) th^2) phi^2/2
f, m, R, mu, B = sp.symbols("f m R mu B", positive=True)
x, y, F1, F2 = sp.symbols("x y F1 F2", real=True)
phi, phib = (x + sp.I * y) / sp.sqrt(2), (x - sp.I * y) / sp.sqrt(2)
F, Fb = F1 + sp.I * F2, F1 - sp.I * F2
L = F * Fb + f * phi * Fb + f * phib * F + (f**2 - m**2) * phi * phib
L += R * (f * phi * F + f * phib * Fb) + R * (f**2 - m**2) * (phi**2 + phib**2) / 2
L += mu * (phi * F + phib * Fb) + mu * (2 * f + B) * (phi**2 + phib**2) / 2
V = sp.expand(-L.subs(sp.solve([sp.diff(L, F1), sp.diff(L, F2)], [F1, F2], dict=True)[0]))
odd = mu + R * f
plus, minus = sp.diff(V, x, 2), sp.diff(V, y, 2)
assert sp.simplify(sp.diff(V, x, y)) == 0
assert sp.simplify(plus - (odd**2 + m**2 + R * (m**2 + f**2) - mu * B)) == 0
assert sp.simplify(minus - (odd**2 + m**2 - R * (m**2 + f**2) + mu * B)) == 0
assert sp.simplify(minus.subs(R, 1) - (odd.subs(R, 1)**2 - f**2 + mu * B)) == 0
print("m_odd = mu + R f,  m_pm^2 = m_odd^2 + mb^2 +- [R (mb^2 + f^2) - mu B]")

# 2. moduli space det M - B Bt = 1 with N = 3 and random invariant k
rng = np.random.default_rng(2)
N = 3
gens = []
for a in range(N):
    for b in range(N):
        if a != b:
            E = np.zeros((N, N), complex)
            E[a, b] = 1
            gens.append(E)
gens += [np.diag([1, -1, 0]).astype(complex), np.diag([1, 1, -2]).astype(complex)]


def kahler(c):
    def k(M, b, bt):
        H = M @ M.conj().T
        t1, t2, n = np.trace(H).real, np.trace(H @ H).real, abs(b)**2 + abs(bt)**2
        return c[0] * t1 + c[1] * n + (c[2] * t1**2 + c[3] * t2 + c[4] * t1 * n + c[5] * n**2) / 10
    return k


def symmetric(z):                                                   # M near 1
    return (1 + z[8] * z[9])**(1 / N) * expm(sum(z[i] * gens[i] for i in range(8))), z[8], z[9]


def baryonic(z):                                                    # M near 0
    M = z[:9].reshape(3, 3)
    r = np.sqrt(np.linalg.det(M) - 1 + 0j)
    return M, r * np.exp(z[9]), r * np.exp(-z[9])


def ratios(k, point, n=10, h=1e-3):
    g = lambda v: k(*point(v[:n] + 1j * v[n:]))
    D, e = np.zeros((2 * n, 2 * n)), np.eye(2 * n) * h
    for i in range(2 * n):
        for j in range(i, 2 * n):
            D[i, j] = D[j, i] = (g(e[i] + e[j]) - g(e[i] - e[j]) - g(e[j] - e[i]) + g(-e[i] - e[j])) / (4 * h * h)
    assert max(abs(g(e[i]) - g(-e[i])) / (2 * h) for i in range(2 * n)) < 1e-4              # stationary
    xx, xy, yy = D[:n, :n], D[:n, n:], D[n:, n:]
    metric, holo = (xx + yy + 1j * (xy - xy.T)) / 4, (xx - yy - 1j * (xy + xy.T)) / 4
    w, U = np.linalg.eigh(metric)
    assert w.min() > 0
    s = (U / np.sqrt(w)) @ U.conj().T
    return np.sort(np.linalg.svd(s.T @ holo @ s, compute_uv=False))[::-1]


for trial in range(3):
    k = kahler(rng.uniform(0.2, 1, 6))
    A, C = ratios(k, symmetric), ratios(k, baryonic)
    near_one = np.sort(np.abs(A - 1))[:8]
    assert near_one.max() < 1e-4 and abs(C[0] - 1) < 1e-4 and np.abs(C[1:]).max() < 1e-4
    RB = [r for r in A if abs(r - 1) > 1e-4]
    print("M = 1: eight octet ratios 1, baryon ratio %s;   M = 0: one ratio 1, nine ratios 0" % np.round(RB[:1], 4))

    # 3. M = diag(0, v, v), B Bt = -1: k grows strictly with v
    line = np.array([k(np.diag([0, v, v]).astype(complex), 1j, 1j) for v in np.linspace(0, 3, 301)])
    assert np.all(np.diff(line) > 0)
print("k grows strictly along M = diag(0, v, v)")

# 4. 't Hooft anomalies with R(Q) = 0 at both symmetric points; charges; colour index
for n in (3, 6):
    micro = {"R^3": (n * n - 1) - 2 * n * n, "SU(N)_V^2 R": -n, "SU(N)_L^2 R": -sp.Rational(n, 2), "SU(N)_L^3": n}
    first = {"R^3": -(n * n - 1 + 2), "SU(N)_V^2 R": -n}
    second = {"R^3": -(n * n + 1), "SU(N)_L^2 R": -sp.Rational(n, 2), "SU(N)_L^3": n}
    assert all(micro[q] == v for q, v in first.items()) and all(micro[q] == v for q, v in second.items())
    print("N = %d: anomalies %s matched at both points" % (n, {q: str(v) for q, v in micro.items()}))
assert 35 == 8 + 8 + 1 + 9 + 9
charges = [sp.Rational(-2, 3), sp.Rational(1, 3), sp.Rational(1, 3)]
neutral_colour = [p - q for p in charges for q in charges]
assert [neutral_colour.count(q) for q in (1, -1, 0)] == [2, 2, 5]
half = sp.Rational(1, 2)
assert half * 2 * 6 == 3 + half * 2 * 3                              # hyperquarks against (8,1) + (3,3) + conjugate
print("colour-neutral odd states: charges +1, -1, 0 with multiplicity 2, 2, 5")
print("all assertions hold")
