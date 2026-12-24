"""How well can half a step of Newton's polygon keep a body together?

One step U is a free flight followed by a push by the attraction k/r^2.  Units: the radius r*
of the rectangles and the interval tau are one, so tau^2 k = 2.  The angular momentum per mass is
L = 1/2 in units of L* = r*^2/tau = (k/2)^(2/3) tau^(1/3).  It is m times the unit h, so h = 1/(2m).

A half R with R^2 = U that respects turns is a sum over the eigenstates of U with half of each
phase and a free sign.  The body starts in a round packet of area h on the short side of the
rectangle, at the distance 1 with the radial velocity cos(30 deg) - 1.  For a given target packet
the largest amplitude over all signs is max_eta sum_j |Re(e^{i eta} A_j)|.  The program maximizes
this over targets of any place, velocity, width and tilt.

The free flight uses a discrete Hankel transform in a disc of radius BOX.

    python3 best_half.py            table, about half a minute
    python3 best_half.py fig.png    table and figure
    python3 best_half.py box 9      three values in a larger disc
"""
import sys
from multiprocessing import Pool

import numpy as np
from scipy.linalg import polar, schur
from scipy.special import jn_zeros, jv

START = np.cos(np.pi / 6) - 1


def step(m, box):
    h, vmax = 0.5 / m, max(6.0, box)
    z = jn_zeros(m, int(box * vmax / h / np.pi) + 21)
    s, z = z[-1], z[:-1]
    r, k, w = z * box / s, z / box, np.abs(jv(m + 1, z))
    t = polar(2 * jv(m, np.outer(z, z) / s) / np.outer(w, w) / s)[0]
    u = np.exp(2j / r / h)[:, None] * ((t * np.exp(-0.5j * h * k**2)) @ t)
    return h, r, np.sqrt(r) / w, u


def packets(h, r, weight, r0, vs, width=1.0, tilt=0.0):
    d = r - r0
    g = np.exp(-d**2 / (2 * h * width) + 0.5j * tilt * d**2 / h) * weight
    return np.exp(1j * np.outer(vs, d) / h) * (g / np.linalg.norm(g))


def best(arg):
    m, box = arg
    h, r, weight, u = step(m, box)
    d, q = schur(u, output="complex")
    phase = np.diag(d) / np.abs(np.diag(d))
    root = np.sqrt(phase)
    assert np.abs((q * phase) @ q.conj().T - u).max() < 1e-10
    c = (q.conj().T @ packets(h, r, weight, 1.0, [START])[0]) * root
    top = (0,)
    for r0 in np.linspace(0.4, 2.4, 21):
        for width in (0.3, 0.6, 1.0, 1.8, 3.2):
            for tilt in (-1.5, -0.75, 0, 0.75, 1.5):
                vs = np.linspace(-2.4, 1.6, 41)
                a = (packets(h, r, weight, r0, vs, width, tilt).conj() @ q) * c
                f = np.max([np.abs((np.exp(1j * e) * a).real).sum(1)
                            for e in np.linspace(0, np.pi, 20, endpoint=False)], 0)
                i = f.argmax()
                if f[i]**2 > top[0]:
                    top = (f[i]**2, r0, vs[i], width, tilt)
    return (h, len(r)) + top


def figure(rows, name):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, soft, line = "#1f1f1c", "#6b6a63", "#2a78d6"
    fig, ax = plt.subplots(figsize=(6.6, 3.9), dpi=170)
    h, p = np.array([x[0] for x in rows]), np.array([x[2] for x in rows])
    ax.axhline(0.5, color="#b9b7ae", lw=1)
    ax.text(0.6, 0.485, "one half", color=soft, fontsize=9, ha="right", va="top")
    ax.plot(h, p, color=line, lw=2, marker="o", ms=6, mec="white", mew=1.2)
    ax.set_xscale("log")
    ax.set_xlim(0.027, 0.62)
    ax.set_ylim(0, 1)
    ax.set_xticks([0.03, 0.05, 0.1, 0.2, 0.5], ["0.03", "0.05", "0.1", "0.2", "0.5"])
    ax.minorticks_off()
    ax.set_xlabel("unit of action per mass, in units of $L_*=(k/2)^{2/3}\\,\\tau^{1/3}$", color=ink)
    ax.set_ylabel("largest probability in one packet", color=ink)
    ax.set_title("The best half of a step keeps the body together only if the unit is large enough",
                 fontsize=10, color=ink, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#b9b7ae")
    ax.tick_params(colors=soft, labelsize=9)
    ax.grid(axis="y", color="#e9e7df", lw=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(name)


if __name__ == "__main__":
    if sys.argv[1:2] == ["box"]:
        jobs = [(m, float(sys.argv[2])) for m in (2, 4, 8)]
    else:
        jobs = [(m, 6.0) for m in (1, 2, 3, 4, 5, 6, 8, 10, 12, 16)]
    with Pool(5) as pool:
        rows = pool.map(best, jobs, chunksize=1)
    print("  m   h/L*   size  probability   place  velocity  width  tilt")
    for (m, _), x in zip(jobs, rows):
        print(f"{m:3d} {x[0]:7.4f} {x[1]:5d} {x[2]:10.2f} {x[3]:9.2f} {x[4]:8.2f} {x[5]:8.1f} {x[6]:6.2f}")
    if sys.argv[-1].endswith(".png"):
        figure(rows, sys.argv[-1])
