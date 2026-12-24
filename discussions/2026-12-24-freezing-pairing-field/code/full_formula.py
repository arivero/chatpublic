"""V_C from eq. (S154) without expanding in g0: random gauge fields on 32^3, exact SU(5) transports, derivative by finite difference. Compared with the lowest order."""
import numpy as np, sys
from multiprocessing import Pool
from reference import *
N = 32; k = 2 * np.pi * np.fft.fftfreq(N); KK = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1); v_ = np.exp(1j * KK) - 1; w2 = (abs(v_) ** 2).sum(-1); nz = w2 > 0; w2s = np.where(nz, w2, 1.)
def split(f):                                                                          # field (24, N, N, N, 3) in momentum space -> longitudinal part
    return np.einsum("xyzi,axyzi->axyz", v_.conj(), f)[..., None] * v_ / w2s[..., None] * nz[..., None]
def draw(rng):
    f = np.fft.fftn(rng.normal(size=(24, N, N, N, 3)), axes=(1, 2, 3), norm="ortho"); T = f - split(f); B = np.fft.ifftn(T * (nz / np.sqrt(2 * np.sqrt(w2s)))[..., None], axes=(1, 2, 3), norm="ortho").real
    f = np.fft.fftn(rng.normal(size=(24, N, N, N, 3)), axes=(1, 2, 3), norm="ortho"); Lg = split(f); z = np.fft.ifftn(Lg + D * (f - Lg), axes=(1, 2, 3), norm="ortho").real
    s = np.r_[0:5]; c = lambda q: np.moveaxis(q[:, :5, :5, :5], 0, -1); return c(B), c(z)            # (5,5,5,3,24)
def expi(A):
    H = np.einsum("...a,aij->...ij", A, TA); e, U = np.linalg.eigh(H); return (U * np.exp(1j * e)[..., None, :]) @ np.swapaxes(U.conj(), -1, -2)
def transports(A):
    """U[c][x]: transport from corner c to site x, path in direction 1, then 2, then 3"""
    E = expi(A); Ed = np.swapaxes(E.conj(), -1, -2); T = np.zeros((8, 5, 5, 5, 5, 5), complex)
    for ci, c in enumerate(CORNERS):
        o = 4 * c; L1 = {o[0]: np.eye(5, dtype=complex)}
        for a in range(1, 5):
            x = o[0] + (a if o[0] == 0 else -a); L1[x] = (Ed if o[0] == 0 else E)[(x - 1 if o[0] == 0 else x), o[1], o[2], 0] @ L1[x + (-1 if o[0] == 0 else 1)]
        for x0 in range(5):
            L2 = {o[1]: L1[x0]}
            for a in range(1, 5): x = o[1] + (a if o[1] == 0 else -a); L2[x] = (Ed if o[1] == 0 else E)[x0, (x - 1 if o[1] == 0 else x), o[2], 1] @ L2[x + (-1 if o[1] == 0 else 1)]
            for x1 in range(5):
                m = L2[x1]; T[ci, x0, x1, o[2]] = m
                for a in range(1, 5): x = o[2] + (a if o[2] == 0 else -a); m = (Ed if o[2] == 0 else E)[x0, x1, (x - 1 if o[2] == 0 else x), 2] @ m; T[ci, x0, x1, x] = m
    return T
AY = np.zeros((256, 27)); XY = np.array([x for x, _ in PTS])
for i, (x, w) in enumerate(PTS):
    for f, a in w.items(): AY[i, f] = a
def field(T, X):
    Z = np.einsum("cxyzij,cj->xyzci", T, X[:, :5] + 1j * X[:, 5:]); R = np.concatenate([Z.real, Z.imag], -1); P = np.zeros((5, 5, 5, 27, 10))
    for f, cs in enumerate(FC): M = R[..., cs, :]; F = M @ np.swapaxes(M, -1, -2); w = np.linalg.solve(F, np.ones(F.shape[:-1] + (1,))); q = (np.swapaxes(M, -1, -2) @ w)[..., 0]; P[..., f, :] = q / np.linalg.norm(q, axis=-1, keepdims=True)
    Y = np.einsum("yf,yfi->yi", AY, P[XY[:, 0], XY[:, 1], XY[:, 2]]); return Y / np.linalg.norm(Y, axis=1)[:, None]
def job(a):
    seed, g0s, XS = a; rng = np.random.default_rng(seed); B, z = draw(rng); out = np.zeros((len(g0s), len(XS)))
    for i, g0 in enumerate(g0s):
        h = 2.5e-5; T1, T2, T3 = transports(g0 * B), transports(D * g0 * B), transports(D * g0 * B + h * z)
        for j, X in enumerate(XS): Y1, Y2, Y3 = field(T1, X), field(T2, X), field(T3, X); out[i, j] = KAPPA * (2 * LAM * ((Y1 - Y2) ** 2).sum() + g0 ** 2 / 2 * (((Y3 - Y2) / h) ** 2).sum()) / (g0 / .01) ** 2
    return out
if __name__ == "__main__":
    G = covariance(); rng = np.random.default_rng(8); u = rng.normal(size=(400, 8, 10)); u /= np.linalg.norm(u, axis=-1, keepdims=True); T = np.array([np.trace(np.linalg.inv(x @ x.T)) for x in u]); names, XS = [], []
    for lab, sel in (("random, T near 20", (T > 17) & (T < 23)), ("random, T near 40", (T > 35) & (T < 45)), ("random, T near 150", (T > 110) & (T < 200))): names.append(lab); XS.append(u[np.flatnonzero(sel)[0]])
    names.append("orthonormal"); XS.append(equal_overlap(0., rng)[0])
    for th in (.3, .1, .03, .01, .001): names.append("aligned, spread %.3f" % th); XS.append(equal_overlap(np.cos(th) ** 2, rng)[0])
    g0s = (.01, .03, .05); n = int(sys.argv[1])
    with Pool(int(sys.argv[2])) as p: R = np.array(p.map(job, [(s, g0s, XS) for s in range(n)], chunksize=1))
    m, e = R.mean(0), R.std(0) / n ** .5
    for j, lab in enumerate(names): print("%-24s lowest order %.4f |" % (lab, direct(XS[j][None], G)[0]), "  ".join("g0 %.2f: %.4f(%.4f)" % (g0s[i], m[i, j], e[i, j]) for i in range(3)))
