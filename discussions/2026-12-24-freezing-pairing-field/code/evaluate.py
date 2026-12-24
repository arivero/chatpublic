"""Model II: energies per rotor (times a), by direct counting and by integrating dE/ds = <V + L>/s over s = (g0/.01)^2"""
import re, sys, glob, numpy as np
from collections import defaultdict
VMIN, V0, L0 = .04946, .3417, .0360          # L0: 8 <L_C>, multiplied by rho below
def load(files):
    R = []
    for fn in files:
        for l in open(fn):
            t = l.replace("|", " ").split(); 
            if len(t) < 60: continue
            d = dict(tag=t[0], L=int(t[2]), rho=float(t[4]), g=float(t[6]), br=float(t[8]), start=t[10], vm=int(t[12]), lm=int(t[14]), sw=int(t[16])); i = t.index("E"); d.update(E=float(t[i + 1]), dE=float(t[i + 2]), V=float(t[i + 4]), dV=float(t[i + 5]), rate=float(t[i + 7]), drate=float(t[i + 8]), Ls=float(t[i + 10])); i = t.index("a1"); d.update(a1=float(t[i + 1]), da1=float(t[i + 2]), a2=float(t[i + 4]), a3=float(t[i + 6])); i = t.index("S/N"); d.update(mG=float(t[i + 2]), mX=float(t[i + 5]), mM=float(t[i + 7]), mR=float(t[i + 9])); i = t.index("chi"); d.update(cG=float(t[i + 2]), cX=float(t[i + 4])); j = [k for k, w in enumerate(t) if w == "S"][0]; d.update(sG=float(t[j + 2]), sX=float(t[j + 4])); d["s"] = (d["g"] / .01) ** 2; R.append(d)
    return R
def integrate(r, v0=V0):
    l0 = L0 * r[0]["rho"]
    """r: list of runs of the moving state, one (L, rho). dE/ds = (V + Ls)/s; polynomial in s^(1/2) (the tail of V gives s^(3/2) terms)"""
    r = sorted(r, key=lambda d: d["s"]); s = np.array([d["s"] for d in r]); f = np.array([(d["V"] + d["Ls"]) / d["s"] for d in r]); w = 1 / np.array([max(d["dV"] / d["s"], 2e-4) for d in r]); s, f, w = np.r_[0, s], np.r_[v0 + l0, f], np.r_[1 / .0015, w]; K = min(6, len(s) - 2); A = np.stack([s ** (k / 2) for k in range(K)], 1); C = np.linalg.inv((A * w[:, None] ** 2).T @ A); p = C @ (A.T @ (w * w * f)); chi = (((A @ p - f) * w) ** 2).sum() / max(1, len(s) - K)
    B = lambda x: np.array([x ** (k / 2 + 1) / (k / 2 + 1) for k in range(K)]); return (lambda x: B(x) @ p), (lambda x: float(np.sqrt(B(x) @ C @ B(x) * max(1, chi)))), chi, p, C * max(1, chi), B
def crossing(r, rho, vmin=VMIN):
    from scipy.optimize import brentq
    E, dE, chi, p, C, B = integrate(r); h = lambda x, q=p: B(x) @ q - rho - vmin * x; x = brentq(h, .5 * rho, 8 * rho); q = np.random.default_rng(0).multivariate_normal(p, C, 300); xs = []
    for z in q:
        try: xs.append(brentq(lambda y: h(y, z), .5 * rho, 9 * rho))
        except ValueError: pass
    return x, np.std(xs), chi
if __name__ == "__main__":
    R = load(sys.argv[1:] or glob.glob("data/model2-*.txt")); G = defaultdict(list)
    for d in R: G[d["tag"], d["L"], d["rho"], d["start"], d["br"]].append(d)
    for k in sorted(G):
        r = sorted(G[k], key=lambda d: d["s"]); print("==", *k)
        mov = [d for d in r if d["rate"] > .45 * d["rho"] and d["a1"] < .12]; ti = integrate(mov) if len(mov) >= 7 and k[3] == "random" else None
        for d in r: print("  g0 %.4f s/rho %.2f | E %.4f(%.4f)%s frozen %.4f | V/s %.4f rate/rho %.3f | align %.3f %.3f %.3f | mG %.3f mX %.4f | S0 %.2f chi0*rho/2 %.2f" % (d["g"], d["s"] / d["rho"], d["E"], d["dE"], " int %.4f(%.4f)" % (ti[0](d["s"]), ti[1](d["s"])) if ti and d in mov else "", d["rho"] + VMIN * d["s"], d["V"] / d["s"], d["rate"] / d["rho"], d["a1"], d["a2"], d["a3"], d["mG"], d["mX"], d["sG"], d["cG"] * d["rho"] / 2))
        if ti:
            try: x, dx, chi = crossing(mov, k[2]); print("  crossing with the frozen line: s = %.3f(%.3f), g0 = %.5f(%.5f), s/rho = %.3f, chi2/dof %.1f" % (x, dx, .01 * x ** .5, .005 * dx / x ** .5, x / k[2], chi))
            except ValueError as e: print("  no crossing in range", e)
