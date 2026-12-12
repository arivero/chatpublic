#!/usr/bin/env python3
"""Exact-integer zero-energy radial comparison through s=3 at gamma=2683/1000."""

import json
from math import factorial
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "calculations" / "adjoint_gap"
N, D, GAMMA_NUM, GAMMA_DEN = 10000, 10**15, 2683, 1000
F24 = factorial(24)
QNUM = GAMMA_NUM * F24 * N**48 // GAMMA_DEN
assert GAMMA_NUM * F24 * N**48 % GAMMA_DEN == 0
CONSTANTS = [(F24//factorial(j))*N**(2*(24-j)) for j in range(24)]

def polynomial(i):
    t = i*i
    p = 1
    for j in range(23,-1,-1):
        p = t*p + CONSTANTS[j]
    return p

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    p0 = polynomial(0)
    an = 2*p0*N*N-QNUM
    rho = D*an//(2*p0*N)
    assert rho > 0
    minimum = rho
    for i in range(1,3*N):
        p = polynomial(i)
        an = 2*p*N*N-QNUM
        numerator = D*(rho*an-2*D*QNUM*N)
        denominator = D*an+2*p*N*rho
        assert denominator > 0
        rho = numerator//denominator
        assert rho > 0, f"nonpositive lower derivative ratio at i={i}"
        minimum = min(minimum,rho)
    pend = polynomial(3*N)
    tail_margin = 36*rho*pend-QNUM*(6*D+rho)
    assert tail_margin > 0
    result = {'gamma':'2683/1000','N':N,'D':D,'steps':3*N,
              'rho_end':str(rho),'rho_min':str(minimum),
              'tail_margin_numerator':str(tail_margin),
              'positive_throughout':True,'tail_condition':True}
    (OUT/'dimer_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__ == '__main__':
    main()
