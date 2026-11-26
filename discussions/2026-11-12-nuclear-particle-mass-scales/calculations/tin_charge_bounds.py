"""Test additive nuclear charges on AME2020 and the conditional particle-mass relation.

Run with python3 -I calculations/tin_charge_bounds.py from the discussion directory.
Mass calculations below use MeV. Isotope keys follow audit.py's (Z, A) convention.
"""
import math
import pathlib
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import audit


HE4 = (2, 4)
SN100, SN116, SN132 = (50, 100), (50, 116), (50, 132)
NI56, NI58, NI64, NI66 = (28, 56), (28, 58), (28, 64), (28, 66)
ZN80, GE82 = (30, 80), (32, 82)
MASSES = {key: 1000 * audit.m_nuclear(*key) for key, row in audit.AME.items() if not row["est"]}


def mass_difference(terms):
    """Signed coefficients must conserve both Z and A. Bound sigma for any covariance."""
    for index in (0, 1):
        assert sum(count * key[index] for key, count in terms.items()) == 0
    gap = math.fsum(count * MASSES[key] for key, count in terms.items())
    sigma_bound = math.fsum(abs(count) * audit.AME[key]["unc"] / 1000 for key, count in terms.items())
    return gap, sigma_bound


def charge(key, neutron, proton):
    z, a = key
    return (a - z) * neutron + z * proton


def sharp_bound(label, target, terms, contacts):
    """The mass combination bounds every complex charge. A real charge attains it."""
    gap, sigma_bound = mass_difference(terms)
    first, second = contacts
    z1, a1 = first
    z2, a2 = second
    n1, n2 = a1 - z1, a2 - z2
    determinant = n1 * z2 - n2 * z1
    neutron = (MASSES[first] * z2 - MASSES[second] * z1) / determinant
    proton = (n1 * MASSES[second] - n2 * MASSES[first]) / determinant
    tolerance = 1e-7  # MeV, for floating-point roundoff
    assert all(abs(charge(key, neutron, proton)) <= mass + tolerance for key, mass in MASSES.items())
    max_charge = abs(charge(target, neutron, proton))
    target_mass = math.fsum(count * MASSES[key] for key, count in terms.items() if count > 0)
    assert math.isclose(target_mass - max_charge, gap, abs_tol=tolerance, rel_tol=0)
    print(f"{label:10}  {max_charge:14.6f}  {gap:11.6f}  {sigma_bound:11.6f}"
          f"  {neutron:12.6f}  {proton:12.6f}")
    return max_charge


def common_scale(d_mass, vev):
    neutron = (vev / 2 - 50 * d_mass) / 32
    proton = d_mass - neutron
    scale, (z, a) = max((abs(charge(key, neutron, proton)) / mass, key) for key, mass in MASSES.items())
    assert math.isclose(charge(SN132, neutron, proton), vev / 2)
    assert math.isclose(charge(HE4, neutron, proton), 2 * d_mass)
    print(f"{d_mass:10.3f}  {neutron:12.6f}  {proton:12.6f}  {scale:13.9f}  {a}{audit.AME[z, a]['sym']}")


def main():
    print(f"AME2020 nuclear masses, {len(MASSES)} entries without extrapolation flags")
    midpoint, sigma = mass_difference({SN100: 1, SN132: 1, SN116: -2})
    print(f"100Sn + 132Sn - 2(116Sn) = {midpoint:.6f} MeV, sigma <= {sigma:.6f} MeV")
    print("sector           max |C|      mass gap    sigma cap           c_n           c_p  (MeV)")
    nickel = (NI56, NI58)
    sharp_bound("100Sn", SN100, {SN100: 1, NI56: -Fraction(25, 14)}, nickel)
    max_sn132 = sharp_bound("132Sn", SN132, {SN132: 1, ZN80: -Fraction(31, 25), GE82: -Fraction(2, 5)},
                            (ZN80, GE82))
    pair = {SN100: 1, SN132: 1, NI64: -Fraction(13, 7), NI66: -Fraction(12, 7)}
    max_pair = sharp_bound("tin pair", (100, 232), pair, (NI64, NI66))
    max_alpha = sharp_bound("4He", HE4, {HE4: 1, NI56: -Fraction(1, 14)}, nickel)
    stable_gap, _ = mass_difference({SN100: 1, SN132: 1, NI64: -Fraction(31, 13), (36, 86): -Fraction(12, 13)})
    print(f"64Ni and 86Kr alone give a tin-pair mass gap >= {stable_gap:.6f} MeV")

    vev = audit.V * 1000
    d_mass = audit.D0[0]  # same central value in PDG 2025 and 2026
    d_sigma = 0.04  # PDG 2026 fit, MeV
    mz, mz_sigma = audit.PDG2026["MZ"]
    mh, mh_sigma = audit.PDG2026["MH"]
    pole = audit.mz_pole(mz)
    ceiling = vev / 2 + 50 * d_mass
    vev_sigma = vev * 6e-12 / (2 * audit.G_F)
    higgs_sigma = math.hypot(vev_sigma / 2, 50 * d_sigma, 1000 * mz_sigma)
    print(f"Particle mass above maximum unscaled |C| (R1, R2 with BW Z, R3), MeV:"
          f" {vev - 2 * max_sn132:.3f}  {1000 * (mz + mh) - max_pair:.3f}  {2 * d_mass - max_alpha:.3f}")
    print(f"v/2 + 50 m(D0) = {ceiling:.6f} MeV. BW input uncertainty on M_H = {higgs_sigma:.3f} MeV")
    for convention, z_mass in (("Breit-Wigner", mz), ("pole", pole)):
        aligned = ceiling / 1000 - z_mass
        print(f"{convention:12} M_H at alignment = {aligned:.6f} GeV,"
              f" PDG 2026 measured minus aligned = {1000 * (mh - aligned):+.3f} MeV (exp. sigma {1000 * mh_sigma:.0f})")
    print(f"Separation from 116 m(D0) and (29/33)v, MeV:"
          f" {ceiling - 116 * d_mass:.3f}  {audit.RATIO_2933 * vev - ceiling:.3f}")
    print("m(D0) MeV    scaled c_n    scaled c_p      kappa_min  limiting nucleus")
    for value in (d_mass - d_sigma, d_mass, d_mass + d_sigma):
        common_scale(value, vev)


if __name__ == "__main__":
    main()
