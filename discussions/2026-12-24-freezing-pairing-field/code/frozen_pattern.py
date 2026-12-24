"""cost of the frozen state against the spread of its pattern, full formula at g0 = .01, .02, .03; identical directions as the limit"""
import numpy as np, sys
from multiprocessing import Pool
from full_formula import *
if __name__ == "__main__":
    n, P = int(sys.argv[1]), int(sys.argv[2]); g0s = (.01, .02, .03); rng = np.random.default_rng(12); ths = (.6, .45, .35, .27, .2, .15, .1, .05, .02, 0.); XS = [equal_overlap(np.cos(t) ** 2, rng)[0] if t else np.tile(np.eye(10)[0], (8, 1)) for t in ths]
    with Pool(P) as p: R = np.array(p.map(job, [(5000 + s, g0s, XS) for s in range(n)], chunksize=1))
    m, e = R.mean(0), R.std(0) / n ** .5; G = covariance()
    for j, t in enumerate(ths): print("spread %.2f lowest order %s |" % (t, "%.4f" % direct(XS[j][None], G)[0] if t else "  -   "), "  ".join("g0 %.2f: %.4f(%.4f)" % (g0s[i], m[i, j], e[i, j]) for i in range(3)), "| medians", " ".join("%.3f" % np.median(R[:, i, j]) for i in range(3)))
