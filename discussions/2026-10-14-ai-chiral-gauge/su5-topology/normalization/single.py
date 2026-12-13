"""Resolve one magnetic plane by half turns and free momentum. Save each block on request."""
import sys
import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigh,cholesky
from pathlib import Path
from product import sigma


def blocks(n):
    m = n*n
    offset = int(n%2==0)
    z = np.exp(1j*np.pi*offset/m)
    j = np.arange(m)
    U = sp.csr_matrix((np.full(m,z),(j,(j+1)%m)),shape=(m,m))
    V = sp.diags(z*np.exp(2j*np.pi*j/m))
    W = sp.eye(m)
    dest = (-j-offset)%m
    R = sp.csr_matrix((z**(2*j+offset),(dest,j)),shape=(m,m))
    def basis(sign):
        cols = np.where((j<dest) | ((j==dest)&(sign*R.diagonal().real>0)))[0]
        proj = (W+sign*R).tocsc()[:,cols]
        return proj@sp.diags(1/np.sqrt(np.where(cols==dest[cols],4.,2.)))
    spaces = {s:basis(s) for s in (-1,1)}
    w = 3*W-(U+U.conj().T+V+V.conj().T)/2
    d = sum(sp.kron(g,(t-t.conj().T)/2) for g,t in zip(sigma,[U,V]))
    a = sp.kron(np.eye(2),w)
    H = sp.bmat([[a,d],[d.conj().T,-a]],format='csr')
    Y = sp.kron(np.block([[np.zeros((2,2)),1j*sigma[2]],
                          [-1j*sigma[2].conj().T,np.zeros((2,2))]]),W)
    for s in (-1,1):
        parts = [spaces[s*i] for i in [1,-1,-1,1]]
        B = sp.block_diag(parts,format="csr")
        data = []
        for op in [H,Y]:
            A = B.conj().T@op@B
            assert sp.linalg.norm(op@B-B@A)<1e-9
            data.append(A.toarray())
        yield data


def run(n,path=None):
    reduced = list(blocks(n))
    p = (np.arange(n)*2+1)*np.pi/n
    w = 3-sum(np.cos(q) for q in np.ix_(p,p,p,p))
    r = np.sqrt(w*w+sum(np.sin(q)**2 for q in np.ix_(p,p,p,p)))
    free = np.log((1+w/r)/2).sum()
    count = {}
    for i in range(n):
        for j in range(n):
            key = tuple(sorted([min(i,n-1-i),min(j,n-1-j)]))
            count[key] = count.get(key,0)+1
    m = n*n
    one = 0.
    for index,((i,j),weight) in enumerate(count.items()):
        save = Path(path)/f"single-{n}-{i}-{j}" if path else None
        if save and save.exists():
            value = float(save.read_text())
        else:
            c = np.cos(p[i])+np.cos(p[j])
            s = np.hypot(np.sin(p[i]),np.sin(p[j]))
            value = 0.
            for H,Y in reduced:
                a = H+s*Y
                a.flat[::2*m+1] += np.repeat([-c,c],m)
                e,v = eigh(a.T,overwrite_a=True,driver="evd")
                assert sum(e>0)==m
                top = v[:m,e>0]
                value += np.log(cholesky(top@top.conj().T).diagonal().real).sum()
            if save:
                save.write_text(str(float(value)))
        one += weight*value
        if (index+1)%10==0:
            print("blocks",index+1,len(count),flush=True)
    one -= free
    print(n,one,one+np.log(n)/6,flush=True)


if __name__=="__main__":
    run(int(sys.argv[1]),*sys.argv[2:])
