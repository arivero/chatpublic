"""Finite-W crossover, threshold limits and a one-generation example. Energies in GeV."""
import argparse
import csv
from math import asinh, atan, cosh, hypot, log, pi, sinh, sqrt
from pathlib import Path

import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

HERE = Path(__file__).resolve().parent
val, err = {}, {}
for name in ("cubic-sargent", "neutral-widths"):
    with (HERE.parent/"data"/(name+".tsv")).open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            key = row["quantity"]
            val[key] = float(row["value"])
            if row["sigma"] != "NA":
                err[key] = float(row["sigma"])

GF, MW, MZ, GZ = (val[key] for key in ("fermi", "mw", "Z_mass", "Z_total"))
V = (sqrt(2)*GF)**(-.5)
G = 2*MW/V
GAMMA = 9*G**2/(48*pi)
A = 1/(16*pi*V**2)
B = GF**2/(192*pi**3)
AZ = GZ/MZ**3


def area(gamma):
    return 1-atan(gamma)/pi


def moments(x, gamma):
    """J and n at zero daughter mass. Extended precision handles cancellations."""
    with mp.workdps(55):
        x, h = mp.mpf(x), mp.mpf(gamma)
        a = 1+h*h
        i0 = mp.atan((a*x-1)/h)+mp.atan(1/h)
        i1 = (i0+h*mp.log((1-x)**2+(h*x)**2)/2)/a
        i2 = (h*x+2*i1-i0)/a
        i3 = (h*x*x/2+2*i2-i1)/a
        j = (i0-3*i2/x**2+2*i3/x**3)/mp.pi
        n = 3+12*(i2/x**2-i3/x**3)/(mp.pi*j)
        return float(j), float(n)


def phase(h, d):
    """Dimensionless spin sum times phase space; h=1-q²/(M-m)^2, d=m/M."""
    if h <= 0:
        return 0.
    b = (1-d)**2
    return ((1-d)**3 * (6*d+(3-8*d+3*d*d)*h-2*b*h*h)
            * sqrt(h*(4*d+b*h)))


def integrate(x, gamma, d=0., fixed=False):
    """Independent integral with t=1+gamma sinh z, resolved even for a narrow pole."""
    u = x*(1-d)**2
    def fun(z):
        s = sinh(z)
        t = 1+gamma*s
        return phase((u-1-gamma*s)/u, d)*cosh(z)/(pi*(s*s+(1 if fixed else t*t)))
    left, right = -asinh(1/gamma), asinh((u-1)/gamma)
    pts = [k for k in (-8., -3., 0., 3., 8.) if left < k < right]
    return quad(fun, left, right, points=pts, epsabs=1e-22, epsrel=3e-10, limit=300)[0]


def toy(t, d0):
    # g'=g/sqrt(3), y_U=.06 t², y_D=d0 t^4. d0 is a Yukawa, not a mass ratio.
    g, yu, yd = .6*t**5, .06*t**2, d0*t**4
    x, d, gamma = 2*(yu/g)**2, yd/yu, g*g/(48*pi)
    j = integrate(x, gamma, d)
    def pair(y, charge, t3):
        z = 1.5*(y/g)**2  # m_f^2 / M_Z^2
        if z >= .25:
            return 0.
        return 3*sqrt(1-4*z)*((1+2*z)*(t3-charge/2)**2+(1-4*z)*t3**2)
    k = .75 + pair(yu, 2/3, .5) + pair(yd, -1/3, -.5)
    return sqrt(x), j, 4*k/3, j/(4*k/3)


def tuned_yukawa():
    # Match the leading one-channel Fermi coefficient at t=1 in this kernel.
    return brentq(lambda y: toy(1.,y)[1]/(B/A*(.06*V/sqrt(2))**2)-1, 0., .02,
                  xtol=2e-15)


def checks():
    for gamma in (GAMMA, .001, 1e-6):
        for x in (.002, .25, .97, 1., 1.02, 2., 8., 50.):
            j, n = moments(x, gamma)
            assert abs(integrate(x,gamma)/j - 1) < 1e-8
            assert 0 < j < area(gamma) and n > 3
            if gamma == GAMMA:
                step = .00001
                diff = log(integrate(x*(1+step),gamma)/integrate(x*(1-step),gamma))/step
                assert abs(3+diff-n) < 2e-5
    # Fixed-width prescription has a different low-energy normalization.
    h = val["old_w_width"]/val["old_w_mass"]
    assert abs(integrate(.0001,h,fixed=True)*2*pi/h/.0001 - 1/(1+h*h)) < .0001
    assert abs(integrate(1e6,h,fixed=True)-area(h)) < 1e-6
    # Compare against the exact tree propagator below threshold.
    for x in (.1,.45,.95):
        f = 12/x**3*(1-x/2-x*x/6+(1-x)*log(1-x)/x)
        assert abs(2*pi*moments(x,1e-9)[0]/(1e-9*x)-f) < 1e-9
    for d in (0., .035, .3):
        for z in (.01,.1,.4):
            q = d*d
            direct = ((1-q)**2 + (1+q)*z - 2*z*z)*sqrt((1-q-z)**2-4*q*z)
            assert abs(phase(1-z/(1-d)**2,d)-direct) < 2e-15
    # Sum neutral fermion charges explicitly with or without the top.
    for s in (0., .125, .25, .375, .6):
        def weight(t3, charge):
            return t3*t3+(t3-2*s*charge)**2
        up = 3*weight(.5,2/3)
        family = up+3*weight(-.5,-1/3)+weight(-.5,-1)+weight(.5,0)
        assert abs(4*family-(10+128/3*(s-.375)**2)) < 1e-12
        assert abs(4*family-4*up/3-(9+320/9*(s-.375)**2)) < 1e-12
    # Check the three threshold limits also away from s=0.
    h = 1e-9
    for s in (-1.,0.,.5,2.):
        x = 1+s*sqrt(h)
        j, n = moments(x,h)
        limit = 2/pi+3*max(s,0.)**2
        assert abs(j/h-limit) < .02
        assert abs(sqrt(h)*(n-3)-12*max(s,0.)/limit) < .01
        shape = sqrt((hypot(s,1)+s)/2)
        for d in (.1, h**(1/3)):
            j = integrate((1+h*s)/(1-d)**2,h,d)
            if d == .1:
                assert abs(j/sqrt(h)-12*d**1.5*(1-d)**3*shape) < .0002
            else:
                assert abs(j/h-(2/pi+12*shape)) < .12


def report():
    amu = val["old_mu_width"]*1e-3/(val["old_mu_mass"]*1e-3)**5
    az = val["old_z_width"]*1e-3/(val["old_z_mass"]*1e-3)**3
    print("GeV units. Historical Figure 1 (muon quintic, Z cubic, formal intersection):")
    print(f"B_mu={amu:.11g} A_Z={az:.11g} M_cross={sqrt(az/amu):.6f}")
    w = val["old_w_mass"]
    h = val["old_w_width"]/w
    k = 9*val["old_fermi"]**2*w**2/(96*pi*pi*h)
    print(f"2007 fixed width, high-M coefficient: {k*area(h):.10g}, NWA: {k:.10g}")
    print(f"2026 v={V:.8f} g={G:.9f} gamma9={GAMMA:.10f} model GammaW={GAMMA*MW:.6f}")
    print(f"B1={B:.11g} A_CC={A:.11g} A_Z={AZ:.11g}")
    ratio = AZ/A
    sigma = ratio*hypot(err["Z_total"]/GZ,3*err["Z_mass"]/MZ,err["fermi"]/GF)
    print(f"Z/CC={ratio:.8f} +/- {sigma:.7f}, model plateau/Z={area(GAMMA)/ratio:.9f}")
    pion = val["pi0_mass"]
    print(f"At m_pi0, in eV: Z cubic {1e9*AZ*pion**3:.7f}, charged cubic {1e9*A*pion**3:.7f}")
    print(f"Z invisible: benchmark {2*A*MZ**3*1000:.5f} MeV, listed {val['invisible']*1000:.3f} MeV")
    for mult in (1,9):
        mc = sqrt(AZ/(mult*B))
        print(f"N={mult}, extrapolation M_cross={mc:.6f}, M/MW={mc/MW:.6f}, Gamma/M={AZ*mc**2:.6f}")
    print("N=9 massless running-width scan: M, J, inclusive Gamma, fixed-spectrum exponent")
    half = brentq(lambda x: moments(x,GAMMA)[0]-.5*area(GAMMA),1,4)
    peak = minimize_scalar(lambda x: -moments(x,GAMMA)[1],bounds=(.9,1.6),method="bounded",
                           options={"xatol":1e-12}).x
    for m in (60,75,MW,sqrt(peak)*MW,90,100,sqrt(half)*MW,130,172.5,250):
        j, n = moments((m/MW)**2,GAMMA)
        print(f"{m:10.5f} {j:.9f} {A*m**3*j:.9f} {n:.6f}")
    print(f"half M/MW={sqrt(half):.8f}  asymptotic area={area(GAMMA):.9f}")
    print("Threshold checks: gamma, J(1)/gamma, J(1+sqrt(gamma))/gamma,")
    print("  sqrt(gamma)*(n-3) at s=sqrt(2/(3 pi)), J/sqrt(gamma) at d=.1, J/gamma at d=gamma^(1/3), both at u=1")
    for h in (1e-2,1e-4,1e-6,1e-8,1e-10):
        d = h**(1/3)
        row = (moments(1,h)[0]/h, moments(1+sqrt(h),h)[0]/h,
               sqrt(h)*(moments(1+sqrt(2*h/(3*pi)),h)[1]-3),
               integrate(1/.9**2,h,.1)/sqrt(h),integrate(1/(1-d)**2,h,d)/h)
        print(f"{h:.0e}", *(f"{v:.7f}" for v in row))
    print("limit", *(f"{v:.7f}" for v in (2/pi, 2/pi+3, sqrt(6*pi),
                                     12*.1**1.5*.9**3/sqrt(2),2/pi+12/sqrt(2))))
    d0 = tuned_yukawa()
    opening = brentq(lambda t: toy(t,d0)[0]*(1-d0/.06*t*t)-1,.3,1)
    print(f"Toy yD0={d0:.11f}, W opens at {opening:.8f}, Z closes U at {(sqrt(6)*.06/.6)**(1/3):.8f}, D at {sqrt(6)*d0/.6:.8f}")
    print("t  M/MW   J   Z coefficient / A_CC   ratio  (1-ratio)/t^4")
    for t in (1.,.6,.5,.3,.1,.02,.01,.005,.002):
        x, j, z, r = toy(t,d0)
        print(f"{t:.4f} {x:.7g} {j:.14g} {z:.8g} {r:.13g} {(1-r)/t**4:.8g}")
    print(f"tree scaled deficit limit {3*(d0/.06)**2:.9g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures", action="store_true")
    args = parser.parse_args()
    checks()
    report()
    if args.figures:
        from plots import draw
        draw()
