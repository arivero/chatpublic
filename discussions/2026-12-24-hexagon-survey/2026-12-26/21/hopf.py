"""Exact monomial Gram matrices and Dirac projections. Python 3 + SymPy."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

import sympy as sp


def powers(d, n):
    if n == 1:
        yield (d,)
    else:
        for i in range(d+1):
            for rest in powers(d-i, n-1):
                yield (i,)+rest


@lru_cache(None)
def norm2(x):
    def part(y):
        return sp.Rational(factorial(len(y)-1)*prod(map(factorial,y)),
                           factorial(sum(y)+len(y)-1))
    return part(x[:3])*part(x[3:])


def scalar(p,q):
    basis = [a+b for a,b in product(powers(p,3),powers(q,2))]
    gram = defaultdict(int)
    for i,j in product(basis,repeat=2):
        k = tuple(x+y for x,y in zip(i,j))
        gram[k] += norm2(k)/(norm2(i)*norm2(j))
    assert len(basis) == 30
    assert len(gram) == comb(2*p+2,2)*(2*q+1)
    assert set(gram.values()) == {sp.Rational(900,len(gram))}
    a = (p,0,0,q,0)
    b = (0,p,0,q,0)
    ratio = norm2(tuple(x+y for x,y in zip(a,b)))/norm2(tuple(2*x for x in a))
    assert ratio == sp.Rational(1,comb(2*p,p))
    print("Scalar",p,q,len(gram),set(gram.values()),"rotated/aligned",ratio)
    return basis


def hooks(basis):
    # For each ordered input build the coefficient of each monomial dx_i.
    # The antisymmetric derivative is horizontal separately on both spheres.
    columns = defaultdict(list)
    for a,b in product(basis,repeat=2):
        k = tuple(i+j for i,j in zip(a,b))
        diff = tuple(j-i for i,j in zip(a,b))
        assert sum(diff[:3]) == sum(diff[3:]) == 0
        columns[k].append((diff,norm2(a)*norm2(b)))
    for axes,r2,eigen,dim in [(range(3),sp.Rational(3,4),sp.Rational(12,7),175),
                              (range(3,5),sp.Rational(1,2),sp.Rational(25,14),84)]:
        rank = trace = 0
        for k, pairs in columns.items():
            active = [i for i in axes if k[i]]
            n = len(active)
            G = sp.zeros(n)
            for i,ii in enumerate(active):
                # Full ambient metric applies on horizontal covectors.
                h = list(k)
                h[ii] -= 1
                for j,jj in enumerate(active):
                    dot = sum(dx[ii]*dx[jj]/w for dx,w in pairs)
                    # Similar to the symmetric Gram by diagonal rescaling.
                    G[i,j] = norm2(tuple(h))*dot/(48*r2)
            assert G*G == eigen*G and G.rank() == n-1
            rank += G.rank()
            trace += G.trace()
            for ii in active:
                # The hook rows annihilate the symmetric product.
                assert sum(dx[ii]/w for dx,w in pairs) == 0
                for jj in set(range(5))-set(axes):
                    assert sum(dx[ii]*dx[jj]/w for dx,w in pairs) == 0
        print("Derivative",rank,eigen,"trace",trace)
        assert rank == dim and trace == eigen*dim


def eigensystem(k, hook=False):
    a=4*k
    if hook:
        D=sp.Matrix([[a-sp.Rational(5,2),sp.sqrt(8*a)],
                     [sp.sqrt(8*a),sp.Rational(3,2)-a]])
        V=sp.Matrix([[sp.sqrt(a),sp.sqrt(2)],[sp.sqrt(2),-sp.sqrt(a)]])/sp.sqrt(a+2)
        eigen=sp.diag(a+sp.Rational(3,2),-a-sp.Rational(5,2))
    else:
        D=sp.Matrix([[sp.Rational(7,2)-a,sp.sqrt(12*a)],
                     [sp.sqrt(12*a),a-sp.Rational(5,2)]])
        V=sp.Matrix([[sp.sqrt(3),sp.sqrt(a)],[sp.sqrt(a),-sp.sqrt(3)]])/sp.sqrt(a+3)
        eigen=sp.diag(a+sp.Rational(7,2),-a-sp.Rational(5,2))
    assert V.T*V == sp.eye(2) and sp.simplify(D*V-V*eigen)==sp.zeros(2)
    return V


def mixing():
    x,y,z = eigensystem(1),eigensystem(2),eigensystem(2,True)
    h = y.T*sp.diag(1,1/sp.sqrt(2))*x
    print("Scalar-product branch squared amplitudes",h.applyfunc(lambda a:a**2))
    assert h.applyfunc(lambda a:a**2)==sp.Matrix([[sp.Rational(7,11),0],
                                                   [sp.Rational(6,77),sp.Rational(11,14)]])
    for j in range(2):
        total = 900*sum(h[i,j]**2 for i in range(2))
        for t in (300,150):
            total += t*x[1,j]**2*sum(z[0,i]**2 for i in range(2))
        assert total == 900
    print("Both total strengths",total)


if __name__ == '__main__':
    scalar(1,9)
    scalar(4,1)
    hooks(scalar(3,2))
    mixing()
