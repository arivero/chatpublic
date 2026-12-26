"""One-loop 422 matching test. See ../../common-scale.md for assumptions and units."""
from dataclasses import dataclass, replace
from math import exp, log, pi, sqrt
from functools import lru_cache

import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq

import running


@dataclass(frozen=True)
class Inputs:
    mt: float = 172.57
    alpha: float = .1180
    mh: float = 125.20
    mw: float = 80.369
    dy: float = 0.      # weak-scale matching shifts
    dl: float = 0.


@dataclass(frozen=True)
class Spectrum:
    # Benchmark a = k = g2^2 / 2. A number overrides that constraint.
    a: float | None = None
    k: float | None = None
    ell: float = 0.
    r: float = sqrt(2)  # x_Q / y_t = inverse sine of mixing angle
    c_vector: float = 5/6
    scale: float = 1.   # mu / v'


@lru_cache(maxsize=256)
def trajectory(p, pure_two=False):
    y = running.start(p.mt, p.mh, p.alpha)
    y[0] -= .00020*(p.mw-running.MW)/.014
    y[1] += .00011*(p.mw-running.MW)/.014
    y[3] += p.dy
    y[4] += p.dl

    def rhs(t, y):
        b = running.beta(t, y)
        if pure_two:
            b[2] -= running.k**3 * (65/2)*y[2]**7
        return b

    s = solve_ivp(rhs, (log(p.mt), log(1e18)), y, dense_output=True,
                  method='DOP853', rtol=2e-11, atol=1e-13)
    if not s.success:
        raise RuntimeError(s.message)
    return s.sol


def colour(a, k, ell):
    """Integral form avoids both the equal-mass pole and division by ell."""
    if min(a, k) <= 0 or abs(ell) >= a+k:
        raise ValueError("outside the strict tree stability region")
    integral = quad(lambda u: u*(1-u)/(a*u+k*(1-u))**2, 0, 1, epsabs=1e-13)[0]
    return -6/(64*pi**2) * (ell**2-(a-k)**2)**2 * integral


def thresholds(y, spec):
    _, g, g4, yt, _ = y   # tree matching in one-loop factors
    r, q = spec.r, spec.scale
    if r <= 1 or q <= 0:
        raise ValueError("a second light doublet or invalid matching scale")
    w = g**2/2
    x = g4**2/2
    a = w if spec.a is None else spec.a
    k = a if spec.k is None else spec.k
    c = colour(a, k, spec.ell)
    # F = T. The doublets have opposite projected indices.
    tv = 7*log(sqrt(w*x)/q**2) - 2/3
    ts = (2/3)*log(sqrt(a)/q)
    tf = -(4/3)*log(1-r**-2)
    gauge = (tv+ts+tf)/(2*pi)
    # Heavy neutral eigenvalue at h=0, light slope by tree matching.
    z = w + 1.5*x
    gy2 = 1/(1/g**2 + 2/(3*g4**2))
    light = (g**2+gy2)/2
    def vector(m):
        return spec.c_vector+.5-log(m/q**2)
    v = (6*w**2*vector(w)+3*light**2*vector(z))/(64*pi**2)
    f = r**4-log(r**2)+(r**6-.5*r**4)*log(1-r**-2)
    top = -3*yt**4/(8*pi**2)*(1+log(q/yt)+f)
    return gauge, v, top, c


def match(p=Inputs(), spec=Spectrum(), pure_two=False):
    s = trajectory(p, pure_two)
    t = brentq(lambda t: running.rel(s, t)-thresholds(s(t), spec)[0],
               log(1e10), log(1e17))
    gauge, v, top, c = thresholds(s(t), spec)
    return exp(t)/spec.scale, s(t)[4]-v-top-c, (gauge, v, top, c)


def predict(p=Inputs(), spec=Spectrum(), pure_two=False):
    # No measured Higgs mass used in this function.
    return brentq(lambda mh: match(replace(p, mh=mh), spec, pure_two)[1], 120, 132)


def response(fn, fields):
    p = Inputs()
    return np.array([.5*(fn(replace(p, **{key: getattr(p, key)+d}))
                          -fn(replace(p, **{key: getattr(p, key)-d})))
                     for key, d in fields])


def uncertainties():
    def reference(p):
        s = trajectory(p)
        return s(running.scale(s))[4]
    for name, fn in [('reference', reference), ('residual', lambda p: match(p)[1]),
                     ('predicted Higgs', predict)]:
        fields = [('mt', .29), ('alpha', .0009)]
        if fn != predict:
            fields.append(('mh', .11))
        basic = response(fn, fields)
        w, yt, lam = response(fn, [('mw', .0133), ('dy', .00050), ('dl', .00030)])
        print(name, 'signed steps', basic, 'MW, yt, lambda', w, yt, lam)
        print('  reference inputs in quadrature', np.linalg.norm(basic))
        for sigma in [.29, .50]:
            shifts = response(fn, [('mt', sigma)]) if sigma != .29 else basic[:1]
            vec = np.r_[shifts, basic[1:], w]
            print('  mt error', sigma, 'rho = -1, 0, 1',
                  [sqrt(vec@vec+2*rho*vec[0]*vec[1]) for rho in (-1, 0, 1)])


def main():
    p, spec = Inputs(), Spectrum()
    s = trajectory(p)
    t = running.scale(s)
    tau, v, top, c = thresholds(s(t), spec)
    d = .0001
    slope = (running.rel(s, t+d)-running.rel(s, t-d))/(2*d)
    b = running.beta(t, s(t))[4]
    print('reference mu, lambda, Fprime, beta_lambda', exp(t), s(t)[4], slope, b)
    print('linear v, R', exp(t+tau/slope), s(t)[4]-v-top-c+b*tau/slope)
    print('matched v, R, (T, vector, top, colour)', match())
    print('Higgs mass', predict(), 'self-consistent v', match(replace(p, mh=predict()))[0])
    for name, trial in [('vector constant 3/2', replace(spec, c_vector=1.5)),
                         ('mu=v/2', replace(spec, scale=.5)), ('mu=2v', replace(spec, scale=2)),
                         ('r=1.2', replace(spec, r=1.2)), ('r=1.7', replace(spec, r=1.7))]:
        print(name, match(spec=trial)[:2], predict(spec=trial))
    print('pure two-loop running', match(pure_two=True)[:2], predict(pure_two=True))
    uncertainties()
    a0 = s(log(match()[0]))[1]**2/2
    print('benchmark a, limiting |colour|', a0, a0**2/(4*pi**2))
    bound = brentq(lambda a: match(spec=Spectrum(a=a))[1]+a*a/(4*pi**2), .1, 1)
    print('infimum a at central values', bound)
    for a in [.5, .75, 1.]:
        v, residual, _ = match(spec=Spectrum(a=a))
        need = (-residual*64*pi**2*a**2)**.25
        print('a, v, required ell, strict bound', a, v, need, 2*a)
        if need < 2*a:
            assert abs(match(spec=Spectrum(a=a, ell=need))[1]) < 1e-11


if __name__ == '__main__':
    main()
