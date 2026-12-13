"""Both magnetic planes. Reduce by independent half turns before diagonalization."""
import sys
import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigh, cholesky
from product import sigma


def blocks(n):
    m = n*n
    offset = 1 if n%2==0 else 0
    z = np.exp(1j*np.pi*offset/m)
    j = np.arange(m)
    U = sp.csr_matrix((np.full(m,z),(j,(j+1)%m)),shape=(m,m))
    V = sp.diags(z*np.exp(2j*np.pi*j/m))
    W = sp.eye(m)
    shifts = [sp.kron(U,W),sp.kron(V,W),sp.kron(W,U),sp.kron(W,V)]
    def kron(a,b):
        return sp.kron(a,b,format='csr')
    eye = sp.eye(m*m)
    w = 3*eye-sum((t+t.conj().T)/2 for t in shifts)
    d = sum(kron(s,(t-t.conj().T)/2) for s,t in zip(sigma,shifts))
    a = kron(np.eye(2),w)
    H = sp.bmat([[a,d],[d.conj().T,-a]],format='csr')
    # Reflection sends j to -j-offset. The phase makes its square one.
    dest = (-j-offset)%m
    R = sp.csr_matrix((z**(2*j+offset),(dest,j)),shape=(m,m))
    for op in [U,V]:
        assert sp.linalg.norm(R@op@R-op.conj().T)<1e-10
    def basis(sign):
        cols = np.where((j<dest) | ((j==dest)&(sign*R.diagonal().real>0)))[0]
        proj = (W+sign*R).tocsc()[:,cols]
        return proj@sp.diags(1/np.sqrt(np.where(cols==dest[cols],4.,2.)))
    spaces = {s:basis(s) for s in (-1,1)}
    # spin lifts can be read from i gamma0 gamma1 and i gamma2 gamma3
    for s in (-1,1):
        for t in (-1,1):
            parts = [kron(spaces[s*u],spaces[t*v])
                     for u,v in [(1,-1),(-1,1),(-1,-1),(1,1)]]
            B = sp.block_diag(parts,format="csr")
            A = B.conj().T@H@B
            assert sp.linalg.norm(H@B-B@A)<1e-9
            yield A, sum(q.shape[1] for q in parts[:2])


def run(n):
    value, surplus = np.zeros(2),0
    shifts = np.array([0.,.25])
    for a,top in blocks(n):
        h = a.toarray(order='F')
        eig, vec = eigh(h,overwrite_a=True,driver="evd" if len(h)<3000 else "evr")
        surplus += sum(eig>0)-top
        b = vec[:top,eig>0]
        gram = b@b.conj().T
        for i,s in enumerate(shifts):
            gram.flat[::top+1] += s
            value[i] += np.log(cholesky(gram).diagonal().real).sum()
        del gram
        del h,eig,vec,b
    assert surplus==1
    p = (np.arange(n)*2+1)*np.pi/n
    w = 3-sum(np.cos(q) for q in np.ix_(p,p,p,p))
    r = np.sqrt(w*w+sum(np.sin(q)**2 for q in np.ix_(p,p,p,p)))
    value -= [np.log((1+w/r)/2+s).sum() for s in shifts]
    print(n,value[0],value[0]-np.log(n)/6,value[1],flush=True)


if __name__=="__main__":
    for n in sys.argv[1:]:
        run(int(n))
