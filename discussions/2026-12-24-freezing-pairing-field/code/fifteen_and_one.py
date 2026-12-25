#!/usr/bin/env python3
"""Checks for ../fifteen-and-one.md: a twin of the SO(32) construction with gauge SU(5) x generations.

Exact arithmetic, standard library only, about a second. Claude Opus 5.6, 25 December 2026.
"""
import itertools
from collections import Counter
from fractions import Fraction as F

h = F(1, 2)

# --- 1. Pairs without spin of n x 5bar + m neutral fields, as multiplets of colour, weak isospin and Y
C3 = [(h, F(1, 6)), (-h, F(1, 6)), (F(0), F(-1, 3))]                       # weights of the colour triplet
FIVEBAR = [((-a, -b), F(0), F(1, 3)) for a, b in C3] + [((F(0), F(0)), t, -h) for t in (h, -h)]   # d^c and the lepton doublet
NEUTRAL = [((F(0), F(0)), F(0), F(0))]
NAME = {(0, 0): "1", (1, 0): "3", (0, 1): "3bar", (2, 0): "6", (0, 2): "6bar", (1, 1): "8"}


def su3(p, q):                                                              # weights from Young tableaux
    w = Counter()
    for a in itertools.combinations_with_replacement(range(3), p + q):
        for b in itertools.combinations_with_replacement(range(3), q):
            if all(y > x for x, y in zip(a, b)):
                w[tuple(sum(C3[x][k] for x in a + b) + F(0) for k in (0, 1))] += 1
    return w


def multiplets(char):
    char, out = +Counter(char), Counter()
    while char:
        top = max(char, key=lambda k: (7 * k[0][0] + 2 * k[0][1], k[1]))
        (a, b), t, y = top
        n, p, q = char[top], int(a + 3 * b), int(a - 3 * b)
        for w, m in su3(p, q).items():
            for k in range(int(2 * t) + 1):
                char[(w, t - k, y)] -= n * m
        assert min(char.values()) >= 0
        char = +char
        out[(NAME[p, q], int(2 * t) + 1, y)] += n
    return out


def add(a, b):
    return (tuple(x + y for x, y in zip(a[0], b[0])), a[1] + b[1], a[2] + b[2])


def pairs(labels, symmetric):
    r = range(len(labels))
    return Counter(add(labels[i], labels[j]) for i in r for j in r if i < j or (symmetric and i == j))


ten = multiplets(pairs(FIVEBAR, False))                                     # antisymmetric channel of SU(5)
assert ten == {("3", 1, F(2, 3)): 1, ("3bar", 2, F(-1, 6)): 1, ("1", 1, F(-1)): 1}   # antiparticles of u^c, Q, e^c
assert [(n, m) for n in range(1, 50) for m in range(50) if n * (n - 1) // 2 == n and n * m == n] == [(3, 1)]
sixteen = FIVEBAR * 3 + NEUTRAL
S, A = multiplets(pairs(sixteen, True)), multiplets(pairs(sixteen, False))
assert S == {("3", 1, F(2, 3)): 3, ("3bar", 2, F(-1, 6)): 3 + 6, ("1", 1, F(-1)): 3, ("3bar", 1, F(1, 3)): 3, ("1", 2, -h): 3,
             ("6bar", 1, F(2, 3)): 6, ("1", 3, F(-1)): 6, ("1", 1, F(0)): 1}
assert 30 + 15 + 90 + 1 == 136 == sum(pairs(sixteen, True).values()) and sum(pairs(sixteen, False).values()) == 120
print("1. n = 3 generations and m = 1 neutral field: all partners once; pairs without spin 136, with spin one 120")
casimir = {5: F(12, 5), 10: F(18, 5), 15: F(28, 5)}
assert casimir[10] - 2 * casimir[5] == F(-6, 5) and casimir[15] - 2 * casimir[5] == F(4, 5)
print("   SU(5) exchange: attraction 6/5 in the antisymmetric channel, repulsion 4/5 in the symmetric one")

# --- 2. Charges of a fermion and of its partner. The partner of a member of the 10 is the antiparticle of the pair.
Y = dict(Q=F(1, 6), uc=F(-2, 3), ec=F(1), dc=F(1, 3), L=-h, N=F(0))
B = dict(Q=F(1, 3), uc=F(-1, 3), ec=F(0), dc=F(-1, 3), L=F(0), N=F(0))
LEP = dict(Q=0, uc=0, ec=-1, dc=0, L=1, N=-1)
partner = dict(Q=("dc", "L", -1), uc=("dc", "dc", -1), ec=("L", "L", -1), dc=("dc", "N", 1), L=("L", "N", 1))
for f, (a, b, s) in partner.items():
    assert s * (Y[a] + Y[b]) == Y[f]
    change = (s * (B[a] + B[b]) - B[f], s * (LEP[a] + LEP[b]) - LEP[f])
    assert change[0] - change[1] == 1 and change == ((1, 0) if f == "uc" else (0, -1))
print("2. every partner has B - L higher by one; B changes for u^c only, L for the others")

# --- 2a. Two pairing fields: antisymmetric and symmetric square of the real vector 5 + 5bar of Spin(10)
vector = [tuple(F(int(i == k)) * s for k in range(5)) for i in range(5) for s in (1, -1)]
charge5 = [F(-1, 3)] * 3 + [F(1), F(0)]                                     # electric charges of the 5: three colours, two weak
for first, small in ((1, 45), (0, 55)):
    square = Counter(tuple(a + b for a, b in zip(vector[i], vector[j])) for i in range(10) for j in range(i + first, 10))
    level = Counter(sum(w) for w in square.elements())                      # 2: pairs of two fives, 0: five and antifive, -2
    assert sum(square.values()) == small and (level[2], level[0], level[-2]) == ((10, 25, 10) if first else (15, 25, 15))
    if first:                                                               # triplets of colour: one colour index left over
        color = Counter()
        for w, m in square.items():
            c = [w[0] - w[1], w[1] - w[2]]
            q = sum(x * y for x, y in zip(w, charge5))
            color[tuple(c), q] += m
        highest = lambda p, q: color[(F(p[0]), F(p[1])), q]                 # highest weights of 3 and 1 (8 has weight zero twice)
        assert [highest((1, 0), F(x, 3)) for x in (2, -1, -4)] == [2, 2, 1] # up twice, down twice, charge -4/3 once
        assert [highest((0, 0), F(x)) for x in (1, 0, -1)] == [2, 1 + 1 + 1 + 2, 2]
print("   product of two pairing fields: 45 = 10 + 10bar + 24 + 1; symmetric 54 + 1 = 15 + 15bar + 24 + 1")

# --- 2b. Koide's rule with the neutral field as common constituent: energies K (z0 + z_A)^2 and K z_C^2 in MeV
mass = dict(e=0.51099895, mu=105.6583755, tau=1776.93)
K, z0 = sum(mass.values()), 6**-0.5
z = {k: (v / K)**0.5 - z0 for k, v in mass.items()}
assert abs(sum(z.values())) < 1e-4 and abs(sum(v * v for v in z.values()) / 3 / z0**2 - 1) < 1e-4
assert [round(K * v * v) for v in z.values()] == [289, 55, 597]
print("   pairs with the neutral field: masses of e, mu, tau; pairs of two fives: 289, 55 and 597 MeV")
electric = lambda ms: {(c, t3 + y) for c, d, y in ms for t3 in [F(d - 1, 2) - k for k in range(d)]}
assert all(abs(q) != F(4, 3) for c, q in electric(S) if c in ("3", "3bar"))
print("   no colour triplet of charge 4/3 among the pairs without spin")

# --- 3. E7 of one site under SU(5) x SU(3) x U(1). Coordinates: five of SO(10), the number D, the spin.
so12 = [tuple(s * (k == i) + t * (k == j) for k in range(6)) + (0,) for i in range(6) for j in range(i) for s in (1, -1) for t in (1, -1)]
spin = [(0,) * 6 + (s,) for s in (1, -1)]
fermi = [tuple(h - ((b >> k) & 1) for k in range(6)) + (t,) for b in range(64) if bin(b).count("1") % 2 == 0 for t in (h, -h)]
roots = {r: k for rs, k in ((so12, "product"), (spin, "spin"), (fermi, "fermion")) for r in rs}
assert len(roots) == 126


def ip(u, v):
    return sum(a * b for a, b in zip(u, v)) + u[6] * v[6]                   # all roots have length two


su5 = [r for r in so12 if r[5] == 0 and sum(r) == 0]
commute = [r for r in roots if all(ip(r, s) == 0 for s in su5)]
assert Counter(roots[r] for r in commute) == {"spin": 2, "fermion": 4}      # rotations, neutral field, its adjoint
assert all(tuple(x + y for x, y in zip(a, b)) in commute for a in commute for b in commute if ip(a, b) == -1)
rest, blocks = set(roots) - set(su5) - set(commute), Counter()
while rest:
    orbit = {rest.pop()}
    grow = list(orbit)
    while grow:
        v = grow.pop()
        for a in commute:
            u = tuple(x + y for x, y in zip(v, a))
            if u in rest:
                rest.remove(u)
                orbit.add(u)
                grow.append(u)
    w = sorted(x - sum(next(iter(orbit))[:5]) / F(5) for x in next(iter(orbit))[:5])
    kinds = Counter("density" if roots[r] == "product" and r[5] == 0 else "pair" if roots[r] == "product" else "fermion" for r in orbit)
    blocks[{F(-3, 5): "10", F(-2, 5): "10", F(-4, 5): "5", F(-1, 5): "5"}[w[0]], tuple(sorted(kinds.items()))] += 1
assert blocks == {("10", (("density", 1), ("fermion", 2))): 20, ("5", (("fermion", 2), ("pair", 1))): 10, ("5", (("pair", 1),)): 10}
assert 24 + 8 + 1 + 2 * 30 + 2 * 15 + 2 * 5 == 133
print("3. E7 = (24,1)+(1,8)+(1,1)+(10,3)+(5bar,3bar)+(5,1)+conjugates; each triplet: two spin states and one spinless product")

# --- 4. Six dimensions: fourth-order traces of Sp(2k), symmetric minus antisymmetric square in units of the fundamental
for k in range(1, 6):
    x = [F(3 * i * i + 2, 7) for i in range(1, k + 1)]
    w = [s * v for v in x for s in (1, -1)]
    square = lambda first: sum((w[i] + w[j])**4 for i in range(2 * k) for j in range(i + first, 2 * k))
    assert square(0) - square(1) == 16 * sum(v**4 for v in w)
print("4. Sp(2k) in six dimensions with one antisymmetric field: sixteen flavours, 16 = 5 x 3 + 1")

# --- 5. SO(N) with 31 constituents: Goldstone bosons, symmetric tensor without trace, by weights of SU(5)
fives = [tuple(F(int(i == k)) - F(1, 5) for k in range(5)) for i in range(5)]
minus = lambda w: tuple(-x for x in w)
plus = lambda a, b: tuple(x + y for x, y in zip(a, b))


def goldstones(n):
    labels = [minus(w) for w in fives] * n + fives * n + [(F(0),) * 5]
    weights = Counter(plus(labels[i], labels[j]) for i in range(len(labels)) for j in range(i, len(labels)))
    weights[(F(0),) * 5] -= 1
    two = lambda start: Counter(plus(fives[i], fives[j]) for i in range(5) for j in range(i + start, 5))
    adjoint = Counter(plus(a, minus(b)) for a in fives for b in fives)
    adjoint[(F(0),) * 5] -= 1
    out = {}
    for name, c in (("15", two(0)), ("24", adjoint), ("10", two(1)), ("5", Counter(fives)), ("1", Counter([(F(0),) * 5]))):
        top = max(c, key=lambda w: sorted(w, reverse=True))
        top = tuple(sorted(top, reverse=True))
        count = weights[top]
        for rep in {tuple(sorted(c.items())), tuple(sorted((minus(w), m) for w, m in c.items()))}:
            for w, m in rep:
                weights[w] -= count * m
        out[name] = (count, sum(x * x + 2 * x * (2 - i) for i, x in enumerate(top)) / 2)
    assert not any(weights.values())
    return out


for n in range(2, 6):
    assert goldstones(n) == {"5": (n, F(12, 5)), "10": (n * (n - 1) // 2, F(18, 5)), "24": (n * n, 5),
                             "15": (n * (n + 1) // 2, F(28, 5)), "1": (n * n, 0)}
assert 31 * 32 // 2 - 1 == 495 == 9 + 2 * 15 + 2 * 30 + 216 + 2 * 90
print("5. SO(N) with 31 constituents: 495 Goldstone bosons, squared masses 0 : 12 : 18 : 25 : 28 for 9 neutral, 5, 10, 24, 15")


def two_loop(N, flavours=31):                                               # generators with T(vector) = 1
    b0 = F(11, 3) * (N - 2) - F(2, 3) * flavours
    b1 = F(34, 3) * (N - 2)**2 - flavours * (F(10, 3) * (N - 2) + (N - 1))
    return b0, b1


assert [N for N in range(4, 16) if two_loop(N)[0] > 0][0] == 8
# fixed point -4 pi b0/b1 against the ladder value pi/(3 C2), C2 = (N - 1)/2
breaks = [N for N in range(8, 16) if two_loop(N)[1] >= 0 or -4 * two_loop(N)[0] / two_loop(N)[1] > F(2, 3 * (N - 1))]
assert breaks[0] == 10
print("   asymptotically free from SO(8), condensate from SO(10) by the ladder estimate")
