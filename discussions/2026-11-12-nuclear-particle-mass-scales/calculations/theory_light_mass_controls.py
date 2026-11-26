"""Compare Fe–Ni charge norms with measured light masses and continuum pair thresholds."""
import csv
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import theory_iron_nickel_charm as study


def light_controls(masses, inputs):
    p = inputs["proton"]
    n = inputs["neutron"]
    alpha = inputs["alpha_particle"]
    deuteron = inputs["deuteron"]
    charm = study.D0_MEV
    emit = study.emit
    iron, nickel = masses[study.FE58], masses[study.NI62]
    hmax, _ = study.phase_limit(masses, iron, nickel)

    def norm(q, h):
        base, slope = study.norm_terms(q, iron, nickel)
        return math.sqrt(base**2 + slope * h)

    def factor(h):
        return study.VEV / (2 * norm(study.SN132, h))

    emit(2 * p, 2 * n, 2 * (p + n), alpha, 2 * alpha, 2 * charm)
    binding = 2 * (p + n) - alpha
    b_deuteron = p + n - deuteron
    emit(binding, 2 * (p + n) - 2 * charm, 2 * charm - alpha, b_deuteron, 2 * charm - alpha - b_deuteron)
    separation = alpha + iron - nickel
    emit(separation, (factor(0) - 1) * (nickel - iron), factor(0) * (nickel - iron) - alpha)
    n0, bn = study.norm_terms(study.NEUTRON, iron, nickel)
    p0, bp = study.norm_terms(study.PROTON, iron, nickel)
    t0, bt = study.norm_terms(study.SN132, iron, nickel)
    for h in (0, hmax):
        k = factor(h)
        ca = norm(study.HE4, h)
        emit(k, norm(study.PROTON, h), norm(study.NEUTRON, h), ca,
             k * norm(study.PROTON, h), k * norm(study.NEUTRON, h), k * ca, k * ca - alpha)
    assert bn * t0**2 > bt * n0**2 and bp * t0**2 > bt * p0**2
    ratio = (n / p)**2
    h_np = (ratio * p0**2 - n0**2) / (bn - ratio * bp)
    assert 0 < h_np < hmax
    k_np = p / norm(study.PROTON, h_np)
    assert math.isclose(k_np * norm(study.NEUTRON, h_np), n, abs_tol=1e-8)
    emit(h_np, k_np, 2 * k_np * norm(study.SN132, h_np) / 1000, k_np * norm(study.HE4, h_np) / 2)

    # Independent of Fe and Ni: fix two lengths and their inner product with 4He.
    inner = ((alpha / 2)**2 - n*n - p*p) / 2

    def light_norm(q):
        neutrons, protons = q
        return math.sqrt((neutrons*n)**2 + (protons*p)**2 + 2*neutrons*protons*inner)

    x = 8 / 33
    u = alpha / 2
    mass_per_pair = 2 * light_norm(study.SN132) / 132
    linear = 2*x*(n*n - p*p) / (mass_per_pair + u)
    quadratic = x*x*(2*(n*n + p*p) - u*u) / (mass_per_pair + u)
    assert math.isclose(mass_per_pair - u, linear + quadratic, abs_tol=1e-9)
    emit(math.degrees(math.acos(inner / (n*p))), mass_per_pair, linear, quadratic,
         2 * light_norm(study.SN132) / 1000, study.VEV - 2 * light_norm(study.SN132))
    free_v_charm = math.sqrt(((study.VEV / 2)**2 - 32*(82*n*n - 50*p*p)) / (82*50))
    emit(free_v_charm, charm - free_v_charm, 2 * free_v_charm - alpha)
    d_target = (alpha + b_deuteron) / 2
    r = (4 * d_target / study.VEV)**2
    a0, ba = study.norm_terms(study.HE4, iron, nickel)
    h = (r * t0**2 - a0**2) / (ba - r * bt)
    assert 0 <= h <= hmax
    d, neutral = study.particle_point(iron, nickel, h)
    assert math.isclose(d, d_target, abs_tol=1e-8)
    emit(d_target, h, neutral / 1000 - study.Z_BW_GEV, neutral / 1000 - study.Z_POLE_GEV)

    # Curvature of |z_B B + z_I I_3| in x=(N-Z)/A, in the unscaled nuclear normalization.
    a_squared = (nickel - iron)**2
    product = iron * nickel
    assert product * a_squared - (product + a_squared) * hmax / 2 - hmax**2 / 8 > 0
    for h in (0, hmax):
        a_b = norm(study.HE4, h) / 4
        area_sq = h * (iron*nickel - h / 4) / 12**2
        curvature = area_sq / (8 * a_b**3)
        emit(h, a_b, curvature)
    mirror = light_norm((2, 1)) - light_norm((1, 2))
    measured = inputs["triton"] - inputs["helion"]
    emit(mirror, measured, measured - mirror)


def main():
    with (study.DATA / "codata2022-rest-masses.tsv").open() as f:
        inputs = {row["particle"]: float(row["mass_MeV"]) for row in csv.DictReader(f, delimiter="\t")}
    light_controls(study.mass_table_2020(), inputs)


if __name__ == "__main__":
    main()
