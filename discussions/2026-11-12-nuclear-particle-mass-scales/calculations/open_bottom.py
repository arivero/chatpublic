"""Open-bottom threshold checks. Run with python3 -I calculations/open_bottom.py."""
import csv
import json
from math import exp, hypot, log, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import eig_banded
from scipy.optimize import brentq

DATA = Path(__file__).resolve().parents[1] / "data"
ROOT = DATA / "open-bottom"
INPUT = json.loads((ROOT / "inputs.json").read_text())
MODEL = INPUT["model"]
HC = INPUT["hbar_c_MeV_fm"] / 1000  # GeV fm
UP = json.loads((DATA / "upsilon.json").read_text())


def physical():
    p = INPUT["physical"]
    bottom = UP["B_plus"]
    ups, du = UP["2026"]["1S"][:2]
    gap = 2*bottom-ups
    print("PDG 2026 central values, threshold minus vector (MeV)")
    for n in range(1, 5):
        print(f"{n}S {2*bottom-UP['2026'][str(n)+'S'][0]:+.3f}")
    print(f"1S independent mass error {hypot(2*p['B_plus_sigma'], du):.4f}")
    print(f"Opposite fractional shifts for equality {gap/(2*bottom+ups):.8f}")
    print(f"Charm analogue {2*p['D_zero']-p['Jpsi']:+.3f}, strange analogue {2*p['K_plus']-p['phi']:+.3f}")
    hyper = ups-p["eta_b"]
    x = p["B_c"]-bottom
    slack = 2*p["B_c"]-p["eta_c"]-p["eta_b"]
    bound = p["eta_c"]-2*x-hyper
    assert abs(gap-slack-bound) < 1e-8
    print(f"Physical proxies: hyperfine {hyper:.3f}, spectator shift {x:.3f}, "
          f"needed at fixed charm/hyperfine {(p['eta_c']-hyper)/2:.3f}")
    print(f"Charm decomposition {bound:.3f} + {slack:.3f} = {gap:.3f}")
    print("Hyperfine fit: vector mass (GeV), connected splitting, pion minus splitting (MeV)")
    h = INPUT["hyperfine"]
    for m, g in zip(h["knots_GeV"], h["G0"]):
        delta = h["scale"]*(h["c0"]+h["c1"]*3/m+g)
        print(f"{m:5.1f} {delta:10.4f} {h['pion_reference']-delta:10.4f}")


def matched():
    print("\nMatched lattice sets: am_h, M_V, 2M_H, gap, mass-fit sigma cap (MeV)")
    pairs = {}
    with (ROOT / "matched.tsv").open() as stream:
        for record in csv.DictReader(stream, delimiter="\t"):
            r = {k: float(v) for k, v in record.items()}
            key = (int(r["heavy_light_set"]), int(r["vector_set"]))
            a_inv = INPUT["hbar_c_MeV_fm"]*r["w0_over_a"]/INPUT["w0_fm"]
            gap = 2*r["aH"]-r["aV"]
            cap = 2*r["unc_aH"]+r["unc_aV"]
            pairs[key, r["amh"]] = (r, a_inv, gap, cap)
            print(f"{key} {r['amh']:.3f} {r['aV']*a_inv:.3f} {2*r['aH']*a_inv:.3f} "
                  f"{gap*a_inv:.3f} {cap*a_inv:.3f}")
    for key in [(7, 3), (8, 5)]:
        lo, a_inv, dl, el = pairs[key, .6]
        hi, other, dh, eh = pairs[key, .8]
        assert a_inv == other and all(lo[k] == hi[k] for k in ("aml", "ams", "amc", "L", "T"))
        diff = (dh-dl)*a_inv
        scale_cap = diff*(hi["unc_w0_over_a"]/hi["w0_over_a"]+INPUT["w0_sigma_fm"]/INPUT["w0_fm"])
        print(f"{key} .8 to .6 drops in V, pair, gap (MeV): "
              f"{(hi['aV']-lo['aV'])*a_inv:.3f} {2*(hi['aH']-lo['aH'])*a_inv:.3f} {diff:.3f}")
        print(f"  sigma caps from fits {(el+eh)*a_inv:.3f}, scale {scale_cap:.3f}, "
              f"log secant {diff/log(.8/.6):.3f} MeV, gap ratio {dl/dh:.6f}")


def potential(row):
    s = MODEL["sqrt_t0_fm"]/HC
    v, e, es, sigma, gamma, gl, gs = (float(row[k]) for k in
                                      ("V0", "E1", "E2", "sigma", "gamma", "gl", "gs"))
    return (v-e)/s, sigma/s**2, gamma, sqrt(2)*gl/s, gs/s, (es-e)/s


def trial(params):
    offset, slope, coulomb = params[:3]
    assert offset < 0 and slope > 0 and coulomb < 0
    left, right = MODEL["trial_interval_fm"]
    centre = (left+right)/(2*HC)
    kinetic = (pi*HC/(right-left))**2 / MODEL["mass_GeV"][0]
    depth = -(offset+slope*centre+coulomb/centre)
    stress = -(.9*offset+1.1*slope*centre+kinetic/.9)  # discard Coulomb attraction
    print(f"  trial lower gaps at y=1, .9, .5 and joint stress (MeV): "
          f"{1000*(depth-kinetic):.2f} {1000*(depth-kinetic/.9):.2f} "
          f"{1000*(depth-2*kinetic):.2f} {1000*stress:.2f}")


def levels(params, y, n=1200, wall=3., zero_energy=False):
    """Three-channel radial Hamiltonian relative to the moving light threshold, GeV."""
    offset, slope, coulomb, gl, gs, strange = params
    m = np.array(MODEL["mass_GeV"])
    m += (y-1)*m[0]
    assert min(m) > 0
    h = wall/(HC*n)
    r = np.arange(1, n)*h
    a, b, fall = MODEL["profile_fm"]
    assert wall-HC*h > b+fall
    w = np.minimum(1, r*HC/a)*.5*(1+np.cos(pi*np.clip((r*HC-b)/fall, 0, 1)))
    # Lower band storage, consecutive channels per site, hard radial walls.
    matrix = np.zeros((4, 3*(n-1)))
    matrix[0] = np.tile(2/(m*h*h), n-1)
    matrix[0, 0::3] += offset+slope*r+coulomb/r
    matrix[0, 1::3] += 2/(m[1]*r*r)
    matrix[0, 2::3] += 2/(m[2]*r*r)+strange
    matrix[1, 0::3] = gl*w
    matrix[2, 0::3] = gs*w
    matrix[3, :-3] = np.tile(-1/(m*h*h), n-2)
    if zero_energy:
        # Only at threshold, eliminate the last meson value using the exact
        # exterior P waves. Their ratio is u(R)/u(R-h).
        for i, k in [(1, 0.), (2, sqrt(m[2]*strange))]:
            ratio = exp(-k*h)*(k+1/(n*h))/(k+1/((n-1)*h))
            matrix[0, -3+i] -= ratio/(m[i]*h*h)
    return eig_banded(matrix, lower=True, eigvals_only=True, select="i", select_range=(0, 3))


def critical(params, n, wall):
    """Zero of fourth eigenvalue with the threshold exterior imposed."""
    return brentq(lambda y: levels(params, y, n, wall, True)[3], .7, 1.02, xtol=2e-8)


def model():
    print("\nThree-channel model, gaps in MeV. y multiplies the heavy kinetic mass.")
    with (ROOT / "bo-static.csv").open() as stream:
        for row in csv.DictReader(stream):
            params = potential(row)
            print(row["ensemble"])
            trial(params)
            for y in (.5, .9, 1., 1.1):
                coarse = levels(params, y, 600)
                fine = levels(params, y)
                assert abs(fine[0]-coarse[0]) < .001
                print(f"  y={y:.1f} ground {-1000*fine[0]:.3f} mesh change {1000*abs(fine[0]-coarse[0]):.3f}")
            a = critical(params, 600, 3.)
            b = critical(params, 1200, 3.)
            c = critical(params, 1440, 3.6)
            assert abs(a-b) < .001 and abs(b-c) < .0001
            print(f"  fourth threshold y, 600/3.0, 1200/3.0, 1440/3.6: {a:.7f} {b:.7f} {c:.7f}")


if __name__ == "__main__":
    physical()
    matched()
    model()
