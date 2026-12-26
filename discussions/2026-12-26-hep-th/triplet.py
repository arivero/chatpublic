"""Exact finite checks for the one-sided E6 standard embedding, Python 3."""
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def epsilon(a,b,c):
    return (b-a)*(c-a)*(c-b)//2


def det_rank(matrix):
    a = [list(map(F,row)) for row in matrix]
    n = len(a)
    k,det = 0,F(1)
    for j in range(n):
        i = next((i for i in range(k,n) if a[i][j]),None)
        if i is None:
            continue
        if i != k:
            a[i],a[k] = a[k],a[i]
            det = -det
        det *= a[k][j]
        for i in range(k+1,n):
            c = a[i][j]/a[k][j]
            a[i] = [x-c*y for x,y in zip(a[i],a[k])]
        k += 1
    return (det if k==n else F(0)),k


def hessian(h):
    indices = list(product(range(3),repeat=2))
    return [[sum(epsilon(i,j,k)*epsilon(a,b,c)*h[k][c] for k,c in indices)
             for j,b in indices] for i,a in indices]


def check_hessian():
    for k in range(4):
        h = [[int(i==j and i<k) for j in range(3)] for i in range(3)]
        mat = hessian(h)
        d,r = det_rank(mat)
        assert r==[0,4,6,9][k] and d==-2*det_rank(h)[0]**3
        print("rank of expectation value, Hessian rank, determinant:", k,r,int(d))
    # For H=I, verify the linear map on all nine matrix units.
    assert mat == [[int(i==a and j==b)-int(i==b and a==j)
                    for j,b in product(range(3), repeat=2)]
                   for i,a in product(range(3), repeat=2)]
    for eigen,mult in [(2,1),(-1,5),(1,3)]:
        shifted = [[v-eigen*(i==j) for j,v in enumerate(row)]
                   for i,row in enumerate(mat)]
        assert det_rank(shifted)[1] == 9-mult
    h = [[1,-2,3],[-1,4,7],[0,2,1]]
    assert det_rank(hessian(h))[0] == -2*det_rank(h)[0]**3


def check_projection():
    # Keep both E6 factors intact. An order-three horizontal matrix is
    # diagonalizable with exponents a,b,c of sum zero. Multiplicity t
    # is either a scalar central phase or all three cube roots once.
    counts=Counter()
    for a,b,o,e in product(range(3), repeat=4):
        horizontal=(a,b,(-a-b)%3)
        for t in ((0,0,0),(1,1,1),(2,2,2),(0,1,2)):
            def survive(bar,centre,flavours):
                return sum((bar*j+centre+k)%3==0
                           for j,k in product(horizontal,flavours))
            # The first two share the same horizontal 3. The last two
            # share its conjugate. Flavour translations fix untwisted U.
            u = survive(1,o,(0,0,0))
            v = survive(1,-o,t)
            h = survive(-1,e,t)
            k = survive(-1,-e,t)
            central = len(set(horizontal))==1
            if abs(u-v)==3:
                assert central and u==0 and (v,h,k)==(3,3,3)
                # Dimensions include a horizontal 3 in each case.
                assert 27*(u+v-h-k)//3 == -27
            counts[u-v]+=1
    assert sum(counts.values())==324
    print("Visible chiral differences over 324 labelled eigenvalue choices:",sorted(counts.items()))


def check_visible():
    # All fields are left-handed. Columns are colour, weak dimension, 6Y.
    family = ((3,2,1),(-3,1,-4),(-3,1,2),(1,2,-3),(1,1,6))
    excess_c = 3*sum((int(c==3)-int(c==-3))*(w==2) for c,w,y in family)
    excess_y = 3*sum(abs(c)*(int(y==1)-int(y==-1))*(w==2) for c,w,y in family)
    assert (excess_c,excess_y)==(3,9)
    assert 2*9*27-(8+1+2*16)-2*9*10 == 9+8*(16+16)
    print("Restricted Standard Model excesses:",excess_c,excess_y)
    # Holomorphic invariant: two epsilon contractions on each side.
    s=sum(epsilon(*p)**2 for p in permutations(range(3)))
    assert s*s == 36


if __name__=="__main__":
    check_hessian()
    check_projection()
    check_visible()
