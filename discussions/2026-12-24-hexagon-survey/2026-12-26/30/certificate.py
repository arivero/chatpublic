"""Rational check of a spin-two residue, conditional on four spectral bounds.

No numerical linear algebra is needed. The coefficients were selected by
Rayleigh minimization, followed by weighted least squares for a dual vector.
All proof inequalities, including those for the rounded vectors, are checked
here by integer arithmetic through fractions.Fraction.
"""
from fractions import Fraction as F
from functools import cache
from math import factorial
from pathlib import Path
import json


def require(test, name):
    if not test:
        raise ArithmeticError(name)


@cache
def rising(t, n):
    if n < 0:
        raise ValueError(n)
    return F(1) if n == 0 else (t+n-1)*rising(t,n-1)


@cache
def complete(n, j):
    """Coefficient of v^j in h_n(s1,s2,s3), with s1*s2*s3=v/16."""
    if n < 0 or j < 0:
        return F(0)
    if n == 0:
        return F(int(j == 0))
    return (F(3,2)*complete(n-1,j)-F(9,16)*complete(n-2,j)
            + F(1,16)*complete(n-3,j-1))


@cache
def angular(k):
    return sum(complete(k,j)*rising(F(3,2),j)/rising(2,j)
               for j in range(k//3+1))*factorial(k)/rising(F(7,2),k)


@cache
def moment(a, b, c, w):
    """Gaussian moment of R^a J^b V^c. Only R can have a negative power."""
    s = b+c
    degree = a+2*s
    require(b >= 0 and c >= 0 and a >= -1, "invalid moment")
    radial = w/7 if degree == -1 else rising(8,degree)/w**degree
    return radial*F(7,7+2*s)/4**s*angular(c)


def energy(i, j, w):
    """Bilinear form for two polynomial times Gaussian trial functions."""
    a,b,c = i
    u,v,l = j
    r,d,s = a+u,b+v,c+l

    def e(da=0,db=0,dc=0):
        return moment(r+da,d+db,s+dc,w)

    h = 8*w*e()-w**2*e(1)/2+e(dc=1)
    kin = 4*(a*u+2*a*(v+l)+2*u*(b+c))*e(-1)
    if d:
        kin += 4*(b*v+b*l+c*v)*e(1,-1)
    if c*l:
        # Integrate the square of grad V by parts.
        value = 8*w*e()-8*r*e(-1)-6*e(1,dc=-1)
        if d:
            value -= 4*d*e(1,-1)
        kin += F(c*l,s-1)*value
    return h+kin/2


def action(k,w):
    """Exact H action in the trial gauge when V occurs at most once."""
    a,b,c=k
    require(c in (0,1), "second V derivative not supported")
    d={(a,b,c):(2*a+4*b+4*c+8)*w, (a+1,b,c):-w**2/2, (a,b,c+1):F(1)}
    if a:
        d[(a-1,b,c)]=-2*a*(a+7+4*(b+c))
    if b:
        d[(a+1,b-1,c)]=-b*(7+2*(b-1)+4*c)
    if c:
        d[(a+1,b,c-1)]=-3*c
    return d


def basis(n):
    return [(k-2*(b+c),b,c) for k in range(n+1)
            for b in range(k//2+1) for c in range(k//2-b+1)]


def gram(i,j,w,shift=0):
    return moment(i[0]+j[0]+shift,i[1]+j[1],i[2]+j[2],w)


def norm2(p,w,shift=0):
    return sum(u*v*gram(i,j,w,shift) for i,u in p.items() for j,v in p.items())


def certificate():
    data=json.loads(Path(__file__).with_name('coefficients.json').read_text())
    w=F(data['omega'])
    indices=basis(data['powers'])
    sub=[k for k in indices if k[2] <= 1]
    require(w > 0 and len(indices) == 55 and len(sub) == 41, "trial space")
    def vector(idx, tag):
        return dict(zip(idx,(F(x,data['denominator']) for x in data[tag]),strict=True))
    trial = vector(indices,'trial')
    dual = vector(sub,'dual')
    require(angular(1)==F(3,7) and moment(0,0,1,w)==6/w**2, "SU(3) convention")
    # Independent evaluation by the differential action whenever the first
    # monomial has no second V derivative.
    for i in sub:
        op = action(i,w)
        for j in indices:
            require(energy(i,j,w) == sum(v*gram(k,j,w) for k,v in op.items()),"form/action")
    norm = norm2(trial,w)
    require(norm > 0, "missing trial")
    ray = sum(u*v*energy(i,j,w) for i,u in trial.items() for j,v in trial.items())/norm
    mid = F('8.142591')
    residual=trial.copy()
    for i,u in dual.items():
        residual[i] += mid*u
        for k,t in action(i,w).items():
            residual[k] = residual.get(k,0)-u*t
    weight = norm2(residual,w,-1)/norm
    dnorm = norm2(dual,w)/norm
    print("Rayleigh, inverse radial square norm, dual square norm")
    print(float(ray),float(weight),float(dnorm))
    require(ray < F('8.14829'),"trial energy")
    require(weight < F('0.394')**2,"dual residual")
    require(dnorm < F('0.293')**2,"dual norm")

    # Inputs to this proof, not re-certified here. Energy of the vacuum,
    # lower bound on every other singlet, lower bound on the spin-two
    # doublet, and lower bound after removing that doublet in its sector.
    low,high=F('8.139369'),F('8.145813')
    floor=F('9.5')
    spin=F('9.791840')
    other=F(10)
    p=(floor-ray)/(floor-low)
    require(p > F('0.9967')**2,"ground overlap")
    radius=(F('0.9967')-F('0.003222')*F('0.293'))**2/F('0.394')**2
    require(high-mid == mid-low == F('.003222'),"energy midpoint")
    require(radius > F('6.38'),"radius bound")
    ratio=8*high/(3*F('6.38'))
    lower=((other-high)**2-ratio)/((other-high)**2-(spin-high)**2)
    require(lower > F('0.045'), "residue bound")
    # Variance of R in the vacuum is at most 2 <R> divided by the gap.
    # Check the threshold in the unsquared variable sqrt(<R>).
    upper=F('7.05')
    lower_spin=F('7.52')
    trial_radius=norm2(trial,w,1)/norm
    require(trial_radius < F('6.477'),"trial radius")
    a2=F('0.9967')**2
    c2=(1-a2)*2/(floor-high)
    require(a2*upper > F('6.477'),"upper sign")
    require((a2*upper-F('6.477'))**2 > 4*c2*upper, "upper radius")
    require(75/F('9.968124') > lower_spin,"spin-two radius")
    require((3*(lower_spin-upper)/8)**2 > 2*F('.124')**2,"shell shift")
    print("Lower <R>, upper m3/m1, lower normalized residue")
    print(float(radius),float(ratio),float(lower))
    print("Trial <R>, upper vacuum <R>, lower spin-two <R>")
    print(float(trial_radius),float(upper),float(lower_spin))
    return radius, ratio, lower


if __name__ == '__main__':
    certificate()
