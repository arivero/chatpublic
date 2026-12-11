"""All additive charge assignments with two nuclear contacts, with and without pions."""
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
import math
from pathlib import Path
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from alpha_transfer import csv_table, LIGHT, U, ELECTRON, base as nuclear_base
from theory_iron_nickel_charm import VEV, Z_BW_GEV, Z_POLE_GEV, D0_MEV, GF_SIGMA, GF_GEV
from audit import PDG2026

with (LIGHT / "charged-pion.tsv").open() as source:
    pion = next(csv.DictReader(source, delimiter="\t"))
PI = F(pion["mass_MeV"])
PI_ERR = float(pion["uncertainty_MeV"])
with (LIGHT / "codata2022-rest-masses.tsv").open() as source:
    light = {r["particle"]: float(r["mass_MeV"]) for r in csv.DictReader(source, delimiter="\t")}
D_DEUT = (light["alpha_particle"] + light["neutron"] + light["proton"] - light["deuteron"]) / 2
YT, YA, YS = F(50, 132), F(1, 2), F(100, 232)  # Sn-132, He-4, Sn-132 + Sn-100
FE, NI = "58Fe", "62Ni"


@dataclass(frozen=True)
class Point:
    name: str
    y: F
    mass: F  # MeV per baryon


def lower_hull(points):
    """Keep collinear points, and check there are no coincident minima."""
    hull = []
    for p in sorted(points, key=lambda a: (a.y, a.mass)):
        if hull and hull[-1].y == p.y:
            assert p.mass > hull[-1].mass
            continue
        while len(hull) >= 2:
            a, b = hull[-2:]
            if (b.mass-a.mass)*(p.y-b.y) <= (p.mass-b.mass)*(b.y-a.y):
                break
            hull.pop()
        hull.append(p)
    return hull


def terms(a, b, y):
    """Per-baryon squared charge at y equals base + slope * |c_p-c_n|^2."""
    w = (y-a.y)/(b.y-a.y)
    return (1-w)*a.mass**2 + w*b.mass**2, (y-a.y)*(y-b.y)


def phase_interval(a, b, hull):
    lo = ((a.mass-b.mass)/(a.y-b.y))**2
    hi = ((a.mass+b.mass)/(a.y-b.y))**2
    for p in hull:
        base, slope = terms(a, b, p.y)
        if slope > 0:
            hi = min(hi, (p.mass**2-base)/slope)
        elif slope < 0:
            lo = max(lo, (p.mass**2-base)/slope)
        else:
            assert base <= p.mass**2
    return lo, hi


def g(a, b, r, y):
    base, slope = terms(a, b, y)
    return base + r*slope


def particle(a, b, r):
    scale = VEV / (264 * math.sqrt(g(a, b, r, YT)))
    return (2*scale*math.sqrt(g(a, b, r, YA)),
            232*scale*math.sqrt(g(a, b, r, YS))/1000 - Z_BW_GEV)


def curvature_for_charm(a, b, charm):
    base_a, slope_a = terms(a, b, YA)
    base_t, slope_t = terms(a, b, YT)
    ratio = (132*charm/VEV)**2
    return (ratio*base_t - base_a)/(slope_a - ratio*slope_t)


def enumerate_pairs(points, report):
    hull = lower_hull(points)
    allowed, nuclear_only = [], []
    for a, b in combinations(hull, 2):
        lo, hi = phase_interval(a, b, hull)
        if lo <= hi:
            ends = sorted(particle(a, b, r)[0] for r in (lo, hi))
            nuclear_only.append((*ends, a.name, b.name))
        hi = min(hi, PI**2)
        if lo > hi:
            continue
        for r in (lo, hi):
            # Also check every row directly, without the hull reduction.
            aa = float(g(a, b, r, 0))
            bb = float(g(a, b, r, 1)) - aa - float(r)
            assert all(aa + float(p.y)*(bb+float(r)*float(p.y)) <= float(p.mass)**2 + 1e-6
                       for p in points)
        left, right = sorted([particle(a, b, lo), particle(a, b, hi)])
        allowed.append((left, right, a.name, b.name))
    print(len(points), "rows,", len(hull), "hull points,", len(allowed), "allowed pairs")
    near_free = [(x, y) for d0, d1, x, y in nuclear_only
                 if d0 <= D0_MEV+.12 and d1 >= D0_MEV-.12]
    print(len(nuclear_only), "nuclear pairs before pion, near charm:", near_free)
    if report:
        print("anchors         D_low (MeV)  D_high (MeV)  H_at_low (GeV)  H_at_high (GeV)")
        for (d0, h0), (d1, h1), x, y in sorted(allowed):
            print(f"{x:>5} {y:>5}    {d0:.7f}  {d1:.7f}    {h0:.8f}     {h1:.8f}")
    near = [(x, y) for (d0, _), (d1, _), x, y in allowed
            if d0 <= D0_MEV+.12 and d1 >= D0_MEV-.12]
    print("pairs intersecting PDG central +/- 0.12 MeV:", near)
    return hull


def covariance(year, rows):
    codes = {10000*rows[k].a+10*rows[k].z: i for i, k in enumerate(rows)}
    cov = np.full((len(codes), len(codes)), np.nan)
    with (LIGHT / f"phase-covariance-{year}.tsv").open() as source:
        for x in csv.DictReader(source, delimiter="\t"):
            i, j = codes[int(x["nuclide_1"])], codes[int(x["nuclide_2"])]
            cov[i, j] = cov[j, i] = float(x["covariance_nano_u_squared"])*(1e-9*U)**2
    assert np.isfinite(cov).all() and np.linalg.eigvalsh(cov).min() > 0
    return cov


def endpoint_error(rows, cov, names, endpoint):
    """Gradient from independent interpolation of the mass or mass squared."""
    ids = [list(rows).index(s) for s in names]
    inputs = [rows[s] for s in names]
    mass = np.array([s.mass for s in inputs])
    y = np.array([s.z/s.a for s in inputs])
    size = np.array([s.a for s in inputs])
    values = mass/size
    if endpoint == "aligned":
        basis = np.stack((np.ones(2), y))
        target = lambda t: [1, t]
        power = 1
    else:
        basis = np.stack((np.ones(len(y)), y, y*y))
        target = lambda t: [1, t, t*t]
        power = 2
        if endpoint == "pion":
            basis = np.column_stack((basis, [0, 0, 1]))
            values = np.append(values, float(PI))
            size = np.append(size, 1.)

    def interpolate(t):
        w = np.linalg.solve(basis, np.array(target(float(t))))
        value = w @ (values**power)
        return value**(1/power), w*values**(power-1)/(size*value)

    a, ja = interpolate(YA)
    t, jt = interpolate(YT)
    d = VEV/132*a/t
    slope = d*(ja-jt)
    j = slope[:len(ids)]
    variance = j @ cov[np.ix_(ids, ids)] @ j
    if endpoint == "pion":
        variance += (slope[-1]*PI_ERR)**2
    return d, 1000*math.sqrt(variance+(d*GF_SIGMA/(2*GF_GEV))**2)


def one_contact(hull, charm):
    # Scaled charge lengths per baryon. The smallest allowed scale gives a contact.
    a = Point("T", YT, VEV/264)
    b = Point("A", YA, charm/2)
    lo = ((a.mass-b.mass)/float(YT-YA))**2
    hi = ((a.mass+b.mass)/float(YT-YA))**2
    bounds = []
    for p in hull:
        base, slope = terms(a, b, p.y)
        denom = float(p.mass**2 - PI**2*slope)
        assert denom > 0
        bounds.append((float(PI**2)*base/denom, p.name))
    cap, active = max(bounds)
    assert lo < cap < hi
    print(f"one contact D={charm:.6f}: pion limit at {active}")
    for r in (lo, cap):
        scale, name = max((math.sqrt(g(a, b, r, p.y))/float(p.mass), p.name) for p in hull)
        h = 232*math.sqrt(g(a, b, r, YS))/1000-Z_BW_GEV
        print(f"  {name} kappa={scale:.9f} H={h:.8f} GeV, pion charge={math.sqrt(r)/scale:.6f} MeV")


def joint_test(rows, endpoints):
    """Infer the Sn-100 excess from each charm endpoint and check active levels."""
    alpha = light["alpha_particle"]
    for d in endpoints:
        cost = 2*d-alpha
        mu = alpha-cost
        mass = rows["96Cd"].mass+rows["132Sn"].mass-rows["136Te"].mass+2*mu
        excess = mass - nuclear_base(50, 100)
        gaps = []
        for x in rows.values():
            if x.name in ("100Sn", "132Sn"):
                continue
            if x.a-2*x.z == 0:
                gaps.append((x.energy(mu)-(mass-25*mu), x.name))
            if x.a-2*x.z == 32:
                gaps.append((x.energy(mu)-rows["132Sn"].energy(mu), x.name))
        gaps.sort()
        assert {k for gap, k in gaps[:2]} == {"96Cd", "136Te"}
        assert abs(gaps[1][0]-gaps[0][0]) < 1e-7 and gaps[0][0] > 0
        print(f"  D={d:.8f} Sn-100 atomic excess={excess:.6f} MeV, "
              f"equal gaps={gaps[0][0]:.6f}, next={gaps[2][0]:.6f}")


def analyse(year, extended=False):
    data = [x for x in csv_table(year) if extended or not x.estimated]
    # Absolute masses rounded to 1e-9 MeV before exact rational geometry.
    points = [Point(s.name, F(s.z, s.a), F(f"{s.mass:.9f}")/s.a) for s in data]
    lookup = {p.name: p for p in points}
    print(f"\nAME{year}", "with extrapolations" if extended else "unflagged")
    hull = enumerate_pairs(points, not extended)
    if extended:
        return
    by_name = {s.name: s for s in data}
    rows = {k: by_name[k] for k in ("1H", "56Fe", FE, NI, "64Ni")}
    cov = covariance(year, rows)
    minima = min(points, key=lambda p: p.mass)
    binding = max(points, key=lambda p: (1-p.y)*lookup["1n"].mass+p.y*lookup["1H"].mass-p.mass)
    print("min M/A, max binding/A:", minima.name, binding.name)
    slope, partner = min(((p.mass-minima.mass)/abs(p.y-minima.y), p.name)
                         for p in points if p.y != minima.y)
    print(f"smallest secant from {minima.name}: {float(slope):.6f} MeV to {partner}")
    cap = .512  # conservative positron + light neutrino threshold, MeV
    eps = cap*float(YA-YT)/(float(minima.mass) - cap*float(abs(minima.y-YT)))
    print(f"leptonic cap {cap} implies D in [{VEV/132*(1-eps):.6f}, {VEV/132*(1+eps):.6f}] MeV")
    assert (minima.name, binding.name) == ("56Fe", NI)
    for name in (FE, "56Fe"):
        a, b = lookup[name], lookup[NI]
        lo, hi = phase_interval(a, b, hull)
        assert lo < PI**2 < hi and g(a, b, hi, 1) == lookup["1H"].mass**2
        print(name, NI, "D (MeV), H (BW GeV), |c_p-c_n| (MeV), D input sigma (keV)")
        for r, label in [(lo, "aligned"), (PI**2, "pion"), (hi, "proton")]:
            d, h = particle(a, b, r)
            anchors = [name, NI] + (["1H"] if label == "proton" else [])
            other, sigma = endpoint_error(rows, cov, anchors, label)
            assert abs(other-d) < 1e-7
            print(f"  {label:8} {d:.8f} {h:.8f} {math.sqrt(r):.6f} {sigma:.4f}")
        for value in (D0_MEV, D_DEUT):
            r = curvature_for_charm(a, b, value)
            if lo <= r <= hi:
                d, h = particle(a, b, r)
                assert abs(d-value) < 1e-7
                print(f"  target {value:.8f}: |c_p-c_n|={math.sqrt(r):.6f}, H={h:.8f} GeV")
    if year == 2026:  # Cd-96 first enters the unflagged sample here.
        a, b = lookup[FE], lookup[NI]
        lo, _ = phase_interval(a, b, hull)
        print("Both hypotheses, fixed other central masses:")
        joint_test(by_name, (particle(a,b,PI**2)[0], D_DEUT, particle(a,b,lo)[0]))
    # Change only the electronic binding input on the two saturated nuclei.
    with (LIGHT / "nist-binding.tsv").open() as source:
        energies = {int(r["Z"]): float(r["neutral_total_binding_eV"])*1e-6
                    for r in csv.DictReader(source, delimiter="\t")}
    for name in (FE, "56Fe"):
        pair = []
        for key in (name, NI):
            x = rows[key]
            shift = x.a*U - x.z*ELECTRON + energies[x.z] - nuclear_base(x.z, x.a)
            pair.append(Point(key, lookup[key].y, lookup[key].mass+F(shift)/x.a))
        delta = particle(*pair, PI**2)[0] - particle(lookup[name], lookup[NI], PI**2)[0]
        print(f"NIST binding shift at {name}, {NI}, pion endpoint (keV): {delta*1000:+.5f}")
    for d in (D0_MEV-.04, D0_MEV, D0_MEV+.04):
        one_contact(hull, d)
    a = Point("T", YT, VEV/264)
    b = Point("A", YA, D0_MEV/2)
    intercept, slope = terms(a, b, YS)
    rho = (((PDG2026["MH"][0]+Z_BW_GEV)*1000/232)**2 - intercept)/float(slope)
    print(f"PDG central D and H, BW Z: kappa >= {math.sqrt(rho)/float(PI):.8f} from pion")


if __name__ == "__main__":
    print(f"u={U}, electron mass={ELECTRON} MeV, bare nuclei, PDG 2026")
    print(f"v={VEV:.6f} MeV, Z BW={Z_BW_GEV} GeV, add {Z_BW_GEV-Z_POLE_GEV:.9f} GeV for pole")
    print(f"pion={float(PI)} MeV, deuteron completion={D_DEUT:.8f} MeV")
    for edition in (2020, 2026):
        analyse(edition)
        analyse(edition, True)
