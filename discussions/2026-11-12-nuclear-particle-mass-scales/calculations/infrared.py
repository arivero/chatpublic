"""Rest-mass cancellation and alpha-transfer curvature. Energies in MeV."""
import csv
from math import fsum, hypot, isclose
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit
from alpha_transfer import csv_table, LIGHT, U

with (LIGHT / "codata2022-rest-masses.tsv").open() as source:
    light = {r["particle"]: float(r["mass_MeV"]) for r in csv.DictReader(source, delimiter="\t")}
alpha = light["alpha_particle"]
bd = light["neutron"] + light["proton"] - light["deuteron"]


def transfer(rows, i):
    cd, left, right, te = [rows[key] for key in
                          (f"{96+i}Cd", f"{100+i}Sn", f"{132-i}Sn", f"{136-i}Te")]
    for field in ("a", "z"):
        assert sum(getattr(x, field) for x in (cd, te)) == sum(getattr(x, field) for x in (left, right))
    l = cd.mass + alpha - left.mass
    r = right.mass + alpha - te.mass
    # Positive sign = final Cd + Te mass exceeds the initial two tin masses.
    return (l+r)/2-bd, l-r, sum(x.sigma for x in (cd, left, right, te))


def shell_gap(rows, symbol, a):
    # Fixed Z cancels electron and electron binding terms. Use atomic excesses directly.
    return fsum(c*rows[f"{a+j}{symbol}"].excess for j, c in [(-2, 1), (0, -2), (2, 1)])


def shell_test(rows):
    terms = [transfer(rows, i) for i in range(0, 17, 2)]
    print("i   mean-Bd     final-initial   sigma cap for final-initial")
    for j, (mean, gap, err) in enumerate(terms):
        print(f"{2*j:2}  {mean:+.6f}    {gap:+.6f}        {err:.6f}")
    print("i    Cd gap    Sn(light)   Te gap     Sn(heavy)  curvature    sigma cap")
    for j in range(len(terms)-2):
        i = 2*j
        x, y, z = terms[j:j+3]
        curvature = x[1] - 2*y[1] + z[1]
        sigma = x[2] + 2*y[2] + z[2]
        gaps = [shell_gap(rows, symbol, a) for symbol, a in
                [("Cd", 98+i), ("Sn", 102+i), ("Te", 134-i), ("Sn", 130-i)]]
        a, b, c, d = gaps
        assert isclose(curvature, (a-b)+(c-d), abs_tol=1e-8, rel_tol=0)
        print(f"{i:2}", *(f"{v:10.6f}" for v in gaps), f"{curvature:+11.6f}   {sigma:.6f}")


def projection(rows):
    t, s = rows["132Sn"].mass, rows["100Sn"].mass
    # Same mass convention for both entries in the neutral nuclear combination.
    a = rows["4He"].mass
    q = s-25*a
    mz, zerr = audit.PDG2026["MZ"]
    mh, herr = audit.PDG2026["MH"]
    d, derr = audit.D0[0], .04  # PDG 2026 central value equals the archived 2025 value
    half_v = 500*audit.V
    p = 1000*(mz+mh) - half_v - 50*d
    residual = ((1000*(mz+mh)-t-s) - (half_v-t) - 25*(2*d-a))
    assert isclose(residual, p-q, abs_tol=1e-8, rel_tol=0)
    z = 1000*mz
    sigma_q = rows["100Sn"].sigma+25*rows["4He"].sigma
    uncertainty = hypot(half_v*6e-12/(2*audit.G_F), 50*derr, 1000*zerr, sigma_q)
    print(f"Q={q:.6f} cap={sigma_q:.6f} P={p:.6f} P-Q={p-q:.6f}")
    print(f"H for P=0: {half_v+50*d-z:.6f}, P=Q: {half_v+50*d-z+q:.6f}, "
          f"input sigma <= {uncertainty:.6f} (independent groups)")
    print(f"H for P=Q, pole Z: {half_v+50*d-1000*audit.mz_pole(mz)+q:.6f}, "
          f"PDG H sigma={1000*herr:.1f}")


if __name__ == "__main__":
    print(f"Bare masses, electron binding included, u={U} MeV, light controls CODATA 2022")
    print(f"Transfer alpha={alpha:.7f}, Bd={bd:.8f}. Projection uses same-edition He and Sn.")
    for year in (2020, 2026):
        table = {x.name: x for x in csv_table(year) if not x.estimated}
        print(f"AME{year}, PDG 2026 Breit-Wigner Z unless stated, MeV")
        projection(table)
        if year == 2026:
            shell_test(table)
