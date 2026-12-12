"""Independent finite calculations for the retrospective. No ensemble is generated.
Run python3 tests.py with SymPy and mpmath. Angles are dimensionless.
"""
from itertools import permutations
import sympy as sp
from mpmath import mp

mp.dps = 45
r = mp.mpf

def equal(x, y):
    assert mp.almosteq(x,y,abs_eps=r("1e-32"),rel_eps=r('1e-32')), (x,y)

def pair(A,B):
    # Ordered slots (i,j);k, with first two slots symmetric.
    def elem(i,j,k):
        if sum(int(n)<2 for n in (i,j,k))!=1:
            return 0
        if k<2:
            return A[k][i-2,j-2]
        if j<2:
            i,j=j,i
        return B[i][j-2,k-2]
    return sp.Matrix(25,5,lambda n,k:elem(n//5,n%5,k))

def sym(T):
    return sp.Matrix(25,5,lambda n,k:sum(T[5*i+j,h] for i,j,h in
                         permutations([n//5,n%5,k]))/6)

def norm2(T):
    return sp.simplify(sp.trace(T.H*T))

def flavour():
    E=sp.eye(3)
    unit=lambda i,j:E[:,i]*E[:,j].T
    omega=(-1+sp.I*sp.sqrt(3))/2
    P=[E,sp.diag(1,omega,sp.conjugate(omega))]
    Z=pair([m/2 for m in P],[m/2 for m in P])
    assert sym(Z)==Z
    three_quarters=sp.Rational(3,4)
    assert (Z.H*Z).applyfunc(sp.simplify)==sp.diag(three_quarters,three_quarters,1,1,1)
    A=[unit(0,0),unit(1,1)]
    C=[unit(1,2)-unit(2,1), unit(2,0)-unit(0,2)]
    B=[(c-a)/2 for a,c in zip(A,C)]
    Y=pair(A,B)
    assert sym(Y)==sp.zeros(25,5)
    assert Y.H*Y==sp.eye(5)
    assert sum(norm2(b-b.T) for b in B)/4==1
    assert sum(norm2(b+b.T) for b in B)/4==sp.Rational(1,2)
    T=pair([m/sp.sqrt(3) for m in P],[m/2 for m in P])
    assert (T.H*T).applyfunc(sp.simplify)==sp.eye(5)
    bound=(7-4*sp.sqrt(3))/15
    assert sp.simplify(norm2(T-sym(T))/norm2(T)-bound)==0
    a,d=sp.symbols('gA gD',real=True)
    U=-4*d-3*a
    D=d+2*a
    assert sp.expand(U+4*D-5*a)==0
    assert sp.expand((2*U**2+3*D**2)/5-7*(d+6*a/7)**2-6*a*a/7)==0
    assert sum([3,3,-2,-2,-2])==0
    print("35 optimal squared singular values: .75 .75 1 1 1")
    print("40 squared singular values: 1 1 1 1 1; mixing floor",float(bound))
    print("Slope floor for five equal column norms / |gA|",float(sp.sqrt(sp.Rational(6,7))))

def flux():
    # Bulk SU(3) tension from arXiv:2402.03096, eq. 3.6. A conditional proxy.
    s2,ds2=r('-.0258'),r('.0014')
    observed = -18*s2
    def cell(theta,p):
        a,b,c=[1-p+p*mp.cos((theta+2*j*mp.pi)/3) for j in (0,-1,1)]
        return mp.log(a/mp.sqrt(b*c))/(-mp.log(1-3*p/2))
    def curvature(p):
        return -9*mp.diff(lambda t:cell(t,p),0,2)
    p=mp.findroot(lambda x:curvature(x)-observed,(r('.30'),r('.38')))
    equal(cell(0,p),1)
    equal(curvature(p),observed)
    alt=mp.diff(lambda t:cell(t,p),0,4)/24
    mix=observed/(24*3**4)
    assert 0<p<r('.5') and mix>0>alt
    print("SU(3) bulk curvature proxy",observed,"+/-",18*ds2)
    print("Finite step p, s4(cell), s4(flat + minimal):",*[float(x) for x in (p,alt,mix)])
    eta=r('.2083')*14
    print("Illustrative imaginary-angle ratios, ordinary finite-a tension vs pure gas floor",
          float(r('.01770')/r('.014104')),float(mp.cosh(eta/3)))

def loop():
    # Baker, Cox & Volkas, arXiv:2103.13401, eq. 7 for Q_S=+1.
    def moment(a,b,n):
        return mp.quad(lambda t:t**n*(1-t)/((1-t+a*t)*(1-t+b*t)),[0,1])
    def R(a,b):
        return 2*moment(a,b,2)/moment(a,b,0)
    def f(x):
        return x*mp.log(x)/(1-x)
    def g(x):
        return ((3*x-1)/(1-x)**2+2*x*x*mp.log(x)/(1-x)**3
                +2*(1/(1-x)+x*mp.log(x)/(1-x)**2))
    for a,b in [(r('1.2'),r('2.7')),(r('.8'),r('4')),(r('2.4'),r('2.6'))]:
        equal(R(a,b),(g(a)-g(b))/(f(a)-f(b)))
        equal(moment(a,b,0),(f(a)-f(b))/(b-a))
    equal(R(1,1),r(1)/3)
    def A(z):
        return 2*z*moment(2*(1-z),2*(1+z),0)
    mu,tau=r('105.6583755'),r('1776.93')
    cap=A(r('.5'))*mu/tau
    z=mp.findroot(lambda x:A(x)-cap,r('.031'))
    print("Common loop example z_mu ceiling, charged mass ratio ceiling, R_mu limits",
          *[float(x) for x in (z,mp.sqrt((1+z)/(1-z)),R(2,2),R(2*(1-z),2*(1+z)))])
    assert r('.03138')<z<r('.03139')

if __name__=="__main__":
    flavour()
    flux()
    loop()
