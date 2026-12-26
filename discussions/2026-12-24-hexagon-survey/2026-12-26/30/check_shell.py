"""Tests of fixed-box Wilson factors and the one-shell curvature.

Direct, dense link-space plaquette differentials are compared to the
flat-background frequency formula. No gauge-fixed Jacobian is used in
this numerical comparison. This tests normalization, not spectral convergence.
"""
from itertools import combinations, product
from math import cos, sin, sqrt, pi, prod
import numpy as np


def generators():
    out=[]
    for i,j in combinations(range(3),2):
        a=np.zeros((3,3),complex)
        a[i,j]=1
        out.extend([(a+a.T)/sqrt(2),1j*(a-a.T)/sqrt(2)])
    out.extend([np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)])
    np.testing.assert_allclose([[np.trace(a@b) for b in out] for a in out],np.eye(8),atol=1e-15)
    return out


T=generators()


def direct(n,theta,strain=0.):
    N=prod(n)
    d=len(n)
    axes=range(d)
    sites=list(product(*(range(k) for k in n)))
    def step(x,i):
        return x[:i]+((x[i]+1)%n[i],)+x[i+1:]
    c=[1,-1,0][:d]
    U=[np.diag(np.exp(1j*theta[i]/n[i])) for i in axes]
    col={(x,i):8*(d*r+i) for r,x in enumerate(sites) for i in axes}
    blocks=[]
    for x in sites:
        for i,j in combinations(axes,2):
            rows=np.zeros((8,8*N*d))
            loop=[(x,i,1),(step(x,i),j,1),(step(x,j),i,-1),(x,j,-1)]
            for pos,(anchor,k,sign) in enumerate(loop):
                for b in range(8):
                    P=np.eye(3,dtype=complex)
                    for w,(_,l,s) in enumerate(loop):
                        M=U[l]
                        if pos==w:
                            M=1j*T[b]@M
                        P=P@(M if s==1 else M.conj().T)
                    factor=(n[i]*n[j]/n[k])*np.exp(strain*(c[k]-c[i]-c[j]))
                    v=np.array([-1j*np.trace(t@P) for t in T])
                    assert np.max(abs(v.imag)) < 5e-14
                    rows[:,col[anchor,k]+b]+=factor*v.real
            blocks.append(rows)
    return np.linalg.svd(np.vstack(blocks),compute_uv=False)


def analytical(n,theta,strain=0.):
    d=len(n)
    c=np.array([1,-1,0][:d])
    weights=[np.zeros(d)]*2+[theta[:,i]-theta[:,j]
                              for i in range(3) for j in range(3) if i!=j]
    out=[]
    slow=0.
    for k in product(*(range(v) for v in n)):
        for t in weights:
            p=(2*np.pi*np.array(k)+t)/n
            val=np.linalg.norm(2*np.array(n)*np.exp(-strain*c)*np.sin(p/2))
            out.extend([val]*(d-1))
            if not any(k):
                slow+=(d-1)*val/2
    return np.sort(out)[::-1],slow


def point(n,theta,strain=0.):
    modes=direct(n,theta,strain)
    ref,slow=analytical(n,theta,strain)
    ref=np.pad(ref,(0,len(modes)-len(ref)))
    np.testing.assert_allclose(modes,ref,rtol=2e-12,atol=1e-13)
    return modes.sum()/2,slow


def coefficients(n):
    d=len(n)
    B=np.zeros(d)
    e=0.
    for k in product(*(range(v) for v in n)):
        if not any(k):
            continue
        w=sqrt(sum((2*l*sin(pi*r/l))**2 for r,l in zip(k,n)))
        B += np.array([cos(2*pi*r/l) for r,l in zip(k,n)])*1.5*(d-1)/w
        e += 4*(d-1)*w
    return e,B


def check(n):
    d=len(n)
    theta=np.array([[.33,-.53,.20],[.40,.01,-.41],[.7,-.3,-.4]][:d])
    E,B=coefficients(n)
    a,_=point(n,np.zeros_like(theta))
    np.testing.assert_allclose(a,E,atol=1e-11)
    assert point(n,theta)[0] > E
    point(n,theta,.12)
    centre=np.tile([2*pi/3,2*pi/3,-4*pi/3],(d,1))
    np.testing.assert_allclose(point(n,centre)[0],E,atol=1e-11)
    t=.01
    full,slow=point(n,t*theta)
    curvature=(full-slow-E)/t**2
    expected=B@(theta**2).sum(axis=1)
    np.testing.assert_allclose(curvature,expected,rtol=0,atol=1.e-5)
    print(n,'zero point',round(E,8),'quadratic coefficients',B,
          'curvature difference',format(curvature-expected,'.2g'))


if __name__ == '__main__':
    for shape in [(1,1),(2,1),(2,2),(2,1,1),(2,2,2)]:
        check(shape)
