"""Numerical companion to 'Why hasn't AI explained the Standard Model?'

Run with Python 3 and NumPy. No network, data files or training are needed.
Inputs for the compactification are rounded entries from Chervonyi and
Ruehle, arXiv:2612.12480v1, tables 6 and 8. This evaluates the high-scale
algebra of Eqs. (B.6) and (B.7). It does not recompute the internal metric,
fit moduli, evolve the Yukawas, or test a complete string vacuum.
"""

from math import exp, pi, sqrt
from cmath import exp as cexp
import numpy as np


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


def compactification():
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
    hol = detabs(idown) / detabs(ilep)
    norm = sqrt(detabs(kl) * detabs(ku) / (detabs(kq) * detabs(kd)))
    ratio = hol * norm
    print("Holomorphic and kinetic factors, product", hol, norm, ratio)
    print("Integral determinants and condition numbers",
          [(detabs(i), np.linalg.cond(i)) for i in (idown, ilep)])
    print("Kinetic determinants Q,U,D,L", [detabs(k) for k in (kq,ku,kd,kl)])
    # See Eq. (4.2). Order is (45,35,34) for both down and lepton couplings.
    v = np.array([.855697, .50991+.08103j, .03457-.00309j])
    kh = np.array([.02702, .005504, .007902])
    c = .00264831
    w = v / np.sqrt(kh)
    yd = c * np.diag(w) @ a
    ye = c * b @ np.diag(w)
    r = np.sum(abs(a)**2, axis=1) / np.sum(abs(b)**2, axis=0)
    print("Ratios b/tau, s/mu, d/e", spectra(yd) / spectra(ye))
    print("Three trace weights, benchmark, upper norm bound",
          r, np.linalg.norm(yd)**2 / np.linalg.norm(ye)**2, sqrt(max(r)))

    # Singular-value derivative in a deliberately enlarged family where the
    # three magnitudes can vary independently, including their common scale.
    left, _, _ = np.linalg.svd(yd)
    slope = (abs(left)**2).T
    eps = 1.e-5
    def log_spectrum(t):
        return np.log(spectra(np.diag(np.exp(t)) @ yd))
    numeric = np.stack([(log_spectrum(eps*e)-log_spectrum(-eps*e))/(2*eps)
                        for e in np.eye(3)], axis=1)
    np.testing.assert_allclose(slope, numeric, atol=1e-7, rtol=0)
    print("Down log-response, determinant, least singular value")
    print(slope)
    print(np.linalg.det(slope), min(spectra(slope)))

    rng = np.random.default_rng(20261217)
    errors = []
    for _ in range(1000):
        trial = rng.normal(size=3) + 1j*rng.normal(size=3)
        scale = np.diag(trial / np.linalg.norm(trial) / np.sqrt(kh))
        sd, se = spectra(scale @ a), spectra(b @ scale)
        errors.append(abs(np.prod(sd/se) / ratio - 1))
        assert min(r)-1e-12 <= (sd@sd)/(se@se) <= max(r)+1e-12
    print("Largest relative product error in 1000 algebraic tests", max(errors))
    assert max(errors) < 1e-8
    # Low-energy entries of table 3. Identical units in each column ratio.
    print("Relative discrepancy factor in e/tau", (.744/1.503) / (.511/1.77693))


def independent_examples():
    # Antusch, Hinze and Saad, arXiv:2510.01312v2, Sec. 2, PDG 2024 set.
    # All three are matched full-SM couplings, using GUT-normalized g1.
    a1, a2, a3 = [4*pi/g**2 for g in (.461228, .65096, 1.2123)]
    b1, b2, b3 = 41/10, -19/6, -7
    t = (a1-a2)/(b1-b2)
    au = a1-b1*t
    predicted = au+b3*t
    print("One-loop inverse couplings at MZ", a1, a2, a3)
    print("Meeting scale (GeV), inverse unified coupling", 91.1876*exp(2*pi*t), au)
    print("Predicted and matched alpha3, residual in 1/alpha3",
          1/predicted, 1/a3, a3-predicted)
    # Quark texture product, following DualSM b0d37c5. CKM phase in radians.
    s12, s23, s13, delta = .2251, .04193, .00370, 1.139
    vtd = abs(s12*s23-sqrt(1-s12**2)*sqrt(1-s23**2)*s13*cexp(1j*delta))
    print("Vtd magnitude and texture test", vtd, .967*vtd*s13/(7.04e-6))


if __name__ == "__main__":
    np.set_printoptions(precision=7)
    compactification()
    independent_examples()
