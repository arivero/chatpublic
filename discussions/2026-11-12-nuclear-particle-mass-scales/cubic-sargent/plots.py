"""Generate the manuscript panels from the width functions, no fitted curves."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
import numpy as np
from scipy.optimize import brentq

from crossover import (A, AZ, B, GAMMA, HERE, MW, MZ, GZ, moments, toy,
                       tuned_yukawa, val)

INK, TEAL, RED, BLUE, GREY = "#183451", "#00756f", "#b4411e", "#4461a0", "#647485"


def panels(title1, title2):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.1), layout="constrained")
    for ax, title in zip(axes, (title1, title2)):
        ax.set_title(title, loc="left", color=INK, fontsize=12, weight="bold", pad=10)
        ax.tick_params(colors=INK, labelsize=10, length=3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="both", which="major", linewidth=.5, color="#dce4ec")
        ax.set_axisbelow(True)
    return fig, axes


def save(fig, name):
    for fmt in ("pdf", "png"):
        fig.savefig(HERE / "figures" / f"{name}.{fmt}", dpi=170, metadata={"Creator": "6.3 astra"})
    plt.close(fig)


def moving():
    fig, (a, b) = panels("A    One weak curve and two guides", "B    Lowering the W mass at fixed v")
    ms = np.geomspace(.065, 320, 500)
    j = np.array([moments((m/MW)**2, GAMMA)[0] for m in ms])
    a.loglog(ms, AZ*ms**3, color=RED, lw=2.2, label="Z cubic")
    a.loglog(ms, B*ms**5, color=BLUE, lw=1.6, ls="--", label="One-channel fifth power")
    a.loglog(ms, A*ms**3*j, color=TEAL, lw=2.4, label="Nine-channel weak width")
    for mass, width, label, off in [
            (.001*val["old_mu_mass"], .001*val["old_mu_width"], r"$\mu$", (7, -3)),
            (val["pi0_mass"], val["pi0_total"]*1e-9, r"$\pi^0$", (-6, 9)),
            (MZ, GZ, "Z", (-16, 5))]:
        a.scatter(mass, width, color=INK, s=22, zorder=5)
        a.annotate(label,(mass,width),xytext=off,textcoords="offset points",color=INK,fontsize=11)
    a.set(xlim=(ms[0],ms[-1]), ylim=(1e-21, 1e3), xlabel="Parent mass M (GeV)", ylabel="Width (GeV)")
    a.legend(loc="upper left", frameon=False, fontsize=9.4)
    for k, color in [(1,TEAL),(.25,BLUE),(.0625,INK)]:
        vals = [moments((m/(k*MW))**2,k*k*GAMMA)[0] for m in ms]
        b.loglog(ms, vals, color=color, lw=2.2, label=f"{k*MW:.1f} GeV")
    b.axhline(AZ/A, color=RED,lw=2,ls="--")
    b.text(.1,13.2,"Z benchmark at the physical inputs", color=RED,fontsize=9)
    b.axhline(1, color=GREY, ls=":", lw=1.1)
    b.set(xlim=(ms[0],ms[-1]), ylim=(1e-9,80), xlabel="Parent mass M (GeV)",
          ylabel=r"$16\pi v^2\,\Gamma/M^3$")
    b.legend(title="W mass", title_fontsize=10, loc="lower right", frameon=False, fontsize=9.6)
    save(fig,"moving")


def threshold():
    fig, (a,b) = panels("A    Local slope through the W pole", "B    Threshold profile as the pole narrows")
    m = np.linspace(45,180,550)
    a.plot(m,[moments((v/MW)**2,GAMMA)[1] for v in m],color=TEAL,lw=2.3)
    a.axvline(MW,color=GREY,lw=1,ls=":")
    for value, color in [(5,BLUE),(3,RED)]:
        a.axhline(value,color=color,ls="--",lw=1)
    a.annotate("W threshold", (MW,17.4),xytext=(101,21), arrowprops={"arrowstyle":"->","color":GREY},color=INK)
    a.set(xlim=(45,180),ylim=(0,28),xlabel="Parent mass M (GeV)",ylabel=r"$d\log\Gamma/d\log M$")
    s = np.linspace(-1.6,2.,301)
    for h, color in [(GAMMA,BLUE),(1e-3,TEAL),(1e-6,RED)]:
        b.plot(s,[np.sqrt(h)*(moments(1+t*np.sqrt(h),h)[1]-3) for t in s],
               color=color, lw=2, label=fr"$\gamma={h:.5f}$" if h==GAMMA else fr"$\gamma=10^{{{int(np.log10(h))}}}$")
    pos=s.clip(min=0)
    b.plot(s,12*pos/(2/np.pi+3*pos**2), color=INK, lw=1.5,ls="--",label="Limit")
    b.set(xlim=(s[0],s[-1]),ylim=(-.15,4.7),xlabel=r"$s=(M^2/M_W^2-1)/\sqrt{\gamma}$",
          ylabel=r"$\sqrt{\gamma}\,(d\log\Gamma/d\log M-3)$")
    b.legend(loc="upper left",fontsize=9.5,frameon=False)
    save(fig,"threshold")


def example():
    fig, (a,b) = panels("A    The charged current changes power", "B    The neutral spectrum changes later")
    t = np.geomspace(1,.002,450)
    t = np.unique(np.r_[t, np.linspace(.49,.53,160),np.linspace(.0094,.00965,70)])[::-1]
    d0 = tuned_yukawa()
    x, j, z, ratio = np.array([toy(v,d0) for v in t]).T
    a.loglog(t, j, lw=2.3, color=TEAL)
    a.axhline(1,color=GREY,ls=":",lw=1)
    a.axvline(.519176,color=GREY,ls=":",lw=1)
    a.text(.49,1e-4,"W opens",color=INK,fontsize=10)
    a.set(xlim=(1,.1),ylim=(1e-7,1.9),xlabel="Decreasing scale t",ylabel=r"$16\pi v^2\,\Gamma_U/M_U^3$")
    b.semilogx(t,z,color=RED,lw=2.1,label="Neutral Z")
    b.semilogx(t,j,color=TEAL,lw=2.2,ls="--",label="Charged current")
    b.set(xlim=(1,.002),ylim=(-.08,3.8),xlabel="Decreasing scale t",ylabel=r"$16\pi v^2\,\Gamma/M^3$")
    for value,label,offset in [((np.sqrt(6)*.06/.6)**(1/3),r"$U\bar U$ closes",(.55,2.1)),
                               (np.sqrt(6)*d0/.6,r"$D\bar D$ closes",(.055,1.48))]:
        b.axvline(value,color=GREY,lw=1,ls=":",ymax=.79)
        b.text(*offset,label,color=INK,fontsize=9.2)
    b.legend(loc="upper right",fontsize=9.4,frameon=False)
    for axis, ticks in [(a,[1,.8,.6,.4,.3,.2,.1]),(b,[1,.3,.1,.03,.01,.003])]:
        axis.xaxis.set_major_locator(FixedLocator(ticks))
        axis.set_xticklabels([f"{s:g}" for s in ticks])
        axis.tick_params(axis="x",which="minor",labelbottom=False)
    save(fig,"example")


def draw():
    plt.rcParams.update({"font.size":11,"axes.labelcolor":INK, "text.color":INK,
                         "axes.edgecolor":INK,"mathtext.fontset":"dejavusans","pdf.fonttype":42})
    moving()
    threshold()
    example()
