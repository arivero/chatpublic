"""Unmarked scalar inversion for three-dimensional Berger lens spaces.

All comparisons between curves are exact.  A surviving positive or negative
parameter is an inconclusive case unless explicitly identified as round.
Python 3 standard library.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt


@lru_cache(maxsize=None)
def progression(p, q):
    a = gcd(p, q-1)
    b = p//a
    return a, b, pow((q-1)//a, -1, b)


def count(p, q, m, j, s=0):
    """Number of v in [-j,m+j] with m+(q-1)v = s mod p for m>=0."""
    assert m >= 0 and j >= 0
    a, b, inv = progression(p, q)
    if (s-m) % a:
        return 0
    v = inv*((s-m)//a) % b
    return (m+j-v)//b - (-j-1-v)//b


def check_polarized(p, q):
    # Compare projected shell multiplicities to direct congruence counts.
    for s in (0, 1):
        for m in range(2*p):
            for j in (0, 1, 2, p//2, p, p+1):
                direct = sum((m+(q-1)*v-s) % p == 0 for v in range(-j, m+j+1))
                assert count(p, q, m, j, s) == direct
    for k in range(1, 2*p+2):
        jump = count(p, q, k-1, 1) - count(p, q, k-1, 0)
        assert jump == ((k-q) % p == 0) + ((q*k-1) % p == 0)


def base(l):
    return l*(l+2)


def compare(p, q, h, extra=5):
    """All tau^-2-1 > -1 where this pair survives the finite tests."""
    @lru_cache(maxsize=None)
    def weight(l, m):
        j = (l-m)//2
        return (2 if m else 1)*(count(p, q, m, j)-count(p, h, m, j))

    def levels(top):
        for l in range(1, top+1):
            for m in range(l % 2, l+1, 2):
                v = weight(l, m)
                if v:
                    yield l, m, v

    # Squashed side: minimal differing m using periodic shell increments.
    # The k=q two-shell jump guarantees a difference with m<=p-2.
    m0, l0, w0 = next((m, m+2*j, weight(m+2*j, m))
                      for m in range(p) for j in range(p+1)
                      if weight(m+2*j, m))
    line0 = l0, m0, w0
    # Stretched side: first differing l, hence l<=p.
    line1 = next(levels(p))

    def intersections(line, other):
        l, m, v = line
        for L, M, V in other:
            if v*V < 0 and M != m:
                yield F(base(l)-base(L), M*M-m*m)

    candidates = {z for z in intersections(line0, levels(l0)) if z >= 0}
    l1 = line1[0]
    candidates.update(z for z in intersections(line1, levels(base(l1)//2))
                      if -1 < z < 0)
    initial = len(candidates)

    def collision_sum(z, l, m):
        # No shell with 2L > E can collide. For nonnegative slope
        # parameter the stronger L(L+2) <= E applies.
        a, b = z.numerator, z.denominator
        e = b*base(l)+a*m*m
        top = isqrt(e//b+1)-1 if a >= 0 else e//(2*b)
        total = 0
        if not a:
            return sum(weight(l, j) for j in range(l % 2, l+1, 2))
        for L in range(1, top+1):
            num = e-b*base(L)
            if num % a or num//a < 0:
                continue
            M = isqrt(num//a)
            if M*M == num//a and M <= L and (L-M) % 2 == 0:
                total += weight(L, M)
        return total

    # Test the forced line first, then further witnesses as needed.
    for z in sorted(candidates):
        if collision_sum(z, *(line0 if z >= 0 else line1)[:2]):
            candidates.remove(z)
    after_first = len(candidates)
    used = 0
    for l, m, v in levels(extra*p):
        if not candidates or candidates == {F(0)} and neg_equiv(p, q, h):
            break
        used += 1
        for z in sorted(candidates):
            if collision_sum(z, l, m):
                candidates.remove(z)
    return initial, after_first, used, candidates


def neg_equiv(p, q, h):
    return (-q-h) % p == 0 or (-q*h-1) % p == 0


def run(p):
    reps = [q for q in range(1, p) if gcd(p, q) == 1 and q <= pow(q, -1, p)]
    for q in reps:
        check_polarized(p, q)
    stats = [0]*4
    failed = []
    for q, h in combinations(reps, 2):
        n, m, extra, remaining = compare(p, q, h)
        stats[0] += n
        stats[1] += m
        stats[2] = max(stats[2], extra)
        stats[3] += len(remaining)
        if remaining != ({F(0)} if neg_equiv(p, q, h) else set()):
            failed.append((q, h, remaining))
    print("order", p, "classes", len(reps), "pairs", len(reps)*(len(reps)-1)//2,
          "candidates, after forced test, max extra lines, round ties", stats)
    if failed:
        print("unresolved", failed)
    return not failed


if __name__ == "__main__":
    for p in (5, 16, 21, 55):
        assert run(p)
