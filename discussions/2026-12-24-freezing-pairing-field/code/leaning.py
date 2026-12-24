"""Leaning of the weak part against the coupling (companion text, section 7). Reads data/leaning.txt, whose first line names the columns, and draws the runs with the coupling ratio of 1 TeV."""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from figures import BLUE, ORANGE, AQUA, INK, SOFT, GRID, clean
def read(path):
    R = {}
    for l in open(path):
        if l.startswith("#") or not l.strip(): continue
        t = l.split()
        if t[0] == "2.76" and t[4] == "20": R.setdefault(int(t[1]), []).append((float(t[2]), t[3], float(t[10]), float(t[11])))
    return R
def main(path, out, onset, stop, latest):
    R = read(path); f, a = plt.subplots(figsize=(6.6, 4.2)); a.axvspan(1e3 * onset, 1e3 * stop, color="#eef4fc", zorder=0)
    for L, c, m in ((4, AQUA, "s"), (6, ORANGE, "^"), (8, BLUE, "o")):
        P = {}
        for g, st, y, e in R.get(L, []): P.setdefault(g, []).append((y, e))
        x = np.array(sorted(P)); w = [np.array([1 / max(e, .004)**2 for _, e in P[g]]) for g in x]; y = np.array([(v * np.array([p[0] for p in P[g]])).sum() / v.sum() for g, v in zip(x, w)])
        if len(x): a.plot(1e3 * x, y, m + "-", color=c, lw=2, ms=8, mec="white", mew=1.5, label="%d³ nodes" % L)
    a.axvspan(1e3 * stop, 1e3 * latest, color="#f6f9fe", zorder=0)
    for v in (stop, latest): a.axvline(1e3 * v, color=SOFT, lw=1.5, dashes=(4, 2.7))
    a.set_xlim(23.4, 31.2); a.set_ylim(-.01, .34); clean(a); a.set_xlabel("bare weak coupling g₂, in units of 10⁻³"); a.set_ylabel("order of the weak part, (|⟨w⟩|/|w|)²")
    for x, t in ((24.9, "even"), (500 * (onset + stop), "leans and\nkeeps moving"), (30.65, "static")): a.text(x, .325, t, ha="center", va="top", color=SOFT, fontsize=10)
    a.legend(frameon=False, loc="upper left", bbox_to_anchor=(0., .86), labelcolor=INK); f.savefig(out + ".png", dpi=180, bbox_inches="tight", facecolor="white")
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "data/leaning.txt", sys.argv[2] if len(sys.argv) > 2 else "../leaning", .0264, .0287, .0300)
