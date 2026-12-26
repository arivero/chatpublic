"""Reproduce the two disjoint contrasts and the release bounds. Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations

vertices = tuple(range(1, 7))
edges = tuple(combinations(vertices, 2))
t = {i: 2*i-7 for i in vertices}
T = {e: t[e[0]]*t[e[1]] for e in edges}
A = {(1,2): 1, (4,6): 1, (1,6): -1, (2,4): -1}
B = {(1,3): 1, (5,6): 1, (1,5): -1, (3,6): -1}


def dot(w, y):
    return sum(c*y[e] for e, c in w.items())


def score(w):
    return F(abs(dot(w, T)), sum(map(abs, w.values())))


def circuits():
    out = {}
    for a,b,c,d,e,f in permutations(vertices):
        for walk in ((a,b,c,d,a), (a,b,c,d,e,f,a),
                     (a,b,c,a,d,e,a), (a,b,c,a,d,e,f,d,a)):
            w = Counter()
            for k, (u,v) in enumerate(zip(walk, walk[1:])):
                w[tuple(sorted((u,v)))] += (-1)**k
            assert all(sum(w[h] for h in w if v in h) == 0 for v in vertices)
            out[frozenset(w)] = score(w)
    return out


def masses(y):
    return {i: F(sum(y[e] for e in edges if i in e), 4)-F(sum(y.values()), 20)
            for i in vertices}


def residuals(y):
    m = masses(y)
    return {(i,j): y[i,j]-m[i]-m[j] for i,j in edges}


def holdouts(y):
    m = {1: F(y[1,2]+y[1,3]-y[2,3], 2)}
    m.update({i: y[1,i]-m[1] for i in vertices[1:]})
    return {(i,j): y[i,j]-m[i]-m[j] for i,j in edges if i > 1 and j > 3}


def check():
    for n,p in [(74462,26),(11,13),(2,11)]:
        r = F(p+1,p-1)
        assert 1 < r < 2 and (r+1)/(r-1) == p
        assert (r/2)**p <= F(1,8*n)/(2*(4+r))
    print("Joint exponents 26, 13, 11 verified")
    scores = circuits()
    assert len(scores) == 285 and max(scores.values()) == 16
    pairs = [tuple(sorted((scores[u], scores[v])))
             for u,v in combinations(scores, 2) if u.isdisjoint(v)]
    assert len(pairs) == 1665 and max(pairs) == (10,12)
    assert (dot(A,T), dot(B,T)) == (48,40) and A.keys().isdisjoint(B)
    assert max(lo for lo,hi in pairs if hi == 16) == 6
    print(len(scores), "circuits,",len(pairs),"disjoint pairs, best",max(pairs))
    assert tuple(holdouts(T).values()) == (4,8,12,16,24,32,40,52,72)
    r = residuals(T)
    assert sum(x*x for x in r.values()) == 1512
    assert sum(map(abs,r.values())) == 120
    print("Omitted Taylor coefficients", tuple(holdouts(T).values()))
    # Exact signed columns, also checking residuals and deletion on a synthetic table.
    for e in edges:
        col = {h:int(h == e) for h in edges}
        R = residuals(col)
        assert all(R[h] == {2:F(3,5), 1:F(-3,20), 0:F(1,10)}[len(set(e)&set(h))]
                   for h in edges)
    y = {(i,j): 100*(i+j)+F(T[i,j],100) for i,j in edges}
    assert F(dot(A,y),48) == F(dot(B,y),40) == F(1,100)
    for e in edges:
        # Adjust the held row until it equals its new fitted value. The
        # remaining normal equations are unchanged by this zero-error row.
        z = y.copy()
        z[e] -= F(5,3)*residuals(y)[e]
        assert residuals(z)[e] == 0
    # In units delta = 1, smallest reference pair 300, worst-sign vertices.
    corners = [(s,u) for s in (-1,1) for u in (-F(9,5),F(9,5))]
    assert max(abs((F(3,5)*s-u)/(300+F(2,5)*s+u)) for s,u in corners) == F(12,1493)
    assert max(abs((s-F(5,3)*u)/(300+F(5,3)*u)) for s,u in corners) == F(4,297)
    print("Projection and deletion bounds checked")


if __name__ == "__main__":
    check()
