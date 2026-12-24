"""figures of the paper; palette and mark rules of the data-visualization guide (three series colors, hairline grid, dashed reference lines, direct labels)"""
import numpy as np, glob, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from evaluate import load, integrate, crossing, VMIN
BLUE, ORANGE, AQUA, INK, SOFT, GRID = "#257de0", "#f47230", "#00b894", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "text.color": INK, "svg.fonttype": "none"})
def clean(ax):
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(length=0)
def fig1(R, vf, gc, out):
    f, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.3), gridspec_kw=dict(wspace=.22)); mov = [d for d in R if d["rho"] == 2 and d["start"] == "random" and d["vm"] == 0 and d["rate"] > .8 and d["a1"] < .12]; base = [d for d in mov if d["L"] == 4 and d["tag"] == "mov24"]; E = integrate(base)[0]; g = np.linspace(.0015, .0345, 200)
    a.plot(g, [E((x / .01) ** 2) for x in g], color=BLUE, lw=2); a.plot(g, 2 + vf * (g / .01) ** 2, color=ORANGE, lw=2)
    for L, mk in ((4, "o"), (6, "s"), (8, "D"), (10, "^")): q = [d for d in mov if d["L"] == L]; a.plot([d["g"] for d in q], [d["E"] for d in q], mk, ms=6, mfc=BLUE, mec="white", mew=1)
    a.axvline(gc, color=SOFT, lw=1.5, dashes=(4, 2.7)); a.text(gc - .0006, .12, "$g_0$ = %.4f" % gc, ha="right", color=SOFT); a.text(.0135, .42, "moving field", color=INK); a.text(.004, 2.12, "frozen field", color=INK); a.set_xlabel("bare coupling $g_0$ (pure number)"); a.set_ylabel("energy per rotor, in units of $1/a$"); a.set_ylim(0, 3); a.set_xlim(0, .036); clean(a); a.set_title("Beyond $g_0$ = .031 the frozen field is cheaper", loc="left", fontsize=11)
    q = sorted(base, key=lambda d: d["g"]); b.plot([d["g"] for d in q], [d["rate"] / 2 for d in q], "-", color=BLUE, lw=2); b.plot([d["g"] for d in q], [d["sG"] / (d["cG"]) for d in q], "-", color=AQUA, lw=2)
    for L, mk in ((4, "o"), (6, "s"), (8, "D"), (10, "^")): q = [d for d in mov if d["L"] == L]; b.plot([d["g"] for d in q], [d["rate"] / 2 for d in q], mk, ms=6, mfc=BLUE, mec="white", mew=1); b.plot([d["g"] for d in q], [d["sG"] / d["cG"] for d in q], mk, ms=6, mfc=AQUA, mec="white", mew=1)
    o = sorted([d for d in R if d["tag"] == "ord" and d["br"] == 160 and d["rate"] < .1], key=lambda d: d["g"]); b.plot([d["g"] for d in o], [d["rate"] / 2 for d in o], "o-", color=ORANGE, lw=2, ms=6, mec="white", mew=1); b.axvline(gc, color=SOFT, lw=1.5, dashes=(4, 2.7)); b.set_ylim(0, 1.05); b.set_xlim(0, .036); clean(b); b.set_xlabel("bare coupling $g_0$ (pure number)"); b.set_ylabel("fraction of the reset rate ρ"); b.text(.0125, .985, "resets, moving field", color=INK); b.text(.0085, .55, "gap of the\nlightest mode", color=INK); b.text(.0225, .05, "resets, frozen field", ha="right", color=INK); b.set_title("Resets stop at once, after a partial softening", loc="left", fontsize=11); f.savefig(out + ".svg", bbox_inches="tight"); f.savefig(out + ".png", dpi=170, bbox_inches="tight")
if __name__ == "__main__":
    R = load(["data/model2-moving.txt", "data/model2-frozen.txt"]); fig1(R, .0500, .0311, "../fig1")
