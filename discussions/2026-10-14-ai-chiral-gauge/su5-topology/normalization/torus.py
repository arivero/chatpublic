"""Continuum finite parts for the fixed flux. Run with Python 3 and mpmath."""
import mpmath as m

m.mp.dps = 45
pi = m.pi


def integrand(t, both):
    c = (-1 if both else 1)/m.mpf(6)
    # Poisson dual for antiperiodic directions at small proper time.
    free = (m.jtheta(4, 0, m.exp(-1/t))**2/(pi*t) if t < .3
            else m.jtheta(2, 0, m.exp(-pi*pi*t))**2)
    mag = 1/(2*m.sinh(pi*t/2))
    heat = 2*(mag**2 if both else m.coth(pi*t/2)*free/2)-2*free**2
    return (heat-c*m.exp(-t))/t


def finite(both, digits):
    eps = m.mpf(10)**(-digits)
    c = (-1 if both else 1)/m.mpf(6)
    return c*eps+m.quad(lambda t: integrand(t, both), [eps, .01, .3, 1, 8, 70])


def z11(s):
    return (2*pi**(-s)*m.zeta(s-1)
            -32*pi**(-2*s)*(1-2**(-s))*(1-2**(1-s))*m.zeta(s)*m.zeta(s-1))


if __name__ == '__main__':
    a, b = [finite(flag, 12) for flag in (False, True)]
    for flag, value in enumerate((a, b)):
        assert abs(finite(flag, 9)-value) < m.mpf('1e-16')
    assert abs(m.diff(z11, 0)-b) < m.mpf('1e-21')
    print("C10, C11, torus contribution to log D*")
    print(*(m.nstr(x, 15) for x in (a, b, -4*a-2*b)))
