import numpy as np, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from figures import BLUE, ORANGE, AQUA, INK, SOFT, GRID, clean
from mean_field import curve
def onset(N, e):
    h, m, G = curve(N, e, 900 if e < .003 else 400); r = 2 * G / m ** 2; i = r.argmin(); return m[i] if r[i] < N * (1 + e * (N - 1)) / 2 - 1e-6 else 0.
def main(points, out):
    x = np.r_[.0005, .001, .002, .004, np.arange(.007, .0771, .005), .0745, .0762, 1 / 13]; k = np.argsort(x); x = x[k]; y = np.array([onset(10, e) if e < .0768 else 0. for e in x]); f, a = plt.subplots(figsize=(6.6, 4.1)); a.plot(np.r_[0, x, .22], np.r_[1, y, 0], color=BLUE, lw=2)
    for e, lo, hi in points: a.plot([e, e], [lo, hi], color=ORANGE, lw=2); a.plot([e], [(lo + hi) / 2], "o", ms=8, mfc=ORANGE, mec="white", mew=1.5)
    a.axvline(1 / 13, color=SOFT, lw=1.5, dashes=(4, 2.7)); a.text(1 / 13 + .003, .93, "ρ/13", color=SOFT); a.text(.031, .62, "mean field", color=INK); a.set_xlim(0, .22); a.set_ylim(-.02, 1.02); clean(a); a.set_xlabel("ordinary motion over reset rate, ε/ρ (pure number)"); a.set_ylabel("mean direction |⟨X⟩| right after ordering"); a.set_title("Enough ordinary motion removes the jump", loc="left", fontsize=11)
    e, lo, hi = points[0]; a.annotate("simulation, 6³ sites", (e, (lo + hi) / 2), (e + .02, (lo + hi) / 2 + .04), color=INK, arrowprops=dict(arrowstyle="-", color=GRID)); f.savefig(out + ".svg", bbox_inches="tight"); f.savefig(out + ".png", dpi=170, bbox_inches="tight")
if __name__ == "__main__": main([(.02, .69, .70), (.05, 0, 0), (.1, 0, 0), (.2, 0, 0)], "../fig2")
