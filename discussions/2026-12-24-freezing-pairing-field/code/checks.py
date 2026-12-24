"""Check values of the paper, about one minute.  Run after "sh build.sh":  OPENBLAS_NUM_THREADS=2 python3 checks.py"""
import subprocess
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from closed_form import vbar
from reference import covariance, direct, equal_overlap, fit, TA


def near(name, value, target, tolerance):
    print(f"{name:66s} {value:10.5f}   expected {target}")
    assert abs(value - target) <= tolerance, name


# exact numbers of the nearest-neighbour model
w = lambda c: (1 - c*c)**3.5
norm = quad(w, -1, 1)[0]
mean = lambda f: quad(lambda c: w(c)*f(c), -1, 1, limit=300)[0]/norm
near("average of 1/(1-c) on S^9, 8/7", mean(lambda c: 1/(1 - c)), 1.142857, 1e-6)
near("two rotors, rho=2, J=1: ground energy", brentq(lambda e: mean(lambda c: 4/(4 - e - c)) - 1, -.2, -1e-6), -.02508, 1e-5)
near("second-order crossing, rho=2, J", min(np.roots([6/80, -3, 2]).real), .678, 5e-4)
out = subprocess.run(["./model1", "1", "2", "2", "10", "0", "30000", "1000", "7"], capture_output=True, text=True).stdout.split()
near("two rotors, J=2, simulation", float(out[11]), -.10131, 5*float(out[12]))

# cube energy
G = covariance()
rng = np.random.default_rng(1)
for overlap, target in ((.99, .0494), (.9, .0502), (.7, .0526), (.5, .0558), (0., .0797)):
    near(f"V_C at g0=.01, all overlaps {overlap}", np.mean([direct(equal_overlap(overlap, rng), G)[0] for _ in range(12)]), target, 2e-4)
near("sum over generators of |t n|^2", sum(np.linalg.norm(t[:, 0])**2 for t in TA), 2.4, 1e-12)
X = rng.normal(size=(6, 8, 10))
X /= np.linalg.norm(X, axis=-1, keepdims=True)
near("closed formula over a rotation average of the direct one", np.mean([vbar(X[0] @ X[0].T, G)/np.mean([direct((X[0] @ np.linalg.qr(rng.normal(size=(10, 10)))[0])[None], G)[0] for _ in range(60)])]), 1., .01)
near("printed fit, orthonormal", fit(equal_overlap(0.))[0][0], .0793, 1e-4)
near("printed fit, all overlaps .99", fit(equal_overlap(.99))[0][0], 1.72, 5e-3)

# short simulation of the lattice theory at the working point, 4^3 nodes, from a random and from an aligned start
for start in ("random", "align"):
    f = subprocess.run(["./model2", "4", "2", ".01", "20", start, "160", "60", "3", "0", "1", "check", "-", "40"], capture_output=True, text=True).stdout.replace("|", " ").split()
    e = f.index("E")
    near(f"energy per rotor at g0=.01, {start} start", float(f[e + 1]), .357, .05)
    near(f"resets per rotor and unit of time, {start} start", float(f[f.index("rate") + 1]), 1.911, .05)
print("all checks passed")
