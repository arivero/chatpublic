# Gauge energy per cube, lowest order: sphere S9 or S5 (colour directions), rule cube (source) or tet (Kuhn tetrahedra), node distance s.
import numpy as np, itertools, sys
import sys; sys.path.insert(0, '..')
import reference as R
from covariance import cov
def subsets(y,s,rule):
    out={}; C=R.CORNERS; cid={tuple(k):i for i,k in enumerate(C)}
    if rule=='cube':
        b=abs(y-s/2)/(s/2); near=(y>s/2).astype(int); cuts=sorted(set([0.,1.]+list(b)))
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            u=(lo+hi)/2; f=[int(near[i]) if b[i]>u else -1 for i in range(3)]; key=tuple(k for k in range(8) if all(f[i] in (-1,C[k][i]) for i in range(3))); out[key]=out.get(key,0)+hi-lo
    else:
        t=y/s; o=sorted(range(3),key=lambda i:-t[i]); v=[0,0,0]; vs=[cid[tuple(v)]]; bt=[1-t[o[0]]]
        for q in range(3): v[o[q]]=1; vs.append(cid[tuple(v)]); bt.append(t[o[q]]-(t[o[q+1]] if q<2 else 0))
        bt=np.array(bt)/max(bt); cuts=sorted(set([0.]+[x for x in bt if x>0]))
        for lo,hi in zip(cuts[:-1],cuts[1:]): key=tuple(sorted(vs[i] for i in range(4) if bt[i]>=(lo+hi)/2)); out[key]=out.get(key,0)+hi-lo
    return out
def pts(s,rule,r=1):
    out=[]
    for x in itertools.product(range(s*r+1),repeat=3):
        for eta in itertools.product((1,-1),repeat=3):
            if eta[0]*eta[1]*eta[2]!=1: continue
            y=(np.array(x)+np.array(eta)/4)/r
            if (y<0).any() or (y>s).any(): continue
            out.append((tuple(int(np.floor(v+.5)) for v in y),subsets(y,s,rule)))
    return out
def cost(X,G,P,gens):  # X (B,8,10); gens list of real 10x10 generator blocks -> V per block, units g^2
    B=len(X); keys=sorted({k for _,w in P for k in w}); pol={}; dp={}; I=np.eye(10)
    for cs in keys:
        M=np.swapaxes(X[:,list(cs)],1,2); J=np.linalg.inv(np.swapaxes(M,1,2)@M); w=J.sum(-1); r=np.sqrt(w.sum(-1)); pol[cs]=(M@w[...,None])[...,0]/r[:,None]; Mt=M@J; Pi=Mt@np.swapaxes(M,1,2); D=np.zeros((B,8,10,10))
        for i,c in enumerate(cs): D[:,c]=(w[:,i]/r)[:,None,None]*(I-Pi)-np.einsum('bi,bj->bij',Mt[:,:,i]-pol[cs]*(w[:,i]/r)[:,None],pol[cs])
        dp[cs]=D
    V=np.zeros((len(gens),B)); dP=[{cs:np.einsum('bcij,bcaj->bcai',dp[cs],np.einsum('aij,bcj->bcai',g,X)) for cs in keys} for g in gens]
    for x,w in P:
        Z=sum(a*pol[cs] for cs,a in w.items()); r=np.sqrt((Z*Z).sum(-1)); Y=Z/r[:,None]
        for q in range(len(gens)):
            dZ=sum(a*dP[q][cs] for cs,a in w.items()); dY=(dZ-np.einsum('bcai,bi,bj->bcaj',dZ,Y,Y,optimize=True))/r[:,None,None,None]; V[q]+=np.einsum('cd,bcai,bdai->b',G[x],dY,dY,optimize=True)
    return R.KAPPA*V
real=lambda T: np.block([[(1j*T).real,-(1j*T).imag],[(1j*T).imag,(1j*T).real]])
col=np.array([real(t) for t in R.TA if abs(t[3:]).max()==0 and abs(t[:,3:]).max()==0]); 
weak=[]
for m in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])): t=np.zeros((5,5),complex); t[3:,3:]=m/2; weak.append(real(t))
weak=np.array(weak); yy=np.array([real(np.diag([-1/3]*3+[.5]*2).astype(complex))]); full=np.array([real(t) for t in R.TA])
if __name__=='__main__':
    sph,rule,s,B=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); rng=np.random.default_rng(3); assert len(col)==8
    X=rng.normal(size=(B,8,10)); mask=np.array([1,1,1,0,0]*2) if sph=='S5' else np.ones(10); X*=mask; X/=np.linalg.norm(X,axis=-1,keepdims=True)
    if sph=='orb': c=np.array([1,1,1,0,0]*2,bool); X[...,c]*=np.sqrt(.6)/np.linalg.norm(X[...,c],axis=-1,keepdims=True); X[...,~c]*=np.sqrt(.4)/np.linalg.norm(X[...,~c],axis=-1,keepdims=True)
    r=int(sys.argv[5]) if len(sys.argv)>5 else 1; G=cov(s); P=pts(s,rule,r); V=np.concatenate([cost(X[i:i+100],G,P,[full,col,weak,yy]) for i in range(0,B,100)],1)
    a=X[:300,:1]+1e-3*rng.normal(size=(300,8,10))*mask; a/=np.linalg.norm(a,axis=-1,keepdims=True); A=np.concatenate([cost(a[i:i+100],G,P,[full,col,weak,yy]) for i in range(0,len(a),100)],1); sm=A[1]+A[2]+.6*A[3]; j=np.argsort(sm)[len(sm)//20]; ms=(V[1]+V[2]+.6*V[3]); print('  SM equal couplings: random %.2f(%.2f)  aligned: median %.2f, lowest 5%% %.2f  -> product estimate of the freezing coupling (resets 2/a): %.3f'%(ms.mean(),ms.std()/B**.5,np.median(sm),sm[j],np.sqrt(2/max(ms.mean()-sm[j],1e-9)))); A=A[:,j]
    print('%-3s %-4s s=%d r='%(sph,rule,s)+str(r)+' points %d'%len(P)); print('  random: SU(5) %7.1f(%4.1f) colour %7.1f weak %6.1f Y %6.1f   aligned: SU(5) %6.1f colour %6.1f weak %5.1f Y %5.1f   [units g^2]'%(V[0].mean(),V[0].std()/B**.5,V[1].mean(),V[2].mean(),V[3].mean(),*A),flush=True)
