"""Higgs mass if supersymmetry holds above the energy mu and the Standard Model below it: lambda(mu) = (g2^2 + gY^2)/8 cos^2(2 beta), V = lambda |H|^4.
usage: python3 high_scale_susy.py"""
import numpy as np
from higgs_mass import low
from running import run

for mu in (1e11, 4.5e13):
    gY, g2, g3 = run(172.57)(np.log(mu))[:3]
    top = (g2 ** 2 + gY ** 2) / 8
    print('mu = %.1e GeV, largest lambda %.4f:' % (mu, top), ' '.join('cos^2(2b) = %.2f: %.1f GeV,' % (c, 1.0125 * 246.22 * np.sqrt(2 * low(c * top, mu, 2))) for c in (0, .1, .25, 1)))
