"""Checks for the pairing doublet and the real exterior quotient. Python + NumPy."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, pi
import numpy as np


X, Y, Z = (np.array(a, dtype=complex) for a in
           ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]))
I = np.eye(2)
J = np.kron(Z, 1j * Y)
G = np.array([np.kron(X, a) for a in (X, Y, Z)] +
             [np.kron(Y, I), np.kron(Z, I)])


def check(A, B):
    np.testing.assert_allclose(A, B, rtol=0, atol=1e-11)


def projector(p):
    return (np.eye(4) - np.einsum("i,ijk->jk", p, G))/2


def loop(axis, n):
    # The normalized overlap is the polar factor for two quaternionic lines.
    frame = np.eye(4, dtype=complex)[:, 2:]
    theta = np.arccos(0.75)
    for t, phi in [(theta, 2*pi*k/n) for k in range(n+1)] + [(0, 0)]:
        p = np.zeros(5)
        p[(axis+1) % 3] = np.sin(t)*np.cos(phi)
        p[(axis+2) % 3] = np.sin(t)*np.sin(phi)
        p[4] = np.cos(t)
        step = projector(p) @ frame
        norm = np.linalg.norm(step[:, 0])
        check(step.conj().T @ step, I*norm**2)
        frame = step/norm
    return frame[2:]


def hopf():
    check(J.T, -J)
    check(J @ J.conj(), -np.eye(4))
    check(np.linalg.multi_dot(list(G)), -np.eye(4))
    for a in G:
        check(a @ a, np.eye(4))
        check(a @ J, J @ a.conj())
    for a, b in combinations(G, 2):
        check(a @ b + b @ a, np.zeros((4, 4)))
    p = np.array([2, -3, 5, 7, 11], dtype=float)
    p /= np.linalg.norm(p)
    P = projector(p)
    H = 4*np.eye(4)-2*P
    delta = H@J
    check(delta, -delta.T)
    A = np.block([[np.zeros_like(H), delta], [delta.conj().T, np.zeros_like(H)]])
    check(np.linalg.eigvalsh(A), [-4, -4, -2, -2, 2, 2, 4, 4])
    W = np.vstack([np.eye(4), J.conj().T])/np.sqrt(2)
    check(A @ W @ P, 2*W @ P)
    # tr(F wedge F) at north on the positive tangent basis.
    P = projector([0, 0, 0, 0, 1])
    def curv(i, j):
        return P @ (G[i]@G[j]-G[j]@G[i]) @ P / 4
    form = 2*np.trace(curv(0, 1)@curv(2, 3) - curv(0, 2)@curv(1, 3)
                      + curv(0, 3)@curv(1, 2))
    check(form, 3)
    print("tr(F wedge F) / vol at north", form)
    errors = []
    for n in (128, 512, 2048):
        U, V = loop(2, n), loop(0, n)
        errors.append(np.linalg.norm(U-(I-1j*Z)/np.sqrt(2)))
        def prob(A):
            return abs(A[:, 0].sum())**2/2
        print(n, "holonomy error", errors[-1], "+x probabilities", prob(V@U), prob(U@V))
    assert errors[2] < errors[1]/12 < errors[0]/144 and errors[2] < 4e-6
    assert abs(prob(V@U)-0.5) < 1e-7 and abs(prob(U@V)-1) < 1e-7


def casimirs(n, tangent):
    r = n//2
    theta = [1, 1] + [0]*(r-2)
    spin = [F(1, 2)]*r
    def casimir(weight):
        return sum(x*(x+n-2*j) for j, x in enumerate(weight, 1))
    top = [a+b for a, b in zip(theta, spin)]
    assert (casimir(theta)+casimir(spin)-casimir(top))/2 == -1
    norm = F(tangent, 8)
    k = comb(n, 2)
    assert casimir(spin) == F(k, 4)
    q2 = comb(tangent, 2)-k
    q3 = comb(tangent, 3)-(k-1)*tangent
    print("so", n, "Q2,Q3", q2, q3)
    if n == 16:
        assert (q2, q3) == (8008, 326144)
        bounds = [1-F(j*r, 4)/(norm-j+1) for j in range(1, 6)]
        assert bounds == [F(7, 8), F(11, 15), F(4, 7), F(5, 13), F(1, 6)]
        print("squared bounds", *bounds)
    else:
        assert q3 == 0 and q2-(tangent-1) == 69


def octonions():
    # A direct integer check of the independent F II cubic rank.
    left = np.zeros((8, 8, 8), dtype=np.int64)
    left[0] = np.eye(8, dtype=np.int64)
    for a in range(1, 8):
        left[a, a, 0] = 1
        left[a, 0, a] = -1
    for s in ["123", "145", "176", "246", "257", "347", "365"]:
        i, j, k = map(int, s)
        for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
            left[a, c, b], left[b, c, a] = 1, -1
    zero = np.zeros_like(left[0])
    gamma = [np.block([[zero, a], [a.T, zero]]) for a in left]
    gamma.append(np.diag([1]*8+[-1]*8))
    J9 = np.array([a@b for a, b in combinations(gamma, 2)])
    assert np.array_equal(J9, -J9.transpose(0, 2, 1))
    U = np.zeros((560, 16, 36), dtype=np.int64)
    for m, (i, j, k) in enumerate(combinations(range(16), 3)):
        U[m, i], U[m, j], U[m, k] = J9[:, j, k], -J9[:, i, k], J9[:, i, j]
    U = U.reshape(560, -1)
    A = U @ U.T
    assert np.array_equal(22*A-A@A, 72*np.eye(560, dtype=np.int64))
    print("F II integer right inverse verified, obstruction 69")


if __name__ == "__main__":
    hopf()
    casimirs(16, 128)
    casimirs(9, 16)
    octonions()
