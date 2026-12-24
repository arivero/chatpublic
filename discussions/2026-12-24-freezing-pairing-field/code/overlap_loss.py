"""Lost overlap of one reset, eq. (S155), to lowest order in g0: l_C = (kappa/2)(1-d)^2 sum_y < |dY_new[B] - R dY_old[B]|^2 >, with R the parallel transport along Craig's path (S11C) at flat links.
Compared with the printed fit [L_C(X) + L_C(X~)]/2."""
import numpy as np, sys
from reference import *
def cov_B(n=32):
    k = 2 * np.pi * np.fft.fftfreq(n); K = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1); v = np.exp(1j * K) - 1; w2 = (abs(v) ** 2).sum(-1); z = (w2 > 0)[..., None, None]; w2s = np.where(w2 > 0, w2, 1.)
    C = np.fft.ifftn((np.eye(3) - v[..., :, None] * v[..., None, :].conj() / w2s[..., None, None]) / (2 * np.sqrt(w2s))[..., None, None] * z, axes=(0, 1, 2)).real; G = np.zeros((5, 5, 5, 8, 8))
    def path(c, x):
        p, out = list(4 * c), []
        for i in range(3):
            while p[i] < x[i]: out.append((tuple(p), i, 1)); p[i] += 1
            while p[i] > x[i]: p[i] -= 1; out.append((tuple(p), i, -1))
        return out
    for x in itertools.product(range(5), repeat=3):
        P = [path(c, x) for c in CORNERS]
        for a in range(8):
            for b in range(a, 8): G[x][a, b] = G[x][b, a] = sum(s * t * C[p[0] - q[0], p[1] - q[1], p[2] - q[2], i, j] for p, i, s in P[a] for q, j, t in P[b])
    return G
AY = np.zeros((256, 27)); XY = np.array([x for x, _ in PTS])
for i, (x, w) in enumerate(PTS):
    for f, a in w.items(): AY[i, f] = a
def poles(X, extra=None, k=None):
    """pole of every face; with extra, the list of a face containing corner k has one more member"""
    P = np.zeros((27, 10))
    for f, cs in enumerate(FC):
        M = X[cs].T
        if extra is not None and k in cs: M = np.concatenate([M, extra[:, None]], 1)
        w = np.linalg.solve(M.T @ M, np.ones(M.shape[1])); q = M @ w; P[f] = q / np.linalg.norm(q)
    return P
def response(X):
    P = poles(X); DP = np.zeros((27, 8, 24, 10)); RX = np.einsum("aij,cj->cai", RT, X)
    for f, cs in enumerate(FC):
        M = X[cs].T; J = np.linalg.inv(M.T @ M); w = J.sum(1); r = np.sqrt(w.sum()); Mt = M @ J
        for i, c in enumerate(cs): v = RX[c]; DP[f, c] = w[i] / r * (v - v @ Mt @ M.T) - np.outer(v @ P[f], Mt[:, i] - P[f] * w[i] / r)
    Z = AY @ P; r = np.linalg.norm(Z, axis=1); Y = Z / r[:, None]; d = np.einsum("yf,fcai->ycai", AY, DP, optimize=True) / r[:, None, None, None]; return Y, d - np.einsum("ycai,yi,yj->ycaj", d, Y, Y, optimize=True)
def loss(X, new, k, GB, g0=.01, steps=4):
    X2 = X.copy(); X2[k] = new; Y0, d0 = response(X); Y1, d1 = response(X2); Pa, Pu, Pb = poles(X), poles(X, new, k), poles(X2); has = np.array([k in cs for cs in FC]); dim = np.array([int(np.log2(len(cs))) for cs in FC]); cur = Pa.copy(); Y = Y0; v = d0
    for A, B, order in ((Pa, Pu, (3, 2, 1, 0)), (Pu, Pb, (0, 1, 2, 3))):
        for h in order:
            sel = has & (dim == h)
            for s in range(1, steps + 1):
                q = A[sel] + (B[sel] - A[sel]) * s / steps; cur[sel] = q / np.linalg.norm(q, axis=1)[:, None]; Z = AY @ cur; N = Z / np.linalg.norm(Z, axis=1)[:, None]; S = Y + N; v = v - np.einsum("ycai,yi,yj->ycaj", v, S, S / (1 + (Y * N).sum(1))[:, None], optimize=True) + 2 * np.einsum("ycai,yi,yj->ycaj", v, Y, N, optimize=True); Y = N
    assert abs(Y - Y1).max() < 1e-8; D = d1 - v; return KAPPA / 2 * (1 - D_) ** 2 * g0 ** 2 * np.einsum("ycd,ycai,ydai->", GB[XY[:, 0], XY[:, 1], XY[:, 2]], D, D, optimize=True)
D_ = D
if __name__ == "__main__":
    from multiprocessing import Pool
    GB = cov_B(); rng = np.random.default_rng(3); u = lambda *s: (lambda z: z / np.linalg.norm(z, axis=-1, keepdims=True))(rng.normal(size=s + (10,)))
    A = np.fromfile("data/frozen_lattice.bin", np.float32).reshape(4, 4, 4, 10).astype(float)          # z, y, x
    def cube(kind):
        if kind == "random": return u(8)
        if kind == "eight directions": X = u(8) * .3; X[np.arange(8), np.arange(8)] += 1; return X / np.linalg.norm(X, axis=1)[:, None]
        if kind == "aligned, cheapest": b = rng.integers(0, 4, 3); return np.array([A[(b[2] + c[2]) % 4, (b[1] + c[1]) % 4, (b[0] + c[0]) % 4] for c in CORNERS])
        e = float(kind.split()[1]); X = u(8) * e; X[:, 0] += 1; return X / np.linalg.norm(X, axis=1)[:, None]
    for kind in ("random", "eight directions", "aligned, cheapest", "leaning 1.0", "leaning 0.5"):
        d, f, c2 = [], [], []
        for i in range(60): X = cube(kind); k = int(rng.integers(0, 8)); n = u(); X2 = X.copy(); X2[k] = n; d.append(loss(X, n, k, GB)); f.append(.5 * (fit(X[None])[1][0] + fit(X2[None])[1][0])); c2.append(loss(X, n, k, GB, steps=8) if i < 8 else np.nan)
        d, f = np.array(d), np.array(f); print("%-18s direct: median %.5f mean %.5f | fit: median %.5f mean %.5f | direct/fit, medians %.2f | steps 8/4: %.3f" % (kind, np.median(d), d.mean(), np.median(f), f.mean(), np.median(d) / max(np.median(f), 1e-9), np.nanmean(np.array(c2)[:8] / d[:8])))
