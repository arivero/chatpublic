"""Exact checks for the secant, cubic kick and quartic response notes. Python 3 and SymPy."""
from sympy import I, Rational as R, Symbol, symbols, expand, diff, integrate, simplify, summation
from sympy import Function, cos, trigsimp


def zero(expr):
    assert simplify(expand(expr)) == 0, expr


def chords():
    x,y,z,q,v,h,b,d,lam = symbols('x y z q v h b d lambda', real=True)
    j=Symbol('j',integer=True)
    n=Symbol('n',integer=True,positive=True)
    mid=q+h*v*((j+R(1,2))/n-R(1,2))
    phase=summation(lam*mid**2*v/n,(j,0,n-1))
    exact=lam*((q+h*v/2)**3-(q-h*v/2)**3)/(3*h)
    zero(phase-exact+lam*h**2*v**3/(12*n**2))
    edge=lambda a,b: phase.subs({q:(a+b)/2,v:(a-b)/h})
    zero(edge(x+2*d,x+d)+edge(x+d,x)+edge(x,x+2*d)-lam*d**3/(2*h*n**2))
    t=Symbol('t',real=True)
    # g=1/(2 cos t), Phi=pi-3t at the limiting three-point determinant.
    assert trigsimp(8*cos(t)**3-6*cos(t)-2*cos(3*t),method="fu")==0
    # Coherent state with positive circulation b. Chord covariance is b*h/2.
    X,Y,vx,vy=symbols('X Y vx vy',real=True)
    left=X-h*vx/2-I*(Y-h*vy/2)
    right=X+h*vx/2+I*(Y+h*vy/2)
    zero((b*left*right/(2*h)).expand().as_real_imag()[1]-b*(X*vy-Y*vx)/2)
    zero(summation(b*h*(vx**2+vy**2)/(4*n**2),(j,0,n-1))-b*h*(vx**2+vy**2)/(4*n))
    print("Subdivision, phase, determinant boundary and coherent-state coefficients passed")


def kicks():
    # Use differential operators on an arbitrary function rather than commuting symbols.
    x,h,a,lam=symbols('x h a lambda',real=True,nonzero=True)
    psi=Function('psi')(x)
    def action(mult,degree):
        f=psi
        for _ in range(degree):
            f=expand(-I*h*diff(f,x)+mult*f)
        return f
    def D(L):
        return (action(L*x*x,3)-action(-L*x*x,3))/(2*L)
    W=(action(a*x,4)+action(-a*x,4)-2*action(0,4)-2*(a*x)**4*psi)/(12*a*a)
    zero(D(lam)-3*W+h**2*psi/2-lam**2*x**6*psi)
    zero(6*W-R(2,3)*(4*D(lam)-D(2*lam))-h**2*psi)
    p=Symbol('p')
    zero(((p+lam*x*x)**3-(p-lam*x*x)**3)/(2*lam)-3*x*x*p*p-lam**2*x**6)
    print("Raw third and fourth moment identity on a general test function passed")


def bridges():
    u,h,T,m,c,w=symbols('u h T m c w',positive=True)
    def half_integral(f):
        return 2*integrate(f,(u,0,R(1,2)))
    first=12*half_integral((u/2)**2*u*(1-u))
    cubic=4*half_integral((u/2)**4)
    zero(first-R(9,160))
    zero(cubic-R(1,320))
    def chi(t):
        return t/(4*m)-w**2*t**3/(48*m)-first*c*h*t**4/m**3
    c3=-cubic*c*T**5/m**4
    for terms,den,omega in [([(2,1),(1,-2)],63,0), ([(4,1),(2,-10),(1,16)],504,w)]:
        residual=sum(weight*chi(b*T) for b,weight in terms).subs(w,omega)
        zero(T/(4*m)*residual-den*c3*h)
    print("Continuum Gaussian integrals and both action-scale cancellations passed")


def clocks():
    from sympy import asin, asinh, sqrt
    radius, ell, m, c, L = symbols("r ell m c L", positive=True)
    u=ell**2/radius**2
    for v, sign in ((-asin(ell/radius)/ell,-1),(-asinh(ell/radius)/ell,1)):
        k=1/sqrt(1+sign*u)
        zero(radius**2*diff(v,radius)-k)
        beta2=u if sign<0 else u/(1+u)
        ratio=1-beta2+radius*diff(k,radius)/k
        zero(ratio-(1-u-u/(1-u) if sign<0 else 1))
    kinetic=sqrt(m*m*c**4+c*c*L**2/radius**2)
    outward=-diff(kinetic,radius)
    zero(radius*diff(outward,radius)/outward+3-(c*L/(radius*kinetic))**2)
    cutoff=(3-sqrt(5))/2
    zero(1-cutoff-cutoff/(1-cutoff))
    print("Both relativistic potentials and radial stability threshold passed")


if __name__=="__main__":
    chords()
    kicks()
    bridges()
    clocks()
