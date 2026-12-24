"""Charges in the supersymmetric pairing theory of arXiv:2009.05037 (section 2.3) and scalar pairs of five light quarks with the same charges.
All fields are left-handed, hypercharge Y with Q = T3 + Y, and SU(2)' is the confining group.
usage: python3 partners.py"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

# name: (SU(2)' dimension, colour triality: 3 -> 1, 3bar -> -1, colour dimension, weak dimension, Y)
GEN = {'Q': (1, 1, 3, 2, F(1, 6)), 'U': (1, -1, 3, 1, F(-2, 3)), 'E': (1, 0, 1, 1, F(1)),
       'D': (2, -1, 3, 1, F(1, 3)), 'L': (2, 0, 1, 2, F(-1, 2)), 'N': (2, 0, 1, 1, F(0)),
       "D'": (1, 1, 3, 1, F(-1, 3)), "L'": (1, 0, 1, 2, F(1, 2))}
W = [('L', 'L', 'E'), ('D', 'D', 'U'), ('L', 'D', 'Q'), ('L', 'N', "L'"), ('D', 'N', "D'")]
X = {'z': (1, 3, 1, F(-1, 3)), 'w': (0, 1, 2, F(1, 2))}  # triality, colour, weak, Y


def anomalies(fields):
    s = lambda f: sum(f(*v) for v in fields.values())
    return {'Y^3': s(lambda p, t, c, w, y: p * c * w * y ** 3), 'Y': s(lambda p, t, c, w, y: p * c * w * y),
            'SU(3)^2 Y': s(lambda p, t, c, w, y: p * w * y if c == 3 else 0), 'SU(2)^2 Y': s(lambda p, t, c, w, y: p * c * y if w == 2 else 0),
            "SU(2)'^2 Y": s(lambda p, t, c, w, y: c * w * y if p == 2 else 0), 'SU(3)^3': s(lambda p, t, c, w, y: t * p * w),
            "doublets of SU(2)'": s(lambda p, t, c, w, y: c * w if p == 2 else 0)}


print('terms of the superpotential: hypercharge, triality, number of doublets')
for term in W:
    print('  ', ' '.join(term), '|', sum(GEN[f][4] for f in term), sum(GEN[f][1] for f in term) % 3, sum(GEN[f][0] == 2 for f in term), sum(GEN[f][3] == 2 for f in term))
print('anomalies:', {k: str(v) for k, v in anomalies(GEN).items()})
print('partners of D and L against the conjugate of the pairing field:', all((-X[a][0], X[a][1], X[a][2], -X[a][3]) == GEN[b][1:] for a, b in (('z', 'D'), ('w', 'L'))))
# scalar pairs of right-handed down quarks d_A (A = d, s, b) with the fields of the first two generations (alpha = 1, 2)
quarks = {'u_R': (1, 1, F(2, 3)), 'anti q_L': (-1, 2, F(-1, 6)), 'anti d_R': (-1, 1, F(1, 3)), 'd_R': (1, 1, F(-1, 3)), 'anti u_R': (-1, 1, F(-2, 3)), 'q_L': (1, 2, F(1, 6))}
S = (1, 1, F(-1, 3))
want = {(-1, 1, F(1, 3)): 'D', (0, 2, F(-1, 2)): 'L', (0, 1, F(0)): 'N'}
for name, (t, w, y) in quarks.items():
    tri = (t + S[0]) % 3; tri = -1 if tri == 2 else tri
    print('  d_A with %-9s colour %s weak %d Y %5s  %s' % (name, {0: '1 ', -1: '3b', 1: '3 '}[tri], w * S[1], y + S[2], want.get((tri, w * S[1], y + S[2]), '-')))
up, down = ('u', 'c'), ('d', 's', 'b')
print('electric charges: ', {a + b: str(F(2, 3) - F(1, 3)) for a, b in product(up, down)}, {'anti-' + a + ' ' + b: str(-F(2, 3) - F(1, 3)) for a, b in product(up, down)})

# The 27 of E6 under SU(2)' x SU(6): (2, 6bar) = (D, L, N) and (1, 15) = pairs of the six labels 3 + 2 + 1.
LABEL = {'D': '3', 'L': '2', 'N': '1'}
PAIR = {'U': '33', 'Q': '32', "D'": '31', 'E': '22', "L'": '21'}
print('\nnumber of fields: (2,6bar)', sum(p * c * w for n, (p, t, c, w, y) in GEN.items() if p == 2), ' (1,15)', sum(p * c * w for n, (p, t, c, w, y) in GEN.items() if p == 1))
first = sorted({tuple(sorted((a, b))) + (c,) for a in LABEL for b in LABEL for c in PAIR if sorted(LABEL[a] + LABEL[b]) == sorted(PAIR[c])})
second = sorted({tuple(sorted(t)) for t in combinations_with_replacement(PAIR, 3) if sorted(''.join(PAIR[f] for f in t)) == sorted('333221')})
print("(2,6bar)(2,6bar)(1,15):", [' '.join(t) for t in first])
print('(1,15)^3              :', [' '.join(t) for t in second], ' hypercharges', [str(sum(GEN[f][4] for f in t)) for t in second])
# the nine terms of the pairing matrix with the vector X = (z, w): 16.16.10
NINE = {'nu d z': ('N', 'D', "D'"), 'u e z': ('U', 'E', "D'"), 'Q Q z': ('Q', 'Q', "D'"), 'u d zbar': ('U', 'D', 'D'), 'Q l zbar': ('Q', 'L', 'D'),
        'Q u w': ('Q', 'U', "L'"), 'nu l w': ('N', 'L', "L'"), 'Q d wbar': ('Q', 'D', 'L'), 'l e wbar': ('L', 'E', 'L')}
have = {tuple(sorted(t)) for t in W}; rest = {tuple(sorted(t)) for t in second}
print('terms of the pairing matrix in W:', [n for n, t in NINE.items() if tuple(sorted(t)) in have], '\nthe others, in (1,15)^3        :', [n for n, t in NINE.items() if tuple(sorted(t)) in rest])

# One force for N generations: Sp(2N) with six fundamentals and a traceless antisymmetric tensor (hep-ph/9705411, section 2).
# Dynkin indices with mu(fundamental) = 1; confinement without breaking needs the sum minus mu(adjoint) = 2.
import numpy as np
print()
for n in (1, 2, 3):
    print('Sp(%d): index sum %d, 6 x %d constituents = %d x (2,6bar), copies of the 15: %d' % (2 * n, 6 + (2 * n - 2) - (2 * n + 2), 2 * n, n, n))
form = np.kron([[0, 1], [-1, 0]], np.eye(3))
a, b = .7, 1.1
u = np.array([[np.exp(1j * a) * np.cos(b), np.sin(b)], [-np.sin(b), np.exp(-1j * a) * np.cos(b)]])
r = np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, np.cos(b), np.sin(b)], [0, -np.sin(b), np.cos(b)]])
g = np.kron(u, r)
print('6 = (2,3) of SU(2) x SO(3) keeps the antisymmetric form:', np.allclose(form, -form.T) and np.allclose(g.T @ form @ g, form))
