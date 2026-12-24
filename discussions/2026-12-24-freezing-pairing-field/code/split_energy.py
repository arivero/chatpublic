"""Cube energy for a gauge group acting separately on the six colour and the four weak components: closed formula in the two Gram matrices F^z, F^w,
averaged over O(6) x O(4), with strengths c_z, c_w (sum over generators of |t n|^2 is 5 c_z |z|^2 + 3 c_w |w|^2). Checked against the sum over generators."""


import numpy as np
import reference as ref
from reference import covariance, FC, PTS, KAPPA, direct
Z, W = [0, 1, 2, 5, 6, 7], [3, 4, 8, 9]
def split(Fr, G, c, g0=.01, pts=None):
    F = Fr[0] + Fr[1]; nr = (6, 4); f = {}
    for k, cs in enumerate(FC):
        j = np.linalg.inv(F[np.ix_(cs, cs)]); w = j.sum(1); r = np.sqrt(w.sum()); p = np.zeros(8); p[cs] = w / r; J = np.zeros((8, 8)); J[np.ix_(cs, cs)] = j; i = np.zeros(8); i[cs] = 1
        f[k] = dict(r=r, p=p, J=J, i=i, n=len(cs), q=[p @ X for X in Fr], t=[(J * X).sum() for X in Fr], be=[(X * J).sum(1) for X in Fr], R=[X - X @ J @ X for X in Fr])
    tot = 0.
    for x, w in (PTS if pts is None else pts):
        g = G[x]; ks = sorted(w, key=lambda k: len(FC[k])); a = [w[k] for k in ks]; K = len(ks); rho = lambda i, j: f[ks[min(i, j)]]["r"] / f[ks[max(i, j)]]["r"]
        Z2 = sum(a[i] * a[j] * rho(i, j) for i in range(K) for j in range(K)); t = [a[m] * (sum(a[k] * rho(k, m) for k in range(m)) - sum(a[l] * rho(m, l) for l in range(m + 1, K))) for m in range(K)]; s = 0.
        for r in (0, 1):
            if c[r] == 0: continue
            X = Fr[r]; phi = lambda i, j: f[ks[i]]["q"][r] @ f[ks[j]]["p"]; e = 0.
            for i in range(K):
                for l in range(i, K):
                    k_, l_ = f[ks[i]], f[ks[l]]; rk = rho(i, l); pk, pl, qk, ql = k_["p"], l_["p"], k_["q"][r], l_["q"][r]
                    psi_l = (ql @ l_["J"]); psi_k = (ql @ k_["J"]); br = psi_l - pl * phi(l, l) - psi_k + pl * rk * phi(i, l)      # P_l . P_r (mu^l - ...), already zero outside
                    A = np.outer(pk, pl) * (nr[r] - l_["t"][r]) - np.outer(pk, br); H = k_["J"] - np.outer(pk, pk)
                    b2 = l_["be"][r] * l_["i"] - pl * ql - k_["be"][r] * k_["i"] + pl * rk * qk
                    M = X * A + H * (X * phi(i, l) - np.outer(ql, qk)) - np.outer(pk, pl) * l_["R"][r] + np.outer(pk * ql, b2)
                    e += (1 if i == l else 2) * a[i] * a[l] * (g * M).sum()
            U = sum(t[m] * np.outer(f[ks[m]]["p"], f[ks[m]]["q"][r]) for m in range(K)); T = sum(t[m] * t[n] * np.outer(f[ks[m]]["p"], f[ks[n]]["p"]) * phi(m, n) for m in range(K) for n in range(K)); s += c[r] * (e - (g * (X * T - U * U.T)).sum() / Z2)
        tot += s / Z2
    return KAPPA * g0 ** 2 * tot
def generators(cz, cw):
    out = []
    for idx, c in ((Z, cz), (W, cw)):
        for i in idx:
            for j in idx:
                if i > j: m = np.zeros((10, 10)); m[i, j], m[j, i] = np.sqrt(c), -np.sqrt(c); out.append(m)
    return np.array(out)
def grams(X): return X[:, Z] @ X[:, Z].T, X[:, W] @ X[:, W].T
if __name__ == "__main__":
    G = covariance(); rng = np.random.default_rng(3); X = rng.normal(size=(12, 8, 10)); X[4:8, :, 3] += 3; X[8:, :, 0] += 2; X /= np.linalg.norm(X, axis=-1, keepdims=True)
    for cz, cw in ((.5, .5), (.28, .30), (.28, 0.), (0., .3)):
        keep = ref.RT; ref.RT = generators(cz, cw); d = direct(X, G); ref.RT = keep; v = np.array([split(grams(x), G, (cz, cw)) for x in X]); print("c_z %.2f c_w %.2f: largest relative difference %.1e" % (cz, cw, abs(v / d - 1).max()))
