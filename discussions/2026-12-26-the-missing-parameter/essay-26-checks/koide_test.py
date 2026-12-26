"""Koide tests for the printed CICY 2544 point, arXiv:2612.12480v1.

Requires Python 3, NumPy and SciPy. Optional: install rundec==0.7 to
repeat the low-energy QCD comparison. No files or network calls needed.
The low-energy inputs come directly from Table 3. The second calculation
uses Tables 6 and 8 independently. No refit or RG evolution of the new
high-scale directions is performed.
"""
from itertools import product
from math import sqrt
import numpy as np
from scipy.optimize import brentq, root


def hermitian(diagonal, upper):
    """Upper entries are (12), (13), (23), with their conjugates below."""
    block = np.diag(np.asarray(diagonal, dtype=complex))
    i, j = np.triu_indices(3, 1)
    block[i, j] = upper
    block[j, i] = np.conj(upper)
    return block


def invroot(k):
    vals, vecs = np.linalg.eigh(k)
    if np.min(vals) <= 0:
        raise ValueError("Nonpositive kinetic matrix")
    return (vecs * vals**(-0.5)) @ vecs.conj().T


def spectra(m):
    return np.linalg.svd(m, compute_uv=False)  # largest first


def detabs(m):
    return abs(np.linalg.det(m))


def fixed_geometry():
    # Table 8, D and L are full Hermitian matrices. K_E = K_U.
    kq = np.diag([.35414, .69705, .93231])
    ku = np.diag([.06750, .23938, .20335])
    kd = hermitian([.001607, .01352, .01888],
                   [-.00147-.00033j, .00160-.00093j, .00352-.00333j])
    kl = hermitian([.001424, .008980, .02135],
                   [-.00158-.00094j, .00034+.00001j, -.00019+.00130j])
    # I_d has rows Q3,Q4,Q5. I_e has columns U3,U4,U5.
    idown = np.array([
        [.08131+.09238j, -.03570+.17821j, -.12206+.64078j],
        [-.00153-.00495j, .00451-.01540j, .01193-.01497j],
        [-.01754-.04302j, .06706-.10314j, .07874-.15010j]])
    ilep = np.array([
        [-.06910-.03880j, .16705+.02975j, -.30873+.15163j],
        [-.00268-.00849j, .03492+.00748j, -.09049+.02046j],
        [-.00075-.01128j, .05193+.02783j, -.14265-.02340j]]).T
    # The rightmost transpose in A is ordinary, not Hermitian, in (B.7).
    a = invroot(kq) @ idown @ invroot(kd).T
    b = invroot(kl) @ ilep @ invroot(ku)
    kh = np.array([.02702, .005504, .007902])  # 45, 35, 34
    v = np.array([.855697, .50991+.08103j, .03457-.00309j])
    return a, b, kh, v


def koide(m, sign=(1, 1, 1)):
    """Input masses or Yukawas, with the sign applied to their square roots."""
    return np.sum(m) / np.dot(sign, np.sqrt(m))**2


def low():
    # Table 3, endpoint masses in GeV. In order d,s,b / e,mu,tau / c.
    for name, d, l, charm in [
        ("Full PDE", [.0044, .1082, 3.30], [.000744, .1235, 1.503], 1.635),
        ("comparison", [.00470, .0935, 4.183], [.000511, .1056584, 1.77693], 1.273)]:
        strange, bottom = d[1:]
        t = [strange, charm, bottom]
        print(name, "endpoints")
        for label, y, signs in [("signed scb", t, (-1, 1, 1)),
                                ("positive scb", t, (1, 1, 1)),
                                ("positive leptons", l, (1, 1, 1))]:
            print("  ", label, "%.9f" % koide(y, signs))
        if name == "Full PDE":
            # Solve exactly for the positive s with -sqrt(s) as the signed root.
            s_req = (sqrt(3*(charm+bottom+4*sqrt(charm*bottom))) -
                     2*(sqrt(charm)+sqrt(bottom)))**2
            print("  required endpoint s (MeV)", s_req*1000)
            assert abs(koide([s_req, charm, bottom], (-1, 1, 1))-2/3) < 1e-14


def qcd():
    try:
        import rundec
    except ImportError:
        print("Skipping QCD-only comparison. Optional dependency: rundec==0.7")
        return
    def matched(s, c, b, n=4, alpha=.1180):
        # CRunDec conventions: four-loop running, matching through O(a^2)
        # at mb(mb) via nloops=3. Treat c and s as four-flavour inputs.
        r = rundec.CRunDec()
        a5 = r.AlphasExact(alpha, 91.1876, b, 5, n)
        a4 = r.DecAsDownMS(a5, b, b, 4, 3)
        def run(m, scale):
            ai = r.AlphasExact(a4, b, scale, 4, n)
            m4 = r.mMS2mMS(m, ai, a4, 4, n)
            return r.DecMqUpMS(m4, a4, b, b, 4, 3)
        return np.array([run(s, 2.), run(c, c), b])

    def signed(*args, **kw):
        return koide(matched(*args, **kw), (-1, 1, 1))

    for row in [(.1082, 1.635, 3.30), (.0935, 1.273, 4.183)]:
        print("At own bottom scale (GeV)", matched(*row),
              "K =", signed(*row), "3-loop", signed(*row, n=3))
    req = brentq(lambda s: signed(s, 1.635, 3.30)-2/3, .09, .125)
    print("Required s(2 GeV) to enforce signed rule at mb (MeV)", 1000*req)
    # Sensitivity only, not a distribution or physically realized seeds.
    corners = [signed(.1082+i*.0018, 1.635+j*.005, 3.30+k*.04)
               for i, j, k in product([-1, 1], repeat=3)]
    print("Eight one-spread corners, minimum and maximum", min(corners), max(corners))


def high():
    a, b, kh, v = fixed_geometry()
    initial_w = np.abs(v) / np.sqrt(kh)
    z0 = np.log(initial_w[1:]/initial_w[0])
    def mats(z):
        w = np.exp(np.r_[0., z])
        w /= np.linalg.norm(np.sqrt(kh)*w)
        diagonal = np.diag(.00264831*w)
        return diagonal @ a, b @ diagonal, w*np.sqrt(kh)
    def observables(z, signs=(1, 1, 1)):
        d, l, profile = mats(z)
        dm, lm = spectra(d)[::-1], spectra(l)[::-1]
        kd = koide(1/dm)
        kl = koide(lm, signs)
        np.testing.assert_allclose(koide(np.prod(dm)/dm), kd, rtol=1e-13)
        np.testing.assert_allclose(np.prod(dm/lm), detabs(a)/detabs(b), rtol=1e-11)
        return np.array([kl, kd]), np.r_[dm, lm], profile

    def gradient(z, signs):
        # Derivatives of log K with respect to the three log magnitudes.
        d, l, _ = mats(z)
        ud, dm, _ = np.linalg.svd(d)
        _, lm, vel = np.linalg.svd(l)
        def f(y, sig):
            r = np.sqrt(y)*sig
            return y/np.sum(y) - r/np.sum(r)
        gl = (abs(vel[::-1, :])**2).T @ f(lm[::-1], signs)
        gd = -(abs(ud[:, ::-1])**2) @ f(1/dm[::-1], np.ones(3))
        return np.stack((gl, gd))

    print("Fixed geometry R =", detabs(a)/detabs(b))
    m0 = observables(z0)[1]
    print("Benchmark d,s,b,e,mu,tau", m0)
    print("Signs on d,s,b or e,mu,tau, respectively")
    for signs in [(1,1,1), (-1,1,1), (1,-1,1), (1,1,-1)]:
        print(signs, "Kinv, Klepton", koide(1/m0[:3], signs), koide(m0[3:], signs))
    for signs in [(1, 1, 1), (-1, 1, 1)]:
        print("Lepton signs", signs, "inverse-down signs +++")
        def logk(z):
            return np.log(1.5*observables(z, signs)[0])
        def jac(z):
            return gradient(z, signs)[:, 1:]
        ans = root(logk, z0, jac=jac, tol=1e-11)
        assert np.max(np.abs(ans.fun)) < 1e-10
        for kind, z in [("printed", z0), ("intersection", ans.x)]:
            k, m, vec = observables(z, signs)
            print(kind, "v", vec, "Klep, Kinv", k, "quotient", k[0]/k[1])
            print("fractional changes d,s,b,e,mu,tau", m/m0-1)
            g = gradient(z, signs)
            print("d log Q/d log x", g[0]-g[1], "two-coordinate det",
                  np.linalg.det(jac(z)))
            step=1e-5
            fd=np.array([(logk(z+step*t)-logk(z-step*t))/(2*step)
                         for t in np.eye(2)]).T
            np.testing.assert_allclose(fd, jac(z), rtol=0, atol=1e-7)
        # Change only w35/w45; keep w34/w45 at its printed ratio.
        eq = brentq(lambda t: np.diff(logk([t, z0[1]]))[0], -.25, .6)
        k, _, vec = observables([eq, z0[1]], signs)
        np.testing.assert_allclose(k[0], k[1], atol=1e-10)
        print("Quotient one only:", vec, k)


if __name__ == "__main__":
    np.set_printoptions(precision=10, suppress=True)
    low()
    qcd()
    high()
