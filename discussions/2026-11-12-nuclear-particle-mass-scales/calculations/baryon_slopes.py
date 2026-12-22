"""Pair readings of quark masses, flavour channels of baryon sources, and first-order mass slopes. Checks of ../notes/baryon_slopes.md.

Run python3 baryon_slopes.py (numpy, one second). Masses in MeV.
"""
import itertools

import numpy as np

# 1. fifteen readings b_ij = m_i + m_j: projection, amplification of errors, independent tests
pairs = list(itertools.combinations(range(6), 2))
A = np.array([[1.0 if i in p else 0.0 for i in range(6)] for p in pairs])
P = np.linalg.pinv(A)
assert np.allclose(P, [[1 / 5 if i in p else -1 / 20 for p in pairs] for i in range(6)])
print("one mass: bound %.1f eta, independent errors %.3f sigma; a difference: %.1f eta, %.3f sigma; tests: %d" % (
    abs(P[0]).sum(), np.sqrt((P[0] ** 2).sum()), abs(P[0] - P[1]).sum(), np.sqrt(((P[0] - P[1]) ** 2).sum()), 15 - np.linalg.matrix_rank(A)))
assert 3 - np.linalg.matrix_rank(np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]])) == 0


# 2. contractions of (ab)c = eps (a^T C g5 b) c with distinct flavour labels; D has the propagators of d
def corr(op1, op2, mass):
    """formal two-point function: {(propagator types, permutation of the quark lines): coefficient}"""
    out = {}
    for f, c in op1.items():
        for g, e in op2.items():
            for p in itertools.permutations(range(3)):
                if all(f[i] == g[p[i]] for i in range(3)):
                    key = (tuple(mass[x] for x in f), p)
                    out[key] = out.get(key, 0) + c * e * round(np.linalg.det(np.eye(3)[list(p)]))
    return {k: v for k, v in out.items() if abs(v) > 1e-12}


same = lambda x, y: all(abs(x.get(k, 0) - y.get(k, 0)) < 1e-12 for k in set(x) | set(y))
m = {"u": "u", "d": "d", "D": "d", "s": "s"}
h = 2 ** -0.5
neutron = {("u", "d", "d"): 1.0}
S = {("u", "d", "D"): h, ("u", "D", "d"): h}
T = {("u", "d", "D"): h, ("u", "D", "d"): -h}
assert same(corr(neutron, neutron, m), corr(S, S, m)) and not same(corr(neutron, neutron, m), corr(T, T, m)) and not corr(S, T, m)
print("neutron correlator = correlator of [(ud)D + (uD)d]/sqrt2 with the propagators of D equal to those of d; the antisymmetric source decouples")


# explicit neutron correlator, equation (2) of the note, against a brute-force contraction with random propagators
rng = np.random.default_rng(5)
sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
g = [np.kron(sy, s) for s in (sx, sy, sz)] + [np.kron(sz, np.eye(2))]
X = g[1] @ g[3] @ g[0] @ g[1] @ g[2] @ g[3]                                                # C g5
Xb, Gam = g[3] @ X.conj().T @ g[3], (np.eye(4) + g[3]) / 2
assert np.allclose(X.T, -X)
eps = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    eps[p] = np.linalg.det(np.eye(3)[list(p)])
G = {f: rng.normal(size=(3, 4, 3, 4)) + 1j * rng.normal(size=(3, 4, 3, 4)) for f in "ud"}


def brute(f, h):
    tot = 0
    for p in itertools.permutations(range(3)):
        if all(f[i] == h[p[i]] for i in range(3)):
            idx = ["ABC"[i] + "abc"[i] + "DEF"[p[i]] + "def"[p[i]] for i in range(3)]
            tot += np.linalg.det(np.eye(3)[list(p)]) * np.einsum("ABC,DEF,ab,ed,fc," + ",".join(idx) + "->", eps, eps, X, Xb, Gam, *[G[q] for q in f], optimize=True)
    return tot


Gt = np.einsum("ed,AaDd,ab->AeDb", Xb, G["u"], X)
direct = np.einsum("ABC,DEF,fc,CcFf,AeDb,BbEe->", eps, eps, Gam, G["d"], Gt, G["d"], optimize=True)
exchange = np.einsum("ABC,DEF,fc,CcEe,AeDb,BbFf->", eps, eps, Gam, G["d"], Gt, G["d"], optimize=True)
assert abs(direct - exchange - brute("udd", "udd")) < 1e-9
print("explicit contraction (2) agrees with the brute-force sum for random propagators")

# flavour vectors in the basis (ud)s, (ds)u, (su)d; (ab) = -(ba)
sigma0, lambda8, lambda1 = np.array([0, -1, 1]) * h, np.array([2, -1, -1]) / np.sqrt(6), np.ones(3) / np.sqrt(3)
F = np.array([sigma0, lambda8, lambda1])
assert np.allclose(F @ F.T, np.eye(3))
swap = np.array([[-1, 0, 0], [0, 0, -1], [0, -1, 0]])                                       # u <-> d
assert np.allclose(swap @ sigma0, sigma0) and np.allclose(swap @ lambda8, -lambda8) and np.allclose(swap @ lambda1, -lambda1)

# 3. first-order slopes with respect to (m_u, m_d, m_s): three constants c0, A1, A2
slope = {"n": lambda c, a, b: np.array([c + a + b, c + 2 * a - b, c]),
         "p": lambda c, a, b: np.array([c + 2 * a - b, c + a + b, c]),
         "Sigma0": lambda c, a, b: np.array([c + a - b / 2, c + a - b / 2, c + a + b]),
         "Lambda": lambda c, a, b: np.array([c + a + b / 2, c + a + b / 2, c + a - b])}
for _ in range(20):
    c, a, b = rng.normal(size=3)
    n = slope["n"](c, a, b)
    x, y = n[0] - n[2], n[1] - n[2]
    a1, a2 = (x + y) / 3, (2 * x - y) / 3
    assert np.allclose([a1, a2], [a, b])
    assert np.allclose(slope["Sigma0"](n[2], a1, a2), slope["Sigma0"](c, a, b)) and np.allclose(slope["Lambda"](n[2], a1, a2), slope["Lambda"](c, a, b))
    assert np.isclose(slope["Sigma0"](c, a, b)[2] - slope["Lambda"](c, a, b)[2], 2 / 3 * (2 * x - y))
print("the three neutron slopes fix all slopes of Lambda and Sigma0 at first order")

# 4. size of the constants from the octet masses
MN, ML, MS, MX = 938.92, 1115.68, 1193.15, 1318.28
a2, a1 = (MS - ML) / 2, ((MX - MN) + (MS - ML) / 2) / 2                                      # times (m_s - m_l)
ratio = 35.9                                                                               # (m_s - m_l)/(m_d - m_u), lattice average
print("A1 (ms-ml) = %.1f, A2 (ms-ml) = %.1f; Gell-Mann-Okubo defect %.1f of %.0f" % (a1, a2, (3 * ML + MS - 2 * MN - 2 * MX) / 4, (2 * MN + 2 * MX) / 4))
print("strong part of M_n - M_p: first order %.2f, lattice 2.52(17)(24)" % ((a1 - 2 * a2) / ratio))
print("sum of |valence slopes| times (ms-ml): n %.0f, Sigma0 %.0f, Lambda %.0f" % tuple(abs(slope[k](0, a1, a2)).sum() for k in ("n", "Sigma0", "Lambda")))
print("all assertions hold")
