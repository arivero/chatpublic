# p -> e+ pi0 from an operator (c a^2) (u d)_R u_L e: limit on c for a lattice spacing a
import numpy as np
mp,mpi=.938272,.134977; W0=.131; hbar=6.582e-25; yr=3.156e7
# short-distance running of the operator from mu to 2 GeV: gauge factors at one loop, (alpha_3 ratio)^(2/b0) with thresholds, plus electroweak (about 1.6 in total from 1e14 GeV)
def alpha3(mu): # crude one-loop running with thresholds, alpha_s(MZ)=.118
    a=1/.118
    if mu>172.6: return 1/(a+(23/6/np.pi)*np.log(172.6/91.19)+(7/2/np.pi)*np.log(mu/172.6))
    if mu>4.2: return 1/(a+(23/6/np.pi)*np.log(mu/91.19))
    return 1/(a+(23/6/np.pi)*np.log(4.2/91.19)+(25/6/np.pi)*np.log(mu/4.2))
def AR(mu): return (alpha3(4.2)/alpha3(172.6))**(6/23)*(alpha3(2)/alpha3(4.2))**(6/25)*(alpha3(172.6)/alpha3(mu))**(2/7)
for M in (4.5e13,1e14,1e15,1e16):
    ew=1.25   # electroweak part of the running, rough
    G=mp/(32*np.pi)*(1-mpi**2/mp**2)**2*(W0*AR(M)*ew)**2/M**4; tau=hbar/G/yr
    print('1/a=%.1e GeV: A_R(QCD)=%.2f, lifetime for c=1: %.1e years, limit 2.4e34 years needs c < %.1e ; lifetime for c=1e-6: %.1e, 1e-5: %.1e years'%(M,AR(M),tau,np.sqrt(tau/2.4e34),tau*1e12,tau*1e10))
