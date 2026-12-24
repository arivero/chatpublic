# Response M in random pairing fields for several interpolation rules; perturbations: white noise (tangent) and those caused by gauge links (white link noise, SU(5) generators)
import numpy as np, sys, time, itertools
sys.path.insert(0,'..'); import response as R, reference as Ref
from gap_bound import rule_sets
def build(L,s,rule,sphere,rng,link=None):
    """returns Y (sites,10) and list of dY from link noise fields"""
    n=L.n; ns=n//s; nodes={}; X={}
    def draw():
        x=rng.normal(size=10); c=np.array([1,1,1,0,0]*2,bool)
        if sphere=='S5': x[~c]=0
        x/=np.linalg.norm(x)
        if sphere=='S5xS3': x[c]*=np.sqrt(.6)/np.linalg.norm(x[c]); x[~c]*=np.sqrt(.4)/np.linalg.norm(x[~c])
        return x
    for c in itertools.product(range(ns),repeat=3): X[c]=draw()
    Y=np.zeros((L.ne,10)); D=np.zeros((L.ne,10)); gens=Ref.RT
    for i,y in enumerate(L.pos):
        W=rule_sets(y,s,rule); labs=sorted({k for f in W for k in f if k[0]!='c'}); site=np.floor(y+.5).astype(int); V={}; dV={}
        for k in labs:
            x=X[tuple(np.array(k)%ns)]; V[k]=x
            if link is not None:
                p=s*np.array(k); th=np.zeros(len(gens))
                for a in range(3):
                    while p[a]<site[a]: th+=link[tuple(p%n)+(a,)]; p[a]+=1
                    while p[a]>site[a]: p[a]-=1; th-=link[tuple(p%n)+(a,)]
                dV[k]=np.einsum('a,aij,j->i',th,gens,x)
        Z=np.zeros(10); dZ=np.zeros(10)
        for f,w in W.items():
            ks=[k for k in f]; M=np.array([V[k] for k in ks]).T; J=np.linalg.inv(M.T@M); o=J.sum(1); r=np.sqrt(o.sum()); P=M@o/r; Z+=w*P
            if link is not None:
                dM=np.array([dV[k] for k in ks]).T; Mt=M@J; Pi=Mt@M.T
                dZ+=w*((dM-Pi@dM)@o/r - Mt@(dM.T@P) + P*((o/r)@(dM.T@P)))
        l=np.linalg.norm(Z); Y[i]=Z/l; D[i]=(dZ-Y[i]*(Y[i]@dZ))/l
    return Y,D
if __name__=='__main__':
    n,s,rule,sphere,seed=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]); rng=np.random.default_rng(seed); L=R.Lat(n); t=time.time()
    link=rng.normal(size=(n,n,n,3,24)); Y,D=build(L,s,rule,sphere,rng,link)
    w=rng.normal(size=Y.shape); w-=(w*Y).sum(-1,keepdims=True)*Y
    # finite difference check of the tangent at one site is done in test()
    big=(D**2).sum(-1); r=R.response(L,Y,[w,D],1,rng,deg=230)
    print('%s nodes %da %s n=%d seed %d: M white noise %.3f, M from gauge links %.3f  (|dY|^2 per site %.2f, share of the largest 1%% of sites %.2f)  %.0f s'%(rule,s,sphere,n,seed,r[0,0],r[1,0],big.mean(),np.sort(big)[-max(1,len(big)//100):].sum()/big.sum(),time.time()-t),flush=True)
