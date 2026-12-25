#!/usr/bin/env python3
"""All states of one site, ordered by E6, E7 and E8 (strings.md, section 2), and the levels by spin (section 5).

A site with F flavours of spin 1/2 has 4F real fermion operators, a product (S,2) of a group K and the spin.
If K + su(2) + (S,2) is one of the algebras E6, E7, E8, the 2^(2F) states of the site are the spinor of SO(4F).
It splits into representations with the highest weights w(rho) - rho', one for each class of the Weyl groups.
Exact arithmetic for this part. Needs numpy. Claude Opus 5.6, 25 December 2026.
"""
from collections import Counter
from fractions import Fraction as F

import numpy as np

# --- 1. The three algebras. Bourbaki numbering, E6 and E7 are the first nodes of E8.
EDGES = [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)]
E8 = [[2 if i == j else -int((i, j) in EDGES or (j, i) in EDGES) for j in range(8)] for i in range(8)]


def site(n):
    C = [row[:n] for row in E8[:n]]
    lab = lambda v: tuple(sum(v[j] * C[j][i] for j in range(n)) for i in range(n))      # pairing with simple roots
    pair = lambda lam, r: sum(a * b for a, b in zip(lam, r))
    roots = {tuple(int(i == j) for j in range(n)) for i in range(n)}
    todo = list(roots)
    while todo:                                                                        # positive roots
        r = todo.pop()
        for i, c in enumerate(lab(r)):
            s = tuple(x - c * (j == i) for j, x in enumerate(r))
            if min(s) >= 0 and s not in roots:
                roots.add(s)
                todo.append(s)
    top = max(roots, key=sum)                                                          # root of the spin SU(2)
    K = [r for r in roots if pair(lab(r), top) == 0]
    fermions = sum(pair(lab(r), top) == 1 for r in roots) * 2                          # real fermion operators
    flavours = fermions // 4
    half = lambda rs: tuple(F(sum(r[i] for r in rs), 2) for i in range(n))
    rho, rhoK, posK = half(roots), half(K + [top]), K + [top]
    signed = list(roots) + [tuple(-x for x in r) for r in roots]
    seen = {lab(rho): rho}
    todo = [lab(rho)]
    while todo:                                                                        # chambers inside that of K
        lam = todo.pop()
        for b in signed:
            if pair(lam, b) == 1:
                new = tuple(x - y for x, y in zip(lam, lab(b)))
                if new not in seen and all(pair(new, r) > 0 for r in posK):
                    seen[new] = tuple(x - y for x, y in zip(seen[lam], b))
                    todo.append(new)
    total, casimir = 0, set()
    for lam, v in seen.items():
        d = F(1)
        for r in posK:
            d *= F(pair(lam, r)) / pair(lab(rhoK), r)
        total += d
        w = tuple(x - y for x, y in zip(v, rhoK))
        casimir.add(pair(lab(w), w) + 2 * pair(lab(w), rhoK))
    assert total == 2 ** (2 * flavours) and casimir == {F(flavours * (flavours + 2), 2)}
    print(f"E{n}: {2 * len(roots) + n} = {2 * len(K) + n - 1} + 3 + {fermions}, {flavours} flavours, "
          f"{len(seen)} representations, C(K) + 2S(S+1) = {casimir.pop()}")


for n in (6, 7, 8):
    site(n)

# --- 2. The 63 representations of SO(12) x SU(2) in coordinates, and the lowest level of each spin.
half = F(1, 2)
so12 = [tuple(s * (k == i) + t * (k == j) for k in range(6)) for i in range(6) for j in range(i) for s in (1, -1) for t in (1, -1)]
spinor = [tuple(half - ((b >> k) & 1) for k in range(6)) for b in range(64) if bin(b).count("1") % 2 == 0]
roots = [r + (0,) for r in so12] + [(0,) * 6 + (s,) for s in (1, -1)] + [r + (s,) for r in spinor for s in (half, -half)]
ip = lambda u, v: sum(a * b for a, b in zip(u, v)) + u[6] * v[6]                        # long roots have length 2
generic = (F(1000), F(310), F(97), F(31), F(11), F(3), F(5, 7))
pos = [r for r in roots if ip(r, generic) > 0]
posK = [r for r in pos if r[6] in (0, 1)]
hs = lambda rs: tuple(sum(F(r[k]) for r in rs) / 2 for k in range(7))
rho, rhoK = hs(pos), hs(posK)
seen, todo = {rho}, [rho]
while todo:
    v = todo.pop()
    for b in roots:
        if ip(v, b) == 1:
            u = tuple(x - y for x, y in zip(v, b))
            if u not in seen and all(ip(u, r) > 0 for r in posK):
                seen.add(u)
                todo.append(u)
assert len(roots) == 126 and len(seen) == 63
levels = {}
for v in seen:
    *w, S = (x - y for x, y in zip(v, rhoK))
    assert w[0] <= 8 - S and sum(x * (x + 10 - 2 * i) for i, x in enumerate(w)) == 144 - 2 * S * (S + 1)
    # largest C(so11) - C(so10): the first weight stays, all others are as small as interlacing allows
    best = w[0] * (w[0] + 9) - w[2] - w[3] - w[4] - abs(w[5]) - (F(1, 4) if S.denominator == 2 else 0)
    levels[S] = min(levels.get(S, 10**9), 4 * (136 - best))
assert [levels[F(k, 2)] for k in range(5)] == [0, 58, 104, 154, 192] and levels[F(8)] == 544
print("lowest level of each spin above the ground state, in units of V:",
      ", ".join(f"{S}: {levels[S]}" for S in sorted(levels)))

# --- 3. The identity for the pairs on states with 0, 1 and 2 fermions, with explicit matrices.
table = [(1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 1), (6, 7, 2), (7, 1, 3)]  # octonions
A = []
for i in range(1, 8):
    m = np.zeros((8, 8))
    m[i, 0], m[0, i] = 1, -1
    for t in table:
        if i in t:
            j, k = t[(t.index(i) + 1) % 3], t[(t.index(i) + 2) % 3]
            m[k, j], m[j, k] = 1, -1
    A.append(m)
Z, I8 = np.zeros((8, 8)), np.eye(8)
N = [np.block([[Z, a], [-a, Z]]) for a in A] + [np.block([[Z, I8], [I8, Z]]), np.block([[I8, Z], [Z, -I8]])]
N = [m.astype(complex) for m in N] + [1j * np.eye(16)]
for a in range(10):
    assert np.allclose(N[a], N[a].T)
    for b in range(10):
        assert np.allclose(N[a].conj().T @ N[b] + N[b].conj().T @ N[a], 2 * (a == b) * np.eye(16))
J = np.array([[0, 1], [-1, 0]])
one = np.eye(32)
L = [np.kron(np.eye(2), 0.5j * N[a].conj().T @ N[b]) for a in range(10) for b in range(a)]
s = [np.kron(m, np.eye(16)) / 2 for m in (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))]
two = lambda ms: sum(np.kron(m @ m, one) + np.kron(one, m @ m) + 2 * np.kron(m, m) for m in ms)
swap = np.eye(1024).reshape(32, 32, 1024).transpose(1, 0, 2).reshape(1024, 1024)
anti = (np.eye(1024) - swap) / 2
pairs = [np.kron(J, m).conj().ravel() / np.sqrt(2) for m in N]                          # P_a^dagger on the empty site
right = lambda S2, C10, D: 288 - 4 * S2 - 2 * C10 - 2 * D**2
C1 = sum(m @ m for m in L)
assert np.allclose(C1, 45 / 4 * one)                                                   # one fermion in the 16
assert right(0, 0, -8) == 10 * 16 and right(3 / 4, 45 / 4, -7.5) == 10 * 15
left2 = 2 * sum(np.outer(p, p.conj()) for p in pairs) + 10 * 14 * anti                  # two fermions, D = -7
C2, S2 = two(L), two(s)
assert np.allclose(left2, anti @ (190 * np.eye(1024) - 4 * S2 - 2 * C2.conj()) @ anti)  # the adjoints carry the conjugate matrices
print("sum of P P^+ + P^+ P = 288 - 4S(S+1) - 2C - 2D^2 on states with 0, 1 and 2 fermions")


# --- 4. How many masses anticommute? Smallest real representation of the Clifford algebra with 3 hops and q masses.
def real_dimension(p, q):
    n, k = p + q, (p - q) % 8
    return {0: 2 ** (n // 2), 1: 2 ** ((n - 1) // 2), 2: 2 ** (n // 2), 3: 2 * 2 ** ((n - 1) // 2), 4: 4 * 2 ** ((n - 2) // 2),
            5: 4 * 2 ** ((n - 3) // 2), 6: 4 * 2 ** ((n - 2) // 2), 7: 2 * 2 ** ((n - 1) // 2)}[k]


masses = {f: max(q for q in range(1, 12) if real_dimension(3, q) <= 4 * f) for f in (1, 2, 4, 8, 16)}
assert masses == {1: 2, 2: 3, 4: 4, 8: 6, 16: 10} and real_dimension(3, 10) == 64 and real_dimension(3, 11) == 128
print("anticommuting masses for 1, 2, 4, 8, 16 two-component fields:", list(masses.values()))
