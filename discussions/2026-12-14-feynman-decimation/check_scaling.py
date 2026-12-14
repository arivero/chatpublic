"""Finite-dimensional checks for harmonic focusing and Cantor multipliers.

Run with Python 3 and NumPy. The checks concern the stated finite-dimensional
formulas and arithmetic. Operator convergence requires a separate argument.
"""

from fractions import Fraction
from math import asin, cos, pi, sin, sqrt

import numpy as np


def verlet_matrix(step):
    diagonal = 1 - step**2 / 2
    return np.array([[diagonal, step], [-step * (1 - step**2 / 4), diagonal]])


def angle_remainder(step):
    """Evaluate 2 asin(step / 2) - step without subtracting nearly equal terms."""
    half_step = step / 2
    term = half_step**3 / 3
    total = term
    degree = 1
    while True:
        term *= half_step**2 * (2 * degree + 1)**2 / (2 * (degree + 1) * (2 * degree + 3))
        updated = total + term
        if updated == total:
            return total
        total = updated
        degree += 1


def scaled_uniform(slices):
    step = pi / slices
    excess = slices * angle_remainder(step)
    frequency_factor = sqrt(1 - step**2 / 4)
    lower_left = -frequency_factor * sin(excess)
    upper_left = cos(excess)
    return lower_left / (2 * step**2 * upper_left)


def scaled_nonuniform(slices):
    step = pi / slices
    half_step = step / 2
    full_angle = 2 * asin(step / 2)
    total_excess = angle_remainder(step) + 2 * (slices - 1) * angle_remainder(half_step)
    full_factor = sqrt(1 - step**2 / 4)
    half_factor = sqrt(1 - half_step**2 / 4)
    factor_difference = (half_step**2 - step**2) / (4 * (full_factor + half_factor))

    # Q = -M(a/2)^(2N-2) M(a). Its total rotation angle is pi + total_excess.
    half_angle_offset = total_excess - full_angle
    lower_left = -half_factor * sin(total_excess) - factor_difference * cos(half_angle_offset) * sin(full_angle)
    upper_left = cos(total_excess) - factor_difference / half_factor * sin(half_angle_offset) * sin(full_angle)
    return lower_left / (2 * step**2 * upper_left)


def scaled_direct(slices, first_step, later_step, later_count):
    step = pi / slices
    product = verlet_matrix(first_step)
    matrix = verlet_matrix(later_step)
    for _ in range(later_count):
        product = matrix @ product
    q_matrix = -product
    return q_matrix[1, 0] / (2 * step**2 * q_matrix[0, 0])


def check_harmonic_scaling():
    uniform_limit = -pi / 48
    nonuniform_limit = -pi / 192
    print("Harmonic focusing, T = pi, mass = omega = 1")
    print("  Residual c / (2 a^2 Q_11), a = pi/N")
    print("  N          uniform stable    uniform product    nonuniform stable   nonuniform product")
    for slices in (16, 64, 256, 1024, 4096):
        step = pi / slices
        uniform = scaled_uniform(slices)
        nonuniform = scaled_nonuniform(slices)
        uniform_product = scaled_direct(slices, step, step, slices - 1)
        nonuniform_product = scaled_direct(slices, step, step / 2, 2 * (slices - 1))
        np.testing.assert_allclose((uniform, nonuniform), (uniform_product, nonuniform_product),
                                   atol=1e-8, rtol=0)
        print(f"  {slices:5d}     {uniform:+.12f}    {uniform_product:+.12f}"
              f"     {nonuniform:+.12f}      {nonuniform_product:+.12f}")

    slices = 2**20
    uniform = scaled_uniform(slices)
    nonuniform = scaled_nonuniform(slices)
    np.testing.assert_allclose(uniform, uniform_limit, atol=1e-11, rtol=0)
    np.testing.assert_allclose(nonuniform, nonuniform_limit, atol=1e-7, rtol=0)
    print(f"  {slices:7d}   {uniform:+.12f}                         {nonuniform:+.12f}")
    print(f"  limits    {uniform_limit:+.12f} (-pi/48)                "
          f"{nonuniform_limit:+.12f} (-pi/192)")


def retained_interval_length(level):
    return Fraction(1, (1 << level) * (level + 1))


def plateau_value(level, gap_index):
    return Fraction(2 * gap_index + 1, 1 << level)


def phase_turns(level, gap_index, cutoff):
    # In units of pi, the shift in inverse h is 4 * 2^r / (a * V0).
    # The coefficient of 2 pi in a V0 f times this shift is exact.
    return (1 << (cutoff + 1)) * plateau_value(level, gap_index)


def remainder_measure(through_level):
    removed_measure = Fraction(0)
    previous_length = retained_interval_length(0)
    for level in range(1, through_level + 1):
        child_length = retained_interval_length(level)
        gap_length = previous_length - 2 * child_length
        gap_count = 1 << (level - 1)
        assert gap_length > 0
        assert gap_count * gap_length == Fraction(1, level * (level + 1))
        removed_measure += gap_count * gap_length
        previous_length = child_length
    remaining = 1 - removed_measure
    assert remaining == (1 << through_level) * previous_length == Fraction(1, through_level + 1)
    return remaining


def check_cantor_scaling():
    print("\nCantor plateaus and inverse-h tuning (exact rational arithmetic)")
    tested = 0
    for cutoff in range(9):
        for level in range(1, cutoff + 4):
            for gap_index in range(1 << (level - 1)):
                turns = phase_turns(level, gap_index, cutoff)
                assert (turns.denominator == 1) == (level <= cutoff + 1)
                tested += 1

    print(f"  {tested} plateau phase congruences verified without rounded phases.")
    print("  The multiplier is 1 on each plateau through level r+1.")
    print("  r     complement through r     complement through r+1     r × latter")
    for cutoff in (1, 2, 4, 8, 16, 32, 64, 128):
        through_r = remainder_measure(cutoff)
        through_r_plus_one = remainder_measure(cutoff + 1)
        print(f"  {cutoff:3d}   {str(through_r):>12s}             "
              f"{str(through_r_plus_one):>12s}                {float(cutoff * through_r_plus_one):.9f}")
    print("  The complement through r+1 has measure 1/(r+2), asymptotic to 1/r.")


if __name__ == "__main__":
    check_harmonic_scaling()
    check_cantor_scaling()
    print("\nAll checks passed. These finite-dimensional checks do not prove operator limits.")
