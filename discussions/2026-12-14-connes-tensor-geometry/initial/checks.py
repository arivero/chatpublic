"""Finite checks for pages 2, 3 and 6 of Connes_OpenAI.pdf.

Run with Python 3, NumPy and SymPy. The checks concern the group character
calculation and finite identities. They assume no implementations of the
OpenAI theorems and give no verification of those theorems.
"""
from itertools import permutations, product, combinations
import numpy as np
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
assert bad==0 and good>0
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
print('Adelic identity, 5000 tests, maximum absolute residual',maxerr)
assert maxerr<1e-12

# Matrix test. D is computed in two ways. The left bound uses the
# prime factors of the invariant factors, with |p|_p = 1/p.
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import smith_normal_form
from math import gcd, prod, log, sqrt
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
    examples+=1
print('Nonzero integral matrices checked',examples)
