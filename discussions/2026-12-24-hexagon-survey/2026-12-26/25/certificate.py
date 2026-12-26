"""Integer enclosures of relative scalar determinants; no floating-point proofs.

Lens pairs are compared at the same R and tau and in the trivial sector.
The pullback wave trace has no support before 2*pi*min(1,tau)/p.
Use R = 1. Endpoints of the printed enclosures are rounded outwards.
"""
from fractions import Fraction as F
from math import factorial, isqrt

from invert import count


SCALE = 10**72
LIMIT = 60
K = 256
J = 36
ELOW = F(27, 10)
XERR = F(1, 10**26)


def nearlog(num, den):
    """Floor recurrence for log(y) at y = num/den in [1, 2]."""
    assert den <= num <= 2*den
    a, b = num-den, num+den
    u = SCALE*a//b
    value = 0
    for j in range(J):
        value += u//(2*j+1)
        u = u*a*a//(b*b)
    return 2*value


LOG2 = nearlog(2, 1)


def log_ratio(num, den):
    shift = 0
    while num >= 2*den:
        den *= 2
        shift += 1
    assert 0 <= shift <= 30
    return shift*LOG2 + nearlog(num, den)


def poly(num, den):
    """Floor the successive x^j / j!, then divide each term by j."""
    v = SCALE
    value = 0
    for j in range(1, K+1):
        v = (v*num)//(j*den)
        if not v:
            break
        value += (-1)**j*(v//j)
    return value


AT_LIMIT = poly(LIMIT, 1)


def check_constants():
    # log tail: ratio at most 1/9, and the next term has power 2J+1.
    log_error = 31*(F(3, 3**(2*J+1)) + F(2*J*(2*J+1), SCALE))
    # Taylor remainder is alternating and decreasing at the truncation.
    # A single discarded unit can be magnified by at most exp(60) < 3^60.
    poly_error = (F(LIMIT**(K+1), (K+1)*factorial(K+1))
                  +F(K*(3**LIMIT+1), SCALE))
    assert log_error+2*poly_error+ELOW**(-LIMIT)/LIMIT < XERR


def enclose(p, q, ref, tau2):
    """Return rigorous [lo, hi] for D0(q)-D0(ref), and shell cutoff."""
    tau2 = F(tau2)
    delta_sq = F(36, p**2)*min(1, tau2)
    b = delta_sq/8
    t0 = b/72
    c = F(3, 4)*min(1, 1/tau2)
    N = 1+isqrt(LIMIT//(c*t0))
    assert c*t0*N*N >= LIMIT and N >= 2
    # Rational upper bounds on the wave and large-shell tails.
    M = 2/c**2
    small = 425*M*73*ELOW**(-72)/b**2
    d = c*t0*(2*N+1)
    large = (2/(c*t0))*ELOW**(-LIMIT)*(1+d)/d
    beta = 1/tau2-1
    den = t0.denominator*beta.denominator
    weights = {}
    for n in range(2, N):
        for j in range((n-1)//2+1):
            m = n-1-2*j
            weight = (1+(m != 0))*(count(p, q, m, j)-count(p, ref, m, j))
            if not weight:
                continue
            num = t0.numerator*((n*n-1)*beta.denominator+m*m*beta.numerator)
            assert num > 0
            if num < LIMIT*den:
                weights[num] = weights.get(num, 0) + weight
    value = sum(-w*(log_ratio(LIMIT*den, num)+AT_LIMIT-poly(num, den))
                for num, w in weights.items() if w)
    err = small+large+2*N**3*XERR
    return F(value, SCALE)-err, F(value, SCALE)+err, N


def decimal_out(x, places=14, upper=False):
    a = 10**places
    n = -((-x*a)//1) if upper else (x*a)//1
    return ("-" if n < 0 else "")+str(abs(n)//a)+"."+str(abs(n)%a).zfill(places)


if __name__ == "__main__":
    check_constants()
    for p, q, ref, tau2 in [(5, 2, 1, F(1, 2)), (5, 2, 1, 1), (5, 2, 1, 2),
                            (16, 3, 7, 1), (16, 3, 7, F(9, 4)),
                            (21, 8, 1, 1), (55, 21, 1, 1)]:
        lo, hi, N = enclose(p, q, ref, tau2)
        print(p, q, ref, tau2, N, decimal_out(lo), decimal_out(hi, upper=True))
        assert hi-lo < F(1, 10**14)
        if p == 16:
            assert hi < -F(29, 100) if tau2 == 1 else lo > F(10, 100)
        if p == 5 and tau2 == 1:
            assert F("0.56187258304680") < 2*lo < 2*hi < F("0.56187258304681")
