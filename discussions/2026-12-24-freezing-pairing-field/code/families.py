# Companion of ../mirror-mixing.md: three families and their mirrors, paired by one force with the strengths Delta (1, eta, eta^2).
# A mass matrix joins the light fields Q, U, E to their mirrors. All couplings are random complex numbers of order one. Units: Delta = 1.
import numpy as np

K = 20000                                   # number of draws
rng = np.random.default_rng(1)
nature = dict(c_t=.058**2, u_t=.0027**2, s_b=.022, d_b=.0011, mu_tau=.059, e_tau=.0003, Vus=.225, Vcb=.04, Vub=.004)
                                            # running masses at 4e12 GeV, arXiv:1112.3112, Table I

def g():
    return (rng.normal(size=(K, 3, 3)) + 1j*rng.normal(size=(K, 3, 3)))/np.sqrt(2)

ANTISYMMETRIC = False                       # True: the mass matrix m is antisymmetric in the family index

def light(x, D):
    """Mirrors couple to x*m (light fields) and to l*D (bound states), m and l random. The light states are the null space.
    Returns their elementary and composite parts, rows are states."""
    m = g()
    if ANTISYMMETRIC: m = (m - np.swapaxes(m, 1, 2))/np.sqrt(2)
    w = np.linalg.svd(np.concatenate([x*m, g()*D[None, None, :]], 2))[2][:, 3:].conj()
    return w[:, :, :3], w[:, :, 3:]

def draw(eta, x, all_mix=False):
    """x = m/Delta. all_mix: D and L mix with their mirrors as well."""
    D = np.array([1, eta, eta**2])
    (Q, Qc), (U, Uc), (E, Ec) = [light(x, D) for _ in range(3)]
    d, l = [light(x, D)[0] for _ in range(2)] if all_mix else [np.eye(3)[None]]*2
    t = lambda a: np.swapaxes(a, 1, 2)
    Lu, su, Ru = np.linalg.svd(Q @ g() @ t(U)); Ld, sd, _ = np.linalg.svd(Q @ g() @ t(d)); Le, se, _ = np.linalg.svd(E @ g() @ t(l))
    V = abs(np.einsum('kai,kaj->kij', Lu.conj(), Ld))        # order: third, second, first family
    o = dict(c_t=su[:, 1]/su[:, 0], u_t=su[:, 2]/su[:, 0], s_b=sd[:, 1]/sd[:, 0], d_b=sd[:, 2]/sd[:, 0],
             mu_tau=se[:, 1]/se[:, 0], e_tau=se[:, 2]/se[:, 0], Vus=V[:, 2, 1], Vcb=V[:, 1, 0], Vub=V[:, 2, 0])
    # composite parts of the mass eigenstates, by copy n: rows are families (third, second, first)
    b = lambda L, c: np.einsum('kai,kan->kin', L.conj(), c)
    bu, bd, bE = b(Lu, Qc), b(Ld, Qc), b(Le, Ec); bU = np.einsum('kia,kan->kin', Ru.conj(), Uc)
    # generated couplings M_a M_b M_n with a + b + n = 4 to the triplet n, triplet masses l*D with random l
    J = lambda a, b: np.stack([sum(a[:, i]*b[:, 4-n-i] for i in range(3) if 0 <= 4-n-i <= 2) for n in range(3)], 1)
    X = np.linalg.inv(g()*D[None, None, :])              # inverse mass matrix, triplet n (row) with its partner j (column)
    amp = lambda A, B: abs(np.einsum('kn,knj,kmj,km->k', A, X, X.conj(), B.conj()))
    proton = {'e+ pi0': amp(J(bu[:, 2], bd[:, 2]), J(bU[:, 2], bE[:, 2])), 'mu+ pi0': amp(J(bu[:, 2], bd[:, 2]), J(bU[:, 2], bE[:, 1])),
              'e+ K0': amp(J(bu[:, 2], bd[:, 1]), J(bU[:, 2], bE[:, 2])), 'mu+ K0': amp(J(bu[:, 2], bd[:, 1]), J(bU[:, 2], bE[:, 1]))}
    return o, su[:, 0], proton

def neutrinos():
    """Lepton doublets are elementary, so all couplings are random: M = Y^T R^(-1) Y with heavy right-handed neutrinos.
    Returns the shares of draws below the measured values of arXiv:2410.05380, Table 1 (normal ordering)."""
    Y, R = g(), g(); R = R + np.swapaxes(R, 1, 2)
    _, m, v = np.linalg.svd(np.swapaxes(Y, 1, 2) @ np.linalg.inv(R) @ Y)
    L = np.linalg.svd(g())[0]                            # left rotation of the charged leptons
    P = abs(np.swapaxes(L.conj(), 1, 2) @ np.swapaxes(v.conj(), 1, 2))**2      # columns: heavy, middle, light neutrino
    s13 = P[:, 0, 0]; s12 = P[:, 0, 1]/(1 - s13); s23 = P[:, 1, 0]/(1 - s13)
    ratio = (m[:, 1]**2 - m[:, 2]**2)/(m[:, 0]**2 - m[:, 2]**2)
    return dict(sin2_12=np.mean(s12 < .307), sin2_23=np.mean(s23 < .561), sin2_13=np.mean(s13 < .02195), ratio_dm2=np.mean(ratio < .0298))

def partners(R, antisymmetric):
    """The other picture, ../floors.md section 4: masses by the exchange of heavy partners with the mass matrix M = R v'.
    Couplings x v (light doublets to partners) and x' v' (light singlets to partners), random. Returns the three masses / v."""
    M = g()
    if antisymmetric: M = (M - np.swapaxes(M, 1, 2))/np.sqrt(2)
    w = np.linalg.svd(np.concatenate([g(), R*M], 2))[2][:, 3:].conj()
    return np.linalg.svd(g() @ np.swapaxes(w[:, :, 3:], 1, 2), compute_uv=False)

def bound(S, mode):
    """Lower bound on Delta/y in GeV from the limit on a decay mode, for the operator S (y/Delta)^2 QQ(UE)^dagger.
    Lifetime 1.0e26 years/c^2 at 4.5e13 GeV for e+ pi0 (closer/proton.py). Limits: arXiv:2010.16098, 2208.13188."""
    limit = {'e+ pi0': 2.4e34, 'mu+ pi0': 1.6e34, 'mu+ K0': 3.6e33}[mode]
    kaon = 'K0' in mode; mp, mpi, mK = .938272, .134977, .497611
    R = (.103/.131)**2*((1 - mK**2/mp**2)/(1 - mpi**2/mp**2))**2 if kaon else 1.     # matrix elements of arXiv:1705.01338
    return 4.5e13*np.sqrt(S)*(limit*R/1.0e26)**.25

def distance(o):
    """Distance from the centre of the draws in units of their spread, with correlations: nature, and share of draws farther away."""
    L = np.array([np.log(o[k]) for k in nature]); c = np.median(L, 1); C = np.linalg.inv(np.cov(L))
    n = np.log(list(nature.values())) - c; z = L - c[:, None]
    q = np.einsum('ik,ij,jk->k', z, C, z)
    return n @ C @ n, np.mean(q > n @ C @ n)

if __name__ == '__main__':
    e0, x0 = 1/(4*np.pi), 1.
    o, top, proton = draw(e0, x0)
    print('eta = 1/(4 pi) = %.3f, m = Delta' % e0)
    for k in nature:
        a, b, c = np.percentile(o[k], [16, 50, 84])
        print('  %-7s median %.2g, 68%% %.2g to %.2g, nature %.2g, share of draws below nature %.2f' % (k, b, a, c, nature[k], np.mean(o[k] < nature[k])))
    print('  Vcb/Vus median %.2f, share below 0.18: %.2f' % (np.median(o['Vcb']/o['Vus']), np.mean(o['Vcb']/o['Vus'] < .18)))
    print('  top coupling / Y: median %.2f, elementary share of the heavy family at equal couplings %.2f' % (np.median(top), 1/(1 + x0**2)))
    print('  distance of nature %.1f, share of draws farther away %.2f' % distance(o))
    print('operator QQ(UE)^dagger in units (y/Delta)^2 and lower bound on Delta/y:')
    for m in proton:
        q = np.percentile(proton[m], [50, 16, 84]); w = '' if m == 'e+ K0' else ', Delta/y above %.1e GeV (%.1e to %.1e)' % tuple(bound(q, m))
        print('  %-8s median %.2g, 68%% %.2g to %.2g' % (m, *q) + w)
    kin = lambda M, l: (1 - ((M + l)/.938272)**2)*(1 - ((M - l)/.938272)**2)    # square of 2p/m_p, enters the rate twice for light leptons
    w = {m: proton[m]**2*(.103 if 'K0' in m else .131)**2*kin(.497611 if 'K0' in m else .134977, .10566 if 'mu' in m else .000511) for m in proton}
    tot = sum(w.values()); print('  shares of the four modes: ' + ', '.join('%s %.2g (%.1g to %.1g)' % (m, *np.percentile(w[m]/tot, [50, 16, 84])) for m in w))
    r = proton['mu+ K0']/proton['e+ pi0']; print('  amplitude mu+ K0 over e+ pi0: median %.0f, 68%% %.0f to %.0f' % tuple(np.percentile(r, [50, 16, 84])))
    print('neutrinos, share of draws below nature: ' + ', '.join('%s %.2f' % x for x in neutrinos().items()))
    o = draw(e0, x0, True)[0]
    print('D and L mix as well: ' + ', '.join('%s %.2g' % (k, np.median(o[k])) for k in ('s_b', 'd_b', 'mu_tau', 'e_tau')))
    print('scan, distance of nature (share of draws farther away):')
    for x in (.5, 1., 2., 4.):
        print('  m/Delta %.1f: ' % x + ', '.join('eta %.3f %.1f (%.2f)' % (e, *distance(draw(e, x)[0])) for e in (.03, .05, e0, .12)))
    print('other picture, masses from heavy partners with M = R v\':')
    for R in (10, 100):
        for a in (False, True):
            s = partners(R, a); print('  R = %d, %s: top %.2f, second/top %.2g, first/second %.2f' % (R, 'antisymmetric' if a else 'general', np.median(s[:, 0]), np.median(s[:, 1]/s[:, 0]), np.median(s[:, 2]/s[:, 1])))
    ANTISYMMETRIC = True
    print('antisymmetric mass matrix, eta = 1/(4 pi):')
    for x in (1., 2., 3., 4., 6.):
        o, top, _ = draw(e0, x)
        print('  m/Delta %.0f: distance %.1f (%.2f), top coupling / Y %.2f, Vcb/Vus median %.2f, share below 0.18 %.2f' % (x, *distance(o), np.median(top), np.median(o['Vcb']/o['Vus']), np.mean(o['Vcb']/o['Vus'] < .18)))
