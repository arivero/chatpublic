"""Optional numerical scout. Print new coefficients to stdout only.

Use OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B choose_trials.py.
The independent proof checks the supplied rational coefficients, with no
need to reproduce floating-point eigensolver conventions.
"""
import json
import numpy as np
from scipy import linalg
from certificate import F, action, basis, energy, gram


def whiten(H):
    scale=np.sqrt(np.diag(H))
    ev,U=linalg.eigh(H/scale[:,None]/scale[None,:])
    good=ev>1e-12
    return U[:,good]/np.sqrt(ev[good])[None,:]/scale[:,None]


def choose():
    w=F(7,4)
    indices=basis(8)
    G=np.array([[gram(i,j,w) for j in indices] for i in indices],float)
    H=np.array([[energy(i,j,w) for j in indices] for i in indices],float)
    basis_map=whiten(G)
    a=basis_map.T@H@basis_map
    _,U=linalg.eigh((a+a.T)/2)
    trial=basis_map@U[:,0]
    sub=[p for p in indices if p[2]<=1]
    full=basis(10)
    residual_map=np.zeros((len(full),len(sub)))
    for j,k in enumerate(sub):
        for loc,coeff in action(k,w).items():
            residual_map[full.index(loc),j]+=coeff
        residual_map[full.index(k),j]-=8.142591
    metric=np.array([[gram(i,j,w,-1) for i in full] for j in full],float)
    W=whiten(residual_map.T@metric@residual_map)
    dual=W@(W.T@(residual_map.T@metric[:,:len(indices)]@trial))
    def rounded(v):
        return [int(round(y*10**19)) for y in v]
    return dict(omega='7/4',powers=8,denominator=10**19,trial=rounded(trial),dual=rounded(dual))


if __name__ == '__main__':
    print(json.dumps(choose(),indent=2))
