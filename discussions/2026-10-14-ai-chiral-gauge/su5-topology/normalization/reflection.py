"""Direct spin-reflection test at positive shift, including the missing singular value."""
import numpy as np
from scipy.linalg import eigh
from product import plane, sigma


def compression(n, reverse):
    u,v = plane(n)
    eye = np.eye(n*n)
    links = [np.kron(u,eye),np.kron(v,eye),np.kron(eye,u.conj().T if reverse else u),
             np.kron(eye,v)]
    a = np.kron(np.eye(2),3*np.eye(n**4)-sum(t+t.conj().T for t in links)/2)
    d = sum(np.kron(g,t-t.conj().T) for t,g in zip(links,sigma))/2
    H = np.block([[a,d],[d.conj().T,-a]])
    eig,vec = eigh(H)
    top = vec[:2*n**4,eig>0]
    return np.linalg.eigvalsh(top@top.conj().T)


if __name__=="__main__":
    for n in (3,4):
        plus,minus = [compression(n,rev) for rev in (False,True)]
        assert abs(minus[0])<1e-11 and abs(plus[-1]-1)<1e-11
        assert np.max(abs(plus[:-1]-minus[1:]))<1e-11
        for s in (.01,.25,1.):
            defect = np.log((minus+s)/(plus+s)).sum()-np.log(s/(1+s))
            print(n,s,defect)
            assert abs(defect)<1e-9
