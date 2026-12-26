"""Spatial checks for mixed families at identity links. Requires NumPy.
The proofs of uniformity in volume and the reset estimate are analytic.
"""
import numpy as np
from itertools import permutations, product
from math import pi
from families import mixed, blocks, adj, same

if not __debug__:
    raise RuntimeError("Run without -O")

sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
spin = sig.sum(axis=0)/np.sqrt(3)
I = np.eye(2)


def pauli(v):
    return np.einsum("i,ijk->jk", v, sig)


def wilson(q):
    c = np.cos(q/2)
    scalar = -1+2*np.dot(c, np.roll(c, 1))/3
    vector = np.sin(q/2)*(np.roll(c, 1)+np.roll(c, -1))/np.sqrt(3)
    return scalar*I+1j*pauli(vector)


def hops():
    steps = sorted(set(permutations((1, 1, 0))))
    result = {}
    for pair in steps:
        for sign in product((-1, 1), repeat=3):
            d = tuple(a*b/2 for a, b in zip(pair, sign))
            result[d] = I/6+pauli(d)/(2*np.sqrt(3))
    return result


def absolute(h):
    x, v = np.linalg.eigh(h)
    return (v*np.abs(x)) @ adj(v)


def check_hops():
    h = hops()
    assert len(h) == 12
    same(sum(absolute(m) for m in h.values()), np.sqrt(6)*I)
    rng = np.random.default_rng(42)
    for _ in range(50):
        q = rng.uniform(-pi, pi, 3)
        w = -I+sum(np.exp(1j*np.dot(q, d))*x for d, x in h.items())
        same(wilson(q), w)
        assert np.linalg.svd(w, compute_uv=False).min() >= 1-1e-12
    # Sufficient nearest-neighbour variation for a full phase turn.
    assert 4*np.sqrt(6)*np.sin(pi/32) < 1.5
    assert 12*np.sqrt(6)*np.sin(pi/64) < 1.5


def right(k):
    # The radial Wilson mixing z vanishes on the selected subband.
    q = k*np.ones(3)
    assert np.linalg.norm(q) < 4
    W = wilson(q)
    same(W, np.cos(k)*I+1j*np.sin(k)*spin)
    s = (W-adj(W))/(4j)
    p2 = (1-np.trace(W).real/2)/2
    b = s/(1-p2)
    same(b, np.tan(k/2)*spin)
    return b


def check_texture():
    X = np.eye(5)[:, :3]
    M = mixed(blocks(X, 1j*X[:, 0])[1:])
    same(mixed(blocks(-X, -1j*X[:, 0])[1:]), -M)
    u, s, v = np.linalg.svd(M)
    same(s, [2]*16+[1]*32)
    l, r = u[:, 16:], adj(v)[:, 16:]
    same(M @ r, l)
    same(adj(M) @ l, r)
    f = np.linalg.eigh(spin)[1][:, -1:]
    identity = np.eye(48)
    c = np.kron(I, M)
    residual = 0
    for n in (8, 12, 16, 24, 32, 64):
        k = pi/2+pi/n
        assert abs(np.exp(1j*k*n)+1) < 1e-12
        assert abs(np.exp(1j*(k-pi)*n)+1) < 1e-12
        assert abs(k-pi/2) < pi/6
        # The lower hole output has been negated as in Craig S11F.
        A = np.block([[np.kron(right(k), identity), c],
                      [-adj(c), np.kron(right(k-pi), identity)]])
        modes = np.vstack((np.cos(k/2)*np.kron(f, l),
                          -np.sin(k/2)*np.kron(f, r)))
        same(adj(modes) @ modes, np.eye(32))
        residual = max(residual, np.linalg.norm(A @ modes, ord=2))
    assert residual < 1e-12
    print("32 orthogonal zero vectors at each selected momentum on six boxes.")
    print("Maximum residual of the rotated 192 by 192 blocks:", f"{residual:.3g}")


def check_commutator():
    # Test the abstract sufficient estimate on noncommuting finite matrices.
    rng = np.random.default_rng(77)
    for _ in range(60):
        z = rng.normal(size=(16, 16))+1j*rng.normal(size=(16, 16))
        Q = np.linalg.qr(z)[0]
        H = Q @ np.diag([1, -1, 1, -2, 1, -1, 2, -1]*2) @ adj(Q)
        theta = rng.uniform(-0.2, 0.2, 16)
        p = np.diag(np.cos(theta))
        tau = np.diag(np.sin(theta))
        V = p+1j*tau
        eps = np.linalg.norm(V @ V @ H-H @ V @ V, 2)
        A = p+1j*tau @ H
        rhs = max(0, 2-eps)/8
        diff = adj(A) @ A-rhs**2*(np.eye(16)+H @ H)
        assert np.linalg.eigvalsh(diff).min() >= -1e-12
    print("60 noncommuting commutator tests passed.")


if __name__ == "__main__":
    check_hops()
    check_texture()
    check_commutator()
