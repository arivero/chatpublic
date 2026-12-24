# Gauge energy of a cube of the source paper against the distance s between rotor nodes (s = 4 in the source), lowest order in g, SU(5).
import numpy as np, itertools, sys
import sys; sys.path.insert(0, '..')
import reference as R
def cov(s,n=32,d=R.D,lam=R.LAM):
    k=2*np.pi*np.fft.fftfreq(n); K=np.stack(np.meshgrid(k,k,k,indexing="ij"),-1); v=np.exp(1j*K)-1; w2=(abs(v)**2).sum(-1); w2s=np.where(w2>0,w2,1.); ws=np.sqrt(w2s)
    PL=v[...,:,None]*v[...,None,:].conj()/w2s[...,None,None]; PT=np.eye(3)-PL; z=(w2>0)[...,None,None]
    S=(2*lam*(1-d)**2*PT/(2*ws[...,None,None])+.5*(PL+d*d*PT))*z+.5*d*d*np.eye(3)*(~z); C=np.fft.ifftn(S,axes=(0,1,2)).real
    def path(c,x):
        p,out=list(s*c),[]
        for i in range(3):
            while p[i]<x[i]: out.append((tuple(p),i,1)); p[i]+=1
            while p[i]>x[i]: p[i]-=1; out.append((tuple(p),i,-1))
        return out
    G={}
    for x in itertools.product(range(s+1),repeat=3):
        P=[path(c,x) for c in R.CORNERS]; g=np.zeros((8,8))
        for a in range(8):
            for b in range(a,8): g[a,b]=g[b,a]=sum(u*t*C[p[0]-q[0],p[1]-q[1],p[2]-q[2],i,j] for p,i,u in P[a] for q,j,t in P[b])
        G[x]=g
    return G
def pts(s):
    out=[]
    for x in itertools.product(range(s+1),repeat=3):
        for eta in itertools.product((1,-1),repeat=3):
            if eta[0]*eta[1]*eta[2]!=1: continue
            y=np.array(x)+np.array(eta)/4
            if (y<0).any() or (y>s).any(): continue
            b=abs(y-s/2)/(s/2); near=(y>s/2).astype(int); cuts=sorted(set([0.,1.]+list(b))); w={}
            for lo,hi in zip(cuts[:-1],cuts[1:]):
                u=(lo+hi)/2; f=tuple(int(near[i]) if b[i]>u else -1 for i in range(3)); w[R.FIDX[f]]=w.get(R.FIDX[f],0)+hi-lo
            out.append((x,w))
    return out
if __name__=="__main__":
    rng=np.random.default_rng(1); B=1500
    X=rng.normal(size=(B,8,10)); X/=np.linalg.norm(X,axis=-1,keepdims=True)
    Xa=R.equal_overlap(.999); res={}
    for s in (4,3,2,1):
        G=cov(s); R.PTS=pts(s); v=np.concatenate([R.direct(X[i:i+250],G) for i in range(0,B,250)]); va=R.direct(Xa,G)[0]
        res[s]=(v.mean(),va); 
        print('s=%d points %3d  random %.4f +- %.4f (median %.4f)  aligned %.4f   difference %.4f'%(s,len(R.PTS),v.mean(),v.std()/np.sqrt(B),np.median(v),va,v.mean()-va),flush=True)
    d4=res[4][0]-res[4][1]
    for s in res: d=res[s][0]-res[s][1]; print('s=%d: freezing coupling about %.3f if the reset cost stays 2/a'%(s,.0311*np.sqrt(d4/d)))
