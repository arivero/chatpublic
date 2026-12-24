"""V_C averaged over O(10): closed formula in the real Gram matrix F only, compared with the 24 generators of SU(5) and with 45 generators of SO(10)"""
import numpy as np
import reference as ref
from reference import *
def vbar(F, G, g0=.01):
    """one 8x8 Gram matrix, double precision, straightforward version of the closed formula"""
    r, p, J, q = {}, {}, {}, {}
    for f, cs in enumerate(FC):
        j = np.linalg.inv(F[np.ix_(cs, cs)]); w = j.sum(1); r[f] = np.sqrt(w.sum()); pp = np.zeros(8); pp[cs] = w / r[f]; p[f] = pp; JJ = np.zeros((8, 8)); JJ[np.ix_(cs, cs)] = j; J[f] = JJ; q[f] = pp @ F
    tot = 0.
    for x, w in PTS:
        g = G[x]; ks = sorted(w, key=lambda f: len(FC[f])); a = [w[f] for f in ks]; K = len(ks); R = lambda i, j: r[ks[min(i, j)]] / r[ks[max(i, j)]]
        Z2 = sum(a[i] * a[j] * R(i, j) for i in range(K) for j in range(K)); t = [a[m] * (sum(a[k] * R(k, m) for k in range(m)) - sum(a[l] * R(m, l) for l in range(m + 1, K))) for m in range(K)]
        A = lambda i, j: p[ks[i]] @ (g * F) @ p[ks[j]]; E = lambda i, j: p[ks[i]] @ g @ p[ks[j]]; U = lambda i, j: p[ks[i]] @ g @ (p[ks[j]] * q[ks[i]]); Bp = lambda i: (g * (F - 1 / r[ks[i]] ** 2) * J[ks[i]]).sum()
        s = 0.
        for k in range(K):
            rk = r[ks[k]]; s += a[k] ** 2 * ((9 - len(FC[ks[k]])) * A(k, k) + Bp(k) + E(k, k) / rk ** 2)
            for l in range(k + 1, K):
                rl = r[ks[l]]; out = np.array([1. if (c in FC[ks[l]] and c not in FC[ks[k]]) else 0. for c in range(8)]); S = p[ks[k]] @ g @ out - E(k, l) / rl + R(k, l) * U(k, l)
                s += 2 * a[k] * a[l] * ((10 - len(FC[ks[l]]) - R(k, l) ** 2) * A(k, l) + R(k, l) * (Bp(k) + E(k, k) / rk ** 2) + S / rl)
        for m in range(K):
            for n in range(K): i, j = min(m, n), max(m, n); s -= t[m] * t[n] * (R(m, n) * A(m, n) - U(i, j) / r[ks[j]]) / Z2
        tot += s / Z2
    return 2.4 / 9 * KAPPA * g0 ** 2 * tot
if __name__ == "__main__":
    G = covariance(); rng = np.random.default_rng(5); X = rng.normal(size=(24, 8, 10)); X[12:18] += 2.5 * np.eye(10)[0]; X[18:] += 8 * np.eye(10)[0]; X /= np.linalg.norm(X, axis=-1, keepdims=True); su5 = direct(X, G); keep = ref.RT
    L = np.array([np.outer(np.eye(10)[a], np.eye(10)[b]) - np.outer(np.eye(10)[b], np.eye(10)[a]) for a in range(10) for b in range(a)]) * np.sqrt(2.4 / 9); ref.RT = L; so10 = direct(X, G); ref.RT = keep
    cl = np.array([vbar(x @ x.T, G) for x in X]); print("closed formula against 45 generators, largest relative difference: %.1e" % abs(cl / so10 - 1).max()); print("SU(5) / averaged: random mean %.4f rms %.4f | partly aligned mean %.4f rms %.4f | strongly aligned mean %.4f rms %.4f" % sum(((a.mean(), a.std()) for a in np.split(su5 / so10, [12, 18])), ()))
