"""Exact arithmetic checks for the projective fibre and signature obstruction."""
from fractions import Fraction as F
from itertools import product


def pairing(x,y,p=3,q=2):
    return F(x[0]*y[1]+x[1]*y[0],p)-F(q*x[1]*y[1],p*p)


def checks():
    # Coordinates are evaluations on the Thom lifts of h,u.
    # The character of the linking form uses the negative inverse.
    a=(0,1)  # h^2
    z=(2,1)  # (-h-u)^2
    assert (-pairing(a,a))%1==F(2,9)
    assert (-pairing(z,z))%1==F(8,9)
    assert (16*(-pairing(z,z))+pairing(a,a))%1==0
    assert pairing((12,12),(12,12))==64
    assert pairing((12,12),z)==F(28,3)
    # P = p_1(E') + p_1(CP^2). Test both orientation choices.
    squares={x*x%7 for x in range(7)}
    forbidden={(576*s-405)%7 for s in (-1,1)}
    assert squares=={0,1,2,4} and forbidden=={3,6}
    assert not (squares & forbidden)
    assert all((p*p-576*s+405)%7 for p in range(63) for s in (-1,1))
    # Compare every generic formula near the chosen example.
    for p,q in product(range(1,12),repeat=2):
        v=(2*p*q,3+p*p)
        assert pairing(v,v,p,q)==F(3*q*(p*p-1)*(p*p+3),p*p)
    m={0:1,2:3,-3:2,-4:3,1:6,6:1}
    assert sum(m.values())==16 and sum(k*v for k,v in m.items())==0
    for q in m:
        for j in range(q%2,15,2):
            for twice in range(-j,j+1,2):
                thrice_charge=F(3*twice+q,2)
                assert thrice_charge.denominator==1 and (thrice_charge+q)%3==0
    print('Linking of generator squared',(-pairing(z,z))%1)
    print('Forbidden squares modulo seven',sorted(forbidden))


if __name__=='__main__':
    checks()


def anomaly_test():
    # Charge units q and 2m. t is the signed colour fundamental index.
    from collections import Counter
    labels = []
    for q in (1,-4,2,-3,6,0):
        n = round(F(q,3))
        t = q-3*n
        assert t in (-1,0,1)
        for twice in ([-1,1] if (2*n-q)%2 else [0]):
            labels.append((q,twice,t,3 if t else 1,F(2*n+1,2)))
    assert sum(d for _,_,_,d,_ in labels)==16
    assert sum(d*r for _,_,_,d,r in labels)==8
    assert sum(d*F(3*m+q,6)**2 for q,m,_,d,_ in labels)==F(16,3)
    counts=Counter()
    for N in product(range(7),range(4),range(4),range(3),range(2),range(2)):
        reps=dict(zip((1,-4,2,-3,6,0),N))
        def anomalies(both):
            a=[0]*9
            for q,m,t,d,_ in labels:
                u,v=(q,m) if both else (q+3*m,0)
                for k,term in enumerate((t,abs(t)*u,abs(t)*v,d*u,d*v,d*u**3,d*v**3,d*u*u*v,d*u*v*v)):
                    a[k]+=reps[q]*term
            return not any(a)
        if anomalies(True):
            counts['both']+=1
            assert len(set(N[:5]))==1
        if anomalies(False):
            counts['electric']+=1
    assert counts=={'both':4,'electric':16}
    print('Anomaly-free choices including empty and sterile variants', dict(counts))


if __name__=='__main__':
    anomaly_test()
