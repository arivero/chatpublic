"""tables.bin for cube_energy.hpp. Argument: 24 (default, weighted points of points.npz) or 256 (every point, weight one)"""
import numpy as np, struct, sys
from reference import *
nm = int(sys.argv[1]) if len(sys.argv) > 1 else 24; d = np.load("points.npz"); sel, wt = (d["index"], d["weight"]) if nm == 24 else (np.arange(256), np.ones(256)); G = covariance() * KAPPA * 1e-4 * 2.4 / 9; order = sorted(range(27), key=lambda f: len(FC[f])); rank = {f: i for i, f in enumerate(order)}; diag, pair, ys = {}, {}, []
for y, om in zip(sel, wt):
    x, w = PTS[y]; ks = sorted(w, key=lambda f: len(FC[f])); K = len(ks); e = [diag.setdefault((rank[k], x), len(diag)) for k in ks]; o = [pair.setdefault((rank[ks[i]], rank[ks[j]], x), len(pair)) for i in range(K) for j in range(i + 1, K)]; ys.append((K, [rank[k] for k in ks], [w[k] for k in ks], e, o, om))
with open("tables.bin", "wb") as h:
    I = lambda *a: h.write(struct.pack("%di" % len(a), *a)); R = lambda a: h.write(np.asarray(a, np.float32).tobytes())
    for f in order: I(len(FC[f]), *(FC[f] + [0] * (8 - len(FC[f]))))
    I(len(diag), len(pair), len(ys))
    for (k, x) in diag: cs = FC[order[k]]; m = np.zeros((8, 8)); m[:len(cs), :len(cs)] = G[x][np.ix_(cs, cs)]; I(k); R(m)
    for (k, l, x) in pair: a, b = FC[order[k]], FC[order[l]]; m = np.zeros((8, 8)); m[:len(a), :len(b)] = G[x][np.ix_(a, b)]; out = np.zeros(8); out[:len(a)] = [sum(G[x][c, d] for d in b if d not in a) for c in a]; I(k, l); R(m); R(out)
    for K, k, a, e, o, om in ys: I(K, *(k + [0] * (4 - K))); R(a + [0.] * (4 - K)); I(*(e + [0] * (4 - K)), *(o + [0] * (6 - len(o)))); R([om])
print("unique diagonal", len(diag), "pairs", len(pair), "points", len(ys), "sum of weights %.2f" % wt.sum())
