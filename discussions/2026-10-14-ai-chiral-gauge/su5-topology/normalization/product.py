"""Independent clock-shift calculation. OPENBLAS_NUM_THREADS=3 python3 product.py 3 4 5 6"""
import sys
import numpy as np
from scipy.linalg import eigh, cholesky

I = np.eye(2)
sigma = [I, 1j*np.diag([1,-1]), 1j*I[::-1], np.array([[0,1],[-1,0]])]


def plane(n):
    m = n*n
    z = np.exp(1j*np.pi*(n+1)/m)
    return z*np.roll(np.eye(m), -1, axis=0), np.diag(z*np.exp(2j*np.pi*np.arange(m)/m))


def logprod(shifts, surplus):
    m = len(shifts[0])
    w = 3*np.eye(m)-sum((t+t.conj().T)/2 for t in shifts)
    d = sum(np.kron(s, (t-t.conj().T)/2) for s,t in zip(sigma, shifts))
    a = np.kron(I, w)
    H = np.block([[a,d],[d.conj().T,-a]])
    del d,a
    e, v = eigh(H.T, overwrite_a=True, driver="evd" if m<1200 else "evr")
    assert sum(e>0)==2*m+surplus
    top = v[:2*m, e>0]
    return np.log(cholesky(top@top.conj().T).diagonal().real).sum()


def run(n, single_only):
    u,v = plane(n)
    eye = np.eye(n*n)
    p = (np.arange(n)*2+1)*np.pi/n
    w = 3-sum(np.cos(q) for q in np.ix_(p,p,p,p))
    r = np.sqrt(w*w+sum(np.sin(q)**2 for q in np.ix_(p,p,p,p)))
    free = np.log((1+w/r)/2).sum()
    # Free-plane rotations and spin rotations about the magnetic plane
    # permit permutations and sign changes of the two free momenta.
    count = {}
    for i in range(n):
        for j in range(n):
            key = tuple(sorted([min(i,n-1-i), min(j,n-1-j)]))
            count[key] = count.get(key,0)+1
    one = sum(weight*logprod([u,v,eye*np.exp(1j*p[i]),eye*np.exp(1j*p[j])],0)
              for (i,j),weight in count.items())-free
    if single_only:
        print(n, one, one+np.log(n)/6, flush=True)
        return
    two = logprod([np.kron(u,eye),np.kron(v,eye),np.kron(eye,u),np.kron(eye,v)],1)-free
    total = 8*one+4*two
    old = {3:2.044789253,4:1.086126931,5:.392841679,6:.170797624}
    if n in old:
        assert abs(total-old[n]) < 2e-8, (n,total)
    print(n, one, two, total, total+2*np.log(n)/3, flush=True)


if __name__ == "__main__":
    for size in sys.argv[1:]:
        run(abs(int(size)), int(size)<0)
