"""On-site family tests. Python 3.10+ and NumPy. No link simulation.
Exact small-integer contractions at the two seeds, floating tests elsewhere.
"""
from itertools import permutations
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")

EVEN = [n for n in range(32) if n.bit_count() % 2 == 0]
F = [EVEN.index(31 ^ (1 << i)) for i in range(5)]  # raw unsigned complements
CYCLIC = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
L = np.zeros((3, 3, 3), dtype=int)
for i, j, k in CYCLIC:
    L[i, j, k], L[i, k, j] = -1, 1


def adj(x):
    return x.conj().T


def same(x, y):
    np.testing.assert_allclose(x, y, rtol=2e-10, atol=2e-10)


def exterior():
    d = np.zeros((5, 32, 32))
    c = np.eye(32)
    for i in range(5):
        for n in range(32):
            if not (n & (1 << i)):
                d[i, n | (1 << i), n] = (-1)**((n % (1 << i)).bit_count())
        c = c @ (d[i]+d[i].T)
    return d, c


D, C = exterior()


def N(x):
    d = np.einsum("i,ijk->jk", x, D)
    return ((d+adj(d)) @ C)[np.ix_(EVEN, EVEN)]


def blocks(X, u):
    v = [N(x) for x in X.T]
    n = N(u)
    return np.array([n]+[n @ adj(v[j]) @ v[k] for _, j, k in CYCLIC])


def mixed(ops):
    return sum(np.kron(L[i], ops[i]) for i in range(3))


def polar(A):
    a, _, b = np.linalg.svd(A)
    return a @ b


def check_holonomy(ops):
    n = len(ops[0])
    M = mixed(ops)
    same(M.T, M)
    K = adj(M) @ M
    edges = [-adj(ops[j]) @ ops[i] for i, j, _ in CYCLIC]
    pos = [slice(i*n, (i+1)*n) for i in range(3)]
    for i, j, k in CYCLIC:
        same(K[pos[i], pos[j]], edges[i])
        same(K[pos[i], pos[i]], 2*np.eye(n))
    w = edges[0] @ edges[1] @ edges[2]
    phase = np.angle(np.linalg.eigvals(w))
    expected = np.hstack([2+2*np.cos((phase+2*np.pi*k)/3) for k in range(3)])
    same(np.sort(expected), np.linalg.eigvalsh(K))
    if np.allclose(w, np.eye(n)):
        U = polar(M)
        for i, j, k in CYCLIC:
            same(U[pos[i], pos[i]], ops[j] @ adj(ops[i]) @ ops[k]/3)
            same(U[pos[i], pos[j]], 2*M[pos[i], pos[j]]/3)
    return w


def check_frame(X, u):
    b = blocks(X, u)
    M = mixed(b[1:])
    P = np.kron(np.eye(3), b[0])
    H = adj(P) @ M
    same(H, adj(H))
    same(H @ H+H, 2*np.eye(48))
    same(check_holonomy(b[1:]), np.eye(16))
    same(polar(M), (P+2*M)/3)
    for t in np.linspace(0, np.pi/2, 9):
        A = np.cos(t)*M+1j*np.sin(t)*P
        expected = [1+3*np.cos(t)**2]*16+[1]*32
        same(np.linalg.svd(A, compute_uv=False)**2, expected)
    # A separate hopping deformation uses a nonunitary congruence.
    lift = (H+2*np.eye(48)+1j*np.sqrt(2)*(np.eye(48)-H))/3
    same(lift.T @ P @ lift, M)
    return M


def su5(rng):
    # Sampling is only used to test covariance, not to integrate the vertex.
    g, _ = np.linalg.qr(rng.standard_normal((5, 5))+1j*rng.standard_normal((5, 5)))
    g[:, 4] /= np.linalg.det(g)
    return g


def wedge(g):
    idx = [[i for i in range(5) if n & (1 << i)] for n in EVEN]
    return np.array([[np.linalg.det(g[np.ix_(a, b)]) if len(a)==len(b) else 0
                      for b in idx] for a in idx])


def tensors():
    # Orthogonal projector on the invariant F T T T tensors is J^T J / 180.
    J = np.zeros((3, 5, 16, 16, 16), dtype=int)
    for order in permutations(range(5)):
        i, j, k, l, y = order
        sign = (-1)**sum(a>b for h, a in enumerate(order) for b in order[h+1:])
        for f in order[:4]:
            pairs = [(i, j), (k, l)]
            for r in range(3):
                q = pairs[:r]+[(f, y)]+pairs[r:]
                slots = [EVEN.index((1 << a) | (1 << b)) for a, b in q]
                J[(r, f, *slots)] += sign*(-1)**(f+sum(a>b for a, b in q))
    assert np.all(J % 4 == 0)
    J = J//4
    flat = J.reshape(3, -1)
    np.testing.assert_array_equal(flat @ flat.T, 180*np.eye(3)-60*np.ones((3, 3)))
    return J


J = tensors()


def contraction(block):
    return np.einsum("xfijk,afi,bjk->xab", J, block[:, F, :], block, optimize=True)


def check_singlet():
    x = np.eye(5)
    X = x[:, :3]
    target = np.array([np.diag(d) for d in
                       [[24, 0, 0, 0], [-12, -6, -6, -6], [-12, 6, 6, 6]]])
    for u in (1j*x[:, 0], x[:, 3]):
        q = blocks(X, u)
        assert np.all(q.real == np.round(q.real)) and np.all(q.imag == np.round(q.imag))
        np.testing.assert_array_equal(contraction(q), target)
    def pair(i, j):
        return EVEN.index((1 << (i-1)) | (1 << (j-1)))
    b, c, d = pair(1, 5), pair(2, 4), pair(3, 4)
    left = J[:, 3, c, b, d]
    right = J[:, 3, d, b, c]
    np.testing.assert_array_equal(left, [-1, 0, 1])
    np.testing.assert_array_equal(right, -left)
    parts = np.concatenate((np.eye(3, dtype=int)[None], 2*L))
    acbd = np.einsum("x,xmn,mac,nbd->abcd", left, target, parts, parts)
    adbc = np.einsum("x,xmn,mad,nbc->abcd", right, target, parts, parts)
    t = acbd-adbc  # 9*180 times the amplitude. All steps here are integral.
    I = np.eye(3, dtype=int)
    Y = np.einsum("ab,cd->abcd", I, I)
    Z = np.einsum("ac,bd->abcd", I, I)+np.einsum("ad,bc->abcd", I, I)
    np.testing.assert_array_equal(t, 12*(4*Y-5*Z))
    same(np.linalg.svd(t.reshape(9, 9)/12, compute_uv=False), [10]*5+[2]+[0]*3)
    print("135 C(1111,1122,1212,1221):", [int(t[i]//12) for i in
          [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0)]])
    # Different skew-unitary orbit with the same optimal gap and no FTTT vertex.
    j = np.array([[0, 1], [-1, 0]])
    a, b = np.kron(j, np.eye(2)), np.kron(np.diag([1, -1]), j)
    order = F+[pair(2, 3), pair(2, 4), pair(2, 5), pair(1, 2), pair(1, 3),
               pair(1, 4), pair(1, 5), 0, pair(3, 4), pair(3, 5), pair(4, 5)]
    idx = np.argsort(order)
    q = np.array([np.kron(np.eye(4), z)[np.ix_(idx, idx)] for z in (a, b, -a@b)])
    same(check_holonomy(q), np.eye(16))
    assert not np.any(contraction(np.concatenate((np.eye(16)[None], q))))
    return target


def main():
    target = check_singlet()
    rng = np.random.default_rng(20261226)
    for _ in range(12):
        basis, g = su5(rng), su5(rng)
        X = basis[:, :3]
        u = 1j*X[:, 0]
        M = check_frame(X, u)
        R = np.kron(np.eye(3), wedge(g))
        same(mixed(blocks(g @ X, g @ u)[1:]), R @ M @ R.T)
        for t in (0, np.pi/6, np.pi/3, np.pi/2):
            axis = np.cos(t)*basis[:, 3]+1j*np.sin(t)*X[:, 0]
            Q = blocks(X, axis)
            same(contraction(Q), target)
            FF = Q[1:][:, F, :][:, :, F].reshape(3, -1)
            same(np.linalg.svd(FF, compute_uv=False), np.sqrt(2)*np.array([1, np.cos(t), np.cos(t)]))
    print("12 SU(5) frames, 108 gap-path samples, 48 rank and vertex tests passed.")
    for n in (2, 4, 8, 16):
        for _ in range(6):
            ops = []
            for _ in range(3):
                g, _ = np.linalg.qr(rng.standard_normal((n, n))+1j*rng.standard_normal((n, n)))
                ops.append(g @ np.kron(np.eye(n//2), [[0, 1], [-1, 0]]) @ g.T)
            check_holonomy(ops)
    print("24 additional skew-unitary triples agree with the phase formula.")


if __name__ == "__main__":
    main()
