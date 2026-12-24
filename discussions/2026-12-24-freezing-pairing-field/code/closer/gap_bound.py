# Worst-case bound (1/2)||[W,T]|| of the source paper (S151) for an interpolation rule; the mirror gap is proved for every field if it is below 1.
# rules: cube (S11C), tet (Kuhn tetrahedra), pyr (faces + centre label, rule of S2C). s = distance of the rotor nodes, auxiliary points y = x + eta/4.
import numpy as np, itertools, sys
from collections import defaultdict
C=np.array(list(itertools.product((0,1),repeat=3)))
def rule_sets(y,s,rule):
    """y absolute position; returns {frozenset of labels: weight}; label = node (tuple) or ('c',cell) for the centre"""
    cell=np.floor(y/s).astype(int); r=y-s*cell; out=defaultdict(float); node=lambda c: tuple(cell+np.array(c))
    if rule=='cube':
        b=abs(r-s/2)/(s/2); near=(r>s/2).astype(int); cuts=sorted(set([0.,1.]+list(b)))
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            u=(lo+hi)/2; f=[int(near[i]) if b[i]>u else -1 for i in range(3)]; out[frozenset(node(c) for c in C if all(f[i] in (-1,c[i]) for i in range(3)))]+=hi-lo
    elif rule=='pyr':
        a=4*abs(r/s-.5); near=(r>s/2).astype(int); m=a.max(); cuts=sorted(set([0.,1.]+[x for x in list(a)+[m-1] if 0<x<1]))
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            t=(lo+hi)/2; fix=[a[i]>t for i in range(3)]; S=set() if not any(fix) else {node(c) for c in C if all((not fix[i]) or c[i]==near[i] for i in range(3))}
            if t>m-1: S.add(('c',)+tuple(cell))
            out[frozenset(S)]+=hi-lo
    else:
        t=r/s; o=sorted(range(3),key=lambda i:-t[i]); v=[0,0,0]; vs=[node(v)]; bt=[1-t[o[0]]]
        for q in range(3): v[o[q]]=1; vs.append(node(v)); bt.append(t[o[q]]-(t[o[q+1]] if q<2 else 0))
        bt=np.array(bt)/max(bt); cuts=sorted(set([0.]+[x for x in bt if x>1e-12]))
        if rule=='tet':
            for lo,hi in zip(cuts[:-1],cuts[1:]): out[frozenset(vs[i] for i in range(4) if bt[i]>=(lo+hi)/2)]+=hi-lo
        else:  # thresholds of the source's simplex rule, b_i > (1-u)/4 with u uniform
            b=np.array([1-t[o[0]],t[o[0]]-t[o[1]],t[o[1]]-t[o[2]],t[o[2]]]); cuts=sorted(set([0.,.25]+[x for x in b if 1e-12<x<.25]))
            for lo,hi in zip(cuts[:-1],cuts[1:]): out[frozenset(vs[i] for i in range(4) if b[i]>(lo+hi)/2)]+=4*(hi-lo)
    return dict(out)
def chord(A,B):
    """largest possible |Y - Y'| from nested (scalar product in [0,1]) and other pairs ([-1,1])"""
    na=np.sqrt(sum(v*v for v in A.values())); nb=np.sqrt(sum(v*v for v in B.values())); lam=na/nb; F=list(set(A)|set(B)); a=[A.get(f,0) for f in F]; b=[lam*B.get(f,0) for f in F]
    def ok(d):
        tot=sum(2*a[i]*b[i]-d*(a[i]**2+b[i]**2) for i in range(len(F)))
        for i in range(len(F)):
            for j in range(i):
                k=2*(a[i]*b[j]+a[j]*b[i])-2*d*(a[i]*a[j]+b[i]*b[j]); nested=F[i]<=F[j] or F[j]<=F[i]; tot+=min(k,0) if nested else -abs(k)
        return tot>=0
    if not ok(0): return 2.
    lo,hi=0.,1.
    if ok(1.): return 0.
    for _ in range(40):
        m=(lo+hi)/2
        if ok(m): lo=m
        else: hi=m
    return np.sqrt(2-2*lo)
def bound(s,rule):
    P=[np.array(x)+np.array(e)/4 for x in itertools.product(range(s),repeat=3) for e in itertools.product((1,-1),repeat=3) if np.prod(e)==1]
    P=[p%s for p in P]; idx={tuple(np.round(p*4).astype(int)):i for i,p in enumerate(P)}; steps=[np.array(v)/2 for v in itertools.product((-1,0,1),repeat=3) if sum(map(abs,v))==2]
    L=[rule_sets(p,s,rule) for p in P]; cache={}; nb=[]
    for i,p in enumerate(P):
        row=[]
        for d in steps:
            q=p+d; j=idx[tuple(np.round((q%s)*4).astype(int))]; row.append((j,chord(L[i],rule_sets(q,s,rule)),d/np.linalg.norm(d)))
        nb.append(row)
    w=np.ones(len(P)); val=lambda i: (lambda h,v: h+np.linalg.norm(v))(sum(c*w[j] for j,c,_ in nb[i])/w[i]/np.sqrt(24),sum(c*w[j]*d for j,c,d in nb[i])/w[i]/6)
    best=9
    for it in range(400):
        r=np.array([val(i) for i in range(len(P))]); best=min(best,r.max()); w*=(r/r.max())**.5
    return best/2,max(c for row in nb for _,c,_ in row)
if __name__=='__main__':
    for a in sys.argv[1:]:
        rule,s=a.split(','); b,c=bound(int(s),rule); print('%-4s nodes %da apart: bound %.4f  (largest change per hop %.3f)  %s'%(rule,int(s),b,c,'gap proved' if b<1 else 'no proof'),flush=True)
