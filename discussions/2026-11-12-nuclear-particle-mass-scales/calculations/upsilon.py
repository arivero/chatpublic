"""Reproduce the bottomonium comparison and the independent Belle shape control."""
import argparse
import json
from math import hypot, log, sqrt
from pathlib import Path

import numpy as np

data = json.loads((Path(__file__).resolve().parents[1]/"data/upsilon.json").read_text())


def guides(edition):
    states = data[edition]
    z, dz, w, dw = states["Z"]
    mu, _, mw, _ = states["mu"]
    print(edition, "total, Z-cubic, Z-quintic in keV, ratio to cubic, sigma and log_137")
    for label in ("1S", "2S", "3S", "4S"):
        m, dm, g, dg = states[label]
        cubic, fifth = w*(m/z)**3, w*(m/z)**5
        r = g/cubic
        dr = r*hypot(dg/g, dw/w, 3*dm/m, 3*dz/z)
        print(f"{label} {1000*g:9.3f} {1000*cubic:9.4f} {1000*fifth:8.4f}"
              f" {r:.7f} {dr:.7f} {log(r,137):+.6f}")
    print(f"4S muon quintic {mw*(m/mu)**5*1e6:.6f} eV")
    print(f"4S factor 137^(1/3): {137**(1/3):.6f}, rescaled cubic {137**(1/3)*cubic:.6f} MeV")
    if edition == "2026":
        m3, _, g3, _ = states["3S"]
        print(f"4S/3S total {g/g3:.4f}, cubic {(m/m3)**3:.6f}, reduced {g/g3*(m3/m)**3:.4f}")
        print(f"Cubic requires {cubic/g:.7f} of total, non-BB cap at central width"
              f" {g*(1-data['BB_lower_95']):.5f} MeV")
        f, df = data["known_hidden_fraction"]
        print(f"Known transitions times total {1000*g*f:.3f} +/- {1000*hypot(g*df,f*dg):.3f} keV")
        print(f"Z-quintic requires {fifth/g:.7f} of total, offset from known {fifth/g-f:+.7f}")


def crossing(neutral):
    """Fixed couplings, open channels saturate the reference width by assumption."""
    charged = data["B_plus"]
    m, _, width, _ = data["2026"]["4S"]
    z, _, wz, _ = data["2026"]["Z"]

    def shape(e):
        return sum(max((e/2)**2-b*b, 0.)**1.5 for b in (charged,neutral))/e**2

    def gap(e):
        return width*shape(e)/shape(m) - wz*(e/z)**3

    a, b = 2*charged, m
    assert gap(a) < 0 < gap(b)
    for _ in range(55):
        c = (a+b)/2
        if gap(c) > 0:
            b = c
        else:
            a = c
    print(f"BB thresholds {2*charged:.3f}, {2*neutral:.3f}, model crossing {c:.4f} MeV")


def shape_test():
    e, x, stat, rv, dm = np.array(data["Belle_bins_3_to_12"]).T
    corr = np.eye(len(x))
    for j, row in enumerate(data["Belle_stat_corr_upper_3_to_12"]):
        corr[j, j:] = corr[j:, j] = row
    vstat = corr*np.outer(stat, stat)
    nuisance = np.column_stack((rv, dm))
    cov = vstat + nuisance@nuisance.T
    assert np.linalg.eigvalsh(vstat).min() > 0
    delta = x[5]-x[0]
    sigma = sqrt(cov[0,0]+cov[5,5]-2*cov[0,5])
    print(f"X8-X3 {delta:.5f} +/- {sigma:.6f}")
    one = np.ones_like(x)
    w = np.linalg.solve(cov, one)
    fit = x@w/sum(w)
    diff = x-fit
    chi2 = diff@np.linalg.solve(cov, diff)
    # Independent nuisance minimization with the two signed systematic shifts.
    shifts = np.linalg.solve(np.eye(2)+nuisance.T@np.linalg.solve(vstat,nuisance),
                             -nuisance.T@np.linalg.solve(vstat,diff))
    residual = diff + nuisance@shifts
    assert abs(residual@np.linalg.solve(vstat,residual)+shifts@shifts-chi2) < 1e-8
    print(f"Constant X for {e[0]} to {e[-1]} MeV: {fit:.6f}, chi2={chi2:.5f} for {len(x)-1} df")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FormatStrFormatter

    fig, (a, b) = plt.subplots(1, 2, figsize=(10.8, 4.4), layout="constrained")
    navy, blue, red, grey = "#162f49", "#007267", "#b7421b", "#586779"
    for ax in (a, b):
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(colors=navy)
        ax.grid(axis="y", alpha=.2)
        ax.set_axisbelow(True)

    a.set_title("A   Four bottomonium levels", loc="left", weight="bold", color=navy)
    z, _, w, _ = data["2026"]["Z"]
    m = np.linspace(9300, 10730, 200)
    a.plot(m/1000, w*(m/z)**3, color=red, lw=2, label="Z cubic")
    a.plot(m/1000, w*(m/z)**5, color=grey, lw=2, ls="--", label="Z quintic")
    for n in range(1,5):
        m, _, g, dg = data["2026"][f"{n}S"]
        a.errorbar(m/1000, g, yerr=dg, color=navy, fmt="o", capsize=3)
        a.annotate(f"{n}S", (m/1000,g), xytext=(-21,5) if n==4 else (-7,11),
                   textcoords="offset points", color=navy)
    a.axvline(2*data["B_plus"]/1000, color=blue, alpha=.7, ls=":")
    a.text(10.49,.21,"B pair threshold", color=blue, rotation=90, ha="center")
    a.set(yscale="log", xlabel="Mass (GeV)", ylabel="Total width (MeV)",
          ylim=(.009,53), xlim=(9.3,10.73))
    a.legend(loc="upper left", frameon=False, ncol=2, fontsize=9)
    b.set_title("B   After removing P-wave phase space", loc="left", weight="bold", color=navy)
    e, x, stat, _, _ = np.array(data["Belle_bins_3_to_12"]).T
    b.axhline(1, ls="--", color=grey)
    b.axvspan(10.565,10.5675,color=red,alpha=.12)
    b.axvspan(10.5775,10.58,color=blue,alpha=.13)
    b.errorbar(e/1000,x,yerr=stat, color=navy,fmt="o",capsize=3)
    b.set(xlabel="Centre-of-mass energy (GeV)",ylabel="Neutral / charged ratio divided by momentum ratio cubed",
          ylim=(.89,1.14),xlim=(10.564,10.591))
    b.yaxis.label.set_size(9)
    b.text(10.56625,1.119,"Crossing", ha="left",color=red,fontsize=9)
    b.text(10.57875,1.119,"4S mass", ha="left",color=blue,fontsize=9)
    b.text(10.5895,.905,"Belle and Belle II, statistical bars",color=grey,ha="right",fontsize=9)
    b.xaxis.set_major_formatter(FormatStrFormatter("%.3f"))
    fig.savefig(Path(__file__).parent/"figures/upsilon.png",dpi=150)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    guides("2004")
    guides("2026")
    crossing(data["B_zero"])
    crossing(data["B_plus"]+data["Belle_mass_difference"])
    shape_test()
    if args.figure:
        plot()
