#!/usr/bin/env python3
"""Matrix-free occupied-projector profile on the two-flux SU(5) background."""

import os
os.environ['OPENBLAS_NUM_THREADS'] = '2'
os.environ['OMP_NUM_THREADS'] = '2'

import argparse
import json
from math import pi
from pathlib import Path

import numpy as np
from scipy.fft import dct
from scipy.sparse.linalg import LinearOperator, cg

from flux import spin_matrices

HERE = Path(__file__).resolve().parent
I0 = 1.3932039297
C2 = 1.7468372848
C4 = -0.6455697134

class Wilson:
    def __init__(self,n):
        self.n=n; self.count=n**4
        i=np.arange(self.count)
        x=np.array(np.unravel_index(i,(n,)*4))
        y=2*x+1
        size=2*n; phi=2*pi/size**2
        self.shifts=[]
        for mu in range(4):
            nxt=x.copy(); nxt[mu]=(x[mu]+1)%n
            j=np.ravel_multi_index(tuple(nxt),(n,)*4)
            step=y.copy(); step[mu]=(y[mu]+1)%size
            def link(v):
                if mu%2: return np.exp(1j*phi*v[mu-1])
                return np.exp(-1j*phi*size*v[mu+1]*(v[mu]==size-1))
            hop=(1-2*(x[mu]==n-1))*link(y)*link(step)
            self.shifts.append((j,hop))
        self.gamma,self.star=spin_matrices()
        self.gstar=[self.star@g for g in self.gamma]

    def H(self,flat):
        v=flat.reshape(4,self.count)
        out=3*(self.star@v)
        for mu,(j,hop) in enumerate(self.shifts):
            forward=hop*v[:,j]
            backward=np.empty_like(v)
            backward[:,j]=hop.conj()*v
            out-=.5*(self.star@(forward+backward))
            out+=.5*(self.gstar[mu]@(forward-backward))
        return out.ravel()

    def H2(self,flat): return self.H(self.H(flat))

def continuum(n):
    grid=np.arange(n)
    s=(grid+.5)/n
    k=np.arange(-5,6)
    phase=np.exp(2j*pi*(k[:,None]+.5)*s[None,:])
    gauss=np.exp(-pi*(s[None,:]+k[:,None]+.5)**2)
    f=2**.25*np.einsum('kt,ks,k->st',phase,gauss,(-1.)**k)
    plane=f[:,:,None,None]*f[None,None,:,:]
    chi=np.zeros((4,n**4),complex)
    chi[3]=plane.ravel()/n**2
    chi/=np.linalg.norm(chi)
    return chi.ravel()

def coefficients(degree,a=0.25,b=49.):
    m=max(2*(degree+1),512)
    z=np.cos(pi*(np.arange(m)+.5)/m)
    f=1/np.sqrt((b+a)/2+(b-a)*z/2)
    c=dct(f,type=2)/m
    c[0]/=2
    return c[:degree+1]

def projector(w,degree,a):
    c=coefficients(degree,a)
    mid=(49+a)/2; scale=(49-a)/2
    def Z(v): return (w.H2(v)-mid*v)/scale
    def inverse(v):
        p=np.zeros_like(v); q=np.zeros_like(v)
        for ck in c[:0:-1]:
            new=2*Z(p)-q+ck*v
            q,p=p,new
        return Z(p)-q+c[0]*v
    def minus(v): return (v-w.H(inverse(v)))/2
    return minus

def run(n,degree,tol=2e-11):
    w=Wilson(n)
    chi=continuum(n)
    chi_lower=chi[2*w.count:]
    a=max(.20,1-20*pi/n**2) if n>=9 else .20
    # The analytic lower bound is 1-20*pi/n^2 for n>=9.
    pm=projector(w,degree,a)
    def act(lower):
        full=np.zeros(4*w.count,complex); full[2*w.count:]=lower
        return pm(full)[2*w.count:]+chi_lower*np.vdot(chi_lower,lower)
    A=LinearOperator((2*w.count,)*2,matvec=act,dtype=np.complex128)
    b=chi_lower
    u,info=cg(A,b,rtol=tol,atol=0,maxiter=80)
    if info: raise RuntimeError(f'CG did not converge: n={n}, info={info}')
    cg_residual=np.linalg.norm(act(u)-b)
    u/=np.linalg.norm(u)
    full=np.zeros(4*w.count,complex);full[2*w.count:]=u
    residual=np.linalg.norm(pm(full))
    rho=np.sum(np.abs(full.reshape(4,w.count))**2,axis=0)
    I=n**4*np.dot(rho,rho)
    c4=n**4*(I-I0-C2/n**2)
    x0,x1=np.unravel_index(np.arange(w.count),(n,)*4)[:2]
    phase0=np.exp(2j*pi*(x0+.5)/n)
    phase01=np.exp(2j*pi*(x0+x1+1)/n)
    weight=rho*rho
    amplitude0=np.dot(weight,phase0)/weight.sum()
    amplitude01=np.dot(weight,phase01)/weight.sum()
    return {'n':n,'degree':degree,'lower_interval_endpoint':a,
            'cg_residual':float(cg_residual),
            'projector_residual':float(residual),'I_n':float(I),
            'scaled_c4':float(c4),'target_c4':C4,
            'first_mode_sq':float(abs(amplitude0)**2),
            'diagonal_mode_sq_scaled':float(n**4*abs(amplitude01)**2)}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('n',nargs='*',type=int,default=[7,8,10,12,16])
    parser.add_argument('--degree',type=int,default=180)
    args=parser.parse_args()
    for n in args.n:
        result=run(n,args.degree)
        path=HERE/f'profile_n{n}_d{args.degree}.json'
        path.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result))

if __name__=='__main__': main()
