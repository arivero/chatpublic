# Figure of ../overview.md, section "Two pictures": the energies of both pictures in GeV.
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

eta = 1/(4*np.pi); D = 6e16                          # mirror-mixing.md, sections 3 and 5; pairing coupling lambda = 1
BLUE, ORANGE, INK, GREY = '#257de0', '#f47230', '#191919', '#666666'
A = [(246, 'Higgs field, 246 GeV', BLUE, False),
     (5e13, 'Condition on the gauge couplings,\nHiggs self-coupling nearly zero', BLUE, False)]
B = [(246, 'Higgs field, 246 GeV', BLUE, False),
     (1.5e3, 'Superpartners (assumed), above the LHC limits', ORANGE, True),
     (eta**2*D, r'$\eta^2\Delta$, weakest pairing', ORANGE, True),
     (eta*D, r'$\eta\Delta$, triplet behind $p\to\mu^+K^0$', ORANGE, True),
     (1.2e16, 'Gauge couplings meet (superpartners at 1 TeV)', BLUE, False),
     (D, r'$\Delta$, strongest pairing', ORANGE, True),
     (D/eta, r'$\Lambda$, the confining force becomes strong', ORANGE, True)]

def y(E):                                            # logarithmic, with the range from 1e4 to 1e13 cut out
    l = np.log10(E)
    return .45*(l - 2) if l < 5 else 1.45 + (l - 13)

fig, ax = plt.subplots(figsize=(8.6, 5.6), dpi=200)
for x0, items, title in ((0, A, r'Scale near $5\times10^{13}$ GeV'), (4.3, B, r'Scale near $10^{16}$ GeV')):
    ax.text(x0, 7.62, title, fontsize=11, color=INK, weight='bold', va='bottom')
    ax.plot([x0, x0], [0, y(1e4)], color='#c8c8c8', lw=1); ax.plot([x0, x0], [y(1e13), y(1e19)], color='#c8c8c8', lw=1)
    ax.plot([x0, x0], [y(1e4), y(1e13)], color='#c8c8c8', lw=1, ls=(0, (1, 3)))
    for E, label, c, bound in items:
        ax.plot([x0 - .13, x0 + .13], [y(E)]*2, color=c, lw=2, solid_capstyle='round')
        if bound: ax.annotate('', (x0, y(E) + .27), (x0, y(E)), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=8))
        ax.text(x0 + .24, y(E), label, fontsize=9, color=INK, va='center', linespacing=1.25)
for e in (2, 3, 4, 13, 14, 15, 16, 17, 18, 19):
    ax.text(-.75, y(10.**e), r'$10^{%d}$' % e, fontsize=9, color=GREY, va='center', ha='right')
    ax.plot([-.68, -.6], [y(10.**e)]*2, color=GREY, lw=.8)
ax.text(-.75, 7.78, 'GeV', fontsize=9, color=GREY, va='bottom', ha='right')
for h, c, t in ((-.55, BLUE, 'from measured masses and couplings'), (-.87, ORANGE, r'estimate of the theory with $\eta=1/4\pi$ and $\lambda=1$; the arrow means "at least"')):
    ax.plot([-.13, .13], [h]*2, color=c, lw=2, solid_capstyle='round'); ax.text(.24, h, t, fontsize=9, color=INK, va='center')
ax.set_xlim(-1.3, 8.6); ax.set_ylim(-1.05, 8.1); ax.axis('off')
fig.savefig('../two-pictures.png', bbox_inches='tight', pad_inches=.08, facecolor='white')
for E, l, c, b in B: print('%.1e  %s' % (E, l))
