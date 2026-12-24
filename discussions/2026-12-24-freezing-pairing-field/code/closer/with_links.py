# Mirror gap with fluctuating gauge links: spectral weight of R' near zero in A[U,X] (S144, S145, S147), hops transported with the mean over six orders of coordinate blocks.
# gauge lattice n^3, auxiliary grid refined by r, rotors on every node distance s (gauge steps), tetrahedral rule, Standard Model group (or none). Kernel polynomial method.
import numpy as np, itertools, sys, time
sys.path.insert(0,'..'); import response as R, reference as Ref, cube_cost
from gap_bound import rule_sets
from finite_g import covs
from scipy.linalg import expm
GAM=R.GAM; G11=R.G11
def spin(om): return expm(.25*np.einsum('ab,aij,bjk->ik',om,GAM,GAM))
def kernels(nb):
    """infinite lattice kernels (large torus nb, fine units) of the 4x4 block (L',R') x spin as function of the site difference (even sublattice of the half-integer grid)"""
    N=2*nb; j=np.arange(N); q1=2*np.pi*j/nb; q1=np.where(q1>=2*np.pi,q1-4*np.pi,q1); q=np.stack(np.meshgrid(q1,q1,q1,indexing='ij'),-1); best=np.full(q.shape[:3],1e9); rep=np.zeros_like(q)
    for a in itertools.product((-1,0,1),repeat=3):
        for h in (-1,0,1):
            v=q+4*np.pi*np.array(a)+2*np.pi*h; d=np.sqrt((v**2).sum(-1)); m=d<best-1e-9; best=np.where(m,d,best); rep[m]=v[m]
    r=best; l=q/2; c=np.cos(l); sn=np.sin(l); h=-1+2/3*(c[...,0]*c[...,1]+c[...,1]*c[...,2]+c[...,0]*c[...,2]); vec=np.stack([sn[...,i]*(c[...,(i+1)%3]+c[...,(i+2)%3]) for i in range(3)],-1)/np.sqrt(3); W=np.sqrt(h*h+(vec**2).sum(-1)); sv=vec/W[...,None]/2; p2=(1-h/W)/2
    z=1-R.ff(4.,5.,r); fac=np.where(z<1,1+(1-z*z)*p2/np.where(z<1,1-p2,1.),1.); xi=R.ff(1.2,2.8,r); bL=-xi[...,None]*np.sin(rep)-(1-xi)[...,None]*sv; bR=fac[...,None]*sv
    f=lambda S: np.fft.fftn(S,axes=(0,1,2))/N**3*1.   # kernel(m) = mean over the zone of exp(+-i q.m/2) S(q)
    P=[R.S1,R.S2,R.S3]; K=np.zeros((N,N,N,4,4),complex)
    for a in range(3): K[...,0:2,0:2]+=np.conj(f(np.conj(bL[...,a])))[...,None,None]*P[a]; K[...,2:4,2:4]+=np.conj(f(np.conj(bR[...,a])))[...,None,None]*P[a]
    t=np.conj(f(np.conj(z*p2)))
    for b in range(2): K[...,b,2+b]+=t; K[...,2+b,b]+=t
    return K

class Sys:
    """geometry and kernels for gauge lattice n^3, refinement r, rotor distance s"""
    def __init__(S,n,r,s,cut=2e-4):
        S.n,S.r,S.s=n,r,s; S.nb=16*max(1,r); KK=kernels(S.nb); S.sites=list(itertools.product(range(n),repeat=3)); S.sid={x:i for i,x in enumerate(S.sites)}; cell=[]
        for x in itertools.product(range(-r,r+1),repeat=3):
            for e in itertools.product((1,-1),repeat=3):
                if np.prod(e)!=1: continue
                y=(np.array(x)+np.array(e)/4)/r
                if all(np.floor(y+.5)==0): cell.append(y)
        S.cell=np.array(cell); S.np=len(cell); mm=np.round((S.cell*r-.25)*2).astype(int); S.KB={}
        for d in itertools.product(range(-(n//2),n//2+1),repeat=3):
            blk=np.zeros((S.np*4,S.np*4),np.complex64)
            for a in range(S.np): dm=mm[a][None]-(mm+2*r*np.array(d)); blk[4*a:4*a+4]=np.transpose(KK[dm[:,0]%(2*S.nb),dm[:,1]%(2*S.nb),dm[:,2]%(2*S.nb)],(1,0,2)).reshape(4,-1)
            if abs(blk).max()>cut: S.KB[d]=blk
        S.idx={d:np.array([S.sid[tuple((np.array(x)+d)%n)] for x in S.sites]) for d in S.KB}; S.sg={d:np.array([(-1.)**int(sum(((np.array(x)+d)//n)%2)) for x in S.sites],np.float32) for d in S.KB}
        S.gens=np.concatenate([cube_cost.col,cube_cost.weak,np.sqrt(.6)*cube_cost.yy]); S.rules={(x,a):rule_sets(np.array(x)+S.cell[a],s,'tet') for x in S.sites for a in range(S.np)}
    def links(S,rng,kind='vacuum'):
        n=S.n; k=2*np.pi*np.fft.fftfreq(n); Kx=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1); v=np.exp(1j*Kx)-1; w2=(abs(v)**2).sum(-1); w2s=np.where(w2>0,w2,1.); w=np.sqrt(w2s); x=rng.normal(size=(len(S.gens),n,n,n,3))
        if kind=='white': return x
        f=np.fft.fftn(x,axes=(1,2,3)); f=f-np.einsum('xyzi,axyz->axyzi',v,np.einsum('xyzi,axyzi->axyz',v.conj(),f)/w2s); f*=(w2>0)[None,...,None]/np.sqrt(2*w)[None,...,None]; return np.fft.ifftn(f,axes=(1,2,3)).real
    def trans(S,B):
        n=S.n; V={}; U={}
        for x in S.sites:
            for a in range(3): om=np.einsum('a,aij->ij',B[(slice(None),)+x+(a,)],S.gens); V[x,a]=expm(om); U[x,a]=spin(om)
        return U,V
    def path(S,x,d,order,L):
        n=S.n; M=np.eye(L[S.sites[0],0].shape[0],dtype=complex); p=np.array(x)+np.array(d)
        for a in order:
            while p[a]>x[a]: p[a]-=1; M=L[tuple(p%n),a]@M
            while p[a]<x[a]: M=L[tuple(p%n),a].conj().T@M; p[a]+=1
        return M
    def hop(S,U): return {d:(np.array([np.mean([S.path(x,d,o,U) for o in set(itertools.permutations([a for a in range(3) if d[a]]))],0) for x in S.sites]).astype(np.complex64) if any(d) else None) for d in S.KB}
    def pair(S,X,V):
        ns=S.n//S.s; Y=np.zeros((len(S.sites),S.np,10))
        for i,x in enumerate(S.sites):
            T={}
            for a in range(S.np):
                Z=np.zeros(10)
                for cs,wt in S.rules[x,a].items():
                    M=[]
                    for k_ in cs:
                        if k_ not in T: T[k_]=S.path(x,S.s*np.array(k_)-np.array(x),(2,1,0),V).real@X[tuple(np.array(k_)%ns)]
                        M.append(T[k_])
                    M=np.array(M).T; J=np.linalg.solve(M.T@M,np.ones(M.shape[1])); Z+=wt*(M@J)/np.sqrt(J.sum())
                Y[i,a]=Z/np.linalg.norm(Z)
        return Y
    def tmat(S,Y): return (1j*np.einsum('xpa,aij->xpij',Y,GAM)).astype(np.complex64)
    def A(S,TU,Tm,p,hopping=True):
        o=np.zeros_like(p); n0=len(S.sites)
        if hopping:
            for d,blk in S.KB.items():
                q=p[S.idx[d]]*S.sg[d][:,None,None]
                if TU[d] is not None: q=np.matmul(TU[d],q)
                o+=np.matmul(q.reshape(-1,S.np*4),blk.T).reshape(p.shape)
        if Tm is not None: o.reshape(n0,32,S.np,4)[...,2:]+=np.einsum('xpij,xjpc->xipc',Tm,p.reshape(n0,32,S.np,4)[...,2:],optimize=True)
        return o*G11.astype(np.float32)[None,:,None]
def field(S,rng,sph):
    X={}; m=np.array([1,1,1,0,0]*2,bool)
    for c in itertools.product(range(S.n//S.s),repeat=3):
        y=rng.normal(size=10)
        if sph=='S9': y/=np.linalg.norm(y)
        else: y[m]*=np.sqrt(.6)/np.linalg.norm(y[m]); y[~m]*=np.sqrt(.4)/np.linalg.norm(y[~m])
        X[c]=y
    return X
