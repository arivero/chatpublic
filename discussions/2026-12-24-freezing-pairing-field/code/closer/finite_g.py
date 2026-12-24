# Energy of a cube (S154) to all orders in g for the tetrahedral rule, Standard Model group, against the lowest order. Random and nearly aligned corners.
import numpy as np, itertools, sys
sys.path.insert(0,'..'); import reference as Ref, cube_cost
from scipy.linalg import expm
KAP,LAM,D=Ref.KAPPA,Ref.LAM,Ref.D
def covs(n=32):
    k=2*np.pi*np.fft.fftfreq(n); K=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1); v=np.exp(1j*K)-1; w2=(abs(v)**2).sum(-1); w2s=np.where(w2>0,w2,1.); w=np.sqrt(w2s); PL=v[...,:,None]*v[...,None,:].conj()/w2s[...,None,None]; PT=np.eye(3)-PL; z=(w2>0)[...,None,None]
    f=lambda S: np.fft.ifftn(S,axes=(0,1,2)).real
    return f(PT/(2*w[...,None,None])*z), f((PL+D*D*PT)*z+D*D*np.eye(3)*(~z))
def links(s):
    return [(p,i) for i in range(3) for p in itertools.product(range(s+1),repeat=3) if p[i]<s]
def run(s,r,g,sph,kind,nc,nb,seed,gr=(1,1,1)):
    rng=np.random.default_rng(seed); CB,CZ=covs(); L=links(s); idx={l:i for i,l in enumerate(L)}; m=lambda C: np.array([[C[tuple(np.subtract(a[0],b[0]))+(a[1],b[1])] for b in L] for a in L]); ch=lambda C: np.linalg.cholesky(m(C)+1e-9*np.eye(len(L)))
    LB,LZ=ch(CB),ch(CZ); gens=np.concatenate([gr[0]*cube_cost.col,gr[1]*cube_cost.weak,gr[2]*np.sqrt(.6)*cube_cost.yy]); P=cube_cost.pts(s,'tet',r); C=Ref.CORNERS
    def paths():
        out={}
        for c in range(8):
            for x in itertools.product(range(s+1),repeat=3):
                p=list(s*C[c]); q=[]
                for a in range(3):
                    while p[a]<x[a]: q.append((idx[(tuple(p),a)],1)); p[a]+=1
                    while p[a]>x[a]: p[a]-=1; q.append((idx[(tuple(p),a)],-1))
                out[c,x]=q
        return out
    pa=paths(); sites=sorted({x for x,_ in P})
    def field(X,th):  # th (links, gens) -> Y at all points
        U=np.array([expm(np.einsum('a,aij->ij',t,gens)) for t in th]); T={}
        for x in sites:
            for c in range(8):
                M=np.eye(10)
                for l,sg in pa[c,x]: M=(U[l].T if sg>0 else U[l])@M   # moving along +a uses the inverse link; the distribution is symmetric, only consistency matters
                T[c,x]=M@X[c]
        Y=np.zeros((len(P),10))
        for i,(x,w) in enumerate(P):
            Z=np.zeros(10)
            for cs,a in w.items():
                M=np.array([T[c,x] for c in cs]).T; J=np.linalg.solve(M.T@M,np.ones(len(cs))); Z+=a*(M@J)/np.sqrt(J.sum())
            Y[i]=Z/np.linalg.norm(Z)
        return Y
    msk=np.array([1,1,1,0,0]*2,bool); res=[]
    for _ in range(nc):
        if kind=='random': X=rng.normal(size=(8,10))
        else: X=rng.normal(size=10)+0.12*rng.normal(size=(8,10))
        if sph=='S9': X/=np.linalg.norm(X,axis=-1,keepdims=True)
        else: X[:,msk]*=np.sqrt(.6)/np.linalg.norm(X[:,msk],axis=-1,keepdims=True); X[:,~msk]*=np.sqrt(.4)/np.linalg.norm(X[:,~msk],axis=-1,keepdims=True)
        lo=cube_cost.cost(X[None],G0(s),P,[gens])[0,0]; v=[]
        for b in range(nb):
            B=g*LB@rng.normal(size=(len(L),len(gens))); z=LZ@rng.normal(size=(len(L),len(gens))); Yd=field(X,D*B); e=1e-3
            for sgn in (1,-1):
                Yb=field(X,sgn*B); Yd=field(X,sgn*D*B); dY=(field(X,sgn*D*B+e*z)-field(X,sgn*D*B-e*z))/2/e; v.append(KAP*(2*LAM*((Yb-Yd)**2).sum()/g**2+.5*(dY**2).sum()))
        res.append((lo,np.mean(v)))
    return np.array(res)
_G={}
def G0(s):
    if s not in _G: _G[s]=cube_cost.cov(s)
    return _G[s]
if __name__=='__main__':
    s,r,g,sph,kind,nc,nb,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5],int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8])
    a=run(s,r,g,sph,kind,nc,nb,seed); q=a[:,1]/a[:,0]
    print('s=%d r=%d g=%.2f %s %-7s lowest order %.2f  all orders %.2f(%.2f)  ratio of means %.3f  median ratio %.3f'%(s,r,g,sph,kind,a[:,0].mean(),a[:,1].mean(),a[:,1].std()/np.sqrt(len(a)),a[:,1].mean()/a[:,0].mean(),np.median(q)),flush=True)
