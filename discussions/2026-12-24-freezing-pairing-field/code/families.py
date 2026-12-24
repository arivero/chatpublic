# Companion of ../mirror-mixing.md: three families and their mirrors, paired by one force with the strengths Delta (1, eta, eta^2).
# A mass matrix joins the light fields Q, U, E to their mirrors. All matrices have random complex elements of order one. Units: Delta = 1.
import numpy as np

K = 20000                                   # number of draws
rng = np.random.default_rng(1)
nature = dict(c_t=.058**2, u_t=.0027**2, s_b=.022, d_b=.0011, mu_tau=.059, e_tau=.0003, Vus=.225, Vcb=.04, Vub=.004)
                                            # running masses at 4e12 GeV, arXiv:1112.3112, Table I

def g():
    return (rng.normal(size=(K, 3, 3)) + 1j*rng.normal(size=(K, 3, 3)))/np.sqrt(2)

def light(m, D):
    """Light states: the null space of (m | Delta). Returns their elementary and composite parts, rows are states."""
    w = np.linalg.svd(np.concatenate([m, np.broadcast_to(np.diag(D), (K, 3, 3))], 2))[2][:, 3:].conj()
    return w[:, :, :3], w[:, :, 3:]

def draw(eta, x, all_mix=False):
    """x = m/Delta. all_mix: D and L mix with their mirrors as well."""
    D = np.array([1, eta, eta**2])
    (Q, Qc), (U, Uc), (E, Ec) = [light(x*g(), D) for _ in range(3)]
    d, l = [light(x*g(), D)[0] for _ in range(2)] if all_mix else [np.eye(3)[None]]*2
    t = lambda a: np.swapaxes(a, 1, 2)
    Lu, su, Ru = np.linalg.svd(Q @ g() @ t(U)); Ld, sd, _ = np.linalg.svd(Q @ g() @ t(d)); Le, se, _ = np.linalg.svd(E @ g() @ t(l))
    V = abs(np.einsum('kai,kaj->kij', Lu.conj(), Ld))        # order: third, second, first family
    o = dict(c_t=su[:, 1]/su[:, 0], u_t=su[:, 2]/su[:, 0], s_b=sd[:, 1]/sd[:, 0], d_b=sd[:, 2]/sd[:, 0],
             mu_tau=se[:, 1]/se[:, 0], e_tau=se[:, 2]/se[:, 0], Vus=V[:, 2, 1], Vcb=V[:, 1, 0], Vub=V[:, 2, 0])
    # composite parts of u_L, d_L, u_R, e_R of the first family, by copy n
    bu, bd, bE = [np.einsum('kai,kan->kin', L.conj(), c)[:, 2] for L, c in ((Lu, Qc), (Ld, Qc), (Le, Ec))]
    bU = np.einsum('kia,kan->kin', Ru.conj(), Uc)[:, 2]
    # generated couplings M_a M_b M_k with a + b + k = 4, triplet masses eta^k
    pair = lambda a, b, k: sum(a[:, i]*b[:, 4-k-i] for i in range(3) if 0 <= 4-k-i <= 2)
    proton = abs(sum(pair(bu, bd, k)*pair(bU, bE, k).conj()/eta**(2*k) for k in range(3)))
    return o, su[:, 0], proton

def distance(o):
    """Distance from the centre of the draws in units of their spread, with correlations: nature, and share of draws farther away."""
    L = np.array([np.log(o[k]) for k in nature]); c = np.median(L, 1); C = np.linalg.inv(np.cov(L))
    n = np.log(list(nature.values())) - c; z = L - c[:, None]
    q = np.einsum('ik,ij,jk->k', z, C, z)
    return n @ C @ n, np.mean(q > n @ C @ n)

if __name__ == '__main__':
    o, top, proton = draw(.05, 1.)
    print('eta = 0.05, m = Delta')
    for k in nature:
        a, b, c = np.percentile(o[k], [16, 50, 84])
        print('  %-7s median %.2g, 68%% %.2g to %.2g, nature %.2g, share of draws below nature %.2f' % (k, b, a, c, nature[k], np.mean(o[k] < nature[k])))
    print('  top coupling / Y: median %.2f' % np.median(top))
    print('  distance of nature %.1f, share of draws farther away %.2f' % distance(o))
    print('  operator QQ(UE)^dagger in units (y/lambda f)^2: median %.1f, 68%% %.1f to %.1f' % tuple(np.percentile(proton, [50, 16, 84])))
    o = draw(.05, 1., True)[0]
    print('D and L mix as well: ' + ', '.join('%s %.2g' % (k, np.median(o[k])) for k in ('s_b', 'd_b', 'mu_tau', 'e_tau')))
    print('scan, distance of nature:')
    for x in (.3, 1., 3.):
        print('  m/Delta %.1f: ' % x + ', '.join('eta %.2f %.1f' % (e, distance(draw(e, x)[0])[0]) for e in (.03, .05, .08)))
