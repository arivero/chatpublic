"""Bounds for a common down-Higgs direction. Python 3.10+ and SymPy.
All input decimals are frozen. No numerical SVD enters the certificate.
"""
from functools import lru_cache
from itertools import product
from math import lcm
import sympy as sp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
Q=sp.Rational
I=sp.I
C=Q("0.00264831")
H=list(map(Q,["0.02702","0.005504","0.007902"]))
Q0=list(map(Q,["0.35414","0.69705","0.93231"]))
U0=list(map(Q,["0.06750","0.23938","0.20335"]))


def z(a,b):
    return Q(a)+I*Q(b)


def hermitian(diag,upper):
    m=sp.diag(*map(Q,diag))
    for (i,j),v in zip(((0,1),(0,2),(1,2)),upper):
        m[i,j]=v
        m[j,i]=v.conjugate()
    return m


# Chervonyi and Ruehle, arXiv:2612.12480v1, rounded Table 8.
KD=hermitian([".001607",".01352",".01888"],
             [z("-.00147","-.00033"),z(".00160","-.00093"),z(".00352","-.00333")])
KL=hermitian([".001424",".008980",".02135"],
             [z("-.00158","-.00094"),z(".00034",".00001"),z("-.00019",".00130")])
ID=sp.Matrix([
    [z(".08131",".09238"),z("-.03570",".17821"),z("-.12206",".64078")],
    [z("-.00153","-.00495"),z(".00451","-.01540"),z(".01193","-.01497")],
    [z("-.01754","-.04302"),z(".06706","-.10314"),z(".07874","-.15010")]])
IE=sp.Matrix([
    [z("-.06910","-.03880"),z(".16705",".02975"),z("-.30873",".15163")],
    [z("-.00268","-.00849"),z(".03492",".00748"),z("-.09049",".02046")],
    [z("-.00075","-.01128"),z(".05193",".02783"),z("-.14265","-.02340")]]).T
# AHS Table 6, 3 TeV supersymmetric matching. Ascending orders.
TARGET=(("5.2","103","6000"),("2.1128","445.15","7889"))


def indices(a):
    return [i for i in range(3) if a & (1<<i)]


def coeffs(m,k):
    # Subset order 0,1,2,12,3,13,23,123. Nonempty minors are positive.
    result=[]
    for a in range(8):
        s=indices(a)
        det=sp.simplify(m.extract(s,s).det())
        val=det*sp.prod(C**2/(H[i]*k[i]) for i in s)
        assert val.is_Rational and val>0
        result.append(val)
    return result


@lru_cache(None)
def grams():
    assert KD.is_positive_definite and KL.is_positive_definite
    return (coeffs(ID*KD.T.inv()*ID.H,Q0),coeffs(IE.H*KL.inv()*IE,U0))


def polynomials(delta,both):
    """For each p(lambda), choose sign so feasibility means nonnegative."""
    power=2 if both else 1
    for target,co in zip(TARGET,grams()):
        lams=[901*(Q(t)/10**6)**2 for t in target]
        low=[a*(1-delta)**power for a in lams]
        high=[a*(1+delta)**power for a in lams]
        assert all(high[j]<low[j+1] for j in (0,1))
        if target==TARGET[1]:
            assert all(32*co[1<<i]>sum(high) for i in range(3))
        for j in (2,1,0):
            for side,e in enumerate((low[j],high[j])):
                row=[(-1)**(1+j+side+len(indices(i)))*v*e**(3-len(indices(i)))
                     for i,v in enumerate(co)]
                den=lcm(*(int(v.q) for v in row))
                yield tuple(int(den*v) for v in row)


def value(p,t,den):
    a,b,c=t
    return (p[0]*den**3+(a*p[1]+b*p[2]+c*p[4])*den**2
            +(a*b*p[3]+a*c*p[5]+b*c*p[6])*den+a*b*c*p[7])


GRID=2**58
CORNERS=tuple(product((0,1), repeat=3))


def contract(lo,hi,rows,unit):
    """Intersect the necessary half-spaces from affine interpolation."""
    for _ in range(20):
        prev=sum(hi)-sum(lo)
        if unit:
            for i in range(3):
                lo[i]=max(lo[i],GRID-sum(hi)+hi[i])
                hi[i]=min(hi[i],GRID-sum(lo)+lo[i])
                if lo[i]>hi[i]:
                    return False
        for p in rows:
            vals=[value(p,tuple(hi[i] if z[i] else lo[i] for i in range(3)),GRID)
                  for z in CORNERS]
            if max(vals)<0:
                return False
            if min(vals)>=0:
                continue
            # At any fixed coordinate, the polynomial cannot exceed the
            # line joining the two face maxima on the original box.
            for i in range(3):
                a=max(v for z,v in zip(CORNERS,vals) if z[i]==0)
                b=max(v for z,v in zip(CORNERS,vals) if z[i]==1)
                width=hi[i]-lo[i]
                if a<0:
                    lo[i]+=(-a)*width//(b-a)
                if b<0:
                    hi[i]-=(-b)*width//(a-b)
        if sum(hi)-sum(lo) >= prev*9//10:
            break
    return True


def exclude(delta,both,unit):
    tests=list(polynomials(Q(delta),both))
    stack=[([0]*3,[(1 if unit else 32)*GRID]*3)]
    visits=0
    while stack:
        lo,hi=stack.pop()
        visits+=1
        if not contract(lo,hi,tests,unit):
            continue
        i=max(range(3),key=lambda j: hi[j]-lo[j])
        middle=(lo[i]+hi[i])//2
        if middle<=lo[i] or visits>100000:
            raise RuntimeError(("unresolved",visits,lo,hi))
        high=hi.copy()
        high[i]=middle
        low=lo.copy()
        low[i]=middle
        stack.extend([(lo,high),(low,hi)])
    return visits


# Two allowed metrics for one sector if both is True, one otherwise.
CASES=[
    (False,True,".47916793",".47916794",[".8751197023122357",".1238188385775859",".0010614591101784"]),
    (True,True,".27825460",".27825461",[".8752484075148403",".1235765861335426",".0011750063516171"]),
    (False,False,".40820930",".40820931",[".9937787480212926",".3430473649597552",".0009975719322594"]),
    (True,False,".21339944",".21339945",["1.0390347584846487",".3586695093947787",".0010430006817614"])]


def main():
    for both,unit,low,high,witness in CASES:
        t=tuple(map(Q,witness))
        assert min(t)>0 and (not unit or sum(t)==1)
        assert all(value(p,t,1)>0 for p in polynomials(Q(high),both))
        visits=exclude(low,both,unit)
        print("both",both,"unit",unit,low,high,"boxes",visits,flush=True)


if __name__=="__main__":
    main()
