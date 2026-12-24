"""What a real lattice of spacing a does to photons and protons.
Energies: fermion p - a^2 p^3/12 in all directions (source paper, S143, a function of |p|), photon p - g a^2 p^3 with g = 1/24 along an axis and 1/72 along a body diagonal.
A photon decays into e+ e- if a^2 k^3 [(1-3u)/12 - g] > m^2/(2 k u), with u = x(1-x) for the momentum fraction x.
usage: python3 real_lattice.py"""
import numpy as np

M_E, M_PLANCK = .511e-3, 1.2209e19  # GeV

for inverse in (4.5e13, 1e14):
    a = 1 / inverse
    print('1/a = %.1e GeV' % inverse)
    for name, g in (('axis', 1 / 24), ('body diagonal', 1 / 72)):
        u = np.linspace(1e-4, .25, 200001)
        best = (2 * u * np.clip((1 - 3 * u) / 12 - g, 0, None)).max()
        k = (M_E ** 2 / (a * a * best)) ** .25
        print('  photon along %-14s decays above %4.0f TeV; 1.4 PeV photons need 1/a > %.1e GeV' % (name, k / 1e3, inverse * (1.4e6 / k) ** 2))
    c = (M_PLANCK * a) ** 2 / 6
    print('  coefficient of p^4 in E^2 for a free quark: %.1e in Planck units; the limit 1e-6 for protons needs 1/a of the order %.0e GeV' % (c, inverse * (c / 1e-6) ** .5))
