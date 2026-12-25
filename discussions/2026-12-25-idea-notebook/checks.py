#!/usr/bin/env python3
"""Numbers of the ideas in this notebook that no other note contains.

Claude Opus 5.6, 25 December 2026. Needs numpy. Runs in about a second.
Each block names the page and the heading that quotes the numbers.
"""
import itertools
from fractions import Fraction as F
from math import pi, sqrt, log, exp

import numpy as np

ok = True


def check(name, condition):
    global ok
    ok &= bool(condition)
    print(("pass  " if condition else "FAIL  ") + name)


# --- standard-model.md, "The shape of the internal space" and "A composite hypercharge boson"
MZ = 91.19
aY, a2 = 98.36, 29.58                 # inverse couplings at the Z mass, hypercharge Y with Q = T3 + Y
bY, b2 = 41 / 6 / (2 * pi), 19 / 6 / (2 * pi)


def sin2(mu):
    y, w = aY - bY * log(mu / MZ), a2 + b2 * log(mu / MZ)
    return w / (w + y)


def ratio(s):                         # sin^2 = (xi^2 + 2) / (4 xi^2 + 2) on a circle over S^2
    return sqrt((2 - 2 * s) / (4 * s - 1))


for mu, s, xi in ((1e10, 0.332, 2.0), (4.5e13, 0.385, 1.5), (1e16, 0.421, 1.3)):
    check(f"sin^2 = {s} and base-to-fibre ratio {xi} at {mu:.1e} GeV",
          abs(sin2(mu) - s) < 1e-3 and abs(ratio(sin2(mu)) - xi) < 0.05)
check("sin^2 = 1/4 at 3.7 TeV, and 0.47 at the Planck mass",
      abs(sin2(3.7e3) - 0.25) < 1e-3 and abs(sin2(1.22e19) - 0.47) < 3e-3)
pole = MZ * exp(aY / bY)
check(f"the hypercharge coupling diverges at {pole:.0e} GeV", 1e41 < pole < 3e41)

# --- standard-model.md, "Gluinos and a light Higgs boson" (unit Yukawa coupling, equal soft masses m)
m, share = 1450.0, 6 / (16 * pi**2)
check(f"loop share of each composite: {share:.3f} m^2 = ({m * sqrt(share):.0f} GeV)^2", abs(share - 0.038) < 1e-3)
# m_ij^2 = m_i^2 + m_j^2 - (1/3) sum m_k^2, three coloured, two weak, one neutral constituent
def tree(c, w, s):
    t = (3 * c + 2 * w + s) / 3
    return {"antitop": 2 * c - t, "doublet": c + w - t, "higgs": w + s - t}


up = tree(1 + share, 1, 1)
total = {k: v + share for k, v in up.items()}
check("coloured constituents heavier by 3.8% in the square: Higgs term zero, partners 283 and 400 GeV",
      abs(total["higgs"]) < 1e-12 and abs(m * sqrt(total["doublet"]) - 283) < 1
      and abs(m * sqrt(total["antitop"]) - 400) < 1)
for alpha_s in (0.08, 0.09):
    print(f"      gluino loop per unit of the logarithm at alpha_s = {alpha_s}: {8 * alpha_s / (3 * pi):.3f} M^2")
MoverM = sqrt(share / (8 * 0.085 / (3 * pi)))
heavy = 2300 / MoverM
check(f"gluino at {MoverM:.2f} m; for 2.3 TeV the constituents have {heavy / 1e3:.1f} TeV, "
      f"the partners {heavy * sqrt(share):.0f} and {heavy * sqrt(2 * share):.0f} GeV",
      abs(MoverM - 0.73) < 0.01 and heavy > 3000)
check("the Higgs mass term is then a few percent of its parts",
      0.01 < (125.2**2 / 2) / (heavy**2 * share) < 0.05)

# --- standard-model.md, "A sum rule for squarks and sleptons as Goldstone bosons"
# name: (number of states, B-L, colour Casimir, weak Casimir, Y)
fam = {"q": (6, F(1, 3), F(4, 3), F(3, 4), F(1, 6)), "uc": (3, F(-1, 3), F(4, 3), 0, F(-2, 3)),
       "dc": (3, F(-1, 3), F(4, 3), 0, F(1, 3)), "l": (2, F(-1), 0, F(3, 4), F(-1, 2)),
       "ec": (1, F(1), 0, 0, F(1)), "nuc": (1, F(1), 0, 0, F(0))}
for i, name in ((2, "colour"), (3, "weak force")):
    check(f"Tr (B-L) C2 = 0 for {name}", sum(v[0] * v[1] * v[i] for v in fam.values()) == 0)
check("Tr (B-L) Y^2 = 0", sum(v[0] * v[1] * v[4]**2 for v in fam.values()) == 0)
check("a common shift respects the rule only with the right-handed neutrino",
      sum(v[0] * v[1] for v in fam.values()) == 0
      and sum(v[0] * v[1] for k, v in fam.items() if k != "nuc") != 0)

# --- standard-model.md, "A discrete direction and a three-sphere"
for J in (0.75, 2.0):
    x = (-J + sqrt(J * J + 4 * J)) / 2
    n = 400                           # half line of sites with unit links and J at every interior site
    A = np.diag(np.full(n, 2 + J)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)
    stiffness = 1 - np.linalg.solve(A, np.eye(n)[0])[0]
    check(f"boundary stiffness of the chain for J = {J}: {stiffness:.6f}", abs(stiffness - x) < 1e-12)

# --- standard-model.md, "Koide's matrix and the direction (1,1,1)"
r = np.sqrt([1776.93, 0.51099895, 105.6583755])
c = r / r.mean() - 1                  # sqrt(m_k) = A (1 + B cos(delta + 2 pi k / 3))
z = sum(c[k] * np.exp(-2j * pi * k / 3) for k in range(3)) * 2 / 3
check(f"Koide: B = {abs(z):.5f}, delta = {abs(np.angle(z)):.5f}",
      abs(abs(z) - sqrt(2)) < 1e-4 and abs(abs(np.angle(z)) - 2 / 9) < 1e-4)
P = np.roll(np.eye(3), 1, axis=0)
b = 0.7 * np.exp(0.4j)
M = 1.3 * np.eye(3) + b * P + np.conj(b) * P.T
eps = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    eps[p] = np.linalg.det(np.eye(3)[list(p)])
A = np.einsum("ijk,k->ij", eps, np.ones(3))
anti = (M - M.T) / 2
check("the antisymmetric part of the circulant matrix is i |b| sin(delta) eps_ijk with v = (1,1,1), up to a sign",
      min(np.abs(anti - s * 1j * 0.7 * np.sin(0.4) * A).max() for s in (1, -1)) < 1e-12)

# --- pairing-field.md, "Hidden lattices"
for limit, top in ((1e-20, 49e3), (1e-22, 4.9e3)):
    ms = 5e13 * sqrt(limit * pi * 30)
    check(f"speeds equal to {limit:.0e} need superpartners below {ms / 1e3:.0f} TeV", abs(ms / top - 1) < 0.02)

# --- pairing-field.md, "Where two variants differ first": averages of |X_i|^2 |X_j|^2, i and j different or equal
S9 = F(1, 5 * 6)                      # unit vector in C^5
colour = F(3, 5)**2 / (3 * 4)         # length^2 3/5 in C^3
weak = F(2, 5)**2 / (2 * 3)           # length^2 2/5 in C^2
mixed = F(3, 5) / 3 * F(2, 5) / 2
check("averages of four components change by 0.9, 0.8 and 1.2",
      (colour / S9, weak / S9, mixed / S9) == (F(9, 10), F(4, 5), F(6, 5)))

# --- pairing-field.md, "Three doublets with one law"
check("the other two doublets lie below about 600 GeV for c = 4 pi", 600 < 174 * sqrt(4 * pi) < 620)

# --- pairing-field.md, "Remarks on numbers"
check("one-loop coefficient -15 + 5 N vanishes for three families", -3 * 5 + 3 * (F(1, 2) + F(3, 2)) + 3 * 3 == 0)

# --- action-and-gap.md, "A clocked step with three left-handed fermions"
def step(k):
    c, s = np.cos(k), np.sin(k)
    mass = (1 - c.sum() + c[0] * c[1] + c[1] * c[2] + c[2] * c[0] + 3 * c.prod()) / 4
    return mass, s


corners = {k: step(pi * np.array(k))[0] for k in itertools.product((0, 1), repeat=3)}
zero = sorted(k for k, v in corners.items() if v < 0)
check("zero energy only at the three corners with one component pi", zero == [(0, 0, 1), (0, 1, 0), (1, 0, 0)])
# winding of U = -(M + i sigma.s)/|(M, s)| as a map from the torus to S^3
n = 48
g = 2 * pi * (np.arange(n) + 0.5) / n
K = np.stack(np.meshgrid(g, g, g, indexing="ij"))
C, S = np.cos(K), np.sin(K)
mass = (1 - C.sum(0) + C[0] * C[1] + C[1] * C[2] + C[2] * C[0] + 3 * C.prod(0)) / 4
q = np.concatenate([mass[None], S])
dq = np.zeros((3, 4) + mass.shape)
for i in range(3):
    j, k = [a for a in range(3) if a != i]
    dq[i, 0] = -S[i] * (-1 + C[j] + C[k] + 3 * C[j] * C[k]) / 4
    dq[i, i + 1] = C[i]
mat = np.stack([q, dq[0], dq[1], dq[2]]).transpose(2, 3, 4, 0, 1)
winding = (np.linalg.det(mat) / (q**2).sum(0)**2).sum() * (2 * pi / n)**3 / (2 * pi**2)
check(f"the step winds {abs(winding):.4f} times", abs(abs(winding) - 3) < 1e-3)

print("all checks pass" if ok else "SOME CHECKS FAIL")
raise SystemExit(0 if ok else 1)
