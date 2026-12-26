"""Directed bounds on the reduced action with frozen decimal couplings."""
from mpmath import iv

iv.dps = 45
real = iv.mpf
w = real('0.1447187348002023')
D = real('0.3807442754569468')
L = real('0.2344307011413487')
y = real('0.20415667842910729')  # y_t^2
B = real('1.7745119721746296')
a = real('0.75')
amp = real('0.3')
assert L/D > real('0.25') and 12*y**2 > 6*w**2+3*L**2
assert 4*a*a>B


def f(x):
    return x*x*iv.log(x) if x else real(0)


def df(x):
    return x*(2*iv.log(x)+1) if x else real(0)


def pair(d, b, j, z, gap):
    first = (d+b+gap)/2
    second = (d*b+j*z)/first
    sub = (df(d)-df(b))/(d-b) if d != b else 2*iv.log(d)+3
    return f(first)+f(second)-f(d)-f(b)+j*z*sub


def W(theta):
    # U = z^2 W. Factor the discriminants before enclosing the endpoints.
    s = iv.sin(2*theta)
    c = iv.cos(2*theta)
    z = (s/2)**2
    u = (6*pair(w,0,w*w,z,w*c)
         +3*pair(D,0,D*L,z,iv.sqrt(D*D-4*D*L*z))
         -12*pair(4*y,0,4*y*y,z,4*y*iv.sqrt(1-z))
         -12*pair(4*y,2*y,4*y*y,z,2*y*c)
         +6*pair(a,a,-B,z,iv.sqrt(B)*s))
    return u/(64*iv.pi**2*z**2)


def weight(theta):
    return (iv.sin(2*theta)/(2*theta))**4 if theta != 0 else real(1)


def lower(n):
    # On a cell use W at the right and the fourth power of sinc at the left.
    step = iv.pi/(4*n)
    worst = max([real(0)]+[(-W((i+1)*step)*weight(i*step)).b for i in range(n)])
    return 8*iv.pi**2/(3*worst)


def upper(n):
    # Integral of x(1-x) sinc(2 amp x)^4 W(amp x).
    # At x<=x0 use W <= 1+log(1/x). The first bin is integrated analytically.
    x0 = real('1e-5')
    total = x0*x0*(real('0.75')-iv.log(x0)/2)
    assert y < real('0.21')
    for i in range(n):
        lo = x0 if i == 0 else real(i)/n
        hi = real(i+1)/n
        cap = W(amp*lo).b
        mult = weight(amp*(lo if cap >= 0 else hi))
        integral = (hi**2-lo**2)/2-(hi**3-lo**3)/3
        total += cap*mult*integral
    assert total < 0
    return -4*iv.pi**2/(9*total)


if __name__ == '__main__':
    lo = lower(256)
    hi = upper(1024)
    print('Lower bound on radial minimax:', lo)
    print('Upper bound on radial minimax:', hi)
    assert lo > 4172 and hi < 4295
