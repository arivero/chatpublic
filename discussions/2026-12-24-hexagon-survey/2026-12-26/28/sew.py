"""Exact SU(3) trace integrals for up to four occurrences of each link.

Each oriented trace has one free colour index per corner. Quadratic and
quartic integrals identify corner indices. Cubic integrals leave two
Levi-Civita tensors. The colouring sum includes all permutation signs.
"""
from collections import defaultdict, Counter
from itertools import product, permutations
from fractions import Fraction
from functools import lru_cache


perms = [(x,(-1)**sum(x[i]>x[j] for i in range(3) for j in range(i+1,3))) for x in permutations(range(3))]


@lru_cache(maxsize=256)
def epsilon(triples):
    """Contract pairs of Levi-Civita tensors by exact 3-colouring."""
    if any(len(set(t))<3 for t in triples):
        return 0
    assert set(Counter(i for t in triples for i in t).values()) <= {2}
    # Disconnected index contractions multiply. Split components first.
    if not triples:
        return 1
    comp={0}
    seen=set(triples[0])
    for _ in range(len(triples)):
        for i,t in enumerate(triples):
            if seen.intersection(t):
                seen.update(t)
                comp.add(i)
    if len(comp)<len(triples):
        return (epsilon(tuple(t for i,t in enumerate(triples) if i in comp))*
                epsilon(tuple(t for i,t in enumerate(triples) if i not in comp)))
    colour={}
    def rec(todo):
        if not todo:
            return 1
        T=max(todo,key=lambda t:sum(i in colour for i in t))
        indices=[i for i in T if i not in colour]
        less=list(todo)
        less.remove(T)
        res=0
        for perm,val in perms:
            if all(colour.get(i,j)==j for i,j in zip(T,perm)):
                colour.update(zip(T,perm))
                res+=val*rec(less)
                for i in indices:del colour[i]
        return res
    return rec(triples)


def integral(words):
    locations=defaultdict(list)
    n=0
    for v in words:
        for i,(e,s) in enumerate(v):
            a=n+i
            b=n+((i+1)%len(v))
            locations[e].append((s,a,b) if s==1 else (s,b,a))
        n+=len(v)
    parent=list(range(n))
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    def union(a,b):
        parent[root(b)]=root(a)
    special=[]
    tr=[]
    den=1
    for e,loc in locations.items():
        pos=[(a,b) for s,a,b in loc if s==1]
        neg=[(a,b) for s,a,b in loc if s==-1]
        if len(loc)==2:
            assert len(pos)==len(neg)==1
            union(pos[0][0],neg[0][0])
            union(pos[0][1],neg[0][1])
            den*=3
        elif len(loc)==3:
            assert not pos or not neg
            tr.extend(zip(*(pos+neg)))
            den*=6
        else:
            assert len(pos)==len(neg)==2
            special.append((pos,neg))
    base=parent.copy()
    result=0
    for choice in product((0,1), repeat=2*len(special)):
        parent[:]=base
        weight=Fraction(1,den)
        for k,(pos,neg) in enumerate(special):
            p,q=choice[2*k:2*k+2]
            for a in range(2):
                union(pos[a][0],neg[a^p][0])
                union(pos[a][1],neg[a^q][1])
            weight*=Fraction(1,8) if p==q else Fraction(-1,24)
        triples=tuple(tuple(root(i) for i in t) for t in tr)
        free=set(root(i) for i in range(n))-set(i for t in triples for i in t)
        result+=weight*epsilon(triples)*3**len(free)
    return result
