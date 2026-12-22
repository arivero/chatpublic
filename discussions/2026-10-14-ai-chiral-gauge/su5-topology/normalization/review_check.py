"""Referee recomputation of D_* for "Normalizing a chiral SU(5) vertex at fixed flux" (23 December 2026).

    OPENBLAS_NUM_THREADS=1 python3 review_check.py          (about half a minute; NumPy, SciPy, mpmath)

Nothing here is taken from the article's scripts.  The three ingredients are obtained as follows.

1. Second-order magnetic symbol of K = upper block of 1_{H>0}: resolvent of the 4x4 Wilson symbol,
   R1 = -R C1(A,R), R2 = -R [C1(A,R1) + C2(A,R)], contour integral around the positive level
   (the article expands the inverse square root of H*H instead).
2. Lattice finite part: subtract the periodic model
       M_s = alpha/(khat+s)^2 + sum_j beta_j sin^2 p_j/(khat+s)^3,   khat = sum_j sin^2(p_j/2),
   whose Brillouin-zone integrals are Bessel integrals with finite parts g2, g3
   (the article subtracts a radial finite part sector by sector).  g2 is the Luescher-Weisz constant F0.
3. Torus finite parts: closed forms with zeta'(-1) plus a winding sum of Bessel K1 functions
   (the article uses heat quadrature and a Hurwitz sum).

Extras: exact Bloch (Hofstadter) matrices at flux 2 pi/q test the symbol integral at shift 1/4 without any
expansion; a 3^4 torus built from the continuum transporters tests the reflection identity.
"""
import time
import numpy as np
from scipy.special import ive, kv
from scipy.integrate import quad
from scipy.linalg import eigh
import mpmath

pi = np.pi
EULER = 0.5772156649015329
T0 = time.time()

# ---------------------------------------------------------------- spin matrices (README convention)
s0 = np.eye(2)
s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]])
s3 = np.diag([1.0 + 0j, -1.0])
Z2 = np.zeros((2, 2))
offd = lambda a: np.block([[Z2, a], [a.conj().T, Z2]])
GAM = [offd(-1j * s1), offd(-1j * s2), offd(-1j * s3), offd(s0)]
G5 = GAM[0] @ GAM[1] @ GAM[2] @ GAM[3]
assert np.allclose(G5, np.diag([1, 1, -1, -1]))
IG = [1j * G5 @ g for g in GAM]                 # H(p) = G5 w + sum_j IG_j sin p_j


# ---------------------------------------------------------------- 1. symbol
def kscalar(p):
    s, c = np.sin(p), np.cos(p)
    w = 3 - c.sum(1)
    E = np.sqrt(w * w + (s * s).sum(1))
    k = np.where(w < 0, (s * s).sum(1) / (2 * E * (E - w)), (1 + w / E) / 2)
    Ei2 = 2 * w[:, None] * s + 2 * s * c
    g = (s / E[:, None] - w[:, None] * Ei2 / (2 * E[:, None] ** 3)) / 2
    hes = np.zeros((len(p), 4, 4))
    for i in range(4):
        for j in range(4):
            wij = c[:, i] * (i == j)
            Eij2 = 2 * s[:, i] * s[:, j] + (i == j) * (2 * w * c[:, i] + 2 * (c[:, i] ** 2 - s[:, i] ** 2))
            hes[:, i, j] = (wij / E - (s[:, i] * Ei2[:, j] + s[:, j] * Ei2[:, i]) / (2 * E ** 3)
                            - w * Eij2 / (2 * E ** 3) + 3 * w * Ei2[:, i] * Ei2[:, j] / (4 * E ** 5)) / 2
    return k, g, hes


def density(p, x, y, shift=0.0, M=10, rad=0.125):
    """Integrand of F(s) = int_s^inf J(v) dv:  -tr k2/z + (tr k1^2/2 - D2/8)/z^2 + D3/(6 z^3),  z = k+s."""
    N = len(p)
    s, c = np.sin(p), np.cos(p)
    w = 3 - c.sum(1)
    E = np.sqrt(w * w + (s * s).sum(1))
    H = w[:, None, None] * G5 + sum(s[:, i, None, None] * IG[i] for i in range(4))
    Hd = [s[:, i, None, None] * G5 + c[:, i, None, None] * IG[i] for i in range(4)]
    Hdd = [c[:, i, None, None] * G5 - s[:, i, None, None] * IG[i] for i in range(4)]
    B = np.zeros((4, 4))
    B[0, 1], B[1, 0], B[2, 3], B[3, 2] = x, -x, y, -y
    act = [i for i in range(4) if np.any(B[i])]
    pairs = [(i, j, B[i, j]) for i in act for j in act if B[i, j]]
    k1 = np.zeros((N, 2, 2), complex)
    k2 = np.zeros(N, complex)
    I4 = np.eye(4)
    for m in range(M):
        u = np.exp(2j * pi * (m + .5) / M)
        zeta = E * (1 + rad * u)
        R = (zeta[:, None, None] * I4 + H) / (zeta ** 2 - E ** 2)[:, None, None]
        a = {i: R @ Hd[i] for i in act}
        cc = {i: R @ Hdd[i] for i in act}
        R1 = -0.5j * sum(b * (a[i] @ a[j]) for i, j, b in pairs) @ R
        acc = 0
        for kk, l, bkl in pairs:                       # R C1(A,R1) = (i/2) B_kl a_k d_l R1
            d = 0
            for i, j, b in pairs:
                t = a[l] @ a[i] @ a[j] + a[i] @ a[l] @ a[j] + a[i] @ a[j] @ a[l]
                if i == l:
                    t = t + cc[i] @ a[j]
                if j == l:
                    t = t + a[i] @ cc[j]
                d = d + b * t
            acc = acc + bkl * (a[kk] @ d)
        RC1 = 0.25 * acc @ R
        acc2 = 0
        for i in act:                                  # R C2(A,R)
            for j in act:
                for l in act:
                    if B[i, j] and B[i, l]:
                        t = a[l] @ a[j] + a[j] @ a[l]
                        if j == l:
                            t = t + cc[j]
                        acc2 = acc2 + B[i, j] * B[i, l] * (cc[i] @ t)
        R2 = -(RC1 + acc2 @ R / 8)
        wgt = (E * rad * u / M)[:, None, None]
        k1 += (R1 * wgt)[:, :2, :2]
        k2 += np.trace((R2 * wgt)[:, :2, :2], axis1=1, axis2=2)
    assert np.max(abs(np.trace(k1, axis1=1, axis2=2))) < 1e-8          # tr k1 = 0, eq. (6)
    k, g, hes = kscalar(p)
    trk1sq = np.einsum('nij,nji->n', k1, k1).real
    D2 = np.einsum('ij,kl,nik,njl->n', B, B, hes, hes)
    D3 = np.einsum('ij,kl,nik,nj,nl->n', B, B, hes, g, g)
    z = k + shift
    return -k2.real / z + (trk1sq / 2 - D2 / 8) / z ** 2 + D3 / (6 * z ** 3)


# ---------------------------------------------------------------- 2. lattice finite part
def bessel_constants(T=400.0, K=12):
    """Finite parts of int_BZ (khat+s)^-2 and int_BZ sin^2 p_j (khat+s)^-3; both have (1/pi^2) log(1/s)."""
    a0, a1 = [1.0], [1.0]
    for k in range(1, K):                              # large-argument series of e^-z I_nu(z) sqrt(2 pi z), z = t/2
        a0.append(a0[-1] * (2 * k - 1) ** 2 / (4.0 * k))
        a1.append(a1[-1] * ((2 * k - 1) ** 2 - 4) / (4.0 * k))
    mul = lambda u, v: [sum(u[i] * v[k - i] for i in range(k + 1)) for k in range(K)]
    out = []
    for f, ser in ((lambda t: t * ive(0, t / 2) ** 4, mul(mul(a0, a0), mul(a0, a0))),
                   (lambda t: t * ive(0, t / 2) ** 3 * ive(1, t / 2), mul(mul(a0, a0), mul(a0, a1)))):
        val = quad(f, 0, 1, epsabs=1e-14, epsrel=1e-14)[0]
        for lo, hi in ((1, 4), (4, 16), (16, 64), (64, T)):
            val += quad(lambda t: f(t) - 1 / (pi * pi * t), lo, hi, epsabs=1e-14, epsrel=1e-13, limit=200)[0]
        val += sum(ser[k] / (k * T ** k) for k in range(1, K)) / pi ** 2
        out.append(val - EULER / pi ** 2)
    return out


def model(p, x, y):
    alpha = (x - y) ** 2 / 16 - (x * x + y * y) / 16
    beta = np.array([x * x, x * x, y * y, y * y]) / 48
    kh = (np.sin(p / 2) ** 2).sum(1)
    return alpha / kh ** 2 + (np.sin(p) ** 2 @ beta) / kh ** 3, alpha, beta.sum()


def remainder(nv, nr, x, y, pyramids, delta=0.25):
    """int_BZ [D_0 - M_0] d^4p/(2 pi)^4: pyramids of [0,pi]^4, p = pi r (1,v), sinh map in v, two sign classes."""
    t, w = np.polynomial.legendre.leggauss(nv)
    t, w = (t + 1) / 2, w / 2
    tr, wr = np.polynomial.legendre.leggauss(nr)
    tr, wr = (tr + 1) / 2, wr / 2
    U = np.arcsinh(1 / delta)
    v, wv = delta * np.sinh(U * t), w * U * delta * np.cosh(U * t)
    R, V1, V2, V3 = np.meshgrid(tr, v, v, v, indexing="ij")
    W = np.einsum('i,j,k,l->ijkl', wr, wv, wv, wv).ravel()
    r = R.ravel()
    vv = np.stack([V1.ravel(), V2.ravel(), V3.ravel()], 1)
    res = []
    for i in pyramids:
        p = pi * r[:, None] * np.insert(vv, i, 1.0, axis=1)
        tot = 0.0
        for sgn in (1, -1):
            pp = p.copy()
            pp[:, 1] *= sgn
            for a in range(0, len(pp), 20000):
                sl = slice(a, a + 20000)
                tot += 0.5 * np.dot(W[sl] * r[sl] ** 3, density(pp[sl], x, y) - model(pp[sl], x, y)[0])
        res.append(tot)
    return res


def clat(a, b, nv, nr, g2, g3):
    x, y = 2 * pi * a, 2 * pi * b
    _, alpha, bsum = model(np.ones((1, 4)), x, y)
    assert abs((alpha + bsum) / pi ** 2 - ((a * a + b * b) / 6 - a * b / 2)) < 1e-12      # coefficient of log(1/s)
    if b == 0:
        tot = 2 * sum(remainder(nv, nr, x, y, (0, 2)))
    else:
        tot = 4 * remainder(nv, nr, x, y, (0,))[0]
    return alpha * g2 + bsum * g3 + tot


# ---------------------------------------------------------------- 3. torus finite parts
def torus_constants():
    zp = float(mpmath.zeta(-1, derivative=1))
    c11 = np.log(pi) / 6 + 2 * zp + 4 * np.log(2) / 3
    mult = {}
    for a in range(-12, 13):
        for b in range(-12, 13):
            if a or b:
                key = (a * a + b * b, (-1) ** (a + b))
                mult[key] = mult.get(key, 0) + 1
    wind = 0.0
    for (r2, sgn), m in mult.items():
        r = np.sqrt(r2)
        kmax = int((45 / (2 * r)) ** 2 / pi) + 2
        k = np.arange(1, kmax + 1)
        wind += sgn * m * np.sum(np.sqrt(pi * k) / r * kv(1, 2 * r * np.sqrt(pi * k)))
    c10 = 1 / 6 - np.log(pi) / 6 - 2 * zp + np.log(2) / 3 + 4 / pi * wind
    return c10, c11


# ---------------------------------------------------------------- extras
def bloch_test(shift=0.25, qs=(32, 48, 64), Nperp=20, Nsym=24):
    """Exact flux 2 pi/q in plane 01 on the infinite lattice against the symbol integral F_10(shift)."""
    h = 2 * pi * (np.arange(Nsym // 2) + .5) / Nsym
    grid = np.stack(np.meshgrid(h, h, h, h, indexing="ij"), -1).reshape(-1, 4)
    F = 0.0
    for sgn in (1, -1):
        g = grid.copy()
        g[:, 1] *= sgn
        F += sum(density(g[a:a + 20000], 2 * pi, 0.0, shift).sum() for a in range(0, len(g), 20000))
    F /= 2 * len(grid)
    idx = np.arange(Nperp // 2)
    pp = 2 * pi * (idx + .5) / Nperp
    N2 = 96
    p2 = 2 * pi * (np.arange(N2) + .5) / N2
    P0, P1 = np.meshgrid(p2, p2, indexing="ij")
    vals = []
    for q in qs:
        j = np.arange(q)
        T1 = np.diag(np.exp(1j * (0.21 * 2 * pi / q + 2 * pi * j / q)))
        Tq = np.zeros((q, q), complex)
        Tq[j, (j + 1) % q] = 1
        Tq[q - 1, 0] = np.exp(1j * 0.37 * 2 * pi)
        I = np.eye(q)
        base = np.kron(G5, 3 * I - (Tq + Tq.conj().T) / 2 - (T1 + T1.conj().T) / 2)
        base += np.kron(IG[0], (Tq - Tq.conj().T) / 2j) + np.kron(IG[1], (T1 - T1.conj().T) / 2j)
        tot = 0.0
        for a in idx:
            for b in idx[a:]:
                c = np.cos(pp[a]) + np.cos(pp[b])
                s2 = np.sin(pp[a]) ** 2 + np.sin(pp[b]) ** 2
                e, v = eigh(base - c * np.kron(G5, I) + np.sqrt(s2) * np.kron(IG[2], I))
                assert np.sum(e > 0) == 2 * q
                up = v[:2 * q, e > 0]
                flux = np.log(np.linalg.eigvalsh(up @ up.conj().T) + shift).sum() / q
                w = 3 - np.cos(P0) - np.cos(P1) - c
                E = np.sqrt(w * w + np.sin(P0) ** 2 + np.sin(P1) ** 2 + s2)
                free = 2 * np.log((1 + w / E) / 2 + shift).mean()
                tot += (1 if a == b else 2) * 4 / Nperp ** 2 * (flux - free)
        vals.append(q * q * tot)
    xq = 1 / np.array(qs, float) ** 2
    lim = np.linalg.solve(np.vander(xq, len(qs), increasing=True), np.array(vals))[0]
    return F, lim, vals


def torus3():
    """3^4 torus from the continuum transporters: reflection identity and one-generation log ratio."""
    n = 3

    def plane(q):
        N = n * n
        Ts, Tt = np.zeros((N, N), complex), np.zeros((N, N), complex)
        for j in range(n):
            for l in range(n):
                s, t = (j + .5) / n, (l + .5) / n
                Ts[j * n + l, ((j + 1) % n) * n + l] = 1 if j < n - 1 else -np.exp(-2j * pi * q * t)
                Tt[j * n + l, j * n + (l + 1) % n] = np.exp(2j * pi * q * s / n) * (1 if l < n - 1 else -1)
        return Ts, Tt

    def spectrum(a, b):
        A0, A1 = plane(a)
        B0, B1 = plane(b)
        I = np.eye(n * n)
        T = [np.kron(A0, I), np.kron(A1, I), np.kron(I, B0), np.kron(I, B1)]
        d = n ** 4
        H = np.kron(G5, 3 * np.eye(d) - sum((t + t.conj().T) / 2 for t in T))
        for g, t in zip(IG, T):
            H += np.kron(g, (t - t.conj().T) / 2j)
        e, v = eigh(H)
        up = v[:2 * d, e > 0]
        return np.linalg.eigvalsh(up @ up.conj().T), int(np.sum(e > 0)) - 2 * d

    mu = {ab: spectrum(*ab) for ab in ((0, 0), (1, 0), (1, 1), (1, -1))}
    defect = max(abs(np.log(mu[(1, -1)][0] + s).sum() - np.log(mu[(1, 1)][0] + s).sum() - np.log(s / (1 + s)))
                 for s in (.01, .25, 1.))
    half = lambda ab: 0.5 * (np.log(mu[ab][0]).sum() - np.log(mu[(0, 0)][0]).sum())
    return defect, mu[(1, 1)][1], mu[(1, -1)][1], 8 * half((1, 0)) + 4 * half((1, 1))


# ---------------------------------------------------------------- main
if __name__ == "__main__":
    g2, g3 = bessel_constants()
    F0 = 4.369225233874758                               # Luescher-Weisz constant, from memory
    print("Bessel finite parts g2 = %.12f (from F0: %.12f), g3 = %.12f" % (g2, (F0 - EULER - np.log(4)) / pi ** 2, g3))
    c10a = clat(1, 0, 10, 20, g2, g3)
    c10b = clat(1, 0, 12, 24, g2, g3)
    c11 = clat(1, 1, 10, 20, g2, g3)
    err = abs(c10b - c10a) + 3e-10
    print("C_lat(1,0) = %.10f (10x20 nodes), %.10f (12x24 nodes)   article -0.79783171" % (c10a, c10b))
    print("C_lat(1,1) - 2 C_lat(1,0) = %.1e   (reflection identity, section 7)" % (c11 - 2 * c10a))
    t10, t11 = torus_constants()
    print("C_tor(1,0) = %.12f   article 0.294847138152" % t10)
    print("C_tor(1,1) = %.12f   article 0.784142267654   [= log(pi)/6 + 2 zeta'(-1) + (4/3) log 2]" % t11)
    logD = -8 * c10b - 4 * t10 - 2 * t11
    D = np.exp(logD)
    I0 = sum(np.exp(-pi * j * j) for j in range(-8, 9)) ** 4
    print("log D_* = %.8f +- %.0e     article 3.63498059" % (logD, 8 * err))
    print("D_*     = %.5f +- %.0e      article 37.9011" % (D, D * 8 * err))
    print("(16 I0 D_*)^3 = %.6e      article 6.03059e8   (I0 = %.10f)" % ((16 * I0 * D) ** 3, I0))
    print("limits of the finite products: b_* = %.6f, l11 - log(n)/6 -> %.6f" % (-(c10b + t10) / 2, -(2 * c10b + t11) / 2))
    F, lim, vals = bloch_test()
    print("exact Bloch matrices, shift 1/4: q^2 x per-site log ratio at q = 32, 48, 64:", np.round(vals, 8))
    print("   extrapolated %.7f   symbol integral -F_10(1/4) = %.7f   difference %.1e" % (lim, -F, lim + F))
    defect, sp, sm, total = torus3()
    print("3^4 torus: surplus (1,1) %+d, (1,-1) %+d, reflection defect %.1e, one-generation log ratio %.9f (archived 2.044789253)"
          % (sp, sm, defect, total))
    print("elapsed %.1f s" % (time.time() - T0))
