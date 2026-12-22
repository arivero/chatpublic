"""Residual of nuclear mass responses after the free-nucleon subtractions.

R_A = X(A,Z) - Z X_p - N X_n = -dB/dlog T, with B the positive nuclear binding.
Inputs are typed from the named sources; see ../notes/binding_response.md.
Signed by Claude Sonnet 5.6, 22 December 2026. Unreviewed.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
NUCLEI = ["2H", "3H", "3He", "4He"]
ZN = {"2H": (1, 1), "3H": (1, 2), "3He": (2, 1), "4He": (2, 2)}

# Flambaum and Wiringa, arXiv:0709.0077v2, Tables II (p. 24), III and IV (p. 25).
# Columns: (mN + deltaN), deltaDelta, mpi (full), mV.  d(ln E)/d(ln m_H).
# mpi (full) is (+TPE-L) for AV14 and AV28, (+TNI) for AV18+UIX; the deuteron
# has no three-body force, so its AV18 entry is (+TPE-L).
FW = {
    "AV14": {"2H": (13.03, -5.12, -4.31, 22.92), "3H": (12.32, -7.35, -4.53, 29.36),
             "3He": (13.17, -7.82, -4.85, 31.30), "4He": (9.03, -5.89, -3.47, 23.60)},
    "AV18+UIX": {"2H": (17.82, -10.36, -6.74, 41.74), "3H": (16.56, -12.20, -6.91, 47.98),
                 "3He": (17.73, -13.02, -7.40, 51.23), "4He": (11.86, -9.16, -5.12, 36.34)},
}
AV28_D = (13.06, -5.15, -4.02, 20.88)  # Table II; here the columns are mN, mDelta
FW_TABLE_V = {"AV14": (-0.84, -0.89, -0.96, -0.69),
              "AV18+UIX": (-1.39, -1.44, -1.55, -1.08)}
# Mass-only mN rows (kinetic term alone) and mpi (OPE) rows, for the term split.
MN_KIN = {"AV14": (8.63, 6.00, 6.44, 3.97), "AV18+UIX": (8.90, 6.07, 6.54, 3.99)}
MPI_OPE = {"AV14": (-1.55, -0.45, -0.50, -0.20), "AV18+UIX": (-1.40, -0.37, -0.42, -0.19)}

# Hadron sigma terms sigma_H/m_H in the order (N, Delta, pi, V).
SIGMA = {
    # 0709.0077 p. 16: Dyson-Schwinger values; V is their average 0.03.
    "DSE": (0.064, 0.041, 0.498, 0.030),
    # Berengut et al., arXiv:1301.1738v2: N eq. (2.4) p. 7, pi and rho Table I;
    # omega = rho is the assumption of that paper; Delta is kept from DSE.
    "update": (0.048, 0.041, 0.494, 0.058),
}

# Chiral EFT calibration on the deuteron: 1301.1738v2 eq. (4.1) p. 25.
KD, KD_UP, KD_DOWN = -0.86, 0.45, 0.50
KAS, KAS_UP, KAS_DOWN = 2.3, 1.9, 1.8          # 1S0 scattering length, eq. (4.1)
PIONLESS = {"3H": (0.12, 1.41), "3He": (0.12, 1.41), "4He": (0.037, 0.74)}  # eq. (5.2) p. 27
# Common variation of c, b, t masses at fixed high-scale coupling, leading order.
A_T = 3 * 2 / 27

# NIST ASD ionization energies (eV).
I_H, I_HE1, I_HE2 = 13.598434599702, 24.587389011, 54.4177655282


def bindings():
    """Nuclear binding energies (MeV) from AME2020 atomic mass excesses."""
    rows = {}
    with open(HERE.parent / "data" / "ame2020_mass_table.csv") as handle:
        for row in csv.DictReader(handle):
            rows[(int(row["Z"]), int(row["N"]))] = float(row["mass_excess_keV"])
    out = {}
    for name, (z, n) in ZN.items():
        atomic = z * rows[(1, 0)] + n * rows[(0, 1)] - rows[(z, n)]
        electrons = (I_HE1 + I_HE2 - 2 * I_H) / 1000 if z == 2 else 0.0  # keV
        out[name] = (atomic - electrons) / 1000
    return out


def light_k(model, sigma):
    return {a: sum(d * s for d, s in zip(FW[model][a], SIGMA[sigma])) for a in NUCLEI}


def toy_sum_rule():
    """Central two-Yukawa toy deuteron (illustrative parameters, no fit to data)."""
    hbarc, mass = 197.327, 938.9
    a, b, rep = 1.4, 0.5, 600.0  # fm, fm, MeV

    def binding(att, rep_, m, a_, b_, rmax=35.0, n=3000):
        # Uniform grid for u(r) with u(0) = u(rmax) = 0.
        h = rmax / (n + 1)
        r = h * np.arange(1, n + 1)
        kin = hbarc**2 / m / h**2
        v = -att * np.exp(-r / a_) / (r / a_) + rep_ * np.exp(-r / b_) / (r / b_)
        off = np.full(n - 1, -kin)
        return -eigh_tridiagonal(2 * kin + v, off, select="i", select_range=(0, 0))[0][0]

    att = brentq(lambda x: binding(x, rep, mass, a, b) - 2.2246, 100, 600, xtol=1e-10)

    def dlog(scale_strength, eps=1e-4):
        vals = []
        for lam in (1 + eps, 1 - eps):
            st = lam if scale_strength else 1.0
            vals.append(np.log(binding(att * st, rep * st, mass * lam, a / lam, b / lam, 35.0 / lam)))
        return (vals[0] - vals[1]) / (2 * eps)

    fine = binding(att, rep, mass, a, b, n=6000)
    assert abs(fine - 2.2246) < 0.02
    assert abs(dlog(True) - 1) < 1e-3
    return att, dlog(True), dlog(False)


def main():
    b = bindings()
    print("B_nuc (MeV):", ", ".join(f"{a} {b[a]:.6f}" for a in NUCLEI))

    print("\n1. Dilation sum rule: sum over hadron masses of d ln E/d ln m (exact value 1)")
    for model in FW:
        for a in NUCLEI:
            total = sum(FW[model][a])
            print(f"   {model:9s} {a:4s} sum {total:7.2f}   missing derivatives {1 - total:8.2f}")
    print(f"   AV28      2H   sum {sum(AV28_D):7.2f}   missing derivatives {1 - sum(AV28_D):8.2f}")
    att, full, frozen = toy_sum_rule()
    print(f"   toy (attraction {att:.2f} MeV): strengths scaled {full:.4f}, strengths frozen {frozen:.2f}")

    print("\n2. Light-mass direction: K = d ln B/d ln m_q at fixed Lambda")
    for sigma in SIGMA:
        for model in FW:
            k = light_k(model, sigma)
            print(f"   {sigma:6s} {model:9s} " + " ".join(f"{a} {k[a]:6.3f}" for a in NUCLEI))
    for model in FW:
        for i, a in enumerate(NUCLEI):
            assert abs(light_k(model, "DSE")[a] - FW_TABLE_V[model][i]) < 0.008
    print("   DSE values reproduce Table V of 0709.0077")

    print("\n   Residual R = -K B (MeV), per Hamiltonian, no calibration")
    for sigma in SIGMA:
        for model in FW:
            k = light_k(model, sigma)
            print(f"   {sigma:6s} {model:9s} " + " ".join(f"{a} {-k[a] * b[a]:6.2f}" for a in NUCLEI))

    print("\n   Term split of R (MeV), DSE: kinetic, delta_N, delta_Delta, OPE, rest of mpi, mV")
    s_n, s_d, s_pi, s_v = SIGMA["DSE"]
    for model in FW:
        for i, a in enumerate(NUCLEI):
            mn, dd, mpi, mv = FW[model][a]
            kin, ope = MN_KIN[model][i], MPI_OPE[model][i]
            parts = (kin * s_n, (mn - kin) * s_n, dd * s_d, ope * s_pi, (mpi - ope) * s_pi, mv * s_v)
            print(f"   {model:9s} {a:4s} " + " ".join(f"{-p * b[a]:7.2f}" for p in parts))

    print("\n3. Ratios kappa = K_A/K_d, heavy direction uses (1-K_d*kappa)")
    kappa = {}
    for sigma in SIGMA:
        for model in FW:
            k = light_k(model, sigma)
            kappa[sigma, model] = {a: k[a] / k["2H"] for a in NUCLEI}
            print(f"   {sigma:6s} {model:9s} " + " ".join(f"{a} {kappa[sigma, model][a]:6.3f}" for a in NUCLEI))

    print("\n4. Calibrated on the deuteron (K_d = -0.86 +0.45 -0.50), MeV")
    print("   columns: central, upper calibration error, lower, Hamiltonian half-spread, R_A/R_d")
    for direction in ("light", "heavy"):
        for a in NUCLEI:
            vals, ks = [], []
            for model in FW:
                kp = kappa["DSE", model][a]
                k = KD * kp
                ks.append(kp)
                vals.append(-k * b[a] if direction == "light" else -A_T * (1 - k) * b[a])
            mid, half = np.mean(vals), abs(vals[0] - vals[1]) / 2
            kp = np.mean(ks)
            if direction == "light":
                up, down = kp * b[a] * KD_DOWN, kp * b[a] * KD_UP
                ref = -KD * b["2H"]
            else:
                up, down = A_T * kp * b[a] * KD_UP, A_T * kp * b[a] * KD_DOWN
                ref = -A_T * (1 - KD) * b["2H"]
            print(f"   {direction} {a:4s} {mid:7.2f} +{up:5.2f} -{down:5.2f}  +-{half:4.2f}   {mid / ref:6.2f}")
        upd = [KD * kappa["update", m][a] for m in FW for a in NUCLEI]
        out = []
        for i, a in enumerate(NUCLEI):
            v = [-upd[i] * b[a], -upd[i + 4] * b[a]]
            if direction == "heavy":
                v = [-A_T * (1 - upd[i]) * b[a], -A_T * (1 - upd[i + 4]) * b[a]]
            out.append(f"{a} {np.mean(v):.2f}+-{abs(v[0] - v[1]) / 2:.2f}")
        print(f"   {direction} with updated sigma terms: " + ", ".join(out))

    print("\n5. Cross-checks from chiral EFT")
    for a, (cs, cd) in PIONLESS.items():
        k = cs * KAS + cd * KD
        heavy = [(1 - cs * x - cd * y) * b[a] / ((1 - y) * b["2H"])
                 for x in (KAS - KAS_DOWN, KAS + KAS_UP) for y in (KD - KD_DOWN, KD + KD_UP)]
        central = (1 - k) * b[a] / ((1 - KD) * b["2H"])
        print(f"   {a}: K {k:.2f}, light R {-k * b[a]:.2f}, heavy R {-A_T * (1 - k) * b[a]:.2f};"
              f" heavy R/R_d {central:.1f} (corners {min(heavy):.1f} to {max(heavy):.1f});"
              f" per binding {(1 - k) / (1 - KD):.2f}")
    print(f"   deuteron heavy R {-A_T * (1 - KD) * b['2H']:.3f}")
    # Epelbaum et al., arXiv:1303.4856: eqs. (57), (15) and (94).
    # The slopes of eq. (94) derive from the two-body analysis of 1301.1738.
    abar_s, abar_t = 0.29, -0.18
    k_pi = 1.652 * abar_s + 3.401 * abar_t - 0.185
    k_q = 0.494 * k_pi
    err = 0.494 * np.hypot(1.652 * 0.25, 3.401 * 0.10)
    print(f"   1303.4856 4He: K^pi {k_pi:.3f}, K^q {k_q:.3f} +-{err:.2f}, R {-k_q * b['4He']:.1f} +-{err * b['4He']:.1f}")


if __name__ == "__main__":
    main()
