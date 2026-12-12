#!/usr/bin/env python3
"""Reproducible Gaussian Ritz trial for the equal-mass retained-adjoint well."""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "2"
os.environ["OMP_NUM_THREADS"] = "2"

import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

GAMMA = 2.683
OUT = Path(__file__).resolve().parents[2] / "calculations" / "adjoint_gap"

def components(i, j):
    a, d = 2.0**i, 2.0**j
    one = np.array([[a+d/4, -d/2], [-d/2, d]])
    return np.array([one, one[::-1, ::-1]])

def matrices(params):
    basis = np.array([components(*p) for p in params])
    n = len(params)
    overlap = np.zeros((n, n)); hamiltonian = np.zeros((n, n))
    J = np.array([[1., .5], [.5, 1.]])
    for k in range(n):
        A = basis[k, :, None, None, :, :]
        B = basis[None, k:, :, :, :]
        C = A+B
        det = np.linalg.det(C)
        S = det**-1.5
        inv = np.linalg.inv(C)
        T = 3*S*np.trace(A @ J @ B @ inv, axis1=-2, axis2=-1)
        Cx = C.copy(); Cx[..., 0, 0] += 2
        Cy = C.copy(); Cy[..., 1, 1] += 2
        V = -GAMMA*(np.linalg.det(Cx)**-1.5 + np.linalg.det(Cy)**-1.5)
        overlap[k, k:] = S.sum(axis=(0, 2))
        hamiltonian[k, k:] = (T+V).sum(axis=(0, 2))
    overlap += np.triu(overlap, 1).T
    hamiltonian += np.triu(hamiltonian, 1).T
    return overlap, hamiltonian

def solve(params):
    S, H = matrices(params)
    norm = np.sqrt(np.diag(S))
    S = S / norm[:,None] / norm[None,:]
    H = H / norm[:,None] / norm[None,:]
    vals, U = np.linalg.eigh(S)
    keep = vals > vals[-1]*1e-12
    X = U[:, keep] / np.sqrt(vals[keep])
    es, cs = eigh(X.T @ H @ X)
    coeff = (X @ cs[:, 0]) / norm
    return float(es[0]), coeff, len(vals)-int(keep.sum())

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    saved = None
    for step in (4,3,2,1):
        params = [(i,j) for i in range(-20, 5, step) for j in range(-20, i+1, step)]
        e, c, removed = solve(params)
        print(f"step={step} basis={len(params)} dropped={removed} energy={e:.12g}")
        if step == 2:
            saved = (params, e, c, removed)
    params, e, c, removed = saved
    with (OUT / "trial.json").open("w") as f:
        json.dump({"gamma": "2683/1000", "basis": len(params), "float_energy": e,
                   "dropped": removed, "parameters": params,
                   "coefficients": [format(x, ".18e") for x in c]}, f, indent=2)

if __name__ == "__main__":
    main()
