"""Finite-volume check of the spectral weights at a frustrated bond.
OPENBLAS_NUM_THREADS=1 python3 -B interface.py
"""
import sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, cg, eigsh


def check(L, h):
    # After the right half-chain spin flip, use the antiferromagnetic central bond.
    n = 2**L
    indices = np.arange(n, dtype=np.int32)
    spins = [1-2*((indices >> j) & 1) for j in range(L)]
    diagonal = -h*sum(spins)-spins[0]-spins[-1]
    c = L//2
    for j in range(L-1):
        diagonal -= (-1 if j == c-1 else 1)*spins[j]*spins[j+1]
    H = csr_matrix((np.hstack([diagonal, -np.ones(L*n)]),
                    (np.tile(indices, L+1),np.hstack([indices]+[indices^(1<<j) for j in range(L)]))),
                   shape=(n,n))
    start = np.random.default_rng(42).standard_normal(n)
    e, v = eigsh(H, k=6, which='SA', v0=start, tol=2e-12, ncv=36)
    residual = np.max(np.linalg.norm(H@v-v*e, axis=0))
    assert residual < 1e-8
    gs = v[:,0]
    gaps = e[1:]-e[0]
    m = 5.4154422341*h**(8/15)
    reverse = sum(((indices>>j)&1)<<(L-1-j) for j in range(L))
    signs = np.sum(v* v[reverse,:], axis=0)
    assert np.max(abs(abs(signs)-1)) < 1e-8
    print('L',L,'h',h,'scale',m,'residual',residual)
    print('gap/m', gaps/m,'parity',np.rint(signs).astype(int))
    op = LinearOperator(H.shape, matvec=lambda b: H@b-e[0]*b+gs*(gs@b),dtype=float)
    for sign in (-1,1):
        z = (spins[c-1]+sign*spins[c])*.5*gs
        z -= (gs@z)*gs
        w = (z@v[:,1:])**2
        sol, info = cg(op,z,rtol=5e-12)
        assert info==0 and np.linalg.norm(op@sol-z)<1e-9
        assert np.max(w[signs[1:]*sign < 0]) < 1e-15
        f = w/(z@z)
        chi = (w/gaps)/(z@sol)
        assert f.sum()<1+1e-9 and chi.sum()<1+1e-9
        print('Z',sign,'total',z@z,'inverse-energy total',z@sol)
        print('weights',w,'fractions',f,'susceptibility fractions',chi,'first four sum',sum(chi[:4]))


if __name__ == '__main__':
    np.set_printoptions(precision=10)
    for length in list(map(int, sys.argv[1:])) or [14,16,18]:
        check(length, .15)
