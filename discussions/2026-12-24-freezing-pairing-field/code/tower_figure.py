"""the tower of spaces with the role of every floor in the pairing mechanism"""
import sys, json
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
INK, SOFT, BLUE, ORANGE, EDGE = "#191919", "#666666", "#1f63b8", "#c4541a", "#bdbdbd"
plt.rcParams.update({"font.family": "DejaVu Sans"})
def main(g, out):
    f, a = plt.subplots(figsize=(10.4, 11.6)); a.set_xlim(0, 104); a.set_ylim(0, 116); a.axis("off")
    a.axhspan(39.5, 116, xmin=.0, xmax=1, color="#eef4fc", zorder=0); a.axhspan(0, 39.5, color="#fdf3ec", zorder=0)
    a.text(103, 114.3, "X must keep moving: some fields are chiral, W or Z is massless", ha="right", va="top", color=BLUE, fontsize=10); a.text(103, 1.2, "X may rest: a direction is left fixed, no field is chiral", ha="right", va="bottom", color=ORANGE, fontsize=10)
    a.plot([0, 104], [39.5, 39.5], color=SOFT, lw=1.5, dashes=(4, 2.7), zorder=1)
    def box(x, y, w, h, title, lines, color=BLUE, full=False):
        a.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc="#f4f4f4", ec=INK if full else EDGE, lw=2.6 if full else 1.4, zorder=3)); a.text(x, y + h/2 - 2.6, title, ha="center", va="center", fontsize=13, weight="bold", color=INK, zorder=4)
        for i, l in enumerate(lines): a.text(x, y + h/2 - 5.9 - 2.75*i, l, ha="center", va="center", fontsize=9.3, color=SOFT if i == 0 else color, zorder=4)
    def arrow(p, q, dashed=False, color=SOFT): a.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=13, lw=1.6, color=color, ls=(0, (4, 3)) if dashed else "-", zorder=2, shrinkA=0, shrinkB=0))
    for y, n in ((104, 9), (84, 8), (64, 7), (45.6, 6), (13.5, 5)): a.text(2.5, y, str(n), color=SOFT, fontsize=13, va="center")
    box(54, 104, 36, 13, "S⁹", ["SO(10), full orbit of SU(5) too", "16 chiral fields", "freezes at %s" % g["so10"]], full=True)
    box(30, 84, 44, 13, "S⁵ × S³", ["SU(4) × SU(2) × SU(2), full orbit of the SM too", "16 chiral fields", "freezes at %s" % g["ps"]], full=True); box(79, 84, 36, 13, "CP⁴", ["SU(5), one phase left out", "15 chiral fields", "freezes at %s" % g["su5"]])
    box(54, 64, 46, 13, r"$\mathbf{M}^{\mathbf{pqr}}$", ["SU(3) × SU(2) × U(1)", "15 chiral fields, one phase left out", "freezes at %s" % g["sm"]])
    box(21, 45.6, 33, 10.4, "CP² × S²", ["SU(3) × SU(2), two phases left out", "14 chiral, freezes at %s" % g["c23"]]); box(87, 45.6, 31, 10.4, "S⁵ × S¹", ["SU(4) × U(1), W gone", "16 chiral fields"])
    a.add_patch(FancyBboxPatch((39.5, 30.2), 30, 18.6, boxstyle="round,pad=0,rounding_size=1.2", fc="white", ec=BLUE, lw=2.6, ls=(0, (4, 3)), zorder=3)); a.text(54.5, 45.7, "Generic M₆", ha="center", fontsize=13, weight="bold", color=INK, zorder=4)
    for i, (l, c) in enumerate((("full orbit U(3)/SU(2) = S⁵ × S¹", SOFT), ("with a leaning X:", BLUE), ("W and Z finite,", BLUE), ("U(3) unbroken", BLUE))): a.text(54.5, 42 - 2.9*i, l, ha="center", va="center", fontsize=9.3, color=c, zorder=4)
    box(40, 13.5, 33, 11.5, "CP² × S¹", ["U(3) less one phase", "all 16 fields can have mass"], ORANGE); box(80, 13.5, 33, 11.5, "S⁵", ["SU(4), or U(3) less one phase", "all 16 fields can have mass"], ORANGE)
    arrow((46, 97.4), (33, 90.8)); arrow((62, 97.4), (76, 90.8)); arrow((33, 77.4), (46, 70.8)); arrow((76, 77.4), (62, 70.8)); arrow((42, 57.4), (24, 51.1)); arrow((66, 57.4), (84, 51.1)); arrow((54.5, 57.4), (54.5, 49.1), True, BLUE)
    arrow((24, 40.2), (33, 19.6)); arrow((84, 40.2), (82, 19.6)); arrow((79, 40.2), (50, 19.6)); arrow((50, 30), (43, 19.6), True, BLUE); arrow((60, 30), (75, 19.6), True, BLUE)
    f.savefig(out, dpi=150, bbox_inches="tight", facecolor="white")
if __name__ == "__main__": main(json.loads(sys.argv[1]) if len(sys.argv) > 1 else dict(so10=".023", su5=".031", ps=".032", sm=".043", c23=".044"), "../tower.png")
