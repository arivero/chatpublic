"""Plot the two mass tests directly from the same AME2026 inputs."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import phase_windows as phase
from alpha_transfer import csv_table

rows = [x for x in csv_table(2026) if not x.estimated]
data = {x.name: x for x in rows}
alpha = phase.light["alpha_particle"]
cost = np.linspace(1.13, 2.81, 801)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.8, 4.55), layout="constrained")
ink, teal, amber, grey = "#183451", "#007769", "#b7471c", "#778592"
for panel in (ax, bx):
    panel.spines[["top", "right"]].set_visible(False)
    panel.tick_params(colors=ink)
    panel.set_axisbelow(True)
    panel.grid(axis="y", color="#e6eaee")
ax.set_title("A    Energy gap to the nearest competitor", color=ink, loc="left", weight="bold", pad=15)
for d, name, color in [(0, "100Sn", teal), (32, "132Sn", ink)]:
    group = [x for x in rows if x.a-2*x.z == d and x.name != name]
    gaps = [x.energy(alpha-cost)-data[name].energy(alpha-cost) for x in group]
    ax.plot(cost, np.min(gaps, axis=0), lw=2.5, color=color, label=name)
s1 = data["96Cd"].mass + alpha - data["100Sn"].mass
s2 = data["132Sn"].mass + alpha - data["136Te"].mass
c = (s1+s2)/2
ax.scatter(c, (s1-s2)/2, s=40, color=amber, zorder=3)
ax.annotate(f"Optimum {c:.3f}", (c, (s1-s2)/2), xytext=(-23, 36),
            ha="center", textcoords="offset points", color=amber, weight="bold",
            arrowprops=dict(arrowstyle="-", color=amber))
ax.axvline(2*phase.D_DEUT-alpha, ymax=.85, ls="--", color=grey, label="Deuteron binding")
ax.axhline(0, lw=0.8, color=grey)
ax.set(xlabel="Cost of adding helium-4 (MeV)", ylabel="Gap (MeV)", xlim=(1.13, 2.81), ylim=(-0.55, 2.78))
ax.legend(ncols=3, loc="upper center", frameon=False, handlelength=1.5, columnspacing=1.2)
bx.set_title("B    Charm mass from two saturated nuclei", color=ink, loc="left", weight="bold", pad=15)
bx.axvspan(phase.D0_MEV-.04, phase.D0_MEV+.04, color="#e3eaf0")
bx.axvline(phase.D0_MEV, ymax=.74, color=ink, lw=1.3, ls=":")
bx.text(phase.D0_MEV, 2.51, "PDG 2026 ± 1σ", ha="center", color=ink)
points = [phase.Point(x.name, phase.F(x.z, x.a), phase.F(f"{x.mass:.9f}")/x.a) for x in rows]
hull = phase.lower_hull(points)
for i, (iron, label) in enumerate([("56Fe", "Fe-56 + Ni-62"), ("58Fe", "Fe-58 + Ni-62")]):
    a, b = [next(x for x in hull if x.name == n) for n in (iron, "62Ni")]
    lo, hi = phase.phase_interval(a, b, hull)
    end, cut, start = [phase.particle(a,b,r)[0] for r in (lo, phase.PI**2, hi)]
    bx.plot([start, cut], [i]*2, color="#edc0ae", lw=8, solid_capstyle="butt",
            label="Removed by pion bound" if not i else None)
    bx.plot([cut, end], [i]*2, color=teal, lw=8, solid_capstyle="butt",
            label="Allowed" if not i else None)
    bx.text(start if i else 1864.87, i+.23, label, color=ink, weight="bold")
    bx.text((cut+end)/2, i-.29, f"{cut:.3f} – {end:.3f}", ha="center", color=teal)
bx.set(xlim=(1864.61,1865.10), ylim=(-.92,2.77), xlabel="Neutral charm mass (MeV)", yticks=[])
bx.xaxis.set_major_formatter(FormatStrFormatter("%.1f"))
bx.spines["left"].set_visible(False)
bx.legend(loc="upper center", bbox_to_anchor=(.5,.87), ncols=2, frameon=False, columnspacing=1.2)
fig.savefig(Path(__file__).parent/"figures/tin_tests.png", dpi=150)
