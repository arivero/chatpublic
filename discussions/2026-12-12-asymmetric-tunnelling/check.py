"""Standard Python 3.10+. Compare parity gaps and verify the signed triangle."""
from decimal import Decimal as D, getcontext
from math import comb
from fractions import Fraction as F
import sys

def pascal(nmax=12):
    # Polynomials in z=delta*T for the two exponential coefficients,
    # after extracting (B/delta)^(n+m+1) and the mean exponential.
    from math import factorial
    import itertools
    data={}
    for n,m in itertools.product(range(nmax+1),repeat=2):
        a,b=[],[]
        for k in range(nmax+1):
            v=data.get((n,m-1),([0]*(nmax+1),)*2)
            u=data.get((n-1,m),([0]*(nmax+1),)*2)
            a.append(v[0][k]-u[0][k]+F(m==0 and k==n,factorial(k)))
            b.append(v[1][k]-u[1][k]-F(n==0 and k==m,factorial(k)))
            assert a[k]==(F((-1)**(n-k)*comb(n+m-k,m),factorial(k)) if k<=n else 0)
            assert b[k]==(F((-1)**(n+1)*comb(n+m-k,n),factorial(k)) if k<=m else 0)
        data[n,m]=a,b
    print(len(data),'exact polynomial pairs')

def three_states():
    # Test the secular equation and the short-time derivative for hbar = 1.
    getcontext().prec=60
    for d in map(D, ('0.1','1','13')):
        for b in map(D, ('0.05','0.3','2')):
            k=b/d
            root=(1+8*k*k).sqrt()
            shift=d*(root-1)/2
            assert abs(shift*(d+shift)-2*b*b)<D('1e-50')
            assert abs(k*(d+2*shift)/root-b)<D('1e-50')
            assert abs(k*(d+4*shift)/root-b)>D('1e-10')
    print('Nine three-state energy and derivative checks')

def propagate(w,e,y,v,x,h,steps,order):
    # Local Taylor coefficients of y''=(w^2 x^2(x^2-1)^2-2E)y.
    for _ in range(steps):
        p=[w*w*sum(c*comb(j,k)*(x**(j-k) if j>k else 1)
                   for j,c in [(2,1),(4,-2),(6,1)] if j>=k) for k in range(7)]
        p[0]-=2*e
        a=[y,v]
        for j in range(order-1):
            a.append(sum(p[k]*a[j-k] for k in range(min(j,6)+1))/((j+2)*(j+1)))
        y,v=a[-1],D(0)
        for t in reversed(a[:-1]):
            v,y=v*h+y,y*h+t
        x+=h
    return y,v

def gap(w,mesh=20,bound=32,order=160,prec=120):
    getcontext().prec=prec
    w=D(w)
    def wronskian(e,odd):
        a,b=propagate(w,e,D(odd==0),D(odd),D(0),D(1)/mesh,mesh*4//5,order)
        c,d=propagate(w,e,D(0),D(1),D(bound)/mesh,-D(1)/mesh,bound-mesh*4//5,order)
        return a*d-b*c
    def level(odd):
        x,y=w-3,w-1
        fx=wronskian(x,odd)
        for _ in range(25):
            fy=wronskian(y,odd)
            if abs(y-x)<D(10)**(8-prec) or not fy:return y
            x,y,fx=y,y-fy*(y-x)/(fy-fx),fy
        raise ArithmeticError(w)
    even,odd=level(0),level(1)
    assert w-4 < odd < even < w
    return even-odd

if __name__=='__main__':
    pascal()
    three_states()
    pi=D('3.1415926535897932384626433832795028841971693993751058209749445923078164')
    print('omega  gap  AL/gap  ST/gap  relative error after cubic term')
    for n in [30,50,110,210,400]:
        d=gap(n)
        if '--refine' in sys.argv:
            d2=gap(n,40,66,182,145)
            print('relative refinement change',format(abs(d2/d-1),'.3E'))
            assert abs(d2/d-1)<D('1e-10')
        w=D(n)
        z=1024*w*(-w/2).exp()/(3*pi)
        al=w*z/(4*((1+z).sqrt()+1))
        st=8*w*w*(w/pi).sqrt()*(-w/2).exp()
        corr=1-141/(16*w)-1671/(512*w**2)-834711/(8192*w**3)
        print(n,format(d,'.12E'),format(al/d,'.6f'),format(st/d,'.6f'),format(st*corr/d-1,'.6E'),flush=True)
