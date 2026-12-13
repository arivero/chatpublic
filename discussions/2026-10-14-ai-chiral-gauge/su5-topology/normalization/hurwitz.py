"""Independent sum for the one-plane constant. No heat integration."""
import mpmath as m
m.mp.dps = 45
pi = m.pi


def beta(s):
    return 4**(-s)*(m.zeta(s,m.mpf(1)/4)-m.zeta(s,m.mpf(3)/4))


def A(s):
    return 4*(2/pi)**s*(1-2**(-s))*m.zeta(s)*beta(s)


def free4(s):
    return 32*pi**(-2*s)*(1-2**(-s))*(1-2**(1-s))*m.zeta(s)*m.zeta(s-1)


def finite(N):
    fp = m.euler - m.log(pi) + (m.stieltjes(1,.75)-m.stieltjes(1,.25))/pi
    leading = -2*m.diff(A,-1)+(fp-m.log(pi))/6-m.diff(free4,0)
    coeff = [(j,2*m.bernpoly(j+1,0)/(j*(j+1))) for j in (3,5,7,9)]
    total = sum(v*A(m.mpf(j)) for j,v in coeff)
    for k in range(N):
        for l in range(k+1):
            a = pi*((k+.5)**2+(l+.5)**2)
            diff = (2*m.loggamma(a)-m.log(2*pi)+m.log(a)-2*a*(m.log(a)-1)
                    -1/(6*a)-sum(v/a**j for j,v in coeff))
            total += (4 if k==l else 8)*diff
    return leading+total


if __name__=="__main__":
    from torus import finite as integral
    for N in [4,8,12]:
        x = finite(N)
        print(N, x)
    print("difference",x-integral(False,12))
    assert abs(x-integral(False,12)) < m.mpf("1e-20")
