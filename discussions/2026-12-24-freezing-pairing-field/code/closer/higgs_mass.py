# (m_H = 1.0125 * 246.22 GeV * sqrt(2 lambda(m_t)); the factor is the matching of arXiv:1307.3536 eq. (55) at 125.15 GeV)
# Higgs mass for a self-coupling given at the cutoff; gauge couplings and top Yukawa along the measured trajectory, only lambda is integrated
import numpy as np
from scipy.integrate import solve_ivp
from running import run,beta
def low(lam0,mu,loops,mt=172.57):
    ref=run(mt); f=lambda t,y: [beta(t,list(ref(t)[:4])+[y[0]],loops)[4]]
    s=solve_ivp(f,(np.log(mu),np.log(mt)),[lam0],rtol=1e-9,atol=1e-11,method='LSODA'); return s.y[0,-1]
if __name__=='__main__':
    for mu in (4.5e13,1e16,1e18):
        print('1/a = %.1e GeV:'%mu,'  '.join('lambda %.2f: %.0f/%.0f'%(l,1.0125*246.22*np.sqrt(2*max(0,low(l,mu,1))),1.0125*246.22*np.sqrt(2*max(0,low(l,mu,2)))) for l in (-.04,-.02,-.01,0,.1,.5,1,3,3.8,5)),' (GeV, one/two loops)')
