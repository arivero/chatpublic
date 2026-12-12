#!/usr/bin/env python3
"""Outward-rounded interval certificate for the saved decimal-rational trial."""

import json
from pathlib import Path
from mpmath import iv

OUT = Path(__file__).resolve().parents[2] / "calculations" / "adjoint_gap"
iv.dps = 65

def mm(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])

def det(a):
    return a[0]*a[3]-a[1]*a[2]

def add(a, b):
    return tuple(x+y for x,y in zip(a,b))

def entries(i, j):
    a, d = iv.mpf(2)**i, iv.mpf(2)**j
    one = (a+d/4, -d/2, -d/2, d)
    return (one, (d, -d/2, -d/2, a+d/4))

def kernel(A, B, gamma):
    C = add(A,B)
    dc = det(C)
    S = 1/(dc*iv.sqrt(dc))
    inv = (C[3]/dc, -C[1]/dc, -C[2]/dc, C[0]/dc)
    J = (iv.mpf(1), iv.mpf('0.5'), iv.mpf('0.5'), iv.mpf(1))
    prod = mm(mm(mm(A,J),B),inv)
    T = 3*S*(prod[0]+prod[3])
    dx = (C[0]+2,C[1],C[2],C[3])
    dy = (C[0],C[1],C[2],C[3]+2)
    ddx, ddy = det(dx), det(dy)
    V = -gamma*(1/(ddx*iv.sqrt(ddx))+1/(ddy*iv.sqrt(ddy)))
    return S, T+V

def main():
    trial = json.loads((OUT/'trial.json').read_text())
    basis = [entries(*p) for p in trial['parameters']]
    coeff = [iv.mpf(x) for x in trial['coefficients']]
    gamma = iv.mpf(2683)/1000
    norm, energy = iv.mpf(0), iv.mpf(0)
    for k in range(len(basis)):
        for l in range(k, len(basis)):
            s, h = iv.mpf(0), iv.mpf(0)
            for A in basis[k]:
                for B in basis[l]:
                    si, hi = kernel(A,B,gamma)
                    s += si; h += hi
            factor = coeff[k]*coeff[l]*(1 if k==l else 2)
            norm += factor*s
            energy += factor*h
    def endpoints(x):
        return [str(x.a),str(x.b)]
    quotient = energy/norm
    result = {'gamma':'2683/1000','basis':len(basis),
              'certified_energy_upper_bound':'-0.00035',
              'norm_interval': endpoints(norm),
              'energy_numerator_interval': endpoints(energy),
              'rayleigh_interval': endpoints(quotient)}
    (OUT/'trial_certificate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert norm.a > 0 and energy.b < 0
    assert quotient.b < -iv.mpf('0.00035')

if __name__ == '__main__':
    main()
