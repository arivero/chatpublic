"""One-loop lepton threshold response and absolute pion Dalitz-width targets."""
import argparse
import csv
from math import acosh, asinh, cosh, exp, hypot, isclose, log, pi, sqrt, tanh
from pathlib import Path

from scipy.integrate import quad
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
inputs = {}
for filename in ("neutral-widths.tsv", "photon-conversion.tsv"):
    with (HERE.parent / "data" / filename).open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            inputs[row["quantity"]] = float(row["value"]), float(row["sigma"])

Z, dZ = inputs["Z_mass"]
WIDTH, dWIDTH = inputs["Z_total"]
M, dM = (1000*x for x in inputs["pi0_mass"])  # MeV
HARD = 1000*Z  # magnitude of a spacelike reference momentum
ME, MU = inputs["electron"][0], inputs["muon"][0]
ALPHA = 1 / inputs["inverse_alpha_0"][0]
C = 2*ALPHA/(3*pi)
SHAPE = inputs["slope"][0], inputs["curvature"][0]


def weight(x, shape):
    a, b = shape
    return (1-x)**3 * (1+a*x+b*x*x)**2


def integral(func, high):
    return quad(func, 0, high, epsabs=1e-13, epsrel=2e-12)[0]


def real(m, shape=SHAPE):
    """I and J=-dI/(2 d log m), with x=(2m/M)^2 cosh^2 t."""
    r = (2*m/M)**2
    if r >= 1:
        return 0., 0.
    top = acosh(M/(2*m))

    def w(t):
        return weight(r*cosh(t)**2, shape)

    i = integral(lambda t: (3-tanh(t)**2)*tanh(t)**2*w(t), top)
    j = 1.5*integral(lambda t: w(t)/cosh(t)**4, top)
    return i, j


def virtual(q, m):
    """V and H=-dV/(2 d log m), spacelike one-loop on-shell subtraction."""
    u = (m/q)**2
    beta = sqrt(1+4*u)
    ell = 2*asinh(q/(2*m))
    v = (1-2*u)*beta*ell+4*u-5/3
    h = 1-6*u*(1-2*u*ell/beta)
    return v, h


def response(m, w):
    return 2*C*(virtual(HARD, m)[1]-w*real(m)[1])


def cross_checks():
    # Separate Feynman-parameter representation at virtualities spanning the crossover.
    for q in (ME, 54., MU, HARD):
        u = (ME/q)**2
        vp = integral(lambda z: 6*z*(1-z)*log(1+z*(1-z)/u), 1)
        assert abs(vp-virtual(q, ME)[0]) < 2e-9
    # Differentiate the two integrals numerically instead of using H,J.
    for m in (ME, 5., 30., 60., MU):
        for w in (0, 1):
            def shift(logstep):
                mass = m*exp(logstep)
                return C*(w*real(mass)[0]-virtual(HARD, mass)[0])
            step = 1e-5
            assert abs((shift(step)-shift(-step))/(2*step)-response(m, w)) < 2e-11
    # Threshold coefficient after dividing out (1-r)^(9/2).
    eps = 1e-4
    i, _ = real(M*sqrt(1-eps)/2)
    limit = (16/105)*(1+sum(SHAPE))**2
    assert isclose(i/eps**4.5, limit, rel_tol=3e-4)
    # Independent light-mass expansion, Eq. (7) of arXiv:1809.01153, linear form factor.
    a = .0355
    expansion = C*(2*log(M/ME)-3.5+a/2+a*a/20+(18-12*a)*(ME/M)**2)
    assert abs(C*real(ME, (a, 0))[0]-expansion) < 1e-10
    assert isclose(expansion, .011879, abs_tol=5e-7)


def rates():
    s = 1e9*WIDTH*(M/HARD)**3
    ds = s*hypot(dWIDTH/WIDTH, 3*dZ/Z, 3*dM/M)
    b, db = inputs["gamma_gamma_fraction"]
    print("Gamma_D in meV, independent marginal propagation")
    for mode in ("dalitz_ratio", "dalitz_ratio_above_0.232"):
        ratio, dr = inputs[mode]
        for target, scale, error in (("total", b, db), ("two-photon", 1., 0.)):
            rate = 1000*s*scale*ratio
            sigma = rate*hypot(ds/s, error/scale, dr/ratio)
            print(f"{mode:25s} {target:11s} {rate:.6f} +/- {sigma:.6f}")


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    masses = np.geomspace(.1, 150., 320)
    fig, ax = plt.subplots(figsize=(8, 4.25), layout="constrained")
    for w, label, color, ls in [(0, "Two real photons only", "#ab471e", "--"),
                                 (1, "Including pair conversion", "#007068", "-")]:
        ax.plot(masses, [response(m,w)*1e3 for m in masses], lw=2.6, color=color,
                label=label, ls=ls)
    for m, label in [(ME, "electron"), (M/2, "pair threshold"), (MU, "muon")]:
        ax.axvline(m, color="#8e9da8", lw=1, ls=":", zorder=0)
        ax.text(m, 1.55, label, va="center", ha="center", rotation=90, color="#354659",
                bbox={"facecolor":"white", "pad":2, "edgecolor":"none"})
    ax.set(xscale="log", xlim=(.1,150), ylim=(-.22,3.55),
           xlabel="Mass of the varied lepton (MeV)",
           ylabel=r"$10^3\,\partial\ln\Gamma/\partial\ln m_\ell$")
    ax.set_title("Neutral-pion response at fixed hard coupling", loc="left", weight="bold")
    ax.grid(axis="y", alpha=.18)
    ax.legend(loc="upper left", bbox_to_anchor=(.26,.82), frameon=False)
    ax.spines[["top","right"]].set_visible(False)
    fig.savefig(HERE / "figures/photon_conversion.png", dpi=180)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    cross_checks()
    print(f"Q={HARD} MeV, pair threshold M/2={M/2:.6f} MeV, 4 alpha/(3 pi)={2*C:.10f}")
    for shape in ((0, 0), SHAPE):
        i, _ = real(ME, shape)
        q = brentq(lambda q: virtual(q, ME)[0]-i, ME, M)
        print(f"a,b={shape}, LO Dalitz ratio {C*i:.10f}, electron matching Q*={q:.6f} MeV")
    print("lepton mass (MeV), H, J, log response exclusive, inclusive")
    for m in (ME, 5., 30., M/2, MU):
        print(f"{m:12.8f} {virtual(HARD,m)[1]:.10f} {real(m)[1]:.10f}"
              f" {response(m,0):.10f} {response(m,1):.10f}")
    rates()
    if args.figure:
        figure()


if __name__ == "__main__":
    main()
