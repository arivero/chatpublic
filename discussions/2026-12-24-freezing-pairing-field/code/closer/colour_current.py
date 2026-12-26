"""One-loop electromagnetic spectral diagnostic for the 422 scalar pair.

The direct numerical path integrates timelike scalar-pair cuts. The independent
path integrates a spacelike Feynman parameter. Both use dimensionless Q²/V².
"""
from math import isclose, log1p, pi, sqrt

import numpy as np
from scipy.integrate import quad

from common_scale import Spectrum, colour, match


def masses(a, k, ell, z):
    """Eigenvalues of M²/V². Parity fixes u<->1-u, z=u(1-u)."""
    if min(a, k) <= 0 or abs(ell) >= a+k or not 0 <= z <= .25:
        raise ValueError("outside the stable branch")
    gap = sqrt((a-k)**2*(1-4*z)+4*ell**2*z)
    return (a+k+gap)/2, (a+k-gap)/2


def dispersion(a, k, ell, z, t, order=0):
    """D(t,z) or one of its first two derivatives at finite z, from pair cuts."""
    plus, minus = masses(a, k, ell, z)
    # y = V²/s for timelike invariant mass squared s. The colour and
    # electric charges have been divided out in the definition of D.
    edges = sorted({1/(4*m) for m in (plus, minus, a, k)})

    def cut(m, y):
        return max(1-4*m*y, 0.)**1.5

    def integrand(y):
        difference = (cut(plus, y)-cut(a, y))+(cut(minus, y)-cut(k, y))
        return -difference/(y*(1+t*y)) * (1., -y/(1+t*y), 2*(y/(1+t*y))**2)[order]

    return quad(integrand, 0., edges[-1], points=edges[:-1], epsabs=2e-13,
                epsrel=2e-13, limit=200)[0]


def spacelike(a, k, ell, z, t):
    def density(x):
        f = t*x*(1-x)
        return 3*(1-2*x)**2*log1p(((a-k)**2-ell**2)*z/((a+f)*(k+f)))
    return quad(density, 0., 1., epsabs=1e-13)[0]


def slopes(a, k, ell, step):
    """One-sided differences at z=0 with two Richardson cancellations."""
    result = []
    for order in range(3):
        q = [dispersion(a, k, ell, z, 0., order)/z for z in [step, step/2, step/4]]
        result.append((q[0]-6*q[1]+8*q[2])/3)
    return result


def reconstruct(r, dr, ddr):
    if r == 0:
        raise ValueError("a vanishing response fixes the quartic alone")
    p, q = -10*dr/r, 35*ddr/r
    product = p*p-q
    if p <= 0 or product <= 0 or q < .75*p*p-1e-7*p*p:
        raise ValueError("moments incompatible with positive masses")
    gap2 = max(0., 4*q-3*p*p)
    a, k = (p+sqrt(gap2))/(2*product), (p-sqrt(gap2))/(2*product)
    ell2 = (a-k)**2-a*k*r
    if ell2 < -1e-7 or r <= -4:
        raise ValueError("moments outside the allowed mixing interval")
    return a, k, sqrt(max(ell2, 0.))


def radiative_test(a, ell, transverse=.5, energy=.5):
    """Fixed hard point. Set V=1 and express momenta in units of M=sqrt(a)."""
    mass = sqrt(a)
    k = mass*energy
    pt = mass*transverse
    e = sqrt(a+pt**2+k**2/4)
    h = np.array([k,0,0,k])
    p = np.array([e,pt,0,-k/2])
    q = np.array([e,-pt,0,-k/2])
    total = p+q+h
    metric = np.diag([1.,-1.,-1.,-1.])

    def norm2(v):
        return v@metric@v
    s = norm2(total)
    assert np.allclose([norm2(p),norm2(q),norm2(h)], [a,a,0])
    shape = (p+h-q)/(norm2(p+h)-a)+(p-q-h)/(norm2(q+h)-a)
    assert abs(total@metric@shape)<1e-12
    g = np.array([[0,ell],[complex(ell).conjugate(),0]])/sqrt(2)
    for basis in [np.eye(2),np.array([[1.,1j],[1j,1.]])/sqrt(2)]:
        strength = (1/3)*np.linalg.norm((basis.conj().T@g@basis)*shape[1])**2
        inferred = 3*k**2*s*strength/(16*pt**2)
        assert abs(inferred-abs(ell)**2)<1e-11
    return strength


def checks():
    for a, k, ell in [(.75, .75, 1.), (.8, .32, .35), (.8, .32, .9),
                      (.8, .32, .48), (.25, .25, 0.), (.5, .5, .99)]:
        r = ((a-k)**2-ell**2)/(a*k)
        assert -4 < r < (a-k)**2/(a*k)+1e-12
        for z in [.02, .10, .25]:
            for t in [0., .3, 5.]:
                actual = dispersion(a,k,ell,z,t)
                assert abs(actual-spacelike(a,k,ell,z,t)) < 2e-10
                if not t:
                    assert abs(actual-log1p(r*z)) < 2e-10
        if abs(r) < 1e-12:
            assert abs(colour(a,k,ell)) < 1e-26
            continue
        expected = [r, -r*(1/a+1/k)/10, r*(1/a**2+1/(a*k)+1/k**2)/35]
        for step in [.001, .0005]:
            extracted = slopes(a,k,ell,step)
            assert all(isclose(s,u,rel_tol=1e-7,abs_tol=1e-8)
                       for s,u in zip(extracted,expected))
            ah, kh, lh = reconstruct(*extracted)
            assert max(abs(ah-a),abs(kh-k),abs(lh-ell)) < .0005
            assert abs(colour(ah,kh,lh)-colour(a,k,ell)) < 1e-8
        print('a,k,ell',a,k,ell,'inferred moments',*extracted)
    print("54 timelike/spacelike checks passed, including equal masses and zero response.")

    # Retrospective example: infer ell from the old Higgs comparison only
    # here, then predict the independent response required by that inference.
    a = .75
    scale, residual, _ = match(spec=Spectrum(a=a))
    ell = (-64*pi**2*a**2*residual)**.25
    r = -ell**2/a**2
    electroweak_z = (246.22/scale)**2/2
    electroweak_z *= 1-electroweak_z
    for pt, energy in [(.5,.5),(.27,.75),(.75,.27)]:
        radiative_test(a, ell*(.6+.8j), pt, energy)
    strength = radiative_test(a,ell)
    assert abs(strength-64*ell**2/(3*a*(1+sqrt(21))**2)) < 1e-11
    print("inclusive transverse strength",strength)
    print("V, ell, R, R', R''", scale,ell,r,-r/(5*a),3*r/(35*a*a))
    print("D(0,1/16)", dispersion(a,a,ell,1/16,0.))
    print("scalar change in alpha inverse at 246.22 GeV", -log1p(r*electroweak_z)/(36*pi))
    print("inferred lambda_C", -a*a*r*r/(64*pi**2))


if __name__ == '__main__':
    checks()
