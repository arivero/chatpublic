"""Figure of the text on the tower and the open questions: S^9 as a quarter circle, and the energy of a leaning, resetting field on the spheres of charge, weak force and colour."""
import sys; sys.path.insert(0, ".."); sys.path.insert(0, ".")
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.optimize import brentq
from figures import BLUE, ORANGE, AQUA, INK, SOFT, GRID, clean
def V(N, m):
    """lowest reset energy at lean m, in units of rho (Legendre transform of the energy in a field)"""
    if N == 2: return 1 - np.sqrt(1 - m * m)
    if N == 4: return m * m
    t = (np.arange(4000) + .5) * np.pi / 4000; w = np.sin(t) ** (N - 2); w /= w.sum(); c = np.cos(t); hc, mc = (N - 2) / (N - 3), 2 / (N - 3)
    def at(h): b = brentq(lambda b: (w / (b - h * c)).sum() - 1, h * (1 + 1e-9), 1 + h + h * h); p = w / (b - h * c) ** 2; k = (p * c).sum() / p.sum(); return k, h * k + 1 - b
    hs = np.linspace(1e-4, hc * .9999, 160); T = np.array([(0., 0.)] + [at(h) for h in hs]); T = np.vstack([T, [1., 1.]]); return np.interp(m, T[:, 0], T[:, 1])
def main(out):
    f, (a, b) = plt.subplots(1, 2, figsize=(10.6, 4.5), gridspec_kw=dict(wspace=.24, width_ratios=[1, 1.15])); t = np.linspace(0, np.pi / 2, 200)
    a.plot(np.sin(t), np.cos(t), color=INK, lw=2); u = np.arcsin(np.sqrt(.4))
    a.plot([0], [1], "s", color=ORANGE, ms=11, mec="white", mew=1.5, clip_on=False, zorder=5); a.plot([1], [0], "o", color=BLUE, ms=11, mec="white", mew=1.5, clip_on=False, zorder=5); a.plot([np.sin(u)], [np.cos(u)], "D", color=SOFT, ms=9, mec="white", mew=1.5, zorder=5)
    a.annotate("$S^5$: colour end\nW and Z massless", (0, 1), (.06, 1.03), color=INK, va="bottom", fontsize=10); a.text(np.sin(u) + .05, np.cos(u) + .03, "$S^5\\times S^3$,\nshare 2/5", color=INK, fontsize=10, va="bottom"); a.text(.95, .03, "$S^3$: weak end", color=INK, fontsize=10, ha="right", va="bottom")
    a.text(.36, .42, "each point of the arc is\none $S^5\\times S^3$.\nWithout weak rotations it is\none $S^5$, and all of them fill\nthe ball $|z|\\leq1$ in six dimensions", color=SOFT, fontsize=10, ha="center", va="center")
    a.set_xlim(0, 1.18); a.set_ylim(0, 1.2); a.set_aspect("equal"); a.set_xticks([0, .5, 1]); a.set_yticks([0, .5, 1]); a.set_xlabel("size of the weak part $|w|$"); a.set_ylabel("size of the colour part $|z|$")
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.tick_params(length=0); m = np.linspace(0, 1, 201)
    for N, c, l, lab, dy in ((10, SOFT, "-", "$S^9$", 0), (6, ORANGE, "-", "$S^5$, colour", 0), (4, BLUE, "-", "$S^3$, weak", 0), (2, AQUA, "-", "$S^1$, charge", 0)):
        y = np.array([V(N, x) for x in m]) - m * m; b.plot(m, y, color=c, lw=2.2); i = {10: 104, 6: 128, 4: 116, 2: 150}[N]; b.text(m[i], y[i] + {10: .015, 6: -.018, 4: -.015, 2: -.02}[N], lab, color=INK, ha="center", va="bottom" if N == 10 else "top", fontsize=11)
    clean(b); b.set_xlim(0, 1.02); b.set_ylim(-.3, .55); b.set_xlabel("lean $m$ of the field"); b.set_ylabel("energy per rotor, in units of the reset rate"); f.savefig(out + ".png", dpi=170, bbox_inches="tight", facecolor="white")
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "../../floors")
