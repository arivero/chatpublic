"""Reproduce the two axion contractions and the balanced-lift counts.
Python 3.10+ and SymPy. All roots and fluxes are stored doubled.
Orbifold chiral weights are in units of 1/6.
"""
from collections import Counter, defaultdict
from itertools import product, combinations, combinations_with_replacement
from math import gcd, lcm
import sympy as sp

S = [(2,2,-2,2,2,0,2,2, 5,0,2,0,-3,-2,2,-2),
     (-2,2,0,0,0,0,2,0, -2,2,2,0,2,-2,2,0),
     (0,0,2,0,0,2,0,2, -2,0,0,2,-2,2,2,-2)]
Y = (1,)*16


def add(*a):
    return tuple(map(sum, zip(*a)))


def dot(a,b):
    return sum(u*v for u,v in zip(a,b,strict=True))


def times(x,a):
    return tuple(x*u for u in a)


def e8(z):
    return sum(z)%4 == 0 and len(set(x%2 for x in z)) == 1


def roots():
    def single():
        for i,j in combinations(range(8),2):
            for r,t in product((-2,2),repeat=2):
                a=[0]*8
                a[i],a[j]=r,t
                yield tuple(a)
        for a in product((-1,1),repeat=8):
            if sum(a)%4==0:
                yield a
    for s in single():
        yield s+(0,)*8
        yield (0,)*8+s


def minima(s):
    out=[]
    for p in (0,1):
        choices=[[v for v in range(-6,7) if (v-2*z)%6==3*p] for z in s]
        for x in product(*choices):
            n=dot(x,x)
            if n<=48 and (sum(x)-2*sum(s))%12==0:
                out.append((n,x))
    m=min(n for n,x in out)
    return sorted(x for n,x in out if n==m)


ROOTS=list(roots())
R=[r for r in ROOTS if all(dot(r,a)%6==0 for a in S)]
BASE=[r for r in R if r < (0,)*16]


def orbifold():
    assert len(ROOTS)==480 and len(R)==12
    assert sp.Matrix(BASE)*sp.Matrix(BASE).T==8*sp.eye(6)
    assert all(sum(r)==0 for r in BASE)
    assert sp.Matrix(S)*sp.Matrix(S).T==sp.diag(78,36,36)
    assert all(e8(times(2,r[:8])) and e8(times(2,r[8:])) for r in S)
    for k in product(range(3),repeat=3):
        if any(k):
            assert any(v%3 for v in add(*(times(a,b) for a,b in zip(k,S))))
    untw=[times(3,r) for r in ROOTS if [dot(r,a)%6 for a in S]==[2,0,0]]
    assert len(untw)==18
    groups=[untw]
    C={}
    for i,j in product(range(3),repeat=2):
        s=add(S[0],times(i,S[1]),times(j,S[2]))
        g=[a+b for a,b in product(minima(s[:8]), minima(s[8:]))]
        assert len(g)==9 and all(dot(z,z)==48 for z in g)
        groups.append(g)
        c=sorted(w for w in g if sum(w)==0)
        assert len(c)==(9 if i==1 else 3)
        for w in c:
            assert dot(w[:8],w[:8])==4*(4+2*i)
            assert sum(w[:8])==8*(1-i)
            assert all(dot(w,r)==0 for r in R)
        C[i,j]=c
    single=sum(groups,[])
    weights=single*3
    assert Counter(map(sum,weights))=={0:153,12:144}
    assert add(*weights)==times(108,Y)
    for i,j,k in combinations_with_replacement(range(16),3):
        assert sum(p[i]*p[j]*p[k] for p in weights)==324*((i==j)+(j==k)+(i==k))
    neutral=[p for p in single if sum(p)==0]
    assert len(neutral)==51 and all(dot(p,r)==0 for r in BASE for p in neutral)
    pairs=[]
    for g in groups:
        for p in g:
            if sum(p)==0:
                continue
            idx=[r for r in BASE if dot(r,p)]
            assert len(idx)==1 and abs(dot(idx[0],p))==12
            sign=1 if dot(idx[0],p)>0 else -1
            q=add(p,times(-3*sign,idx[0]))
            assert q in g
            if sign>0:
                pairs.append(add(p,q))
    assert len(pairs)==24
    # Search for a pure Y/2 charge using two bilinears and two singlets.
    def sums(rows):
        return {add(a,b):(a,b) for a,b in combinations_with_replacement(rows,2)}
    bb,nn=sums(pairs),sums(neutral)
    key=next(u for u in bb if add(times(3,Y),times(-1,u)) in nn)
    witness=bb[key]+nn[add(times(3,Y),times(-1,key))]
    assert add(*witness)==times(3,Y)
    print("Bilinears and singlets in sixths for pure Y/2", witness)
    return C


def universal(w):
    # Return 12 times the characteristic-class functional in Euclidean coordinates.
    return tuple((1 if j<8 else -1)*sum((1-i)*x[j] for i,x in w) for j in range(16))


def smooth(w):
    assert len(w)==27 and not any(add(*(x for i,x in w)))
    assert all(dot(x,x)==48 and not sum(x) for i,x in w)
    assert [r for r in ROOTS if all(dot(r,x)==0 for i,x in w)]==R
    a=universal(w)
    assert dot(a,Y)==288
    spectrum=Counter()
    for r in ROOTS:
        ls=[dot(r,x)//4 for _,x in w]
        assert all(dot(r,x)%4==0 for _,x in w) and max(map(abs,ls))<=3
        phase=tuple(dot(r,s)%6 for s in S)
        h=3*int(phase==(2,0,0))+ls.count(-3)
        opposite=3*int(phase==(4,0,0))+ls.count(3)
        assert 18*(h-opposite)==-sum(t**3 for t in ls)
        if h:
            spectrum[r]=h
    assert sum(spectrum.values())==234
    assert add(*(times(n,r) for r,n in spectrum.items()))==times(2,a)
    assert Counter(sum(r)//2 for r in spectrum.elements())=={0:90,2:144}
    full=sp.Matrix([x for _,x in w]+[a])
    print("Internal rank, full rank, universal(Y)",full[:-1,:].rank(),full.rank(),sum(a)//12)
    return spectrum


def primitive(v):
    den=lcm(*(x.q for x in v))
    row=tuple(int(x*den) for x in v)
    row=times(sp.Rational(1,gcd(*row)),row)
    for c in (1,2,4):
        p=tuple(int(x*c) for x in row)
        if e8(p[:8]) and e8(p[8:]):
            return p
    raise AssertionError("no lattice multiple")


def fixed_k(c):
    # Each choice uses the same lift at all three values of k.
    middle=defaultdict(list)
    for b in product(*(a for (i,j),a in c.items() if i==1)):
        middle[times(-1,add(*b))].append(b)
    ranks,levels=Counter(),Counter()
    picked=None
    for a in product(*(a for (i,j),a in c.items() if i!=1)):
        for b in middle.get(add(*a),[]):
            s=a[:3]+b+a[3:]
            v=[(t//3,x) for t,x in enumerate(s)]*3
            u=universal(v)
            assert dot(u,Y)==288 and not any(add(*s))
            kernel=sp.Matrix(list(s)+BASE+[u]).nullspace()
            ranks[9-len(kernel)]+=1
            if len(kernel)!=1:
                continue
            g=primitive(kernel[0])
            assert dot(g,g)%2==0 and gcd(*(dot(g,r)//4 for r in ROOTS))==1
            levels[dot(g,g)//2]+=1
            if [r.index(x) for r,x in zip(c.values(),s)]==[0,0,1,2,3,8,1,2,0]:
                picked=v,g
    assert ranks=={4:3,5:54,6:276,7:459,8:108}
    assert levels=={16:36,24:36,72:36}
    print("Internal ranks",sorted(ranks.items()),"unique U(1) levels",sorted(levels.items()))
    return picked


def k3():
    q=(2,)*6+(-1,)*9+(-3,)
    r=(3,)*6+(-5,)*9+(27,)
    assert sum(q)==sum(r)==dot(q,r)==0
    assert dot(q,q)==42 and dot(r,r)==1008
    for t in (q,r):
        assert all((t[i]-t[0])%1==0 for i in range(16))
    assert sum(r)%4==0 and len(set(x%2 for x in r))==1
    assert len(set(z%7 for z in q))==3
    # Lattice of constant-block cocharacters in the zero-sum subspace.
    assert abs(sp.Matrix([[3,-2],[4,-5]]).det())==7
    a=(q[0]+q[6],(r[0]+r[6])//2)
    b=(-q[0]-q[-1],(-r[0]-r[-1])//2)
    assert a==(1,-1) and b==(1,-15)
    z=sp.Matrix([a,b])
    mat=z*sp.diag(6,1)*z.T
    assert mat==sp.Matrix([[7,21],[21,231]]) and mat[1,1]==33*mat[0,0]
    print("K3 residue matrix in units g_*^2/(2*252)",mat)


if __name__=="__main__":
    c=orbifold()
    w=[]
    for (i,j),a in c.items():
        triple=a if i!=1 else next(t for t in combinations(a,3) if not any(add(*t)))
        w.extend((i,v) for v in triple)
    smooth(w)
    v,g=fixed_k(c)
    spec=smooth(v)
    print("Doubled generator",g)
    print("Weights by (charge,Y)",sorted(Counter((dot(g,z)//4,sum(z)//2)
                                                    for z in spec.elements()).items()))
    k3()
