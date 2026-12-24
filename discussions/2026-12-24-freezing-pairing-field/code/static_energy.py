"""Static lattices of the companion text: common directions, and gauge energy at the freezing coupling with the full formula over lowest order.
python3 static_energy.py 12 14 14      (cubes, random gauge fields, processes; about one minute)
Names: SM Standard Model, C23 SU(3)xSU(2), SMU1 Standard Model with B-L, all with equal couplings; N1TeV, N1e10, N1e16, NMZ Standard Model with the
coupling ratios of 1 TeV, 10^10 GeV, 10^16 GeV and the Z mass. The ending "orb" means rotors on S^5 x S^3, otherwise on S^9."""
import sys
from multiprocessing import Pool
import numpy as np
import leaning_checks as D
from split_energy import W, Z

ref, FF = D.ref, D.FF
SU5 = ref.generators()
BL, T3R = np.diag([-2, -2, -2, 0, 0])/np.sqrt(24.), np.diag([0, 0, 0, 1, 1])/2


def group(r3, r1, last="Y"):
    """generators of colour, weak force and phases for g3^2/g2^2 = r3 and g1^2/g2^2 = r1, padded to 24"""
    phases = {"Y": [np.sqrt(r1)*D.Y], "": [], "Y, B-L": [T3R, BL]}[last]
    g = [np.sqrt(r3)*SU5[k] for k in D.col] + [SU5[k] for k in D.wk] + [D.T3] + phases
    return np.concatenate([np.array(g, complex), np.zeros((24 - len(g), 5, 5))])


CASES = {"SM": (group(1, 1), .0417), "SMorb": (group(1, 1), .0427), "C23orb": (group(1, 0, ""), .0443), "SMU1orb": (group(1, 1, "Y, B-L"), .0412),
         "N1e16orb": (group(1.0308, 1.21), .0418), "N1e10orb": (group(1.3368, .8291), .0385), "N1TeVorb": (group(2.7621, .5358), .0287),
         "NMZorb": (group(3.4893, .5012), .0258), "N1TeV": (group(2.7621, .5358), .0274)}


def lattice_cubes(name):
    a = np.fromfile(f"data/static/{name}.bin", np.float32).reshape(4, 4, 4, 10).astype(float)
    return a, np.array([[a[(z + c[2]) % 4, (y + c[1]) % 4, (x + c[0]) % 4] for c in ref.CORNERS] for z in range(4) for y in range(4) for x in range(4)])


def full(job):
    g, rest = job
    FF.TA = D.SM = g
    return D.full(rest)


if __name__ == "__main__":
    n, fields, processes = map(int, sys.argv[1:4])
    G, chosen = ref.covariance(), np.random.default_rng(2).permutation(64)[:n]
    for name, (g, coupling) in CASES.items():
        a, x = lattice_cubes(name)
        i = 1j*g
        ref.RT = np.block([[i.real, -i.imag], [i.imag, i.real]])
        low = ref.direct(x[chosen], G).mean()
        with Pool(processes) as p:
            r = np.array(p.map(full, [(g, (s, x[chosen], coupling)) for s in range(fields)], chunksize=1))
        part = [np.linalg.norm(a[..., k].mean((0, 1, 2)))/np.sqrt((a[..., k]**2).sum(-1).mean()) for k in (Z, W)]
        print(f"{name:9s} common direction: colour {part[0]:.2f}, weak {part[1]:.2f} | lowest order {low:.4f}, full at g={coupling} {r[:, 1].mean():.4f}, "
              f"ratio: median cube {np.median(r[:, 1].mean(0)/r[:, 0].mean(0)):.2f}, sums {r[:, 1].sum()/r[:, 0].sum():.2f}", flush=True)
