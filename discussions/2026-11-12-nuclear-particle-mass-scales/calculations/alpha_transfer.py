"""One-fragment lower envelopes at fixed N-Z, with all energies in MeV."""
import csv
import gzip
import math
from collections import defaultdict
from dataclasses import dataclass, replace
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
LIGHT = DATA / "iron-nickel"
U, ELECTRON = 931.49410242, 0.51099895
MAGIC = {2, 8, 20, 28, 50, 82, 126}


def base(z, a):
    """Atomic to bare mass conversion, before adding the atomic mass excess."""
    binding = (14.4381 * z**2.39 + 1.55468e-6 * z**5.35) * 1e-6
    return a * U - z * ELECTRON + binding


@dataclass(frozen=True)
class Nuclide:
    z: int
    a: int
    name: str
    excess: float
    sigma: float
    estimated: bool

    @property
    def mass(self):
        return base(self.z, self.a) + self.excess

    def energy(self, mu):
        return self.mass - self.a * mu / 4


def ame2016():
    with gzip.open(LIGHT / "mass16.txt.gz", "rt", encoding="latin-1") as source:
        for line in source:
            try:
                n, z = int(line[4:9]), int(line[9:14])
            except ValueError:
                continue  # header
            a = n + z
            assert a == int(line[14:19])
            yield Nuclide(z, a, str(a) + line[20:23].strip(),
                          float(line[28:41].replace("#", ".")) / 1000,
                          float(line[41:52].replace("#", ".")) / 1000,
                          "#" in line[28:52])


def csv_table(year):
    # Express both mass excesses and uncertainties in the discussion's common unit.
    scale = U / 931.49410372 if year == 2026 else 1.0
    with (DATA / f"ame{year}_mass_table.csv").open() as source:
        for row in csv.DictReader(source):
            yield Nuclide(int(row["Z"]), int(row["A"]), row["A"] + row["symbol"],
                          scale * float(row["mass_excess_keV"]) / 1000,
                          scale * float(row["mass_excess_unc_keV"]) / 1000,
                          bool(int(row["estimated"])))


def winners(groups, mu):
    return {d: min(rows, key=lambda x: x.energy(mu)) for d, rows in groups.items()}


def window(target, candidates):
    """Every competitor yields a half-line. Return both limiting slopes and names."""
    def slope(r):
        return 4 * (r.mass - target.mass) / (r.a - target.a), r.name

    return (max(slope(r) for r in candidates if r.a < target.a),
            min((slope(r) for r in candidates if r.a > target.a), default=(float("inf"), "none")))


def widest_gap(groups, targets, alpha):
    """Maximize the minimum competitor gap in the two selected sectors."""
    lines = []
    for d in (0, 32):
        tin = targets[d]
        for x in groups[d]:
            if x != tin:
                slope = (x.a - tin.a) / 4
                intercept = x.mass - tin.mass - slope * alpha
                lines.append((intercept, slope, x.name))

    # Each falling/rising pair bounds the common gap by its crossing height.
    gap, cost, left, right = min(
        ((a*t-b*s)/(t-s), (a-b)/(t-s), x, y)
        for a, s, x in lines if s < 0
        for b, t, y in lines if t > 0
    )
    direct = sorted((a + s*cost, x) for a, s, x in lines)
    assert abs(direct[0][0] - gap) < 1e-7
    print(f"maximum minimum gap {gap:.6f} at cost {cost:.6f}, "
          f"{left} and {right}, next gap {direct[2][0]:.6f}, "
          f"conditional D0 {(alpha+cost)/2:.6f}")
    return cost


def scan(rows, alpha, binding):
    mu = alpha - binding
    groups = defaultdict(list)
    for x in rows:
        groups[x.a - 2*x.z].append(x)
    best = winners(groups, mu)
    doubles = sorted((d, x.name, len(groups[d])) for d, x in best.items()
                     if x.z in MAGIC and x.a-x.z in MAGIC)
    print(f"{len(rows)} rows, {len(groups)} sectors, "
          f"{sum(len(g)>1 for g in groups.values())} contested")
    print("double magic (N-Z, winner, entries):", doubles)
    print("magic Z by sector:", " ".join(f"{d}:{x.name}" for d, x in sorted(best.items())
                                          if x.z in MAGIC))
    assert {name for d, name, size in doubles if size > 1} == {"100Sn", "132Sn"}
    lower, upper = [], []
    for d in (0, 32):
        target, runner = sorted(groups[d], key=lambda x: x.energy(mu))[:2]
        lo, hi = window(target, groups[d])
        lower.append(lo[0])
        upper.append(hi[0])
        print(f"{d:2d} ({len(groups[d])}) {target.name} [{lo[0]:.6f} {lo[1]}, "
              f"{hi[0]:.6f} {hi[1]}] next {runner.name} "
              f"gap {runner.energy(mu)-target.energy(mu):.6f}")
    lo, hi = max(lower), min(upper)
    assert lo < mu < hi
    print(f"shared cost [{alpha-hi:.6f}, {alpha-lo:.6f}], "
          f"conditional D0 [{alpha-hi/2:.6f}, {alpha-lo/2:.6f}]")
    widest_gap(groups, best, alpha)
    for cost in (0, 2 * 1864.84 - alpha):
        control = winners(groups, alpha - cost)
        print(f"cost {cost:.6f}: {control[0].name} {control[32].name}")
    # Restrict both fragments individually to N-Z = 0 and 32. No minimum A cut.
    initial = best[0].mass + best[32].mass
    pairs = sorted((x.mass + y.mass - initial, x.name, y.name)
                   for x in groups[0] for y in groups[32] if x.a + y.a == 232)
    assert pairs[0][1:] == ("100Sn", "132Sn")
    print(f"{len(pairs)} fixed-excess pairs, next {pairs[1][1:]} at {pairs[1][0]:.6f}")
    table = {x.name: x for x in rows}
    split = table["56Ni"].mass + table["44Ti"].mass - best[0].mass
    print(f"56Ni + 44Ti minus 100Sn: {split:+.6f}")
    # A shorter chain can be compared with the same cost by its alpha separation energy.
    if "96Cd" in table:
        sn_sep = table["96Cd"].mass + alpha - best[0].mass
        te_sep = best[32].mass + alpha - table["136Te"].mass
        print(f"alpha separation energies: 100Sn {sn_sep:.6f}, 136Te {te_sep:.6f}")
    for a in (101, 116):
        diff = table[f"{a}Sn"].mass + table[f"{232-a}Sn"].mass - initial
        print(f"{a}Sn + {232-a}Sn: {diff:+.6f}")


def exchange_cost(rows):
    """Minimum extra energy per |k| and per k² when the excess may move."""
    table = {(x.z, x.a): x for x in rows}
    initial = table[50, 100].mass + table[50, 132].mass
    cases = []
    for key, x in table.items():
        other = (100-x.z, 232-x.a)
        if other not in table or key > other:
            continue
        y = table[other]
        k = min(abs(x.a-2*x.z), abs(y.a-2*y.z))
        gain = initial - x.mass - y.mass
        if k:
            cases.append((gain, k, x, y))
        else:
            assert gain < 1e-7
    print(f"Distinct unordered pairs with changed excesses: {len(cases)}")
    for power in (1, 2):
        gain, k, x, y = max(cases, key=lambda row: row[0]/row[1]**power)
        error = sum(a.sigma for a in (x, y, table[50, 100], table[50, 132]))
        print(f"power {power}, {x.name} + {y.name}, |k|={k}, gain={gain:.6f}, "
              f"cost={gain/k**power:.6f}, fixed-pair sigma cap={error/k**power:.6f}")
    # For |k| >= 2 the extra cost per unit cannot fall for a nonnegative mixture.
    assert max(g/k for g, k, x, y in cases if k >= 2) == max(g/2 for g, k, x, y in cases if k == 2)


def balance(groups, targets, alpha, temp):
    """Fixed mean total A at positive temperature, unit ground-state weights."""
    def excess(cost):
        total = 0.
        for d in (0, 32):
            tin = targets[d]
            mu = alpha-cost
            weights = [(math.exp((tin.energy(mu)-x.energy(mu))/temp), (x.a-tin.a)/4)
                       for x in groups[d]]
            total += sum(w*j for w, j in weights)/sum(w for w, j in weights)
        return total

    lo, hi = 1.3, 2.6
    assert excess(lo) > 0 > excess(hi)
    for _ in range(50):
        mid = (lo+hi)/2
        if excess(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def main():
    with (LIGHT / "codata2022-rest-masses.tsv").open() as source:
        light = {r["particle"]: float(r["mass_MeV"]) for r in csv.DictReader(source, delimiter="\t")}
    alpha = light["alpha_particle"]
    binding = light["neutron"] + light["proton"] - light["deuteron"]
    mu = alpha - binding
    print("Bare masses with electron binding correction, MeV. CODATA 2022 light inputs.")
    print(f"u {U}, alpha {alpha}, B_d {binding:.8f}, mu4 {mu:.8f}, "
          f"conditional D0 {(alpha+binding)/2:.8f}")
    tables = {"AME2016": list(ame2016()), "AME2020": list(csv_table(2020)),
              "AME2026": list(csv_table(2026))}
    for edition, rows in tables.items():
        for include in (False, True):
            print(f"\n{edition}", "all" if include else "unflagged")
            scan([x for x in rows if include or not x.estimated], alpha, binding)
    for include in (False, True):
        print("\nAME2026 exchange test,", "all" if include else "unflagged")
        exchange_cost([x for x in tables["AME2026"] if include or not x.estimated])
    latest = {x.name: x for x in tables["AME2026"]}
    groups = defaultdict(list)
    for x in tables["AME2026"]:
        if not x.estimated:
            groups[x.a - 2*x.z].append(x)
    targets = winners(groups, mu)
    print("\nAME2026 unflagged unit weights, T, balanced cost, conditional D0 in MeV")
    for temp in (0.03, 0.1, 0.2, 0.5):
        c = balance(groups, targets, alpha, temp)
        print(f"{temp:.2f} {c:.8f} {(alpha+c)/2:.8f}")
    errors = [latest[name].sigma for name in ("96Cd", "100Sn", "132Sn", "136Te")]
    print(f"\nAME2026 active-pair D0 mass-input sigma cap {sum(errors)/4:.6f}, "
          f"independent {(sum(s*s for s in errors))**0.5/4:.6f}")
    for label, cost in (("deuteron", binding), ("charm", 2*1864.84 - alpha)):
        # Invert the two-active-gap formula, then recheck all competitors.
        m100 = (latest["96Cd"].mass + latest["132Sn"].mass
                - latest["136Te"].mass + 2*(alpha - cost))
        target = replace(latest["100Sn"], excess=m100 - base(50, 100))
        print(f"AME2026 {label} condition, 100Sn atomic excess {target.excess:.6f}")
        groups = defaultdict(list)
        for x in latest.values():
            groups[x.a - 2*x.z].append(target if x.name == "100Sn" else x)
        optimum = widest_gap(groups, {0: target, 32: latest["132Sn"]}, alpha)
        assert abs(optimum - cost) < 1e-7
    # Keep the older tin input fixed to test a newly unflagged neighbor.
    for before, after, name in (("AME2016", "AME2020", "92Pd"), ("AME2020", "AME2026", "96Cd")):
        old = {x.name: x for x in tables[before]}
        new = {x.name: x for x in tables[after]}
        assert old[name].estimated and not new[name].estimated
        row, tin = new[name], old["100Sn"]
        threshold = tin.mass + (row.a - tin.a)*mu/4 - base(row.z, row.a)
        print(f"\n{name} atomic excess threshold from {before} {threshold:.6f}, "
              f"{after} {row.excess:.6f}, margin {row.excess-threshold:.6f}")
        print(f"sum of {name} and Sn mass errors {row.sigma + tin.sigma:.6f}")


if __name__ == "__main__":
    main()
