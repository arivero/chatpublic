"""Finite checks of preparation-rate.md: the loss inequality, the borderline admixture and the smoothing bound."""
import numpy as np

rng = np.random.default_rng(7)
vec = lambda n: (lambda v: v / np.linalg.norm(v))(rng.normal(size=n) + 1j * rng.normal(size=n))

# 1. |sqrt(l') - sqrt(l)| <= |(1-U) d| + sqrt(2 l) |d| for unit vectors psi, psi + d
worst = 0
for _ in range(20000):
    n = rng.integers(2, 9)
    E = rng.exponential(size=n) * 10 ** rng.uniform(-2, 2)
    psi = vec(n)
    other = psi + 10 ** rng.uniform(-4, 0) * vec(n)
    other /= np.linalg.norm(other)
    U = np.exp(-1j * E)
    a = np.vdot(psi, U * psi)
    U = U * np.conj(a) / abs(a)                                          # phase that makes the amplitude positive
    a, b, d = np.vdot(psi, U * psi), np.vdot(other, U * other), other - psi
    loss = lambda z: np.sqrt(max(0, 1 - abs(z) ** 2))
    bound = np.linalg.norm((1 - U) * d) + np.sqrt(2) * loss(a) * np.linalg.norm(d)
    worst = max(worst, abs(loss(b) - loss(a)) / bound)
assert worst <= 1 + 1e-9
print("largest ratio to the bound: %.3f" % worst)

# 2. admixture with squared norm rho/N in a sector preserved by the dynamics
gamma, N = 0.7, 10 ** 7
for rho in (0.25, 1.0):
    for c in (0.0, -1.0, 1.0):
        a = np.sqrt(np.exp(-gamma / N))
        eta2 = rho / N
        s = abs((1 - eta2) * a + eta2 * c) ** (2 * N)
        assert abs(s - np.exp(-gamma - 2 * rho * (1 - c))) < 1e-5
        print("rho = %.2f, c = %+.0f: survival %.5f, limit %.5f" % (rho, c, s, np.exp(-gamma - 2 * rho * (1 - c))))

# 3. smoothing with a Gaussian of width l: |1 - exp(-y^2/2)|^2 <= y for y >= 0
y = np.linspace(1e-6, 50, 200001)
print("max of |1 - exp(-y^2/2)|^2 / y = %.3f" % ((1 - np.exp(-y ** 2 / 2)) ** 2 / y).max())
assert ((1 - np.exp(-y ** 2 / 2)) ** 2 / y).max() < 1

# 4. the two inputs of the survival theorem from one pole equation (1 - delta) h k coth(h k) = 1, k L = pi, b = exp(-L)/epsilon
h = np.pi / 2
delta = lambda L: 1 - np.tanh(h * np.pi / L) / (h * np.pi / L)
for L in (1e2, 1e3, 1e4):
    e = L * 1e-5
    dlogb = -2 * e / (delta(L + e) - delta(L - e))
    print("L = %6.0f: L^2 delta / (h^2 pi^2/3) = %.6f, <P>/(b L^3) over 6/pi^4 = %.6f"
          % (L, L * L * delta(L) / (h * h * np.pi ** 2 / 3), dlogb / L ** 3 / (6 / np.pi ** 4)))
print("all assertions hold")
