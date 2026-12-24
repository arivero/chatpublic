# One-loop effective potential of the lean m for resetting rotors on S^(N-1), nearest-neighbour coupling J, simple cubic lattice, rho = 1.
# tree level: V(m) - 3 J m^2 with V the Legendre transform of E(h). For N = 4, V = m^2 exactly (semicircle law).
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.special import gamma
def sphere(N,n=400):
    # weight (1-x^2)^((N-3)/2) on [-1,1], via x = cos(theta)
    t,w=leggauss(n); th=(t+1)*np.pi/2; w=w*np.pi/2*np.sin(th)**(N-2); w/=w.sum()
    return np.cos(th),w
def kgrid(L=24):
    # shifted grid (avoids k=0), returns values of sum cos and multiplicities
    k=(np.arange(L)+.5)*2*np.pi/L; c=np.cos(k)[:L//2]
    a,b,d=np.meshgrid(c,c,c,indexing='ij'); s=(a+b+d).ravel()
    return s
def site(N,h,x,w):
    f=lambda b: (w/(b-h*x)).sum()-1
    if h==0: b=1.
    else: b=brentq(f,h*(1+1e-12),1+h*h+h+1)
    A2=1/(w/(b-h*x)**2).sum(); p0=A2*w/(b-h*x)**2
    m=(p0*x).sum(); return b,A2,p0,m
def chi(N,h,x,w,om):
    b,A2,p0,m=site(N,h,x,w)
    D=1/(b-1j*om[:,None]-h*x[None,:])
    T=2*np.real((D*(p0*(1-x*x)/(N-1))[None,:]).sum(1))
    psi=np.sqrt(A2)/(b-h*x)
    u=(D*(w*psi*(x-m))[None,:]).sum(1); d=(D*w[None,:]).sum(1)
    Lg=2*np.real((D*(p0*(x-m)**2)[None,:]).sum(1)+u*u/(1-d))
    return m,T,Lg
def V1(N,h,J,x,w,s,om,wo):
    m,T,Lg=chi(N,h,x,w,om)
    r=0
    for c,n in ((T,N-1),(Lg,1)):
        a=1-2*J*s[None,:]*c[:,None]
        if a.min()<=0: return m,np.nan
        r+=n*0.5*(np.log(a).mean(1)*wo).sum()/(2*np.pi)
    return m,r
def omgrid(n=120):
    t,w=leggauss(n); u=(t+1)/2; # om = tan(pi u/2)
    om=np.tan(np.pi*u/2); wo=w/2*np.pi/2/np.cos(np.pi*u/2)**2
    return om,2*wo     # both signs
if __name__=='__main__':
    om,wo=omgrid(); s=kgrid(24)
    for N,Jc in ((4,1/3),):
        x,w=sphere(N)
        b0=V1(N,1e-4,Jc,x,w,s,om,wo)[1]
        ms=[];v=[]
        for h in np.array([.1,.2,.3,.4,.5,.6,.8,1.0,1.2,1.4]):
            m,r=V1(N,h,Jc,x,w,s,om,wo); ms.append(m); v.append(r-b0)
            print('N=%d h=%.2f m=%.4f  V1-V1(0)=%.6e  /m^2 = %.5f'%(N,h,m,r-b0,(r-b0)/m**2))
        ms=np.array(ms);v=np.array(v); q=ms<.42
        A=np.vstack([ms[q]**2,ms[q]**4,ms[q]**6]).T; c=np.linalg.lstsq(A,v[q],rcond=None)[0]
        print('fit  e2=%.5f e4=%.5f e6=%.5f'%tuple(c),' V1(0)=%.5f'%b0)
        print('lambda (V = lambda (H+H)^2) = 14.7 e4 = %.4f'%(c[1]*Jc**0/ (Jc/2)**1.5))
