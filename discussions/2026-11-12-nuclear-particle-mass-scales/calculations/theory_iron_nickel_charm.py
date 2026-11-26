"""Nuclear selection, arbitrary charge phases and the charm–Higgs test for Fe-58/Ni-62.

Masses are in MeV internally. See the accompanying Markdown key for stdout units.
"""
import argparse
import csv
import gzip
import math
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
U_MEV = 931.49410242
ELECTRON_MEV = 0.51099895
GF_GEV = 1.1663788e-5
D0_MEV = 1864.84
Z_BW_GEV = 91.1879
Z_WIDTH_GEV = 2.4955


PROTON, NEUTRON = (0, 1), (1, 0)
FE58, NI62, NI64 = (32, 26), (34, 28), (36, 28)
HE4, SN132, TIN_PAIR = (2, 2), (82, 50), (132, 100)
VEV = 1000 / math.sqrt(math.sqrt(2) * GF_GEV)
GF_SIGMA = 6e-12
Z_POLE_GEV = Z_BW_GEV / math.sqrt(1 + (Z_WIDTH_GEV / Z_BW_GEV)**2)
DATA = ROOT / "data" / "iron-nickel"
ALPHA = 1 / 137.035999084
BCC = -1.4442307515


def emit(*numbers):
    print(" ".join(f"{value:.12g}" for value in numbers))


def fractions_in_basis(q):
    n, z = q
    return (28 * n - 34 * z) / 12, (32 * z - 26 * n) / 12


def norm_terms(q, iron, nickel):
    """|C(q)|² = base² + coefficient * h, h = 4 F K sin²(theta/2)."""
    a, b = fractions_in_basis(q)
    return a * iron + b * nickel, -a * b


def particle_point(iron, nickel, h):
    def norm(q):
        base, coefficient = norm_terms(q, iron, nickel)
        return math.sqrt(base**2 + coefficient * h)

    kappa = VEV / (2 * norm(SN132))
    return kappa * norm(HE4) / 2, kappa * norm(TIN_PAIR)


def support_interval(masses, anchor):
    """Interval of eta for which the anchor minimizes (M + Z eta)/A."""
    lower, upper = (-math.inf, None), (math.inf, None)
    for q, mass in masses.items():
        cross = anchor[1] * sum(q) - q[1] * sum(anchor)
        difference = mass * sum(anchor) - masses[anchor] * sum(q)
        if cross > 0:
            upper = min(upper, (difference / cross, q))
        elif cross < 0:
            lower = max(lower, (difference / cross, q))
        else:
            assert difference >= -1e-5
    assert lower[0] < upper[0]
    return lower, upper


def phase_limit(masses, iron, nickel):
    """Intersect all the mass bounds with the physical interval of h."""
    caps = [(4 * iron * nickel, (-1, -1))]
    for q, mass in masses.items():
        base, coefficient = norm_terms(q, iron, nickel)
        assert abs(base) <= mass + 1e-7
        if coefficient > 0:
            caps.append(((mass - base) * (mass + base) / coefficient, q))
    return min(caps)


def nuclear_selection(masses):
    def binding_per_baryon(q):
        n, z = q
        return (n * 939.56542052 + z * 938.27208816 - masses[q]) / (n + z)

    first, second = sorted(masses, key=binding_per_baryon, reverse=True)[:2]
    assert (first, second) == (NI62, FE58)
    emit(len(masses), *first, binding_per_baryon(first), *second, binding_per_baryon(second))
    nickel = masses[NI62]
    iron = masses[FE58]
    neutron, proton = np.linalg.solve([FE58, NI62], [iron, nickel])
    emit(neutron, proton, neutron - proton, masses[HE4] + iron - nickel)
    edges = [support_interval(masses, NI62)[0], support_interval(masses, NI62)[1], support_interval(masses, FE58)[1]]
    for (eta, neighbor), anchor in zip(edges, (NI62, NI62, FE58)):
        n, p = np.linalg.solve([anchor, neighbor], [masses[anchor], masses[neighbor]])
        emit(*anchor, *neighbor, eta, VEV * (n + p) / (2 * (82 * n + 50 * p)))
    assert edges[1][1] == FE58 and support_interval(masses, FE58)[0][1] == NI62
    hmax, limiting = phase_limit(masses, iron, nickel)
    assert limiting == PROTON
    emit(hmax, *limiting, math.degrees(2 * math.asin(math.sqrt(hmax / (4 * iron * nickel)))))
    for h in (0, hmax):
        charm, neutral_sum = particle_point(iron, nickel, h)
        emit(charm, neutral_sum / 1000 - Z_BW_GEV, neutral_sum / 1000 - Z_POLE_GEV)
    return hmax


def squared_mass_slope(iron, nickel):
    a, ba = norm_terms(HE4, iron, nickel)
    t, bt = norm_terms(SN132, iron, nickel)
    s, bs = norm_terms(TIN_PAIR, iron, nickel)
    assert ba - (a / t)**2 * bt < 0 and bs - (s / t)**2 * bt < 0
    return (bs - (s / t)**2 * bt) / (ba - (a / t)**2 * bt)


def load_covariance():
    order = (FE58, NI62, NI64, PROTON)
    codes = {10000 * sum(q) + 10 * q[1]: i for i, q in enumerate(order)}
    cov = np.full((4, 4), np.nan)
    with (DATA / "ame2020-covariance.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            i, j = codes[int(row["nuclide_1"])], codes[int(row["nuclide_2"])]
            cov[i, j] = cov[j, i] = float(row["covariance_nano_u_squared"]) * (1e-9 * U_MEV)**2
    assert np.isfinite(cov).all() and np.linalg.eigvalsh(cov).min() > 0
    return cov


def proton_endpoint(iron, nickel, proton):
    """At the lower endpoint three saturated masses determine the whole Gram matrix."""
    def quadratic(q):
        n, z = q
        return (n*n, 2*n*z, z*z)

    anchors = np.array([iron, nickel, proton])
    basis = np.array([quadratic(q) for q in (FE58, NI62, PROTON)])
    weights = np.linalg.solve(basis.T, np.array([quadratic(HE4), quadratic(SN132)]).T).T
    alpha_sq, tin_sq = weights @ (anchors**2)
    charm = VEV / 4 * math.sqrt(alpha_sq / tin_sq)
    derivatives = charm * anchors * (weights[0] / alpha_sq - weights[1] / tin_sq)
    return charm, derivatives


def endpoint_tests(masses, hmax, cov):
    iron, nickel = masses[FE58], masses[NI62]
    upper, neutral = particle_point(iron, nickel, 0)
    g = squared_mass_slope(iron, nickel)
    lower, total_lower = particle_point(iron, nickel, hmax)
    assert math.isclose(total_lower**2 - neutral**2, 4 * g * (lower**2 - upper**2), rel_tol=1e-9)
    emit(g, 4 * g * upper / neutral)
    r = nickel / iron
    sensitivity = r * (1 / (r - 1) + 133 / (149 - 133 * r))
    j = upper * sensitivity * np.array([-1 / iron, 1 / nickel, 0, 0])
    sigma_mass = math.sqrt(j @ cov @ j)
    sigma_vev = upper * GF_SIGMA / (2 * GF_GEV)
    sigma = math.hypot(sigma_mass, sigma_vev)
    residual = D0_MEV - upper
    emit(sensitivity, 1000 * sigma_mass, 1000 * sigma_vev, 1000 * sigma, 1000 * residual,
         residual / math.hypot(0.04, sigma), 1000 * math.sqrt((residual / 3)**2 - sigma**2))
    limit, gradient = proton_endpoint(iron, nickel, masses[PROTON])
    assert math.isclose(limit, lower, abs_tol=1e-7, rel_tol=0)
    subcov = cov[np.ix_([0, 1, 3], [0, 1, 3])]
    lower_sigma = math.sqrt(gradient @ subcov @ gradient)
    emit(1000 * lower_sigma, 1000 * math.hypot(lower_sigma, lower * GF_SIGMA / (2 * GF_GEV)))

    def electron_binding(z):
        return (14.4381 * z**2.39 + 1.55468e-6 * z**5.35) * 1e-6

    with (DATA / "nist-binding.tsv").open() as f:
        nist = {int(row["Z"]): float(row["neutral_total_binding_eV"]) * 1e-6
                for row in csv.DictReader(f, delimiter="\t")}
    nist_f = iron + nist[26] - electron_binding(26)
    nist_k = nickel + nist[28] - electron_binding(28)
    nist_p = masses[PROTON] + nist[1] - electron_binding(1)
    atom_f = iron + 26 * ELECTRON_MEV - electron_binding(26)
    atom_k = nickel + 28 * ELECTRON_MEV - electron_binding(28)
    emit(particle_point(nist_f, nist_k, 0)[0], proton_endpoint(nist_f, nist_k, nist_p)[0],
         particle_point(atom_f, atom_k, 0)[0])
    ratio_needed = (596 * D0_MEV + 3 * VEV) / (532 * D0_MEV + 3 * VEV)
    reduced_iron = nickel / ratio_needed
    assert math.isclose(particle_point(reduced_iron, nickel, 0)[0], D0_MEV, rel_tol=1e-12)
    assert all(abs(norm_terms(q, reduced_iron, nickel)[0]) <= m + 1e-7 for q, m in masses.items())
    emit(1000 * (iron - reduced_iron))


def crust_comparison(masses, cov, lattice, exchange, screening):
    """Three pure phases at the same pressure, evaluated at the Ni-62/Ni-64 crossing."""
    fe, ni, ni64 = (masses[q] for q in (FE58, NI62, NI64))
    y_fe, y_ni, y_64 = (q[1] / sum(q) for q in (FE58, NI62, NI64))
    eta = (ni64 / 64 - ni / 62) / (y_ni - y_64)
    electron_factor = 1 + exchange * ALPHA / (2 * math.pi)
    lattice_factor = lattice * BCC * ALPHA / (3 * math.pi**2)**(1 / 3)

    def coefficient(z):
        b1 = 1 - 1.1866 * z**(-0.267) + 0.27 / z
        polarization = screening * ALPHA * 12**(4 / 3) / (35 * math.pi**(1 / 3)) * b1 * z**(2 / 3)
        return lattice_factor * z**(2 / 3) * (1 + polarization)

    def electron_term(z, x):
        return ELECTRON_MEV * (electron_factor * math.hypot(1, x) + 4 / 3 * coefficient(z) * x)

    def pressure(z, x):
        ideal = x * (2 * x*x / 3 - 1) * math.hypot(1, x) + math.asinh(x)
        return ELECTRON_MEV**4 / math.pi**2 * (electron_factor * ideal / 8 + coefficient(z) * x**4 / 9)

    x_ni = brentq(lambda x: electron_term(28, x) - eta, 0.2, 12)
    common_pressure = pressure(28, x_ni)
    x_fe = brentq(lambda x: pressure(26, x) - common_pressure, 0.2, 12)
    gap = fe / 58 - ni / 62 + y_fe * electron_term(26, x_fe) - y_ni * eta
    # At zero temperature, dg_i/dP = Y_i/n_e,i. Include the shift of the nickel crossing.
    d = (y_fe * (x_ni / x_fe)**3 - y_ni) / (y_ni - y_64)
    j = np.array([1 / 58, -(1 + d) / 62, d / 64, 0])
    return common_pressure / 197.3269804**3, gap * 1e6, math.sqrt(j @ cov @ j) * 1e6


def draw_figure(masses, hmax, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    iron, nickel = masses[FE58], masses[NI62]
    points = np.array([particle_point(iron, nickel, h) for h in np.linspace(0, hmax, 150)])
    x, y = points[:, 0], points[:, 1] / 1000 - Z_BW_GEV
    fig, ax = plt.subplots(figsize=(7.4, 4.5), layout="constrained")
    ax.errorbar(D0_MEV, 125.13, xerr=0.04, yerr=0.11, fmt="o", color="#444444",
                capsize=4, label="PDG 2026, one standard uncertainty per axis", zorder=1)
    ax.plot(x, y, color="#155879", lw=3, label="Exact Fe-58 and Ni-62 saturation", zorder=2)
    ax.scatter(x[[0, -1]], y[[0, -1]], color="#155879", zorder=3)
    ax.annotate("Aligned charges", (x[0], y[0]), xytext=(-8, 12), textcoords="offset points", ha="right")
    ax.annotate("Proton bound reached", (x[-1], y[-1]), xytext=(0, -18), textcoords="offset points")
    ax.set(xlabel=r"Neutral charm mass $m_{D^0}$ (MeV)", ylabel=r"Higgs mass $M_H$ (GeV)",
           title="Iron–nickel mass relation with the Breit–Wigner Z mass", xlim=(1864.64, 1864.91), ylim=(124.99, 125.28))
    ax.ticklabel_format(useOffset=False, axis="both")
    ax.grid(alpha=0.2)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    fig.savefig(path, dpi=180)
    plt.close(fig)


def bare_mass(n, z, excess_kev):
    binding = (14.4381 * z**2.39 + 1.55468e-6 * z**5.35) * 1e-6
    return (n + z) * U_MEV + excess_kev / 1000 - z * ELECTRON_MEV + binding


def mass_table_2016():
    masses = {}
    with gzip.open(DATA / "mass16.txt.gz", "rt", encoding="latin-1") as f:
        for row in f:
            try:
                n, z = int(row[4:9]), int(row[9:14])
            except ValueError:
                continue  # header
            if "#" in row[28:52] or "*" in row[28:52]:
                continue
            masses[n, z] = bare_mass(n, z, float(row[28:41]))
    return masses


def mass_table_2020():
    masses = {}
    with (ROOT / "data/ame2020_mass_table.csv").open() as f:
        for row in csv.DictReader(f):
            if row["estimated"] == "0":
                n, z = int(row["N"]), int(row["Z"])
                masses[n, z] = bare_mass(n, z, float(row["mass_excess_keV"]))
    return masses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", type=Path, help="also write the charm–Higgs plot")
    args = parser.parse_args()
    masses16 = mass_table_2016()
    masses20 = mass_table_2020()
    nuclear_selection(masses16)
    hmax = nuclear_selection(masses20)
    cov = load_covariance()
    endpoint_tests(masses20, hmax, cov)
    for switches in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)):
        emit(*switches, *crust_comparison(masses20, cov, *switches))
    if args.figure:
        draw_figure(masses20, hmax, args.figure)


if __name__ == "__main__":
    main()
