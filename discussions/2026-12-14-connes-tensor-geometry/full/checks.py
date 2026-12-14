"""Reproducible finite checks for the three Connes papers.

Run with Python 3, NumPy and SymPy. The checks are examples of the local
identities. They do not assume implementations of external manuscript results,
test probability laws on all tensors, or substitute for mathematical proofs.
"""
from itertools import permutations, product, combinations
from math import gcd, prod, log, sqrt, factorial, comb, exp, isclose
from fractions import Fraction
import numpy as np
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import smith_normal_form

# I. Enumerate multiplicity vectors. Check both estimates for their maximum.
def compositions(total, size):
    if size == 1:
        yield (total,)
        return
    for i in range(total+1):
        for suffix in compositions(total-i, size-1):
            yield (i,)+suffix

count=0
for n, m, t in product((1,2,5,9,16),(2,3,4),(.1,1/3,2/3,1.)):
    N=comb(n+m-1,m-1)
    weights=np.log(np.array([1.,1.7,2.1,4.][:m]))
    candidate=t*np.logaddexp.reduce(weights/t)
    bounds=[]
    for nu in compositions(n,m):
        c=factorial(n)//prod(factorial(k) for k in nu)
        H=-sum((j/n)*log(j/n) for j in nu if j)
        assert n*H-log(N)-1.e-11 <= log(c) <= n*H+1.e-11
        bounds.append(t*log(c)+weights@nu)
        count+=1
    assert len(bounds)==N
    assert max(bounds)-1.e-11<=n*candidate<=max(bounds)+t*log(N)+1.e-11
print('I: tested multiplicity vectors',count)

# I. Integrate the support function on a regular angular grid.
triangle=np.array([[0,0],[1,0],[.5,sqrt(3)/2]])
theta=np.arange(36000)*(2*np.pi/36000)
u=np.vstack([np.cos(theta),np.sin(theta)])
def width(points):
    return np.pi*np.mean(np.max(np.array(points)@u,axis=0))
assert abs(width(triangle)-1.5)<2.e-8
assert abs(width(triangle[:2])-1)<2.e-8
assert abs(width(triangle)-width(np.vstack([triangle,[.5,.1]])))<1.e-11
assert width(np.vstack([triangle,[.5,-.1]]))>width(triangle)
print('I: numerical edge and triangle widths',width(triangle[:2]),width(triangle))

# II. Work on the finite abelian quotient of the congruence group.
# Vertex labels start at zero. The oriented adjacency matrix C encodes
# the cocycle, and C-C.T gives its commutator on the abelian quotient.
E={(0,1),(0,2),(1,2),(1,3),(2,4),(2,5)}
n=6
edges=lambda p:{tuple(sorted((p[i],p[j]))) for i,j in E}
aut=[p for p in permutations(range(n)) if edges(p)==E]
assert len(aut)==2 and all(p[:3]==(0,1,2) for p in aut)
for prime in (3,7,11,19):
    assert not any(a*b%prime==a*c%prime==b*c%prime==prime-1 for a,b,c in product(range(1,prime), repeat=3))
p=3
C=np.zeros((n,n),dtype=int)
for i,j in E:C[i,j]=1
A=C-C.T
tests=0;bad=0;good=0
for perm in aut:
    for s in product((1,-1),repeat=n):
        m=np.eye(n,dtype=int)[:,perm]*np.array(s)
        val=m.T@A@m
        tests+=1
        good+=int(not np.any((val-A)%p))
        bad+=int(not np.any((val+A)%p))
assert bad==0 and good==4
K=np.array([v for v in product(range(3),repeat=n) if not v[1] and not v[2]],dtype=int)
assert len(K)==81 and np.all(K@C@K.T==0) and p**n==9*len(K)
print('p=3, graph symmetries, actions, preservers, reversal count, index',len(aut),tests,good,bad,p**n//len(K))
# The final two places carry the archimedean shift. These synthetic
# local prices need only satisfy the two scalar log-sum identities.
rng=np.random.default_rng(216)
maxerr=0.
for _ in range(5000):
    m=int(rng.integers(2,12))
    w,l=rng.uniform(0.3,4,2); h=rng.normal(size=m)
    P=rng.normal(size=(4,m))
    n=np.array([0.25,0.75,0.2,0.8])
    a=np.array([w,w,w+l/2,w+l/2])
    def soft(x,t):return t*np.logaddexp.reduce(x/t)
    H=soft(h,w); R=np.array([soft(x,t) for x,t in zip(P,a)])
    mu=np.exp((h-H)/w); q=np.exp((P-R[:,None])/a[:,None])
    D=(np.log(mu/q)*mu).sum(axis=1)
    left=n@(R-H)
    right=n@(P-h)@mu-l/2*(mu@np.log(mu))+n@(a*D)
    maxerr=max(maxerr,abs(right-left))
    assert min(D)>-1e-11
    assert np.all(D+1.e-11>=0.5*np.sum(np.abs(q-mu),axis=1)**2)
print('Adelic identity, 5000 tests, maximum absolute residual',maxerr)
assert maxerr<1e-12

# Matrix test. D is computed in two ways. The left bound uses the
# prime factors of the invariant factors, with |p|_p = 1/p.
examples=0
for _ in range(160):
    m,k,inner=(int(z) for z in rng.integers(1,6,3))
    X=rng.integers(-4,5,(m,inner))@rng.integers(-4,5,(inner,k))
    M=Matrix(X)
    r=M.rank()
    if not r:
        continue
    D=gcd(*(abs(int(M.extract(I,J).det())) for I in combinations(range(m),r)
                                           for J in combinations(range(k),r)))
    d=[abs(int(v)) for v in smith_normal_form(M,domain=ZZ).diagonal() if v]
    assert len(d)==r and prod(d)==D
    lam,w=rng.uniform(0.5,2,2)
    left=0.
    for p in factorint(D):
        vals=np.array([factorint(v).get(p,0) for v in d],dtype=float)
        left+=w*(log(r)-np.logaddexp.reduce(-log(int(p))*vals*lam/w))
    middle=lam/r*log(D)
    right=lam*log(np.linalg.norm(X,'fro')/sqrt(r))
    assert -1e-10<=left<=middle+1e-10 and middle<=right+1e-10
    # III. Test the derivative from Smith entries against the ideal of minors.
    for prime in (2,3,5,7):
        ords=[int(factorint(v).get(prime,0)) for v in d]
        assert sum(ords)==int(factorint(D).get(prime,0))
        derivative=-log(prime)*sum(ords)*lam/w
        coeffs=np.array([-log(prime)*order*lam/w for order in ords])
        step=1.e-6
        numeric=np.sum(np.sinh(step*coeffs))/step
        assert isclose(numeric,derivative,rel_tol=1.e-8,abs_tol=1.e-10)
    examples+=1
print('Nonzero integral matrices checked',examples)


# III. A finite check of the coupled exterior-algebra identity on all degrees.
def exterior_create(i, subset):
    if i in subset:
        return 0,None
    return (-1)**sum(j<i for j in subset),tuple(sorted(subset+(i,)))

def exterior_contract(i, subset):
    if i not in subset:
        return 0,None
    return (-1)**subset.index(i),tuple(j for j in subset if j!=i)

def apply_pair(left, i, right, j, subset, target):
    a,U=right(j,subset)
    if a==0:
        return
    b,V=left(i,U)
    if b:
        target[V]=target.get(V,0)+a*b

checks=0
for dim in range(1,8):
    for k in range(dim+1):
        for U in combinations(range(dim),k):
            for i,j in product(range(dim),repeat=2):
                out={}
                apply_pair(exterior_contract,j,exterior_create,i,U,out)
                apply_pair(exterior_create,i,exterior_contract,j,U,out)
                assert {k:v for k,v in out.items() if v}==({U:1} if i==j else {})
                checks+=1
print('III: exterior anticommutator evaluations',checks)

# III. Integer Smith relations, prime separation and a nonzero pure square.
primes=(2,3,5,7,11,13,17,19)
for p,q in combinations(primes,2):
    S=smith_normal_form(Matrix.diag(p,q),domain=ZZ)
    assert list(map(abs,S.diagonal()))==[1,p*q]
    def pi(q,place,s):
        return Fraction(q, q**s if q==place else 1)-q
    for r,s in product(primes,(1,2,3)):
        assert pi(p,r,s)*pi(q,r,s)==0
        assert (pi(p,r,s)**2!=0)==(p==r)
print('III: distinct-prime Smith relations',comb(len(primes),2))

# III. Newton recurrence from local ghosts at lambda/w = 1.
from sympy import symbols, expand, Rational
z=symbols('z')
for p,ords in product((2,3,5),[(0,1,1),(0,1,2,4),(1,3),(2,2)]):
    alphas=[Rational(1,p**m) for m in ords]
    ghosts=[sum(a**n for a in alphas) for n in range(1,len(alphas)+1)]
    b=[1]
    for j in range(1,len(alphas)+1):
        b.append(-sum(b[j-m]*ghosts[m-1] for m in range(1,j+1))/j)
    assert expand(prod(1-a*z for a in alphas))==sum(v*z**i for i,v in enumerate(b))
print('III: local Witt polynomial reconstructions',12)

# III. Fractional powers and the Laplace obstruction.
t=Fraction(2,3)
assert t*(t-1)/2==Fraction(-1,9)
assert (1+2*Fraction(-1,2))==0 and t.denominator>1
x=Fraction(1,3)
assert (x+x**3)-2*x**2==x*(1-x)**2

# III. Test the residual decomposition at finite dilation and at the derivative.
# On diag(d_i) over Q the geometric weights are uniform. The determinant
# calculation, the archimedean log norm and the local character formula are
# evaluated independently.
err=0.
cases=0
for _ in range(300):
    m=int(rng.integers(2,7))
    diag=[int(i) for i in rng.integers(1,151,size=m)]
    primes=sorted(factorint(prod(diag)))
    arch=0.5*log(sum(i*i for i in diag))
    lam,w=rng.uniform(0.3,3,2)
    prob=np.array(diag,dtype=float)**2
    prob/=prob.sum()
    corr=lam/2*(log(m)+np.mean(np.log(1/(m*prob))))
    R_limit=lam*(arch-log(prod(diag))/m)
    assert abs(corr-R_limit)<1.e-11
    old_kl=float("inf")
    for scale in (.1,.8,1.,10.,100.):
        b=scale*w
        residual=lam*arch
        divergence=0.
        for r in primes:
            price=-lam*log(r)*np.array([factorint(d).get(r,0) for d in diag],dtype=float)
            log_terms=price/b
            log_sum=np.logaddexp.reduce(log_terms)
            log_q=log_terms-log_sum
            residual+=b*(log_sum-log(m))
            divergence+=b*(-log(m)-np.mean(log_q))
        assert -1.e-11<=divergence<=old_kl+1.e-10
        old_kl=divergence
        err=max(err,abs(residual-corr-divergence))
        cases+=1
assert err<1.e-10
print('III: tested scale and entropy identities',cases,'maximum absolute residual',err)
print('All finite checks passed.')

