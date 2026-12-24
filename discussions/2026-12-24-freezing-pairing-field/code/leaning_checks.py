"""Leaning, even and static state with the formulas of the source paper for the Standard Model group at the coupling ratios of 1 TeV (companion text, section 7).
Lost overlap from (S155) against the scaled fit; cube energy with the true generators and beyond lowest order. Couplings in units of g2.

First write configurations with the simulation (two minutes):
  export CZ=.74373 CW=.27682 ORB=1 DIMG=25.634 GROUP=1TeV
  DUMP=leaning ./floors 4 2 .0276 20 weak 300 100 41 0 1 run -
  DUMP=even ./floors 4 2 .0240 20 random 300 100 42 0 1 run -
Then:  python3 leaning_checks.py loss 5 30      (processes, resets)
       python3 leaning_checks.py energy 5 10 10 (processes, cubes, random fields)
"""
import sys, numpy as np
from multiprocessing import Pool
import reference as ref
R3, R1 = 2.7623, .536                                                    # g3^2/g2^2 and g1^2/g2^2 (SU(5) normalization) at 1 TeV
TA = ref.TA; col = [k for k in range(24) if np.allclose(TA[k][3:], 0) and np.allclose(TA[k][:, 3:], 0)]; wk = [k for k in range(20) if np.allclose(TA[k][:3], 0) and np.allclose(TA[k][:, :3], 0)]; assert len(col) == 8 and len(wk) == 2
T3 = np.diag([0, 0, 0, .5, -.5]).astype(complex); Y = np.diag([-2, -2, -2, 3, 3]) / (2 * np.sqrt(15)); SM = np.concatenate([np.sqrt(R3) * TA[col], TA[wk], [T3], [np.sqrt(R1) * Y], np.zeros((12, 5, 5))]).astype(complex)
iT = 1j * SM; RT = np.block([[iT.real, -iT.imag], [iT.imag, iT.real]]); ref.TA, ref.RT = SM, RT
import overlap_loss as OL, full_formula as FF, split_energy as SE
OL.RT = RT; FF.TA = SM; CZ, CW, DIMG = .74373, .27682, 25.634
n10 = np.eye(10)[0]; assert abs(sum(np.linalg.norm(t @ np.eye(10)[0])**2 for t in RT) - (4 / 3 * R3 + R1 / 15)) < 1e-3
def cubes(name): return np.fromfile("%s.cubes" % name, np.float32).reshape(-1, 8, 10).astype(float)
def static(n, rng):
    A = np.fromfile("data/static/N1TeVorb.bin", np.float32).reshape(4, 4, 4, 10).astype(float); out = []
    for _ in range(n): b = rng.integers(0, 4, 3); out.append([A[(b[2] + c[2]) % 4, (b[1] + c[1]) % 4, (b[0] + c[0]) % 4] for c in ref.CORNERS])
    return np.array(out)
def fitL(X): return ref.fit(X)[1] * 1.                                   # at g0=.01, 24 generators
def kink(a):                                                             # one reset: sum over its eight cubes of the loss exponent, fit and direct, at g2=.01
    k, GB = a; d = f = 0.
    for r in k.reshape(8, 91): X = r[:80].reshape(8, 10).astype(float); new = r[80:90].astype(float); o = int(r[90]); X2 = X.copy(); X2[o] = new; d += OL.loss(X, new, o, GB, steps=4); f += .5 * (fitL(X[None])[0] + fitL(X2[None])[0]) * DIMG / 24
    return f, d
def full(a):                                                             # cube energies at two couplings with the same random fields
    seed, XS, g = a; FF.TA = SM; B, z = FF.draw(np.random.default_rng(seed)); out = np.zeros((2, len(XS)))
    for i, g0 in enumerate((.002, g)):
        h = 2.5e-5; T1, T2, T3_ = FF.transports(g0 * B), FF.transports(ref.D * g0 * B), FF.transports(ref.D * g0 * B + h * z)
        for j, X in enumerate(XS): Y1, Y2, Y3 = FF.field(T1, X), FF.field(T2, X), FF.field(T3_, X); out[i, j] = ref.KAPPA * (2 * ref.LAM * ((Y1 - Y2)**2).sum() + g0**2 / 2 * (((Y3 - Y2) / h)**2).sum()) / (g0 / .01)**2
    return out
if __name__ == "__main__":
    mode, P = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(1); s = 7.6176; G = ref.covariance()
    if mode == "loss":
        GB = OL.cov_B()
        with Pool(P) as p:
            for lab, name in (("leaning .0276", "leaning"), ("even .0240", "even")):
                K = np.fromfile("%s.kinks" % name, np.float32).reshape(-1, 728)[:int(sys.argv[3])]; r = np.array(p.map(kink, [(k, GB) for k in K], chunksize=1)) * s; f, d = r.T
                print("%-14s %d resets, exponent at g2=.0276: fit %.4f direct %.4f (medians %.4f %.4f) ratio of means %.3f  <exp(fit-direct)> %.3f" % (lab, len(K), f.mean(), d.mean(), np.median(f), np.median(d), d.mean() / f.mean(), np.exp(f - d).mean()), flush=True)
    else:
        n = int(sys.argv[3]); S = {"leaning .0276": cubes("leaning"), "even .0240": cubes("even"), "static": static(40, rng)}; XS = [x[rng.permutation(len(x))[:n]] for x in S.values()]
        for lab, x in S.items():
            x = x[:60]; a = np.array([SE.split(SE.grams(c), G, (CZ, CW)) for c in x[:40]]); t = ref.direct(x, G); print("%-14s cube energy per (g/.01)^2, lowest order: averaged generators %.4f, true ones %.4f (same cubes %.4f)" % (lab, a.mean(), t.mean(), t[:40].mean()), flush=True)
        with Pool(P) as p: R = np.array(p.map(full, [(seed, np.concatenate(XS), .0276) for seed in range(int(sys.argv[4]))], chunksize=1)).mean(0)
        for i, lab in enumerate(S): lo, hi = R[0, i * n:(i + 1) * n], R[1, i * n:(i + 1) * n]; print("%-14s full formula at g2=.0276 over g2=.002: ratio of sums %.4f, median ratio %.4f, smallest %.3f" % (lab, hi.sum() / lo.sum(), np.median(hi / lo), (hi / lo).min()))
