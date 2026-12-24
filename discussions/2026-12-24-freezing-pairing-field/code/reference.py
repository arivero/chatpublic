"""Reference for V_C: eq. (S154) of Craig to lowest order in g0, with the exact Gaussian covariance of the links (no random fields).
Also the printed fit (Table S3). Orientations: real 10-vectors (Re, Im) of C^5. Corner c = bits (c1,c2,c3)."""
import numpy as np, itertools
KAPPA, LAM, D = 1.2, 1.5353, .8
def generators():
    g = []
    for a in range(5):
        for b in range(a + 1, 5):
            m = np.zeros((5, 5), complex); m[a, b] = m[b, a] = .5; g.append(m)
            m = np.zeros((5, 5), complex); m[a, b] = -.5j; m[b, a] = .5j; g.append(m)
    for k in range(1, 5):
        m = np.diag([1.] * k + [-k] + [0.] * (4 - k)).astype(complex); g.append(m / np.sqrt(2 * k * (k + 1)))
    return np.array(g)
TA = generators(); assert TA.shape == (24, 5, 5) and np.allclose(np.einsum("aij,bji->ab", TA, TA).real, np.eye(24) / 2)
_iT = 1j * TA; RT = np.block([[_iT.real, -_iT.imag], [_iT.imag, _iT.real]])          # real 10x10 matrices of i t^a
CORNERS = np.array(list(itertools.product((0, 1), repeat=3)))                       # index = 4 c1 + 2 c2 + c3
def covariance(n=32, order=(0, 1, 2), d=D, lam=LAM):
    """G[x][c,c'] = sum over path links of 2 Lam (1-d)^2 <B B> + 1/2 <zeta zeta>, in units g0^2, per colour; x in {0..4}^3"""
    k = 2 * np.pi * np.fft.fftfreq(n); K = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1); v = np.exp(1j * K) - 1; w2 = (abs(v) ** 2).sum(-1); w = np.sqrt(w2); w2s = np.where(w2 > 0, w2, 1.); ws = np.sqrt(w2s)
    PL = v[..., :, None] * v[..., None, :].conj() / w2s[..., None, None]; PT = np.eye(3) - PL; z = (w2 > 0)[..., None, None]
    S = (2 * lam * (1 - d) ** 2 * PT / (2 * ws[..., None, None]) + .5 * (PL + d * d * PT)) * z + .5 * d * d * np.eye(3) * (~z)
    C = np.fft.ifftn(S, axes=(0, 1, 2)).real                                         # C[r][i,j] = <A_i(x+r) A_j(x)>
    def path(c, x):
        p, out = list(4 * c), []
        for i in order:
            while p[i] < x[i]: out.append((tuple(p), i, 1)); p[i] += 1
            while p[i] > x[i]: p[i] -= 1; out.append((tuple(p), i, -1))
        return out
    G = np.zeros((5, 5, 5, 8, 8))
    for x in itertools.product(range(5), repeat=3):
        P = [path(c, x) for c in CORNERS]
        for a in range(8):
            for b in range(a, 8): G[x][a, b] = G[x][b, a] = sum(s * t * C[p[0] - q[0], p[1] - q[1], p[2] - q[2], i, j] for p, i, s in P[a] for q, j, t in P[b])
    return G
FACES = [(np.array(f)) for f in itertools.product((0, 1, -1), repeat=3)]             # -1 = free
FIDX = {tuple(f): i for i, f in enumerate(FACES)}; FC = [[c for c in range(8) if all(f[i] in (-1, CORNERS[c][i]) for i in range(3))] for f in FACES]
def points():
    out = []
    for x in itertools.product(range(5), repeat=3):
        for eta in itertools.product((1, -1), repeat=3):
            if eta[0] * eta[1] * eta[2] != 1: continue
            y = np.array(x) + np.array(eta) / 4
            if (y < 0).any() or (y > 4).any(): continue
            b = abs(y - 2) / 2; near = (y > 2).astype(int); cuts = sorted(set([0., 1.] + list(b))); w = {}
            for lo, hi in zip(cuts[:-1], cuts[1:]): u = (lo + hi) / 2; f = tuple(int(near[i]) if b[i] > u else -1 for i in range(3)); w[FIDX[f]] = w.get(FIDX[f], 0) + hi - lo
            out.append((x, w))
    assert len(out) == 256; return out
PTS = points()
def direct(X, G, g0=.01):
    """X: (B, 8, 10) unit vectors. Returns V_C (B,)"""
    X = np.asarray(X, float); B = len(X); P = np.zeros((B, 27, 10)); DP = np.zeros((B, 27, 8, 10, 10)); I = np.eye(10)
    for f, cs in enumerate(FC):
        M = np.swapaxes(X[:, cs], 1, 2); F = np.swapaxes(M, 1, 2) @ M; J = np.linalg.inv(F); w = J.sum(-1); n = w.sum(-1); q = (M @ w[..., None])[..., 0]; r = np.sqrt(n); P[:, f] = q / r[:, None]
        Mt = M @ J; Pi = Mt @ np.swapaxes(M, 1, 2)
        for i, c in enumerate(cs): DP[:, f, c] = (w[:, i] / r)[:, None, None] * (I - Pi) - np.einsum("bi,bj->bij", Mt[:, :, i] - P[:, f] * (w[:, i] / r)[:, None], P[:, f])
    RX = np.einsum("aij,bcj->bcai", RT, X)                                            # i t^a X_c
    dP = np.einsum("bfcij,bcaj->bfcai", DP, RX, optimize=True); V = np.zeros(B)
    for x, w in PTS:
        Z = sum(a * P[:, f] for f, a in w.items()); r = np.sqrt((Z * Z).sum(-1)); Y = Z / r[:, None]; dZ = sum(a * dP[:, f] for f, a in w.items()); dY = (dZ - np.einsum("bcai,bi,bj->bcaj", dZ, Y, Y, optimize=True)) / r[:, None, None, None]
        V += np.einsum("cd,bcai,bdai->b", G[x], dY, dY, optimize=True)
    return KAPPA * g0 ** 2 * V
CV = np.array([18.0833, 5.26398, -44.9871, -7.18949, 16.0464, 123.241, 31.3967, 52.5536, .466871, 4.60928, .235733, -3.13632, -15.0422, -.391170]) * 1e-3
CL = np.array([23.9079, -32.9866, -47.9887, -14.7059, 188.407, 329.348, 111.616, 11.7335, -5.30730, 9.10288, 1.24242, 3.67447, 10.9902, -23.4913]) * 1e-5
DIST = np.array([[sum(CORNERS[a] != CORNERS[b]) for b in range(8)] for a in range(8)])
def features(X):
    F = X @ np.swapaxes(X, 1, 2); f = [np.ones(len(X))]
    for p in (1, 2): f += [(F ** p)[:, DIST == j].mean(-1) for j in (1, 2, 3)]
    sb = (F ** 2)[:, DIST > 0].mean(-1); J = np.linalg.inv(F + .002 * np.eye(8)); T = np.trace(J, axis1=1, axis2=2); s = J.sum(-1); h = 1 / s.sum(-1); u = h * (s * s).sum(-1)
    return np.stack(f + [(1.02 / (1.02 + F[:, DIST == 1])).mean(-1), T, u, T ** 1.5, T * h, u * h, T * sb], -1), T
def fit(X, g0=.01):
    f, T = features(np.asarray(X, float)); s = (g0 / .01) ** 2; return np.maximum(f @ CV, 0) * s, np.minimum(np.maximum(f @ CL, 0) * s, 4.), T
def equal_overlap(F, rng=None):
    M = np.linalg.cholesky((1 - F) * np.eye(8) + F * np.ones((8, 8))); X = np.zeros((1, 8, 10)); X[0, :, :8] = M
    if rng is not None: Q = np.linalg.qr(rng.normal(size=(10, 10)))[0]; X = X @ Q
    return X
