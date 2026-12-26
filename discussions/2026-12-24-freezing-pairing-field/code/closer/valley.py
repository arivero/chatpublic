"""Parity model. One-loop neutral valley and its coexistence surface."""
import argparse
from dataclasses import replace
from math import exp, log, pi, sqrt, sin, cos

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import mpmath as mp
from common_scale import Inputs, Spectrum, match, predict, trajectory, colour

mp.mp.dps = 42
R0 = sqrt(2)
A0 = 0.75
LOOP = 64*pi*pi


def pair(d, b, j, z):
    """Retuned two-eigenvalue sum over f(x)=x² log x, divided by z²."""
    d, b, j, z = map(mp.mpf, [d, b, j, z])
    gap = (d-b)**2-4*j*z
    if gap < -mp.mpf('1.e-13'):
        raise ValueError('invalid discriminant')
    root = mp.sqrt(max(gap, 0))

    def f(x):
        return x*x*mp.log(x) if x else mp.mpf('0')

    def deriv(x):
        return x*(2*mp.log(x)+1) if x else mp.mpf('0')

    l = (d+b+root)/2
    s = (b*d+j*z)/l
    slope = (deriv(d)-deriv(b))/(d-b) if d != b else 2*mp.log(d)+3
    return float((f(l)+f(s)-f(d)-f(b)+j*z*slope)/z**2)


def ingredients(p, a=A0, r=R0, q=1.):
    # k and ell drop out of the gauge match. Omit the coloured quartic here.
    V, residual, _ = match(p, Spectrum(a=a, k=a, r=r, scale=q))
    _, g, g4, yt, _ = trajectory(p)(log(V*q))
    w = g*g/2
    D = w+3*g4*g4/4
    L = (g*g+1/(1/g**2+2/(3*g4**2)))/2
    X = (r*yt)**2
    m = X*(r*r-1)
    terms = [(w,0,w*w,6), (D,0,D*L,3),
             (m+X,0,X*X,-12), (m+X,m,X*X,-12)]
    conditions = [min(1,L/D) - 1/r**4, 12*yt**4-6*w**2-3*L**2]
    return V, residual, terms, conditions


def components(z, terms):
    return np.array([n*pair(d,b,j,z)/LOOP for d,b,j,n in terms])


def coloured(z, a, k, B):
    return 6*pair(a,k,-B,z)/LOOP


def maximum(terms, a):
    """Coexistence on the degenerate branch, in units of |ell|."""
    base = components(.25,terms).sum()
    assert base > 0
    return brentq(lambda ell: base+coloured(.25,a,a,ell**2),0.,(2-1.e-8)*a)


def rematch(p, a=A0, r=R0, q=1.):
    def equations(mh, at_boundary):
        V, R, terms, cond = ingredients(replace(p,mh=mh),a,r,q)
        assert min(cond) > 0
        ell = maximum(terms,a) if at_boundary else 0
        return R-colour(a,a,ell)
    lo, hi = (brentq(lambda mh: equations(mh, flag),120.,132.) for flag in [True,False])
    V, R, terms, cond = ingredients(replace(p,mh=lo),a,r,q)
    ell = maximum(terms,a)
    np.testing.assert_allclose(predict(p,Spectrum(a=a,ell=ell,r=r,scale=q)),lo,atol=2.e-8,rtol=0.)
    return np.array([lo,hi,ell,V])


def strength(ell, a):
    return 64*ell**2/(3*a*(1+sqrt(21))**2)


def wall(terms, a, ell):
    # Planar trajectory from one endpoint to the equal-share orientation.
    def potential(theta):
        z = (sin(2*theta)/2)**2
        return z*z*(components(z,terms).sum()+coloured(z,a,a,ell**2))
    def tension(theta):
        u = potential(theta)
        assert u > -1.e-15
        return 2*sqrt(max(u,0.))
    return quad(tension,0.,pi/4,epsabs=1.e-12)[0]


def details():
    p = Inputs()
    a = A0
    V, R, terms, cond = ingredients(p)
    assert min(cond)>0
    ell = (-R*LOOP*a*a)**.25
    assert 0<ell<2*a
    assert abs(match(p,Spectrum(a=a,ell=ell))[1])<1.e-10
    print('V, residual, ell, current strength:',V,R,ell,strength(ell,a))
    print('monotonicity margins:',cond)
    for z in [.25,.04,.01]:
        v = components(z,terms)
        colour_term = coloured(z,a,a,ell**2)
        print('z',z,'gauge/top',v,'sum',v.sum(),'colour',colour_term,
              'total/z²',v.sum()+colour_term,'U',z*z*(v.sum()+colour_term))
        bound = 5*(-R/v.sum()-1)/z
        print('excluded -B/(ak) below',bound,'mass ratio below',
              (sqrt(bound)+sqrt(bound+4))/2)
    ellcrit = maximum(terms,a)
    print('central-input maximum ell, strength',ellcrit,strength(ellcrit,a))
    vmin = components(.25,terms).sum()+coloured(.25,a,a,ell**2)
    print('lower bound on radial bounce',-8*pi*pi/(3*vmin))
    edge = rematch(p)
    print('rematched low, high, ellcrit, V',edge)
    print('strength at rematched boundary',strength(edge[2],a))
    _,_,t,_=ingredients(replace(p,mh=edge[0]))
    print('dimensionless tension at rematched boundary',wall(t,a,edge[2]))
    return edge


def uncertainties():
    p = Inputs()
    shifts = []
    for field,d in [('mt',.29),('alpha',.0009),('mw',.0133)]:
        plus,minus = (rematch(replace(p,**{field:getattr(p,field)+s*d})) for s in [1,-1])
        shifts.append((plus-minus)/2)
        print('half shift',field,shifts[-1])
    v = np.stack(shifts)
    for rho in (-1,0,1):
        err = np.sqrt((v*v).sum(axis=0)+2*rho*v[0]*v[1])
        print('rho',rho,'input error',err)
    for q in [.5,2.]:
        print('matching ratio',q,rematch(p,q=q))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    np.set_printoptions(precision=9)
    details()
    if not parser.parse_args().quick:
        uncertainties()
