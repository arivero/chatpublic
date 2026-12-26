"""High-precision potential replay and scale checks for common_scale.py."""
from dataclasses import replace
from math import isclose, log, pi, sqrt

import mpmath as mp
import common_scale as model

mp.mp.dps = 85


def direct(y, spec):
    """Expand sums of m^4 (log m^2 - c) along the tree valley, v'=1.

    Subtract the SM loops and remove constant and linear terms in z by a
    forward second difference. This calculation never uses the analytic
    quartic thresholds or logarithmic divided differences.
    """
    _, g, g4, yt, _ = map(mp.mpf, y)
    r, q, cv = map(mp.mpf, [spec.r, spec.scale, spec.c_vector])
    a, k, ell = map(mp.mpf, [spec.a, spec.k, spec.ell])
    w = g*g/2
    b = 3*g4*g4/2
    Z = (g*g+b)/2
    light = (g*g+g*g*b/(g*g+b))/2
    x2 = (yt*r)**2
    m2 = x2*(r*r-1)

    def loops(z):
        u = (1-mp.sqrt(1-4*z))/2

        def cw(s, c=mp.mpf('1.5')):
            return s*s*(mp.log(s/q**2)-c) if s else mp.mpf(0)

        def pair(trace, det, c=mp.mpf('1.5')):
            d = mp.sqrt(trace**2-4*det)
            return cw((trace+d)/2, c)+cw((trace-d)/2, c)

        colour = 6*pair(a+k, a*k+((a-k)**2-ell**2)*z)
        gauge = (6*cw(w*(1-u), cv)+3*(pair(Z, Z*light*z, cv)-cw(light*u, cv)))
        top = -12*(pair(m2+x2, x2*x2*z)+cw(m2+x2*u)+cw(m2+x2*(1-u))-cw(yt*yt*u))
        return mp.matrix([gauge, top, colour])/(64*mp.pi**2)

    h = mp.mpf('1e-22')
    return (loops(2*h)-2*loops(h)+loops(0))/(2*h*h)


def check():
    p, spec = model.Inputs(), model.Spectrum()
    s = model.trajectory(p)
    v, residual, (t, *_) = model.match()
    y = s(log(v))
    assert abs(model.running.rel(s, log(v))-t) < 1e-10
    assert isclose(v, 1.14120836e14, rel_tol=1e-7)
    assert isclose(residual, -.0088867185, abs_tol=1e-9)
    mh = model.predict()
    assert abs(model.match(replace(p, mh=mh))[1]) < 1e-11
    assert abs(model.predict(replace(p, mh=120))-mh) < 1e-10
    w = y[1]**2/2
    for a, k, ell in [(w,w,0),(.75,.75,1.3),(.63,.27,.12),(.63,.27,.36),(.27,.63,0)]:
        for q in [.5, 1, 2]:
            trial = replace(spec, a=a, k=k, ell=ell, scale=q)
            _, *calc = model.thresholds(y, trial)
            for x, z in zip(calc, direct(y, trial), strict=True):
                assert abs(float(z)-x) < 1e-13, (a, k, ell, x, z)
    alt = replace(spec, a=.75)
    for ell in [.3, 1.3]:
        vv, rr, _ = model.match(p, replace(alt, ell=ell))
        assert vv == model.match(p, alt)[0]
        assert abs(rr-model.match(p, alt)[1]-ell**4/(64*pi**2*.75**2)) < 1e-13
    # Compare gauge projection at mW' with published equations using SU(5) units.
    _, g, g4, _, _ = y
    alt = replace(alt, scale=sqrt(w))
    lhs = (3/5)*2*pi*model.thresholds(y, alt)[0]
    rhs = ((21/5)*log(g4/g)-2/5+(2/5)*log(sqrt(alt.a/w))
           +(8/5)*log(alt.r/sqrt(alt.r**2-1)))
    assert abs(lhs-rhs) < 1e-12
    dt = model.thresholds(y, replace(spec,scale=2))[0]-t
    assert abs(2*pi*dt/log(2)+44/3) < 1e-12
    print("OK: 15 direct potential comparisons, gauge projection, scale, fixed masses and prediction.")


if __name__ == '__main__':
    check()
