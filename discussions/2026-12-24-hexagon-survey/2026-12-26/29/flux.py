"""Finite-volume pure SU(3) flux. Standard library. No Monte Carlo required."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, exp, log, pi, sqrt
from random import Random
from cmath import exp as cexp


D = 128
UNIT = 10**32
LOW = ((0,0), (1,0), (0,1), (1,1))


def dim(label):
    a,b = label
    return (a+1)*(b+1)*(a+b+2)//2


@lru_cache(None)
def character_sums(t):
    # Integer coefficients times D! after dropping the common exp(-beta).
    layer = {(0,0): 1}
    totals = defaultdict(int)
    scale = factorial(D)
    for j in range(D+1):
        more = defaultdict(int)
        for (a,b), c in layer.items():
            totals[a,b] += c*scale
            for i,k in ((1,0),(-1,1),(0,-1),(0,1),(1,-1),(-1,0)):
                if a+i>=0 and b+k>=0:
                    more[a+i,b+k] += c
        assert sum(dim(pair)*c for pair,c in layer.items()) == 6**j
        if j<D:
            scale = scale*t//(j+1)
        layer = more
    beta = 6*t
    tail = F(beta**(D+1), factorial(D+1))/(1-F(beta,D+2))
    assert tail < F(1,10**18)
    vac = totals[0,0]
    ratios = {pair:F(c,dim(pair)*vac) for pair,c in totals.items()}
    f = ratios[1,0]
    next_ratio = max(v for pair,v in ratios.items() if pair not in LOW[:3])
    assert f-next_ratio > 2*tail and 1-f > 2*tail
    return ratios, F(vac,factorial(D)), tail


def haar(t, n=96):
    # Two-angle Weyl measure for class functions. Numerical cross-check.
    roots = [cexp(2j*pi*i/n) for i in range(n)]
    proj = [0.]*4
    for i,x in enumerate(roots):
        for j,y in enumerate(roots):
            z = roots[-(i+j)%n]
            X = x+y+z
            w = abs((x-y)*(x-z)*(y-z))**2/(6*n*n)*exp(2*t*X.real)
            for k,chi in enumerate((1, X, X.conjugate(), abs(X)**2-1)):
                proj[k] += w*chi.conjugate()
    return [p.real/dim(pair) for p,pair in zip(proj,LOW)]


def box(t, area, rows=16):
    ratios,vac,tail = character_sums(t)
    sums = [0,0,0]
    for (a,b),x in ratios.items():
        sums[(a-b)%3] += (x.numerator**area*UNIT)//x.denominator**area
    # Error for all sector sums combined: rounding and Taylor truncation.
    assert F(sum(sums)+len(ratios), UNIT)<2
    err = F(len(ratios),UNIT)+3*area*tail
    assert err < F(1,10**27)
    if t == 2 and area == 16:
        for i in range(3):
            lead = 1 if i==0 else ratios[1,0]**area
            assert F(sums[i],UNIT)-lead+err+area*tail < F(11,10**7)
    z = F(sum(sums), UNIT)
    low_p = [ratios[pair]**area/z for pair in LOW]
    p0,pf,pb,pa = low_p
    cf,ca = 3*ratios[1,0]*vac,8*ratios[1,1]*vac
    # Count probabilities at events (0,0),(1,0),(0,1),(1,1).
    events = [p0/vac,t*pf/cf,t*pb/cf,t*t*(p0/vac+pa/ca)]
    kernel = [[vac,0,0,0],[0,cf/t,0,0],[0,0,cf/t,0],[-ca,0,0,ca/(t*t)]]
    assert [sum(a*b for a,b in zip(row,events)) for row in kernel] == low_p
    cov = [[sum(x*y*p for x,y,p in zip(m,r,events))-w*v
            for r,v in zip(kernel,low_p)] for m,w in zip(kernel,low_p)]
    sign = pa/(pa+2*ca*p0/vac)
    assert cov[0][3] == -ca*p0-p0*pa
    theta = F(sums[1]+sums[2],sum(sums))
    H = (1-3*theta/2)**rows
    charged = 2*(1-H)/3
    # Independently fold trialities using a real circulant stochastic matrix.
    x = [F(1),F(0),F(0)]
    for _ in range(rows):
        x = [(1-theta)*x[j]+theta*(x[j-1]+x[(j+1)%3])/2 for j in range(3)]
    assert sum(x[1:])==charged
    rates = [sqrt(float(cov[i][i]))/float(p) for i,p in enumerate(low_p)]
    print(f'beta={6*t:2} area={area}: p0,p3,p8',
          *(f'{float(v):.10g}' for v in (p0,pf,pa)))
    print('  relative sd0,sd3,sd8,sign,triality sd,global sd',
          *(f'{v:.8g}' for v in (*[rates[i] for i in (0,1,3)],float(sign),
                               sqrt(float(1/theta-1)),sqrt(float(1/charged-1)))))
    print('  local charged,global charged,H', *(f'{float(v):.11g}' for v in (theta,charged,H)))
    conditional_variance = F(4,9)*((1-3*theta/4)**rows-H*H)
    assert 0 < conditional_variance <= charged*(1-charged)
    print("  global conditional/ordinary variance",
          float(conditional_variance/(charged*(1-charged))))
    return theta, events, kernel


def hybrid(t=2, length=4, nt=4):
    # One full Wilson time step followed by nt-1 matched strips.
    ratios,_,tail = character_sums(t)
    z = 3*(1-F(5,4)*(1-ratios[1,0]))
    assert -1 < z < 3
    # Recurrence for h_k in X=Y=z. Use float only for this comparison.
    z = float(z)
    h = [0.,0.,1.]
    for _ in range(D):
        h.append(z*(h[-1]-h[-2])+h[-3])
    sums = [0.,0.,0.]
    for (a,b),r in ratios.items():
        char = h[a+2]*h[b+2]-h[a+1]*h[b+1]
        strip = .2+.8*char/dim((a,b))
        assert abs(strip)<=1.000000001
        sums[(a-b)%3] += float(r)**length*strip**(length*(nt-1))
    print("hybrid one-step smoother, local charged",sum(sums[1:])/sum(sums))


def log_bracket(r, terms=60):
    # For 0<r<1, -log(r)=2*atanh((1-r)/(1+r)).
    y = (1-r)/(1+r)
    assert 0 < y < 1
    lower = sum(2*y**(2*i+1)/(2*i+1) for i in range(terms))
    return lower,lower+2*y**(2*terms+1)/((2*terms+1)*(1-y*y))


def sample(theta, events, kernel):
    # One row per sample. Draw five relevant classes + unmarked neutral.
    rng = Random(260029)
    n = 1600000
    limits = []
    total = F(0)
    for p in (events[1],events[2],theta-events[1]-events[2],events[0],events[3]):
        assert p>0
        total += p
        limits.append(float(total))
    assert limits[-1] < 1
    from bisect import bisect
    hist = [0]*6
    for _ in range(n):
        hist[bisect(limits,rng.random())] += 1
    qhat = sum(hist[:3])/n
    low_counts = [hist[i] for i in (3,0,1,4)]
    print("hist",hist,"charged",qhat,"naive 0,3,3bar,8",
          [float(sum(a*b for a,b in zip(row,low_counts))/n) for row in kernel])
    # With probability >= .99 under ideal iid sampling, Bernstein:
    # |k/n-theta| <= sqrt(2 theta log(200)/n)+2 log(200)/(3 n).
    w = log(200)/n
    # Invert both signs after subtracting the linear term in the radius.
    low = qhat+w/3-sqrt(2*w*(qhat-2*w/3)+w*w)-1e-12
    high = qhat+5*w/3+sqrt(2*w*(qhat+2*w/3)+w*w)+1e-12
    assert 0<low<float(theta)<high<1
    xlo,xhi = [q/(2*(1-q)) for q in (low,high)]
    eps = 1.1e-6
    print("99% probability and energy intervals",low, high,
          -log(xhi*(1+eps))/4, -log(xlo-eps)/4)


def check():
    for t in (1,2,4):
        ratios,vac,tail = character_sums(t)
        direct = haar(t)
        exact = [float(vac*ratios[p]) for p in LOW]
        assert max(abs(u/v-1) for u,v in zip(direct,exact)) < 1e-12
        f,a = ratios[1,0],ratios[1,1]
        strip = F(1,5)+F(1,10)*((3*(1-F(5,4)*(1-f)))**2-1)
        print('beta',6*t,'multipliers',float(f),float(a),'strip adjoint',float(strip),
              'fundamental gap',-4*log(float(f)),'tail',float(tail))
        for area in (16,32):
            result = box(t,area)
            if t==2 and area==16:
                sample(*result)
                hybrid()
                # Outward brackets first rounded to a common denominator.
                den = 10**20
                lo = F((f-tail)*den//1,den)
                hi = F((f+tail)*den//1+1,den)
                assert 4*log_bracket(hi)[0] > F(1556367315,10**9)
                assert 4*log_bracket(lo)[1] < F(1556367316,10**9)


if __name__ == '__main__':
    check()
