"""mean field for rotors on S^(N-1): H1 = rho(1-P) + eps L^2 - h c, energy per site e(m) = E1(h) + h m - z J m^2/2. Order of the transition against eps/rho."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
def site(N, eps, rho=1., K=400):
    l = np.arange(K, dtype=float); lam = (N - 2) / 2; T = rho * (l > 0) + eps * l * (l + N - 2); a = .5 * np.sqrt((l[:-1] + 1) * (l[:-1] + 2 * lam) / ((l[:-1] + lam) * (l[:-1] + lam + 1))); return T, a
from scipy.linalg import eigh_tridiagonal
def ground(N, eps, h, K=400):
    T, a = site(N, eps, K=K); e, v = eigh_tridiagonal(T, -h * a, select="i", select_range=(0, 0)); v = v[:, 0]; return e[0], 2 * (a * v[1:] * v[:-1]).sum()
def curve(N, eps, K=400):
    hs = np.concatenate([np.linspace(.02, 6, 500), np.linspace(6.05, 60, 300)]); E, m = np.array([ground(N, eps, h, K) for h in hs]).T; return hs, m, E + hs * m                       # G(m) = kinetic energy at given m
def transition(N, eps, K=400):
    """smallest zJ (units rho) where some m has G(m) = zJ m^2/2: zJ = min 2G/m^2; continuous if the minimum sits at m -> 0"""
    h, m, G = curve(N, eps, K); r = 2 * G / m ** 2; i = r.argmin(); return r[i], m[i] if i > 0 else 0., r[0]
if __name__ == "__main__":
    for N in (3, 4, 5, 6, 10):
        num = 2 * (N - 1) / (N + 2); star = max(0., (num - 1) / (2 * N - (N - 1) * num)); print("N=%d: Landau tricritical eps/rho = %.4f |" % (N, star), " ".join("eps %.3f: zJ=%.3f m=%.2f" % (e, *transition(N, e)[:2]) for e in ((.02, .05, .07, .08, .09, .1, .15) if N == 10 else (.01, .02, .05, .1))))
