# Response of the paired vacuum (S153) in any pairing field: (1/4) Tr (dP)^2 = 4 M |dY|^2.  Source: uniform field, M(q) in [.258,.371], mean .278; used: .30 for all.
# A = Gamma (S + i Y.gamma) on (u: L' with r >= 4, kept in momentum space ; v: R' on the face-centred sites). dP = -(1/2) d sgn(A), Frechet derivative by the block Chebyshev trick.
import numpy as np, itertools, sys, time
from scipy.fft import fftn, ifftn
sys.path.insert(0,'..')
S1=np.array([[0,1],[1,0]],complex); S2=np.array([[0,-1j],[1j,0]]); S3=np.diag([1.,-1]).astype(complex); I2=np.eye(2)
def kron(*a):
    o=np.eye(1)
    for x in a: o=np.kron(o,x)
    return o
GAM=np.array([kron(*([S3]*k+[p]+[I2]*(4-k))) for k in range(5) for p in (S1,S2)]); G11=np.real(np.diag(kron(*[S3]*5)))
def ff(u,v,r):
    t=np.clip((r-u)/(v-u),1e-9,1-1e-9); return np.where(r<=u,1.,np.where(r>=v,0.,1/(1+np.exp(np.clip(1/(1-t)-1/t,-700,700)))))
class Lat:
    def __init__(s,n):
        s.n=n; N=s.N=2*n; j=np.arange(N); q1=2*np.pi*(j+.5)/n; q=np.stack(np.meshgrid(q1,q1,q1,indexing='ij'),-1); best=np.full(q.shape[:3],1e9)
        for a in itertools.product((-2,-1,0,1),repeat=3):
            for h in (0,1): best=np.minimum(best,np.sqrt(((q+4*np.pi*np.array(a)+2*np.pi*h)**2).sum(-1)))
        r=best; l=q/2; c=np.cos(l); sn=np.sin(l); h=-1+2/3*(c[...,0]*c[...,1]+c[...,1]*c[...,2]+c[...,0]*c[...,2])
        vec=np.stack([sn[...,i]*(c[...,(i+1)%3]+c[...,(i+2)%3]) for i in range(3)],-1)/np.sqrt(3); W=np.sqrt(h*h+(vec**2).sum(-1)); s.sv=(vec/W[...,None]/2).astype(np.float32); p2=(1-h/W)/2
        z=1-ff(4.,5.,r); s.zp=(z*p2).astype(np.float32); s.fac=np.where(z<1,1+(1-z*z)*p2/np.where(z<1,1-p2,1.),1.).astype(np.float32); s.up=(r>=4).astype(np.float32); s.r=r
        m=np.stack(np.meshgrid(j,j,j,indexing='ij'),-1); s.even=(m.sum(-1)%2==0); s.pos=(m/2+.25)[s.even]; s.ph=np.exp(1j*np.pi*m.sum(-1)/(2*n)).astype(np.complex64); s.ne=int(s.even.sum())
    def F(s,x): return fftn(x*s.ph.conj(),axes=(-3,-2,-1),norm='ortho')
    def Fi(s,x): return ifftn(x,axes=(-3,-2,-1),norm='ortho')*s.ph
    def sig(s,x):
        v=s.sv; y=np.empty_like(x); y[:,0]=v[...,2]*x[:,0]+(v[...,0]-1j*v[...,1])*x[:,1]; y[:,1]=(v[...,0]+1j*v[...,1])*x[:,0]-v[...,2]*x[:,1]; return y
    def tmat(s,Y): return (1j*np.einsum('sa,aij->sij',Y,GAM)).astype(np.complex64)
    def T(s,Tm,v):
        o=np.zeros_like(v); o[:,:,s.even]=np.einsum('sij,jcs->ics',Tm,v[:,:,s.even],optimize=True); return o
    def A(s,Tm,u,v):
        V=s.F(v); a=(-s.sig(u)+s.zp*V)*s.up; b=s.Fi(s.zp*u+s.fac*s.sig(V))+s.T(Tm,v); g=G11[:,None,None,None,None].astype(np.float32); return g*a,g*b
def cheb_sign(delta,a,deg):
    # Chebyshev coefficients of sign(x) smoothed inside |x|<delta (error function), on [-a,a]
    K=4*deg; th=np.pi*(np.arange(K)+.5)/K; x=np.cos(th)*a; from math import erf; w=np.array([erf(2.6*t/delta) for t in x]); c=2/K*np.array([(w*np.cos(k*th)).sum() for k in range(deg+1)]); c[0]/=2; return c
def response(L,Y,dYs,nz,rng,delta=.24,a=4.0,deg=230):
    """dYs: list of perturbations (sites,10), tangent to Y. returns M estimates (len(dYs),nz)"""
    Tm=L.tmat(Y); c=cheb_sign(delta,a,deg); out=np.zeros((len(dYs),nz)); N=L.N
    for iz in range(nz):
        def rz(): return ((rng.normal(size=(32,2,N,N,N))+1j*rng.normal(size=(32,2,N,N,N)))/np.sqrt(2)).astype(np.complex64)
        z_u=rz()*L.up; z_v=rz()*L.even
        # the twisted transform identifies j and j+n(1,1,1): u must be the transform of an even-sublattice function
        z_u=L.F(L.Fi(z_u)*L.even)*L.up
        for k,dY in enumerate(dYs):
            E=L.tmat(dY); g=G11[:,None,None,None,None].astype(np.float32); Ev=lambda v: g*L.T(E,v)
            b0=(z_u,z_v); b1=tuple(x/a for x in L.A(Tm,*b0)); a0=(np.zeros_like(z_u),np.zeros_like(z_v)); a1=(np.zeros_like(z_u),Ev(z_v)/a); acc=[c[1]*a1[0],c[1]*a1[1]]
            for m in range(2,deg+1):
                Ab=L.A(Tm,*b1); Aa=L.A(Tm,*a1); b2=(2/a*Ab[0]-b0[0],2/a*Ab[1]-b0[1]); a2=(2/a*Aa[0]-a0[0],2/a*(Aa[1]+Ev(b1[1]))-a0[1]); b0,b1,a0,a1=b1,b2,a1,a2
                if abs(c[m])>1e-9: acc[0]+=c[m]*a1[0]; acc[1]+=c[m]*a1[1]
            nrm=(abs(acc[0])**2).sum()+(abs(acc[1])**2).sum()       # u lives in the transforms of even-sublattice functions, same norm
            out[k,iz]=nrm/16/(4*(dY**2).sum())
    return out
if __name__=='__main__':
    n=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); L=Lat(n); Y=np.zeros((L.ne,10)); Y[:,3]=1; t=time.time()
    q=2*np.pi/n; y=L.pos; d=[]
    lab=[]
    for k in ((0,0,0),(1,0,0),(n//2,0,0),(n,0,0),(n,n,0),(n//2,n//2,n//2),(n,n//2,0)):
        f=np.cos(2*np.pi/n*(y@np.array(k))+.3); e=np.zeros((L.ne,10)); e[:,5]=f; d.append(e); lab.append(k)
    w=rng.normal(size=(L.ne,10)); w[:,3]=0; d.append(w); lab.append('white noise')
    i=int(sys.argv[3]) if len(sys.argv)>3 else None; sel=range(len(d)) if i is None else [j for j in range(len(d)) if j%4==i]
    r=response(L,Y,[d[j] for j in sel],2,rng)
    for j,x in zip(sel,r): print('uniform field, n=%d, q=2pi/n*%s: M = %.3f %.3f   (%.0f s)'%(n,lab[j],x[0],x[1],time.time()-t),flush=True)
