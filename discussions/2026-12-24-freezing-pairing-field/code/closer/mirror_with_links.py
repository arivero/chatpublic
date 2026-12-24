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
def main():
    n,r,s,g,sph,seed,ng,K=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5],int(sys.argv[6]),int(sys.argv[7]),int(sys.argv[8]); rng=np.random.default_rng(seed); t0=time.time()
    nb=16*max(1,r); KK=kernels(nb); sites=list(itertools.product(range(n),repeat=3)); sid={x:i for i,x in enumerate(sites)}
    # fine points of the cell of gauge site 0: y with nearest integer 0
    cell=[]
    for x in itertools.product(range(-r,r+1),repeat=3):
        for e in itertools.product((1,-1),repeat=3):
            if np.prod(e)!=1: continue
            y=(np.array(x)+np.array(e)/4)/r
            if all(np.floor(y+.5)==0): cell.append(y)
    cell=np.array(cell); np_=len(cell); assert np_==4*r**3
    mm=np.round((cell*r-.25)*2).astype(int)      # fine half-integer index of each point
    gens=np.concatenate([cube_cost.col,cube_cost.weak,np.sqrt(.6)*cube_cost.yy]); 
    # links: Gaussian, transverse covariance on the n^3 torus
    k=2*np.pi*np.fft.fftfreq(n); Kx=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1); v=np.exp(1j*Kx)-1; w2=(abs(v)**2).sum(-1); w2s=np.where(w2>0,w2,1.); w=np.sqrt(w2s)
    xi_=rng.normal(size=(len(gens),n,n,n,3)); f=np.fft.fftn(xi_,axes=(1,2,3)); f=f-np.einsum('xyzi,axyz->axyzi',v,np.einsum('xyzi,axyzi->axyz',v.conj(),f)/w2s); f*=(w2>0)[None,...,None]/np.sqrt(2*w)[None,...,None]; B=g*np.fft.ifftn(f,axes=(1,2,3)).real
    Ulink={}; Vlink={}
    for x in sites:
        for a in range(3): om=np.einsum('a,aij->ij',B[(slice(None),)+x+(a,)],gens); Vlink[x,a]=expm(om); Ulink[x,a]=spin(om)   # takes a vector from x+e_a to x
    def path(x,d,order,L):   # transport from x+d to x, coordinate blocks in the given order starting at x+d
        M=np.eye(L[sites[0],0].shape[0],dtype=complex); p=np.array(x)+np.array(d)
        for a in order:
            while p[a]>x[a]: p[a]-=1; M=L[tuple(p%n),a]@M
            while p[a]<x[a]: M=L[tuple(p%n),a].conj().T@M; p[a]+=1
        return M
    dmax=n//2; Ds=[d for d in itertools.product(range(-dmax,dmax+1),repeat=3)]; TU={}
    # kernel blocks for each gauge displacement d: from x+d (point b) to x (point a)
    KB={}; norm=0
    for d in Ds:
        blk=np.zeros((np_*4,np_*4),np.complex64); 
        for a in range(np_):
            dm=mm[a][None]-(mm+2*r*np.array(d))    # y_a - y_b in half steps
            blk[4*a:4*a+4]=np.transpose(KK[dm[:,0]%(2*nb),dm[:,1]%(2*nb),dm[:,2]%(2*nb)],(1,0,2)).reshape(4,-1)
        if abs(blk).max()>2e-4: KB[d]=blk
    for d in KB: TU[d]=np.array([np.mean([path(x,d,o,Ulink) for o in itertools.permutations(range(3))],0) for x in sites]).astype(np.complex64) if any(d) else None
    idx={d:np.array([sid[tuple((np.array(x)+d)%n)] for x in sites]) for d in KB}; sg={d:np.array([(-1.)**int(sum(((np.array(x)+d)//n)%2)) for x in sites],np.float32) for d in KB}
    # pairing field
    ns=n//s; X={}
    for c in itertools.product(range(ns),repeat=3):
        y=rng.normal(size=10); m=np.array([1,1,1,0,0]*2,bool)
        if sph=='S9': y/=np.linalg.norm(y)
        else: y[m]*=np.sqrt(.6)/np.linalg.norm(y[m]); y[~m]*=np.sqrt(.4)/np.linalg.norm(y[~m])
        X[c]=y
    Y=np.zeros((len(sites),np_,10))
    for i,x in enumerate(sites):
        T={}
        for a in range(np_):
            Z=np.zeros(10)
            for cs,wt in rule_sets(np.array(x)+cell[a],s,'tet').items():
                M=[]
                for k_ in cs:
                    if k_ not in T: T[k_]=(path(x,s*np.array(k_)-np.array(x),(2,1,0),Vlink).real)@X[tuple(np.array(k_)%ns)]     # corner -> x: first z, then y, then x (one fixed order)
                    M.append(T[k_])
                M=np.array(M).T; J=np.linalg.solve(M.T@M,np.ones(M.shape[1])); Z+=wt*(M@J)/np.sqrt(J.sum())
            Y[i,a]=Z/np.linalg.norm(Z)
    Tm=(1j*np.einsum('xpa,aij->xpij',Y,GAM)).astype(np.complex64)
    G=G11.astype(np.float32)
    def A(p):   # p: (sites, 32, np_*4) complex64
        o=np.zeros_like(p)
        for d,blk in KB.items():
            q=p[idx[d]]*sg[d][:,None,None]
            if TU[d] is not None: q=np.matmul(TU[d],q)
            o+=np.matmul(q.reshape(-1,np_*4),blk.T).reshape(p.shape)
        pr=p.reshape(len(sites),32,np_,4)[...,2:]; t=np.einsum('xpij,xjpc->xipc',Tm,pr,optimize=True); o.reshape(len(sites),32,np_,4)[...,2:]+=t
        return o*G[None,:,None]
    # hermiticity
    rz=lambda: (rng.normal(size=(len(sites),32,np_*4))+1j*rng.normal(size=(len(sites),32,np_*4))).astype(np.complex64)/np.sqrt(2)
    u,v_=rz(),rz(); e1,e2=np.vdot(u,A(v_)),np.vdot(A(u),v_); a_=4.6; mu=np.zeros(K); t1=time.time()
    for _ in range(ng):
        z=rz(); z.reshape(len(sites),32,np_,4)[...,:2]=0; nz=np.vdot(z,z).real; T0=z; T1=A(z)/a_; mu[0]+=1; mu[1]+=np.vdot(z,T1).real/nz
        for k_ in range(1,K//2):
            mu[2*k_]+=2*np.vdot(T1,T1).real/nz-1; T2=2/a_*A(T1)-T0; T0,T1=T1,T2
    mu/=ng; kk=np.arange(K); jack=((K-kk+1)*np.cos(np.pi*kk/(K+1))+np.sin(np.pi*kk/(K+1))/np.tan(np.pi/(K+1)))/(K+1); mu[1::2]=0   # spectrum symmetric under lambda -> -lambda on average
    def cum(x):  # weight in |lambda|<x
        th=np.arccos(np.clip(x/a_,-1,1)); val=(np.pi-2*th)/np.pi*jack[0]*mu[0]
        for k_ in range(2,K,2): val+=2*mu[k_]*jack[k_]*(np.sin(k_*(np.pi-th))-np.sin(k_*th))/(k_*np.pi)
        return val
    print('n=%d r=%d s=%d g=%.2f %s seed %d: weight of R\' in |lambda| < .04: %.5f  .1: %.5f  .2: %.5f  .3: %.4f  .4: %.4f  .6: %.4f   (link angle rms %.2f, herm %.0e, %d displacements, %.0f+%.0f s)'%(n,r,s,g,sph,seed,cum(.04),cum(.1),cum(.2),cum(.3),cum(.4),cum(.6),np.sqrt(np.mean([np.linalg.norm(np.einsum('a,aij->ij',B[(slice(None),)+x+(0,)],gens))**2/10 for x in sites])),abs(e1-e2)/abs(e1),len(KB),t1-t0,time.time()-t1),flush=True)
main()
