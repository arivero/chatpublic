"""Small-torus check of the signed rank and the local singlet on the two-flux background.

Use OPENBLAS_NUM_THREADS=2 python3 -B flux.py. The main proofs do not use numerical ranks.
Units are dimensionless. Spin-major arrays, site x in row-major order. See §§116–118.
"""
from itertools import combinations, permutations
from math import log, pi, sin, sqrt
from argparse import ArgumentParser

import numpy as np
from scipy.linalg import eigh, svd
from scipy.sparse import eye, kron, csr_matrix


def spin_matrices():
    tau = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    z = np.zeros((2, 2))
    gammas = [np.block([[z, a], [a.conj().T, z]]) for a in [-1j*s for s in tau] + [np.eye(2)]]
    star = np.linalg.multi_dot(gammas)
    assert np.array_equal(star, np.diag([1, 1, -1, -1]))
    return gammas, star


def wilson(n, a, b):
    """Build the actual two-link shifts including both kinds of seam."""
    size = 2*n
    phi = 2*pi/size**2
    count = n**4
    i = np.arange(count)
    x = np.array(np.unravel_index(i, (n,)*4))
    y = 2*x + 1
    shifts = []

    for mu, charge in enumerate((a, a, b, b)):
        def link(v):
            if mu % 2:
                return np.exp(1j*charge*phi*v[mu-1])
            return np.exp(-1j*charge*phi*size*v[mu+1]*(v[mu] == size-1))

        nxt, step = x.copy(), y.copy()
        nxt[mu] = (x[mu]+1) % n
        step[mu] = (y[mu]+1) % size
        j = np.ravel_multi_index(tuple(nxt), (n,)*4)
        hop = (1-2*(x[mu] == n-1))*link(y)*link(step)
        shifts.append(csr_matrix((hop, (i,j)), shape=(count,count)))

    for mu, nu in combinations(range(4), 2):
        t, u = shifts[mu], shifts[nu]
        q = {(0,1): a, (2,3): b}.get((mu,nu),0)
        error = t@u - np.exp(2j*pi*q/(n*n))*(u@t)
        assert np.max(np.abs(error.data), initial=0) < 1e-13

    gamma, star = spin_matrices()
    h = kron(3*star, eye(count))
    for g, t in zip(gamma, shifts):
        adj = t.conj().T
        h = h - .5*kron(star, t+adj) + .5*kron(star@g, t-adj)
    h = h.toarray()
    assert np.max(abs(h-h.conj().T)) < 1e-13
    return h


def band(n, a, b):
    h = wilson(n, a, b)
    # Avoid a rounded-down real workspace query for ZHEEVD at dimension 5184.
    eig, vec = eigh(h, overwrite_a=True, driver="evr" if n >= 6 else "evd")
    half = 2*n**4
    occ = vec[:, eig > 0]
    defect = occ.shape[1]-half
    v, singular, wh = svd(occ[:half], full_matrices=True, check_finite=False)
    assert np.min(np.abs(eig)) > 1e-8 and singular[-1] > 1e-8
    zero = occ@wh[half:].conj().T
    if zero.shape[1]:
        assert np.linalg.norm(zero[:half]) < 1e-10
    print(f"  charges {a:+d},{b:+d} surplus {defect:+d}  Wilson gap {min(abs(eig)):.7f}"
          f"  min paired singular value {singular[-1]:.7f}")
    # Cauchy-Binet gives the magnitude of the nonzero-mode determinant as prod(singular).
    return defect, np.log(singular).sum(), zero[half:].reshape(2, n**4, max(0,defect))


def epsilon(perm):
    return (-1)**sum(j < i for i, j in combinations(perm, 2))


def vertex(vectors):
    """Full colour sum with Grassmann signs. No use of the reduced factor 16."""
    u = [(1,4), (1,5), (2,3), (1,)]
    def parity(label):
        return 1 if len(label) == 1 or label[0]<label[1] else -1

    def contract(a,b):
        return vectors[a][0]*vectors[b][1]-vectors[a][1]*vectors[b][0]

    value = np.zeros(vectors[0].shape[-1], dtype=complex)
    for i,j,k,l,m in permutations(range(1,6)):
        for r in range(1,6):
            labels = [(i,j), (k,l), (m,r), (r,)]
            canonical = [tuple(sorted(t)) for t in labels]
            if set(canonical) != set(u):
                continue
            order = [u.index(t) for t in canonical]
            sign = epsilon([i,j,k,l,m])*epsilon(order)*np.prod([parity(t) for t in labels])
            p,q,s,t = order
            value += sign*contract(p,q)*contract(s,t)
    return value


def run(n):
    print(f"Matter n={n}, gauge side {2*n}, normalized plaquette chord {2*sqrt(2/5)*sin(pi/(2*n)**2):.7f}")
    blocks = {}
    for pair in [(0,0),(1,0),(0,1),(1,1),(-1,-1),(1,-1)]:
        blocks[pair] = band(n,*pair)
    ranks = {k:v[0] for k,v in blocks.items()}
    if n < 3:
        return
    assert all(r == a*b for (a,b),r in ranks.items())
    u = blocks[1,1][2][:,:,0]
    w = blocks[-1,-1][2][:,:,0]
    jw = np.array([u[1].conj(), -u[0].conj()])
    phase = np.vdot(w, jw)
    assert abs(abs(phase)-1) < 1e-10
    w = phase*w
    density = np.sum(abs(u)**2,axis=0)
    value = vertex([u,u,w,w])
    assert np.max(abs(value-16*density**2)) < 1e-12
    # Threefold wedge per generation in 10, one slot in conjugate 5.
    charges = [(1,1),(-1,0),(0,-1),(0,0),(0,0)]
    reps = [[(i+k,j+l) for (i,j),(k,l) in combinations(charges,2)],
            [(-i,-j) for i,j in charges]]
    def block(pair):
        return blocks[pair if pair in blocks else tuple(-i for i in pair)]
    defects = [sum(block(c)[0] for c in r) for r in reps]
    assert defects == [3,1]
    # Nonzero-mode log determinant magnitude, divided by the zero-flux magnitude.
    logdet = sum(block(c)[1] for r in reps for c in r)
    ratio = logdet-15*blocks[0,0][1]
    print(f"  rank excess per generation {defects}; n^4 sum rho^2 = {n**4*(density@density):.9f}")
    print(f"  vertex sum (one generation, paired determinant removed) = {value.real.sum():.10f}")
    print(f"  log determinant ratio (one generation) = {ratio:.9f}")
    print(f"  log of summed three-generation amplitude / free overlap (matter only) = {3*(ratio+log(value.real.sum())):.9f}")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("sides", nargs="*", type=int, default=[2,3,4])
    args = p.parse_args()
    for side in args.sides:
        if side not in (2,3,4,5,6):
            p.error("Only diagnostic sides 2–6 are supported (dense matrix).")
        run(side)
