#!/usr/bin/env python3
"""Independent numerical test of the window law in coulomb-survival.md.

Review check for issue 11, written without the paper's own estimates.

Model. Radial sector of P = h kappa |D| in three dimensions, h = pi/2, with
the core V = kappa min(1/r, 1/eps). In x = log(r/R) and for the bottom trace
g(x) of section 2 the three forms are

    <P>   = int conj(g) N g dx,   N = Fourier multiplier k coth(h k),
    <V>   = int D(x) |g|^2 dx / h,      D(x) = min(1, exp(x + L)),
    norm  = int exp(x) |g|^2 dx         (units kappa h = R = 1, so E_* = 1).

N is the Dirichlet-to-Neumann map of the strip of width h with a Dirichlet
top, which is the strip form of section 2. The script tunes delta so that
(1 - delta) N - D/h has lowest generalized eigenvalue -b, forms
H = (1 - lambda delta) N - D/h + lambda b exp(x), solves
(H + z) phi = H psi and prints z * norm(phi) next to b C_lambda(s)^2 for
z = exp(s L). With --moving it prescribes the final binding d = b N^(-alpha)
instead (sections 11-14) and compares with b G_alpha(s)^2.

Usage:  window_law_check.py [L ...]            fixed fraction, default L = 30 60
        window_law_check.py --moving L [s alpha ...]

Needs NumPy and SciPy. L = 120 takes about a minute on a multicore machine;
the moving test at L = 60 about five.
"""
import sys

import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigh
from scipy.optimize import brentq

h = np.pi / 2


def build(L, dx, xl=14.0, xr=10.0):
    """Grid, kinetic matrix, core profile and weight on a periodic box."""
    xmin = -L - xl
    n = int(round((xr - xmin) / dx))
    x = xmin + dx * np.arange(n)
    k = 2 * np.pi * np.fft.fftfreq(n, d=dx)
    mult = np.full(n, 1 / h)
    nz = np.abs(k) > 1e-12
    mult[nz] = k[nz] / np.tanh(h * k[nz])
    kin = np.real(np.fft.ifft(mult[:, None] * np.fft.fft(np.eye(n), axis=0), axis=0))
    return x, (kin + kin.T) / 2, np.minimum(1.0, np.exp(x + L)), np.exp(x)


def lowest(M):
    """Lowest eigenvalue of S M S, which has the sign of that of M, and the vector mapped back."""
    sc = 1 / np.sqrt(np.maximum(1.0, np.diag(M)))
    w, v = eigh(M * sc[:, None] * sc[None, :], subset_by_index=[0, 0])
    return w[0], sc * v[:, 0]


def tune(kin, D, W, bind, lo, hi):
    """Deficit delta at which (1 - delta) N - D/h has its bottom at -bind."""
    return brentq(lambda d: lowest((1 - d) * kin - np.diag(D) / h + bind * np.diag(W))[0],
                  lo, hi, xtol=1e-15, rtol=1e-13)


def ground(kin, D, W, delta, bind, dx):
    g = lowest((1 - delta) * kin - np.diag(D) / h + bind * np.diag(W))[1]
    g *= np.sign(g[np.argmax(np.abs(g))])
    return g / np.sqrt(dx * np.sum(W * g * g))


def window(A, W, g, z, dx):
    """z * || H (H + z)^(-1) psi ||^2 for the form matrix A of H."""
    M = A + z * np.diag(W)
    sc = 1 / np.sqrt(np.diag(M))
    phi = sc * cho_solve(cho_factor(M * sc[:, None] * sc[None, :]), sc * (A @ g))
    return z * dx * np.sum(W * phi * phi)


def C(lam, s):
    if s >= 1:
        return 0.0
    K = np.pi * np.sqrt(lam)
    slope = 1 / (1 - s) if K == 0 else K / np.tan(K * (1 - s))
    return np.cos(np.pi * s) + np.sin(np.pi * s) / np.pi * slope


def G(alpha, s):
    if s >= 1:
        return 0.0
    return alpha / (1 + alpha) if s == 0 else C((1 + alpha * s) ** -2, s)


def strip_length(delta):
    k = np.sqrt(12 * delta) / np.pi
    for _ in range(60):
        f = (1 - delta) * h * k / np.tanh(h * k) - 1
        df = (1 - delta) * (h / np.tanh(h * k) - h * h * k / np.sinh(h * k) ** 2)
        k -= f / df
    return np.pi / k


def fixed_fraction(L, dx=0.05, b=1.0):
    x, kin, D, W = build(L, dx)
    d0 = np.pi**4 / 12
    delta = tune(kin, D, W, b, 0.2 * d0 / (L + 6) ** 2, 4 * d0 / L**2)
    g = ground(kin, D, W, delta, b, dx)
    P = dx * g @ kin @ g
    ell = strip_length(delta)
    print(f'L={L:g} dx={dx}: delta L^2 = {delta * L * L:.5f} (pi^4/12 = {d0:.5f}), '
          f'ell - L = {ell - L:.4f}, <P>/ell^3 = {P / ell**3:.6f} (6b/pi^4 = {6 * b / np.pi**4:.6f})')
    for lam in (0.0, 0.25, 0.64):
        A = (1 - lam * delta) * kin - np.diag(D) / h + lam * b * np.diag(W)
        row = [(s, window(A, W, g, np.exp(s * L), dx), b * C(lam, s) ** 2) for s in (0.1, 0.3, 0.5, 0.7, 0.9)]
        print(f'  lambda={lam}: ' + '  '.join(f's={s}: {v:.4f} [{t:.4f}]' for s, v, t in row), flush=True)


def moving(L, s, alpha, dx=0.1, b=1.0):
    logN = s * L
    x, kin, D, W = build(L, dx, xr=alpha * logN + 12.0)
    d0 = np.pi**4 / 12
    di = tune(kin, D, W, b, 0.2 * d0 / (L + 6) ** 2, 4 * d0 / L**2)
    g = ground(kin, D, W, di, b, dx)
    bind = b * np.exp(-alpha * logN)
    df = tune(kin, D, W, bind, 0.05 * d0 / (L + alpha * logN + 8) ** 2, di)
    A = (1 - df) * kin - np.diag(D) / h + bind * np.diag(W)
    val = window(A, W, g, np.exp(logN), dx)
    print(f'L={L:g} s={s} alpha={alpha}: lambda = {df / di:.5f} ((1 + alpha s)^-2 = {(1 + alpha * s) ** -2:.5f}), '
          f'window = {val:.4f}, b G^2 = {b * G(alpha, s) ** 2:.4f}, '
          f'contact value (alpha/(1+alpha))^2 = {(alpha / (1 + alpha)) ** 2:.4f}', flush=True)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--moving':
        L = float(args[1])
        rest = [float(a) for a in args[2:]]
        cases = list(zip(rest[::2], rest[1::2])) or [(0.5, 1.0), (0.25, 1.0), (0.5, 2.0)]
        for s, alpha in cases:
            moving(L, s, alpha)
    else:
        for L in [float(a) for a in args] or [30.0, 60.0]:
            fixed_fraction(L)
