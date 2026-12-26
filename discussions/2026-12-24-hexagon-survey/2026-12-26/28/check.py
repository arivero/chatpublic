"""Reconstruct the loop and all triality chains of area <=58. Python + NumPy.
The input data from the published certificate are credited in packing-LICENSE.txt.
All decisions use small integers, modular arithmetic, or exact fractions.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
from sew import integral

axes = list(combinations(range(4), 2))
extent = (4, 6, 2, 2)


def step(x, i):
    return tuple(c + (i == j) for j, c in enumerate(x))


def reverse(word):
    return [(e, -s) for e, s in reversed(word)]


def square(p):
    x = p[:4]
    i, j = axes[p[4]]
    return [(x+(i,), 1), (step(x, i)+(j,), 1),
            (step(x, j)+(i,), -1), (x+(j,), -1)]


def endpoints(e, s):
    v = (e[:4], step(e[:4], e[4]))
    assert s in (-1, 1)
    return v if s == 1 else v[::-1]


def geometry():
    data = json.loads(Path(__file__).with_name('box.json').read_text())
    loop = [(tuple(e), s) for e, s in data['loop']]
    areas = {tuple(p): s for p, s in data['surface']}
    assert len(loop) == len(dict(loop)) == 62 and len(areas) == 56
    assert set(areas.values()) == {-1, 1}
    ends = [endpoints(e, s) for e, s in loop]
    assert len({x for x, _ in ends}) == 62
    assert all(v[1] == w[0] for v, w in zip(ends, ends[1:]+ends[:1]))
    sites = list(product(*(range(n+1) for n in extent)))
    links = [x+(d,) for x in sites for d in range(4) if x[d] < extent[d]]
    faces = [x+(a,) for x in sites for a, (i, j) in enumerate(axes)
             if x[i] < extent[i] and x[j] < extent[j]]
    assert len(links) == 942 and len(faces) == 1052
    assert set(areas) <= set(faces) and set(dict(loop)) <= set(links)
    # Rows are oriented links. Columns are oriented elementary squares.
    index = {x:i for i, x in enumerate(links)}
    D = np.zeros((len(links), len(faces)), dtype=np.int16)
    for j, p in enumerate(faces):
        for e, s in square(p):
            D[index[e], j] = s
    A = np.array([areas.get(p, 0) for p in faces], dtype=np.int16)
    C = np.array([dict(loop).get(e, 0) for e in links], dtype=np.int16)
    assert not np.any((D@A+C) % 3)
    weight = np.zeros(len(faces), dtype=np.int16)
    total = 0
    for value, support in data['packing']:
        assert 1 <= value <= 12 and len(support) <= 20
        rows = [index[tuple(e)] for e in support]
        assert len(rows) == len(set(rows))
        assert C[rows].sum() % 3
        weight += value * (D[rows, :].sum(axis=0) % 3 != 0)
        total += value
    assert len(data['packing']) == 176 and total == 672
    assert max(weight) == 12 and np.count_nonzero(weight == 12) == 100
    return loop, faces, D, A, C, (12-weight).tolist()


def exterior(D, slack, tight, budget):
    # Search all small closed-on-the-outside pieces. The first face is
    # positive, and each extension includes a new neighbour of a defect.
    other = np.flatnonzero(~D[:, tight].any(axis=1)).tolist()
    loose = [p for p, w in enumerate(slack) if 0 < w <= budget]
    cols = {p:tuple((e, int(D[e, p])) for e in other if D[e, p]) for p in loose}
    options = {e:tuple(i for i in loose if D[e, i]) for e in other}
    blocks = []

    def visit(part, defects, left, skip):
        if not defects:
            blocks.append((budget-left, tuple(part)))
            return
        best = None
        for e in defects:
            choose = [p for p in options[e] if p not in skip and slack[p] <= left]
            if not choose:
                return
            if best is None or len(choose) < len(best):
                best = choose
        banned = set(skip)
        for p in best:
            # Siblings exclude earlier choices of the first incident face.
            banned.add(p)
            for sign in (-1, 1):
                rem = defects.copy()
                for e, t in cols[p]:
                    v = (rem.get(e, 0)+sign*t) % 3
                    if v:
                        rem[e] = v
                    else:
                        rem.pop(e)
                cost = left-slack[p]
                if len(rem) <= 4*cost:
                    visit(part+[(p, sign)], rem, cost, banned)

    for p in loose:
        visit([(p, 1)], dict(cols[p]), budget-slack[p], set(range(p+1)))
    return sorted(blocks)


def enumerate_chains(D, A, C, slack):
    tight = np.array([p for p, s in enumerate(slack) if not s])
    blocks = exterior(D, slack, tight, 24)
    assert len(blocks) == 650
    core = np.flatnonzero(D[:, tight].any(axis=1))
    # Row reduce the tight columns, transforming all possible right sides.
    mat = np.concatenate([D[core, :][:, tight], D[core, :]], axis=1).copy() % 3
    piv = []
    for p in range(len(tight)):
        j = len(piv)
        rows = np.flatnonzero(mat[j:, p])
        if not rows.size:
            continue
        k = rows[0]+j
        mat[[j,k]] = mat[[k,j]]
        mat[j] = (mat[j]*mat[j,p]) % 3
        factors = mat[:,p].copy()
        factors[j] = 0
        mat = (mat-np.outer(factors, mat[j])) % 3
        piv.append(p)
    free = sorted(set(range(len(tight)))-set(piv))
    assert len(piv) == 98 and len(free) == 2 and np.all(slack*np.abs(A) == 0)
    kernel = np.zeros((9,len(tight)), dtype=np.int16)
    kernel[:,free] = list(product(range(3), repeat=2))
    kernel[:,piv] = (-kernel[:,free] @ mat[:len(piv),free].T) % 3
    assert not np.any((D[:,tight]@kernel.T) % 3)
    base = kernel + A[tight]
    assert sorted(np.count_nonzero(base % 3,axis=1).tolist()) == [56,58,60,60,60,61,62,63,63]
    candidates = []
    for w, part in blocks:
        rhs = sum(v*mat[:,p+len(tight)] for p,v in part)
        mask = sum(1 << p for p,v in part)
        candidates.append((w,mask,part,rhs))

    small = set()
    def combine(idx, mask, cost, part, rhs):
        if not np.any(rhs[len(piv):] % 3):
            v = base.copy()
            v[:,piv] -= rhs[:len(piv)]
            for i in np.flatnonzero(np.count_nonzero(v % 3,axis=1)+len(part) <= 58):
                sol = np.zeros(len(slack),dtype=np.int16)
                for p,z in part:
                    sol[p] = z
                sol[tight] = v[i]
                sol = (sol+1) % 3-1
                assert not np.any((D@sol+C) % 3)
                small.add(tuple((int(p), int(sol[p])) for p in np.flatnonzero(sol)))
        for c in range(idx, len(candidates)):
            w,occ,block,add = candidates[c]
            if cost+w > 24:
                break
            if mask & occ:
                continue
            for sign in (1,-1):
                combine(c+1, mask|occ, cost+w, part+[(p,sign*z) for p,z in block],
                        rhs+sign*add)

    combine(0,0,0,[],np.zeros(len(core),dtype=np.int16))
    assert Counter(map(len,small)) == {56:1,58:27}
    return sorted(small)


def check():
    loop,faces,D,A,C,slack = geometry()
    solutions = enumerate_chains(D,A,C,slack)
    print("Surfaces through 58:",Counter(map(len,solutions)))
    def words(sol):
        return [loop]+[square(faces[p]) if s==1 else reverse(square(faces[p])) for p,s in sol]
    first = next(sol for sol in solutions if len(sol)==56)
    count = abs(D)@abs(A)+abs(C)
    assert min(sum(count[D[:,p]!=0]==2) for p in np.flatnonzero(A)) == 3
    extra = [p for p in range(len(A)) if not A[p] and min(count[D[:,p]!=0])>=2]
    assert len(extra)==1 and faces[extra[0]]==(2,5,1,1,5)
    assert integral(words(first))*3**57 == -1
    w = square(faces[extra[0]])
    adj = (integral(words(first)+[w,reverse(w)])-integral(words(first)))*3**57
    assert adj == F(1,2)
    hist=Counter()
    marked=Counter()
    costs=Counter()
    for sol in solutions:
        if len(sol)!=58:
            continue
        value = integral(words(sol))*3**59
        hist[value]+=1
        vect = np.zeros(len(A),dtype=np.int16)
        for p,t in sol:
            marked[p]+=value
            vect[p]=t
        costs[int(np.count_nonzero((vect-A) % 3))]+=1
    assert hist=={-1:23,3:4} and marked[extra[0]]==12
    assert costs=={6:24,10:2,14:1}
    assert max(marked[p] for p in np.flatnonzero(A)) < 0
    b = F(56*55,8) - sum(v*k for v,k in hist.items())/9-adj
    assert b==F(6943,18)
    print("Changes of support with signs:",costs)
    print("Scaled Haar integrals:",hist,"adjoint insertion",adj)
    print("Relative coefficients in beta",F(28,6),b/36)
    # Disk constants and uniform sign checks. exp(r)-1 <= r/(1-r).
    r = F(3,500)
    assert 3*r/(1-r)*F(22,21)**20 < F(1,21) and F(21,20)**21 < 3
    assert F(11,10)**24 * r/2 < 1
    assert F(1,10**73)**3 < (r**59/(36*18**56*F(11,10)**372))
    print("Uniform disk and sign constants verified")


if __name__=='__main__':
    check()
