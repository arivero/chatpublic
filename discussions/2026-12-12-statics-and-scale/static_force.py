"""Sharp fourth measurements from three calibrated static exchanges.

Python 3 standard library. Run python3 static_force.py for the example and
internal tests. All radii are in one length unit, all force coefficients in
one coupling unit. Inputs are exact model readings, not confidence limits.
"""
import argparse
from math import exp, isclose, isfinite, log, log1p, sqrt
from random import Random


def bisect_nonpositive(f):
    """First nonpositive root of a continuous decreasing function."""
    if f(0.) == 0:
        return 0.
    hi = 1.
    while f(hi) > 0:
        hi *= 2
    lo = 0.
    for _ in range(90):
        m = (lo+hi)/2
        if f(m) > 0:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


class Window:
    def __init__(self,a,b,c):
        if not (0<a<b<c and isfinite(c)):
            raise ValueError("use finite radii 0<a<b<c")
        self.a, self.b, self.c = a,b,c
        def residual(t):
            x,h,dh = self.point(t)
            return (1+x)*dh-1-h
        self.tangent = bisect_nonpositive(residual)
        self.x0, self.h0, self.slope = self.point(self.tangent)

    def logx(self,t):
        a,b = self.a,self.b
        return (log1p((b-a)*t/(1+a*t))-(b-a)*t)/2

    def point(self,t):
        a,b,c = self.a,self.b,self.c
        x=exp(self.logx(t))
        y=(1+c*t)/(1+b*t)*exp(-(c-b)*t)
        minus_XYp=(c-b)/(b-a)*(b+c+b*c*t)/(a+b+a*b*t)*(1+a*t)/(1+b*t)*exp(-(c-b)*t)
        return x,x*y,y+2*minus_XYp

    def at(self,x):
        if not 0 < x <= 1:
            raise ValueError("normalized curve defined for 0<x<=1")
        return bisect_nonpositive(lambda t:self.logx(t)-log(x))

    def lower(self,q):
        return (-1+self.slope*(1+q) if q <= self.x0
                else self.point(self.at(q))[1])

    def bounds(self,U,V,P):
        positive=sqrt(U)*sqrt(V)
        q=P/positive
        if abs(q)>1+2e-15:
            raise ValueError("cross reading exceeds positive spectral limit")
        q=min(1.,max(-1.,q))
        diag=U*abs(q)*self.point(self.at(abs(q)))[1] if q else 0.
        return diag,positive*self.lower(q),-positive*self.lower(-q)

    def extremizer(self,q,upper=False):
        """Return (convex weight, sign, inverse range) at a boundary point."""
        if upper:
            return [(w,-s,t) for w,s,t in self.extremizer(-q)]
        if q>=self.x0:
            return [(1.,1,self.at(q))]
        w=(q+1)/(1+self.x0)
        return [(1-w,-1,0.),(w,1,self.tangent)]


def g(t):
    return (1+t)*exp(-t)


def read(window,atoms):
    """Atoms are (weight, first signed coupling, second signed coupling, inverse range)."""
    def k(i,j,r):
        return sum(a[0]*a[i]*a[j]*g(a[3]*r) for a in atoms)
    return (k(1,1,window.a), k(2,2,window.b), k(1,2,window.b),
            k(1,1,window.c), k(1,2,window.c))


def tests():
    rng=Random(1701)
    for a,b,c in [(1,2,4),(.02,.3,.5),(.1,.2,3),(1.2,1.3,1.31)]:
        w=Window(a,b,c)
        for q in (-1.,-.991,-.7,-.02,0.,.25,.67,.95,.991,1.):
            U,V=1.01,2.4
            P=sqrt(U)*sqrt(V)*q
            for upper in (False,True):
                atoms=[(p, sqrt(U/g(a*t)), sign*sqrt(V/g(b*t)),t)
                       for p,sign,t in w.extremizer(q,upper)]
                u,v,h,d,z=read(w,atoms)
                assert all(isclose(x,y,rel_tol=1.e-10,abs_tol=1.e-12)
                           for x,y in [(u,U),(v,V),(h,P),(z,w.bounds(U,V,P)[1+upper])])
                if q>=w.x0 and not upper:
                    assert isclose(d,w.bounds(U,V,P)[0],rel_tol=1.e-10)
        for _ in range(150):
            atoms=[(rng.random(),rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(0,2/b))
                    for __ in range(6)]
            u,v,p,d,z=read(w,atoms)
            floor,low,high=w.bounds(u,v,p)
            assert floor<=d+1.e-12 and low-1.e-12<=z<=high+1.e-12


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radii",nargs=3,type=float,default=[1.,2.,4.])
    parser.add_argument("--data",nargs=3,type=float,default=[1.01,1.01,.99],
                        help="K11(a), K22(b), K12(b)")
    args=parser.parse_args()
    tests()
    U,V,P=args.data
    if not (U>0 and V>0 and all(map(isfinite,args.data))):
        parser.error("require positive finite U, V and finite P")
    window=Window(*args.radii)
    d,l,h=window.bounds(U,V,P)
    print("Attainment tests and 600 signed multimode checks passed.")
    print("Tangency x and slope",window.x0,window.slope)
    print(f"K11(c) >= {d:.10f}")
    print(f"{l:.10f} <= K12(c) <= {h:.10f}")
    q=min(1.,max(-1.,P/(sqrt(U)*sqrt(V))))
    for upper in (False,True):
        print(("Upper" if upper else "Lower")+" mixed extremizer (weight, sign, inverse length)",
              window.extremizer(q,upper))
