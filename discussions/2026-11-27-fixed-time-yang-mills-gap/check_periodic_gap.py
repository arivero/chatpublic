"""Two-sided gap bounds from six Wilson partition functions. Standard library only."""

from fractions import Fraction as F

from check_wilson_trace import display, energy, root, wilson_data


def positive_count(a, b, c, d, e, f):
    """Inertia of the symmetric matrix with upper triangle (a,b,c; d,e; f)."""
    # All roots are real, so Descartes' sign count is exact, including multiplicity.
    coefficients = (1, -(a+d+f), a*d + a*f + d*f - b*b - c*c - e*e,
                    -(a*d*f + 2*b*c*e - a*e*e - d*c*c - f*b*b))
    signs = [x > 0 for x in coefficients if x]
    return sum(x != y for x, y in zip(signs, signs[1:]))


def lower_levels(z):
    """z contains six trace centres in common integer units with errors <= 1."""
    grid = 10**18

    def count(t):
        # A - 3I - (t/grid)(G + 3I), multiplied by grid.
        a, b, c, d, e = (grid*y - t*x for x, y in zip(z, z[1:]))
        margin = 3 * (grid + t)
        return positive_count(a-margin, b, c, c-margin, d, e-margin)

    upper = grid
    while count(upper):
        upper *= 2
    for j in range(3):
        lo, hi = 0, upper
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if count(mid) > j:
                lo = mid
            else:
                hi = mid
        yield F(lo, grid)


def bracket(z, scale, k):
    """Use only the six measured centres, common precision and last power."""
    u, v, w = lower_levels(z)
    assert u >= v > 0
    remaining = F(z[-1]+1, scale) - w**k
    # Subtract certified lower powers for all levels except the one bounded above.
    upper = root(remaining/u**k - 1, k)[1]
    lower = 1 / root(remaining/v**k - 1, k)[1]
    assert 0 < lower <= upper < 1
    return energy(upper)[0], energy(lower)[1]


def main():
    qlo, qhi, trace = wilson_data()
    for k, places in [(8, 15), (12, 15), (16, 15), (16, 10), (16, 8), (16, 6)]:
        scale = 10**places
        z = []
        for j in range(k-5, k+1):
            lo, hi = trace(j)
            centre = round(scale * (lo + hi) / 2)
            assert centre-1 <= scale*lo <= scale*hi <= centre+1
            z.append(centre)
        if k == 16 and places == 15:
            print("Six centres in units of 10^-15:", *z)
        bounds = bracket(z, scale, k)
        # Compare with the character answer only after bounding the gap.
        assert bounds[0] <= energy(qhi[2])[0] <= energy(qlo[2])[1] <= bounds[1]
        display(f"k={k}, error <= 1e-{places}", bounds)


if __name__ == "__main__":
    main()
