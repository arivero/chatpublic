# Same as doublet_one_loop.py for two lattice couplings: 6 nearest neighbours, and the 26 nodes that share a cube (weights = number of shared cubes).
import numpy as np
from doublet_one_loop import sphere,site,chi,omgrid
def kcos(L=24):
    k=(np.arange(L)+.5)*2*np.pi/L; c=np.cos(k)[:L//2]
    return [q.ravel() for q in np.meshgrid(c,c,c,indexing='ij')]
def geom(kind):
    a,b,d=kcos()
    if kind=='6':   f=2*(a+b+d); z=6.; r2=1.
    if kind=='26':  # cubes: edges shared by 4 cubes, face diagonals by 2, body diagonals by 1
        w1,w2,w3=4.,2.,1.
        f=w1*2*(a+b+d)+w2*4*(a*b+b*d+a*d)+w3*8*a*b*d; z=w1*6+w2*12+w3*8; r2=(w1*6*1+w2*12*2+w3*8*3)/z
    if kind=='26e':
        f=2*(a+b+d)+4*(a*b+b*d+a*d)+8*a*b*d; z=26.; r2=(6+24+24)/26
    return f/z,r2     # normalized to 1 at k=0
def treeV(N): # e2, e4 of V(m) in units of rho
    return N/4, -N*N*(N-4)/(16*(N+2))
om,wo=omgrid()
for N in (3,4,5,10):
    x,w=sphere(N)
    e2t,e4t=treeV(N); Jt=2*e2t       # Jt = sum of couplings at the mean field onset: V - Jt m^2/2 = 0
    for kind in ('6','26','26e'):
        g,r2=geom(kind)
        def V1(h):
            m,T,Lg=chi(N,h,x,w,om); r=0
            for c,n in ((T,N-1),(Lg,1)):
                a=1-Jt*g[None,:]*c[:,None]
                if a.min()<=0: return m,np.nan
                r+=n*.5*(np.log(a).mean(1)*wo).sum()/(2*np.pi)
            return m,r
        b0=V1(1e-4)[1]; hs=np.array([.15,.3,.45,.6,.75])*(4/N if N>4 else 1)*(1 if N<=5 else .6)
        P=np.array([V1(h) for h in hs]); ms=P[:,0]; v=P[:,1]-b0
        ok=np.isfinite(v)
        A=np.vstack([ms**2,ms**4,ms**6]).T[ok]; c=np.linalg.lstsq(A,v[ok],rcond=None)[0] if ok.sum()>=3 else [np.nan]*3
        # S = 1/2 [ (N/2)w^2 mdot^2 ... ]: coefficient of omega^2: N/2 (rho=1), of k^2: Jt r2/6*... ; c^2 = (Jt r2/6)/(N/2)*... 
        # J(k) = Jt (1 - k^2 r2/6), coefficient of k^2 = Jt r2/6; c^2 = (Jt r2/6)/(N/2)... with N/(2) from (N/2)(1+w^2)
        cs=np.sqrt((Jt*r2/6)/(N/2)); Zt=N/2
        # phi^2 = Zt c m^2/a^3 ; e4 m^4/(c a^3) = (lam/4) phi^4  -> lam = 4 e4/(c^3 Zt^2)
        lam=lambda e4: 4*e4/(cs**3*Zt**2)
        print('N=%2d %-4s c=%.3f  tree e4=%+.4f lam=%+8.3f | loop e2=%+.4f e4=%+.5f lam=%+.4f'%(N,kind,cs,e4t,lam(e4t),c[0],c[1],lam(c[1])))
