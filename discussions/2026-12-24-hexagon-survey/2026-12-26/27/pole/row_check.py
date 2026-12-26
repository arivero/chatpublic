"""Finite-cylinder checks of factors and signs. Python 3 and NumPy.

Spatial row 2 x 2, periodic in both directions. Each positive-coordinate
bond is included, so the two parallel bonds in a two-site direction both
count. Time is infinite. These tests are separate from the scaling proof.
"""
from itertools import product
import numpy as np


def transfer(beta):
    spins = np.array(list(product((-1, 1), repeat=4)), dtype=float)
    grid = spins.reshape((-1, 2, 2))
    spatial = sum((grid*np.roll(grid, 1, axis=j)).sum((1, 2)) for j in (1, 2))
    raw = np.exp(beta*(spins@spins.T + (spatial[:, None]+spatial)/2))
    e, U = np.linalg.eigh(raw)
    vac = abs(U[:, -1])
    T = raw/e[-1]
    np.testing.assert_allclose(T@vac, vac, rtol=2e-13)
    # Real orthonormal zero-momentum odd subspace.
    trans = np.zeros_like(T)
    for i, j in product(range(2),repeat=2):
        rotated = np.roll(grid, (i,j), axis=(1,2)).reshape(spins.shape)
        trans += (rotated@spins.T == 4)/4
    odd = (trans-trans[:, ::-1])/2
    values, basis = np.linalg.eigh(odd)
    basis = basis[:, values > .5]
    assert basis.shape == (16,2)
    q,v = np.linalg.eigh(basis.T@T@basis)
    rest = basis@v[:, ::-1]
    q = q[::-1]
    np.testing.assert_allclose(T@rest,rest*q,atol=2e-13)
    return T, vac, spins, q, rest


def pin_test(T, vac, spins, q, rest):
    state = vac*(spins.sum(axis=1)/2)
    weights = (rest.T@state)**2
    assert min(weights) > 0
    for n in range(1,15):
        odd = (T-T[:, ::-1])/2
        propagated = np.linalg.matrix_power(odd,n)@state
        Gn = state@propagated
        G2n = propagated@propagated
        np.testing.assert_allclose(Gn,weights@(q**n),rtol=3e-13)
        assert G2n <= Gn**2+1e-14
        assert Gn*Gn/G2n >= weights[0]-1e-13
    # Compare martingale increments with arbitrary earlier pinned spins.
    # At all assignments the range of the new conditional mean obeys DSS.
    pi = vac**2
    for n in (1,2,4):
        Tn=np.linalg.matrix_power(T,n)
        pred=(Tn@(vac*spins[:,0]))/vac
        for z in range(4):
            single = 2*(pi*spins[:,z])@pred
            others = [l for l in range(4) if l != z]
            for pins in product((-1,0,1),repeat=3):
                mask=np.ones(len(pi),dtype=bool)
                for k,v in zip(others,pins):
                    if v: mask &= spins[:,k]==v
                means = [np.average(pred[keep],weights=pi[keep])
                         for keep in (mask & (spins[:,z]==1), mask & (spins[:,z]==-1))]
                assert -1e-13 <= means[0]-means[1] <= single+1e-13
    return weights


def replica_test(T, vac, spins, q, rest):
    tilde = (np.kron(rest, vac[:,None])-np.kron(vac[:,None], rest))/np.sqrt(2)
    np.testing.assert_allclose(tilde.T@tilde, np.eye(2), atol=1e-13)
    D = 7
    Y = np.zeros((256,256))
    rhs = np.zeros((2,2))
    for k in (1,3):
        Y.fill(0)
        rhs.fill(0)
        for points in product(range(4), repeat=k):
            word = np.eye(16)
            for t in range(1,D+1):
                word = T@word
                if t in (1,2,5)[:k]:
                    site = points[(1,2,5).index(t)]
                    word = spins[:, site, None]*word
            prob = 4**(-k)
            Y += prob*np.kron(word,word)
            arrival = rest.T@word@vac
            departure = rest.T@word.T@vac
            # w=2, b_R=1. Each unscaled vector omits a factor w.
            rhs -= prob*np.outer(arrival,departure)
        np.testing.assert_allclose(tilde.T@Y@tilde, rhs, atol=1e-14)
        if k == 1:
            u = rest.T@(vac*spins[:,0])
            np.testing.assert_allclose(rhs,-np.outer(u*q**(D-1),u*q),atol=1e-14)
        free=np.linalg.matrix_power(T,D)
        for sign in (-1,1):
            filtered=np.kron(free,free)+sign*Y/2
            # 1 ± Y/2, no clipping needed for this bounded scalar example.
            assert np.min(filtered)>=-1e-16
            np.testing.assert_allclose(tilde.T@filtered@tilde,
                                       np.diag(q**D)+sign*rhs/2,atol=1e-14)


if __name__ == '__main__':
    for b in (.12,.18,.21):
        T,vac,spins,q,rest=transfer(b)
        w = pin_test(T,vac,spins,q,rest)
        replica_test(T,vac,spins,q,rest)
        print(f'beta={b:.2f} rest energies',-np.log(q),'plane weights',w)
    print('Plane sum, conditioning and replica compression passed')
