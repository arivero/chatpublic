# Pull of the top quark on the mass term of its own doublet, against the reset term rho m^2 (energies per rotor, a = 1, rotors on every site)
import numpy as np
from scipy.integrate import quad
eps=lambda r: quad(lambda t: np.exp(-4*t*t/(16-t*t)),0,min(r,3.999))[0]
yt=.46; Nc=3
for rho in (4,6,8):
    B1=5.4*(rho/8.2) # stiffness at the onset scales with g^2 = rho/8.2 for the interpolated field; for a bilinear nearest-neighbour coupling |B1| = 2 rho/3 per direction pair -> c = rho/sqrt6
    c=rho/np.sqrt(6); Z=2/rho; phi=np.sqrt(Z*c)          # canonical field at full lean
    Y=yt*phi/np.sqrt(2)                                   # top mass at full lean
    out=[]
    for kmax in (.8,1.2,np.pi):
        if kmax<3: C=quad(lambda k:k*k/(2*np.pi**2)/eps(k),1e-6,kmax)[0]
        else:
            g=(np.arange(24)+.5)/24*np.pi; K=np.sqrt(sum(x**2 for x in np.meshgrid(g,g,g))); C=np.mean([1/eps(x) for x in K.ravel()[::7]])
        dr=Nc*Y*Y*C; out.append('cut at %.1f: C=%.3f pull %.3f/a, other doublets at %.2f/a'%(kmax,C,dr,np.sqrt(dr*rho)))
    print('rho=%d/a: top mass at full lean %.2f/a ; '%(rho,Y),' | '.join(out))
eps4=lambda e,rho,s: 2*s**3/(5*rho)*e**4
for e in (.01,.03,.1): print('epsilon %.2f: c = %.1e (rotors on every site, rho 4/a), lifetime %.0e years at 4.5e13, %.0e at 1e14 GeV'%(e,eps4(e,4,1),9.9e25/eps4(e,4,1)**2,2.4e27/eps4(e,4,1)**2))
