"""One lattice field with three light points K_A = pi e_A, and the masses it gets from a doublet at nodes.

Two left-handed fields Q and u, each with a mirror R on the same sites and one heavy partner E_A for each point K_A.
Momenta that differ by pi are coupled by nodes on 2Z^3, so the matrix contains eight images of each momentum.
usage: python3 three_points.py
"""
import itertools
import numpy as np

S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
EPS = 1j * S[1]
IMAGES = [np.pi * np.array(c) for c in itertools.product([0, 1], repeat=3)]
POINTS = [i for i, c in enumerate(itertools.product([0, 1], repeat=3)) if sum(c) == 1]


def kinetic(k, parallel):
    """Vector s(k) of the Weyl Hamiltonian -sigma.s for the light field."""
    s, c = np.sin(k), np.cos(k)
    if parallel:  # hops along the diagonals of the cube: equal cones -sigma.(k - K_A)
        return -np.array([s[i] * c[(i + 1) % 3] * c[(i + 2) % 3] for i in range(3)])
    return -s  # nearest neighbours: cones turned against each other, one common handedness


def window(k):
    """Smooth functions that are 1 at K_A and 0 at the other corners, flat at both ends."""
    c = np.cos(k)
    f = np.array([(1 - c[a]) / 2 * (1 + c[(a + 1) % 3]) / 2 * (1 + c[(a + 2) % 3]) / 2 for a in range(3)])
    return f ** 2 * (3 - 2 * f)


def free(p, parallel, heavy=1.0):
    """Free Hamiltonian of one field at the eight images of p: L, R at each image and E_A at K_A."""
    n = 32 + 6
    h = np.zeros((n, n), complex)
    for i, shift in enumerate(IMAGES):
        k = p + shift
        w = -np.einsum('a,abc->bc', kinetic(k, parallel), S)
        f = window(k)
        a = 4 * i
        h[a:a + 2, a:a + 2] = w
        h[a + 2:a + 4, a + 2:a + 4] = -w
        h[a:a + 2, a + 2:a + 4] = h[a + 2:a + 4, a:a + 2] = heavy * (1 - f.sum()) * np.eye(2)
        if i in POINTS:
            b = 32 + 2 * POINTS.index(i)
            h[b:b + 2, b:b + 2] = w
            h[b:b + 2, a + 2:a + 4] = h[a + 2:a + 4, b:b + 2] = heavy * f.sum() * np.eye(2)
    return h


def masses(weights, parallel, size=.01, p=np.array([1e-4, 0, 0])):
    """Energies of the light states; weights = strength of the doublet on the four classes of sites."""
    signs = [np.array(v) for v in ((1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1))]
    n = 38
    big = np.zeros((2 * n, 2 * n), complex)
    big[:n, :n] = free(p, parallel)
    big[n:, n:] = -free(-p, parallel).T
    for i, a in enumerate(IMAGES):
        for j, b in enumerate(IMAGES):
            t = (a + b) / np.pi  # total momentum taken up by the nodes, in units of pi
            # sites c = r + 2Z^3 with r in {0,1}^3; class of r: all components equal, or one that differs
            g = 0
            for r in itertools.product([0, 1], repeat=3):
                r = np.array(r)
                odd = [q for q in range(3) if r[q] != r[(q + 1) % 3] and r[q] != r[(q + 2) % 3]]
                g += weights[1 + odd[0] if odd else 0] * (-1) ** int(round(t @ r)) / 8
            big[4 * i:4 * i + 2, n + 4 * j:n + 4 * j + 2] = size * g * EPS
    big[n:, :n] = big[:n, n:].conj().T
    e = np.sort(np.abs(np.linalg.eigvalsh(big)))
    return e[:12] / size


if __name__ == '__main__':
    one, every = (1, 0, 0, 0), (1, 1, 1, 1)
    for parallel in (True, False):
        print('parallel cones' if parallel else 'nearest-neighbour hops')
        for name, w in (('all sites', every), ('one class of sites', one)):
            print('  doublet on %-19s masses / (y v):' % name, np.round(masses(w, parallel, p=np.zeros(3))[::4] + 0, 3))
            speed = [masses(w, parallel, p=1e-4 * np.array(n) / np.linalg.norm(n))[:12] * 100 for n in ((1, 0, 0), (1, 1, 0), (1, 1, 1))]
            print('    energy / |p| of the 12 light states, |p| = 1e-4, along a body diagonal:', np.round(speed[2], 2))
    w = (1, .012, -.004, .002)
    e = masses(w, True, p=np.zeros(3))[::4]
    m = np.sort(np.abs(np.linalg.eigvalsh(sum(q * np.outer(v, v) for q, v in zip(w, ((1, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)))) / 4)))
    print('small weights on the other classes: lattice', np.round(e, 5), ' matrix', np.round(m, 5))
    gap = min(np.sort(np.abs(np.linalg.eigvalsh(free(np.random.default_rng(s).uniform(-.3, .3, 3), True))))[6] for s in range(50))
    print('next state above the three light points at small momenta: %.2f / a' % gap)
