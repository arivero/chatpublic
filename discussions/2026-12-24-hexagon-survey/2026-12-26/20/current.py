"""Current products and a transported spinor pair. All gauge vectors doubled."""
from collections import Counter
from itertools import product, combinations


def roots(n):
    for i, j in combinations(range(n), 2):
        for x, y in product((-2, 2), repeat=2):
            yield tuple(x*(r == i)+y*(r == j) for r in range(n))


def spinors(n):
    for x in product((-1, 1), repeat=n):
        if sum(x) % 4 == 0:
            yield x


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def count(rs, predicted, prism):
    multiplicity = Counter(tuple(a+b for a,b in zip(x,y))
                           for x in rs for y in rs if dot(x,y) == 0)
    assert Counter(multiplicity.values()) == predicted
    assert sum(t*(t-2)**2 for t in multiplicity.values()) == prism
    assert len(rs)==480 and all(dot(x,x)==8 for x in rs)
    for n in predicted:
        k = next(x for x,t in multiplicity.items() if t == n)
        hist = Counter(dot(x,k)//4 for x in rs)
        assert hist[-2] == n and 4+hist[-1]+2*hist[-2] == 124-2*n
    print(predicted, 'prism', prism,'affine rank',len(multiplicity)+480*16+16+136)


def dual():
    # z=2x. Return winding, momentum and twice exceptional gauge momentum.
    q3 = (2,-1,-1,-1)*2+(2,2,2,2,-1,-1,-1,-3)
    v4 = (1,)*15+(-3,)
    a = (1,)+(0,)*7+(-1,)+(0,)*7
    b = (1,)*4+(-1,)*4+(0,)*8
    hist = Counter()
    for z in spinors(16):
        w = dot(b,z)//2
        n = -w-dot(a,z)//2
        y = tuple(i+2*w*j for i,j in zip(z,a))
        for block in (y[:8],y[8:]):
            assert sum(block)%4 == 0 and all(t%2 for t in block)
        assert 8*w*n+dot(y,y)==16
        assert dot(q3,y)==dot(q3,z) and dot(v4,y)==dot(v4,z)
        assert y[-1]==z[-1]
        assert 32*n+dot(tuple(16*x+y for x,y in zip(a,b)),y)-36*w==0
        grade = (dot(v4,z)//4)%2
        assert dot(v4,z)%4==0
        hist[grade,z[-1],w]+=1
        if z == (-1,-1)+(1,)*14:
            assert (w,n,dot(q3,z)//2,grade)==(-2,3,-1,0)
    for sign in (-1,1):
        for grade in (0,1):
            counts = {w:hist[grade,sign,w] for w in range(-4,5)}
            assert sum(counts.values())==[8128,8256][grade]
            print('grade, twice charge, winding counts',grade,sign,counts)
    assert Counter(x[-1] for x in roots(16))=={0:420,2:30,-2:30}


if __name__ == '__main__':
    zero = (0,)*8
    e8 = list(roots(8))+list(spinors(8))
    count([r+zero for r in e8]+[zero+r for r in e8],{2:57600,14:4320},8709120)
    count(list(roots(16)),{6:29120,30:32},3548160)
    dual()
