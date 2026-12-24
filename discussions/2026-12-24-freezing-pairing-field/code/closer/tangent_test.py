# finite-difference test of the link derivative of the interpolated field
import numpy as np, sys, itertools
from scipy.linalg import expm
sys.path.insert(0,'..'); import response as R, response_random as Q, reference as Ref
from gap_bound import rule_sets
for rule,s,n in (('cube',2,4),('tet',2,4),('cube',4,8)):
    L=R.Lat(n); rng=np.random.default_rng(5); link=rng.normal(size=(n,n,n,3,24)); Y,D=Q.build(L,s,rule,'S9',rng,link)
    rng=np.random.default_rng(5); rng.normal(size=(n,n,n,3,24)); ns=n//s; X={}
    for c in itertools.product(range(ns),repeat=3): x=rng.normal(size=10); X[c]=x/np.linalg.norm(x)
    eps=1e-4; err=[]
    for i in rng.choice(L.ne,12,replace=False):
        y=L.pos[i]; W=rule_sets(y,s,rule); site=np.floor(y+.5).astype(int); out=[]
        for e in (eps,-eps):
            Z=np.zeros(10)
            for f,w in W.items():
                M=[]
                for k in f:
                    v=X[tuple(np.array(k)%ns)].copy(); p=s*np.array(k)
                    for a in range(3):
                        while p[a]<site[a]: v=expm(e*np.einsum('a,aij->ij',link[tuple(p%n)+(a,)],Ref.RT))@v; p[a]+=1
                        while p[a]>site[a]: p[a]-=1; v=expm(-e*np.einsum('a,aij->ij',link[tuple(p%n)+(a,)],Ref.RT))@v
                    M.append(v)
                M=np.array(M).T; o=np.linalg.inv(M.T@M).sum(1); Z+=w*(M@o)/np.sqrt(o.sum())
            out.append(Z/np.linalg.norm(Z))
        fd=(out[0]-out[1])/2/eps; err.append(np.linalg.norm(fd-D[i])/np.linalg.norm(fd))
    print(rule,s,'largest relative error of the tangent %.1e'%max(err))
