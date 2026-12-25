# relation (1) of baryon_slopes.md with published numbers. Quark masses: FLAG 2021 (2111.09849), N_f = 2+1. Sigma terms: RQCD (2211.03744), Table 10. Strong part of M_n - M_p: 1406.4088.
import numpy as np
mud,ms,mu,md=3.364,92.03,2.27,4.67
spi={'N':(43.9,4.7),'L':(28.2,4.9),'S':(25.9,5.1),'X':(11.2,5.5)}; ss={'N':(16,63),'L':(144,67),'S':(229,68),'X':(311,78)}
dM=(2.52,.29)
sl=spi['N'][0]/mud; d=dM[0]/(md-mu); s=ss['N'][0]/ms
rhs=2/3*(sl/2-1.5*d-s); err=2/3*np.sqrt((spi['N'][1]/mud/2)**2+(1.5*dM[1]/(md-mu))**2+(ss['N'][1]/ms)**2)
print('neutron slopes: u %.2f d %.2f s %.2f'%((sl-d)/2,(sl+d)/2,s)); print('right side of (1): %.2f +- %.2f'%(rhs,err))
print('left side, direct: %.2f +- %.2f (errors as independent); from the measured splitting, linear law: %.2f'%((ss['S'][0]-ss['L'][0])/ms,np.hypot(ss['S'][1],ss['L'][1])/ms,(1193.15-1115.68)/(ms-mud)))
print('light slopes: Lambda minus Sigma %.2f, linear law %.2f'%((spi['L'][0]-spi['S'][0])/mud,(1193.15-1115.68)/(ms-mud)))
D=ms-mud; mN,mL,mS,mX=938.92,1115.68,1193.15,1318.3
# linear law: M_L-M_N = (A1-A2)D, M_S-M_N = (A1+A2)D
A1=((mL-mN)+(mS-mN))/2/D; A2=(mS-mL)/2/D; print('A1 D = %.0f, A2 D = %.0f MeV; A1 %.2f A2 %.2f'%(A1*D,A2*D,A1,A2)); print('sigma_piN from the linear law with c0 = %.2f: %.0f MeV, lattice 43.9(4.7)'%(s,(2*s+3*A1)*mud))
print('strange slopes Lambda, Sigma from linear law: %.2f %.2f; lattice %.2f(%.2f) %.2f(%.2f)'%(s+A1-A2,s+A1+A2,ss['L'][0]/ms,ss['L'][1]/ms,ss['S'][0]/ms,ss['S'][1]/ms))
