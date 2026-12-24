"""One-gluon correction to the coupling of a doublet at a node, for a lattice field with three light points K_A = pi e_A.
Fields per site: light L and mirror R with a momentum-dependent mass that vanishes at K_A. The doublet couples to L only.  All hops stay inside the unit cube, links along the mean of the six coordinate paths.
Result: (I_AA - I_AB)/3 in units of 1/16 pi^2, so that m_light/m_heavy = C_F g^2/(16 pi^2) x number.
The gluon has the lattice propagator in Feynman gauge with continuous time; the external quarks have zero momentum and energy.
usage: python3 gluon_loop.py 12 16      (points per axis)"""
import itertools, sys
import numpy as np
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); I2=np.eye(2); EPS=1j*S[1]
HOPS=list(itertools.product((-1,0,1),repeat=3)); ORD=list(itertools.permutations(range(3)))
def coeff():
    """Fourier coefficients of s_i (kinetic) and of f (window) on hops d: h(k)=sum_d h_d e^{ik.d}"""
    n=4; g=2*np.pi*np.arange(n)/n; K=np.array(list(itertools.product(g,repeat=3))); s,c=np.sin(K),np.cos(K)
    kin=-np.stack([s[:,i]*c[:,(i+1)%3]*c[:,(i+2)%3] for i in range(3)],1)
    f=sum((1-c[:,a])/2*(1+c[:,(a+1)%3])/2*(1+c[:,(a+2)%3])/2 for a in range(3))
    ph=np.exp(-1j*K@np.array(HOPS).T)/len(K)
    return kin.T@ph, f@ph      # (3,27),(27)
KIN,WIN=coeff()
def blocks(M):
    """hop matrices h_d (27,4,4) in the space (L,R)"""
    h=np.zeros((27,4,4),complex)
    for q,d in enumerate(HOPS):
        w=np.einsum('a,abc->bc',KIN[:,q],S); one=1.0 if d==(0,0,0) else 0.0
        h[q,0:2,0:2]=-w; h[q,2:4,2:4]=w
        m=M*(one-WIN[q]); h[q,0:2,2:4]=h[q,2:4,0:2]=m*I2
    return h
def symbol(h,k): return np.einsum('nq,qab->nab',np.exp(1j*k@np.array(HOPS).T),h)
def vertex(h,k,l):
    """V_i(k+l,k) for one incoming k and many l: derivative of the hop term with respect to A_i(l)"""
    V=np.zeros((3,len(l),4,4),complex)
    for q,d in enumerate(HOPS):
        if d==(0,0,0): continue
        pre=np.exp(1j*np.dot(k,d))*1j/6
        for o in ORD:
            y=np.zeros(3)
            for i in o:
                if d[i]==0: continue
                e=np.eye(3)[i]; pos=y if d[i]>0 else y-e
                V[i]+=(pre*d[i]*np.exp(1j*l@pos))[:,None,None]*h[q]
                y=y+d[i]*e
    return V
def loop(n,M=1.,nw=48,shift=.5,scale=1.):
    g=2*np.pi*(np.arange(n)+shift)/n; g=(g+np.pi)%(2*np.pi)-np.pi; l=np.array(list(itertools.product(g,repeat=3)))
    x,w=np.polynomial.legendre.leggauss(nw); om=scale*np.tan(np.pi/4*(x+1)); ww=w*np.pi/4*scale/np.cos(np.pi/4*(x+1))**2  # 0..inf
    h=blocks(M); lh2=(4*np.sin(l/2)**2).sum(1); K=np.pi*np.eye(3); out={}
    one=np.broadcast_to(np.eye(4),(len(l),4,4))
    for A,B in ((0,0),(0,1)):
        hQ=symbol(h,K[A]+l); hu=symbol(h,K[B]-l); VQ=vertex(h,K[A],l); Vu=vertex(h,K[B],-l); tot=0
        for o,wt in zip(om,ww):
            for sg in (1,-1):
                GQ=np.linalg.inv(-1j*sg*o*one+hQ); Gu=np.linalg.inv(1j*sg*o*one+hu)
                a=[GQ@(1j*one)]+[GQ@VQ[i] for i in range(3)]; b=[Gu@(1j*one)]+[Gu@Vu[i] for i in range(3)]
                D=1/(o*o+lh2)
                for p,q in zip(a,b): # external states: L with zero momentum (first two components); contact between L and L
                    x_=np.einsum('nac,ab,nbd->ncd',p[:,0:2,0:2],EPS,q[:,0:2,0:2])
                    tot=tot+wt*np.einsum('n,ncd->cd',D,x_)
        out[A,B]=-tot/(2*np.pi)/len(l)   # the colour factor of the exchange is -C_F
    c={k:(np.trace(EPS.T.conj()@v)/2) for k,v in out.items()}; off=max(np.abs(v-c[k]*EPS).max() for k,v in out.items())
    return c[0,0],c[0,1],off
if __name__=='__main__':
    # Ward identity: sum_i (e^{i l_i}-1) V_i(k+l,k) = i (h(k) - h(k+l)) up to a common sign
    h=blocks(1.); rng=np.random.default_rng(0); k=rng.uniform(-3,3,3); l=rng.uniform(-3,3,(4,3)); V=vertex(h,k,l)
    lhs=np.einsum('in,inab->nab',(np.exp(1j*l)-1).T,V); rhs=1j*(symbol(h,k[None]+l)-symbol(h,k[None])); print('Ward identity error: %.1e'%abs(lhs-rhs).max())
    print('zero mode at K_1: ',np.round(np.linalg.eigvalsh(symbol(h,np.pi*np.eye(3)[:1]))[0],6))
    for n in [int(v) for v in sys.argv[1:]] or [8,12,16]:
        for M in (.5,1.,2.):
            a,b,off=loop(n,M); print('M %.1f n %2d  16pi^2 I_AA %.4f  I_AB %.4f  (difference)/3 %.4f   non-scalar part %.1e'%(M,n,a.real*16*np.pi**2,b.real*16*np.pi**2,(a-b).real/3*16*np.pi**2,off))
