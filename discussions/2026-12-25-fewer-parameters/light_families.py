"""Leading charged-flavour matching on the common-scale branch. Python, NumPy, SciPy."""
from dataclasses import dataclass, replace
from functools import lru_cache
from math import exp, log, pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                       '2026-12-24-freezing-pairing-field' / 'code' / 'closer'))
from common_scale import Inputs, Spectrum, match, running, thresholds, trajectory


@dataclass(frozen=True)
class Flavour:
    # Xing, Zhang & Zhou 1112.3112v2 Tables I-II, 1 TeV, MeV.
    b: float = 2410.
    e: float = .489535765
    mu: float = 103.3441945
    tau: float = 1756.81
    td: float = .0085
    ts: float = .040
    # Finite lepton threshold, relative to common unprojected down normalization.
    offset: float = 0.


def row(f):
    return np.array([f.td, f.ts, sqrt(1-f.td**2-f.ts**2)])


def values(masses, v, z):
    p = np.eye(3) + (z-1)*np.outer(v, v.conj())
    return np.linalg.svd(p@np.diag(masses), compute_uv=False)[::-1]


def undo(f, clebsch=3.):
    gap = (f.mu-f.e)/clebsch
    s = .5*(gap+sqrt(gap**2+4*f.mu*f.e))
    return np.array([f.mu*f.e/s, s, f.tau])


@lru_cache(maxsize=32)
def transport(p, pure_two):
    y = trajectory(p, pure_two)

    def beta(t, _):
        gy, _, g3, yt, _ = y(t)
        return running.k*np.array([(10/3)*gy**2-8*g3**2, -1.5*yt**2])

    sol = solve_ivp(beta, (log(1000.), log(1.e18)), [0., 0.], dense_output=True,
                    method='DOP853', rtol=2e-11, atol=1e-13)
    assert sol.success
    return sol.sol


def predictions(p=Inputs(), f=Flavour(), a=.75, q=1., pure_two=False, clebsch=3.):
    # No measured d or s here. Simultaneously solve for them, V and c.
    y = trajectory(p, pure_two)
    tr = transport(p, pure_two)
    goal = undo(f, clebsch)
    v = row(f)

    def residual(x):
        d, s, c, scale = np.exp(x)
        t = log(q*scale)
        R, T = np.exp(tr(t))
        spec = Spectrum(a=a, r=1/sqrt(1-c*c), scale=q)
        est = R*(1+f.offset)*values([d, s, f.b], v, T/c)
        gauge = running.rel(y,t)-thresholds(y(t),spec)[0]
        return np.r_[np.log(est/goal), gauge]

    sol = root(residual, np.log([3., 65., .65, 1.e14]), tol=1e-11)
    assert np.linalg.norm(residual(sol.x)) < 1e-10
    d, s, c, scale = np.exp(sol.x)
    R, T = np.exp(tr(log(q*scale)))
    assert 0 < c < 1 and 0 < d < s < f.b
    spec = Spectrum(a=a, r=1/sqrt(1-c*c), scale=q)
    full_scale, gap, _ = match(p, spec, pure_two)
    assert abs(full_scale/scale-1) < 1.e-9
    # A numerical local identifiability check in log coordinates.
    h = np.eye(4)*1e-5
    jac = np.array([(residual(sol.x+step)-residual(sol.x-step))/2e-5 for step in h]).T
    assert abs(np.linalg.det(jac)) > .1
    return np.array([d, s, d/s, 1/c, scale, R, T, T/c, gap, np.linalg.det(jac)])


def check_spectra():
    rng = np.random.default_rng(20261226)
    v = rng.normal(size=3)+1j*rng.normal(size=3)
    v /= np.linalg.norm(v)
    m = np.sort(np.exp(rng.uniform(-5., 5., size=3)))
    for z in (.81, 150.):
        a, b, t = values(m, v, z)
        if z >= 1:
            assert np.all([a,b] >= (1-1.e-9)*m[:2])
            assert np.all(np.array([a,b])*abs(v[2]) <= (1+1.e-9)*m[:2])
        else:
            for i, x in enumerate([a,b]):
                eta = (z**(-2)-1)*sum(abs(v[i:]*m[i]/m[i:])**2)
                assert m[i]/sqrt(1+eta)-1.e-9 <= x <= m[i]+1.e-9
        assert np.isclose(a*b*t, z*np.prod(m), rtol=1.e-9)
        # Directly diagonalize both Hermitian textures with complex 12 entry.
        u = sqrt(a*b)*np.exp(1j*rng.uniform(-pi,pi))
        for factor in (1.,-3.):
            matrix = np.array([[0.,u],[u.conjugate(),factor*(b-a)]])
            large, small = np.linalg.svd(matrix, compute_uv=False)
            assert np.isclose(large*small,a*b)
            assert np.isclose(large-small,abs(factor)*(b-a))

if __name__ == '__main__':
    check_spectra()
    p, f = Inputs(), Flavour()
    base = predictions()
    print('d, s, d/s, 1/c, V, R, T, T/c, quartic residual before colour, determinant')
    for a in (None, .1, .75, 1.):
        print('a', a, predictions(a=a))
    print('singlet', predictions(clebsch=1.))
    print('coloured mixing required at a=0.75', (-64*pi*pi*.75**2*base[8])**.25)
    for key, minus, plus in [('b',20,140),('tau',.16,.16),
                              ('e',1.3e-8,1.3e-8), ('mu',5.9e-6,5.9e-6),
                              ('offset',.01,.01), ('ts',.01,.01)]:
        print(key, [(predictions(f=replace(f, **{key:getattr(f,key)+shift}))-base)[:4]
                    for shift in (-minus,plus)])
    shifts = []
    for field, err in [('alpha',.0009), ('mt',.29), ('mw',.0133), ('mh',.11)]:
        vals = [predictions(p=replace(p,**{field:getattr(p,field)+d})) for d in (-err,err)]
        shifts.append(.5*(vals[1]-vals[0]))
        print(field, shifts[-1][:4])
    print('conditional absolute input errors', np.linalg.norm(shifts,axis=0)[:4])
    print('matching scale', [(predictions(q=q)-base)[:4] for q in (.5,2.)])
    print('strict two-loop trajectory', (predictions(pure_two=True)-base)[:4])
