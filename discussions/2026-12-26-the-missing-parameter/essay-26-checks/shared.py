"""Shared-metric top bound for the eight calibrated inputs, using exact rationals."""
from functools import lru_cache
from math import isqrt
from fractions import Fraction as R
from six import (Q0,U0,H,C,grams,TARGET,polynomials,contract,GRID)

if not __debug__:
    raise RuntimeError("Run without -O")

def rat(v):
    return R(int(v.p),int(v.q))


def abs2(x,y):
    return R(x)**2+R(y)**2


def down(x):
    assert x>=0
    return R(isqrt(x.numerator*10**24//x.denominator),10**12)


def up(x):
    return down(x)+R(1,10**12)


# (row, column, Higgs metric, forward overlap, reverse overlap)
PAIRS=[
 (0,1,".554",("44.63120","-2.04231"),(".04469",".10865")),
 (0,2,".30622",("-7.77065","2.26615"),("1.56622","1.74537")),
 (1,2,".10290",(".56606","1.10164"),("-.56606","-1.10164"))]


@lru_cache(None)
def up_data(delta):
    vals=[]
    for i,j,h,x,y in PAIRS:
        vals.append((rat(C**2/(Q0[i]*U0[j]))*abs2(*x)/R(h),
                     rat(C**2/(Q0[j]*U0[i]))*abs2(*y)/R(h)))
    w=[x+y for x,y in vals]
    v=[x*y/(x+y)**2 for x,y in vals]
    d=(1+delta)/(1-delta)
    r=R("1390")/502000
    s=R("2.76")/502000
    cap=d**2*(r*r+s*s)+d**4*r*r*s*s
    assert v[0]<cap<min(v[1:])
    h=max(w[0]*(cap-v[0])/(w[i]*(v[i]-cap)) for i in [1,2])
    f=(cap-v[0])/(min(v[1:])-v[0])
    assert 0<f<1
    lead=down(vals[0][0]/(1+h))
    entry=up(vals[2][1]*h/(1+h))
    rest=up(vals[0][1]+w[0]*f/(1-f))
    return lead,entry,rest


def lower(hi,delta):
    # Every square root is bounded in the required direction.
    a=1-delta
    t=[R(i,GRID) for i in hi]
    d,e=grams()
    d1,d2,d3=[rat(d[i]) for i in (1,2,4)]
    l2,l3=[rat(e[i]/e[1]) for i in (3,5)]
    normd=down(sum(901*(R(z)/10**6)**2 for z in TARGET[0]))
    mu=down(901*(R(TARGET[1][1])/10**6)**2)
    if t[0]*t[1]==0:
        raise ArithmeticError("rank-deficient face survived contraction")
    q=max(down(1/(1+delta)),(normd-up((d2*t[1]+d3*t[2])/a))/up(d1*t[0]))
    u=max(down(1/(1+delta)),(mu-up(l3*t[2]/a))/up(l2*t[1]))
    lead,entry,rest=up_data(delta)
    b1=lead*q*u-rest/a
    b2=(lead*q-entry*up(1/a))/up(1+delta)
    return max(b1,b2)


def bound(delta,depth):
    rows=list(polynomials(delta,False))
    stack=[([0]*3,[GRID]*3,0)]
    vals=[]
    while stack:
        lo,hi,k=stack.pop()
        if not contract(lo,hi,rows,True):
            continue
        if k==depth:
            vals.append(lower(hi,R(delta)))
            continue
        i=max(range(3),key=lambda j: hi[j]-lo[j])
        mid=(lo[i]+hi[i])//2
        high=hi.copy()
        high[i]=mid
        low=lo.copy()
        low[i]=mid
        stack.extend([(lo,high,k+1),(low,hi,k+1)])
    return min(vals),len(vals)


if __name__=="__main__":
    for d,threshold in [(".50",".734"),(".55",".593"),(".60",".568"),(".65",".539")]:
        result,count=bound(R(d),6)
        assert result>R(threshold)
        print(d,"boxes",count,"top strictly above",threshold,
              "floor to 8 places",int(result*10**8)/10**8)
    print("reference top",float(up(R("0.502")**2*901/900)))
