#!/usr/bin/env python3
"""Finite-Q and first-vector overlap for the stated hard-wall profiles."""

import json
from math import exp, log
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy import integrate, optimize, special

BASE = Path(__file__).resolve().parents[2]
OUT = BASE/'calculations'/'warped_flavor'
RHO, X = 3000, 10
A = 1/RHO

def probe(t):
    b=special.k0(X)/special.i0(X)
    den=X*A*(special.k1(X*A)+b*special.i1(X*A))
    z=X*t
    return z*(special.k1(z)+b*special.i1(z))/den

def weights_log(y):
    t=exp(y)
    return A/((1-A)*t), 2*t*t/(1-A*A)

def average(profile,power=1):
    def integrand(y):
        wf,wb=weights_log(y)
        return (wf if profile=='F' else wb)*probe(exp(y))**power
    return integrate.quad(integrand,log(A),0,epsabs=3e-13,epsrel=3e-13,limit=300)[0]

def vector_s():
    def d(s): return -special.j1(s*A)/special.y1(s*A)
    def boundary(s): return special.j0(s)+d(s)*special.y0(s)
    s=optimize.brentq(boundary,2,3,xtol=1e-14)
    return s,d(s)

def vector(t,s,d): return t*(special.j1(s*t)+d*special.y1(s*t))

def coupling(s,d,profile):
    def f(y):
        t=exp(y); wf,wb=weights_log(y)
        return (wf if profile=='F' else wb)*vector(t,s,d)
    return integrate.quad(f,log(A),0,epsabs=3e-13,epsrel=3e-13,limit=300)[0]

def ode_check():
    # v'' - v'/t + s^2 v = 0, with v(a)=0 and arbitrary v'(a)=1.
    def integrate_at(s,dense=False):
        def rhs(t,u): return (u[1],u[1]/t-s*s*u[0])
        return integrate.solve_ivp(rhs,(A,1),(0.,1.),rtol=2e-11,atol=2e-13,
                                   dense_output=dense,max_step=.01)
    s=optimize.brentq(lambda z:integrate_at(z).y[1,-1],2,3,xtol=3e-13)
    sol=integrate_at(s,True)
    def overlap(which):
        def f(y):
            wf,wb=weights_log(y)
            return (wf if which=='F' else wb)*sol.sol(exp(y))[0]
        return integrate.quad(f,log(A),0,epsabs=1e-9,epsrel=1e-11,limit=300)[0]
    return s,overlap('F')/overlap('B'),abs(sol.y[1,-1])

def mp_check():
    mp.mp.dps=45
    a=mp.mpf(1)/RHO; x=mp.mpf(X)
    b=mp.besselk(0,x)/mp.besseli(0,x)
    den=x*a*(mp.besselk(1,x*a)+b*mp.besseli(1,x*a))
    def v(t):
        z=x*t
        return z*(mp.besselk(1,z)+b*mp.besseli(1,z))/den
    def av(which,power):
        def f(y):
            t=mp.exp(y)
            w=a/((1-a)*t) if which=='F' else 2*t*t/(1-a*a)
            return w*v(t)**power
        lo=mp.log(a)
        return mp.quad(f,[lo,lo/2,0])
    return [float(av('F',1)),float(av('B',1)),float(av('F',2))]

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    ff,fb=average('F'),average('B')
    vf,vb=average('F',2),average('B',2)
    strength_f=vf-ff*ff
    strength_b=vb-fb*fb
    s,d=vector_s()
    gf,gb=coupling(s,d,'F'),coupling(s,d,'B')
    with mp.workdps(45):
        jm=mp.besseljzero(0,1)
        integral=mp.quad(lambda u:mp.besselj(1,u)/u if u else mp.mpf('.5'),[0,jm])
        C=float(jm*jm/(4*mp.besselj(1,jm))*integral)
        j=float(jm)
    ode_s,ode_ratio,ode_residual=ode_check()
    mp_ff,mp_fb,mp_vf=mp_check()
    archived=json.loads((BASE/'calculations'/'warped_current_experiment.json').read_text())
    old=next(r for r in archived['scan'] if r['r']==RHO and r['t']==X)
    result={
      'conventions':{'rho':RHO,'a':A,'x_Qz1_over_hbar':X,'c':1,
                     'strength':'complete off-diagonal radial sum under the assumed density'},
      'form_factors':{'F_F':ff,'F_B':fb,'F_F_sq':ff*ff,'F_B_sq':fb*fb,
                      'E_F_V_sq':vf,'E_B_V_sq':vb,
                      'offdiagonal_F':strength_f,'offdiagonal_B':strength_b},
      'first_vector':{'s':s,'d':d,'coupling_F_raw':gf,'coupling_B_raw':gb,
                      'coupling_ratio_F_over_B':gf/gb,
                      'j_first_J0_zero':j,'leading_C':C,
                      'leading_C_over_rho':C/RHO},
      'checks':{'archive_F_F':old['F_R'],'archive_F_B':old['F_B'],
                'max_archive_difference':max(abs(ff-old['F_R']),abs(fb-old['F_B'])),
                'mpmath_F_F':mp_ff,'mpmath_F_B':mp_fb,'mpmath_E_F_V_sq':mp_vf,
                'ode_root_s':ode_s,'ode_coupling_ratio':ode_ratio,
                'ode_boundary_derivative_residual':ode_residual},
      'scope':'Fixed hard-wall profiles and external vector only; no dynamical flavor spectrum.'}
    (OUT/'resonance.json').write_text(json.dumps(result,indent=2)+'\n')
    lines=[f'rho={RHO}, x={X}, c=1',
           f'F_F={ff:.12g}; F_B={fb:.12g}',
           f'off-diagonal strength F={strength_f:.12g}; B={strength_b:.12g}',
           f'first vector s={s:.12g}; d={d:.12g}',
           f'coupling F/B={gf/gb:.12g}; leading C/rho={C/RHO:.12g}, C={C:.12g}',
           f'archive max difference={result["checks"]["max_archive_difference"]:.3g}',
           f'ODE root difference={s-ode_s:.3g}; coupling ratio difference={gf/gb-ode_ratio:.3g}']
    (OUT/'resonance.txt').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))

if __name__=='__main__': main()
