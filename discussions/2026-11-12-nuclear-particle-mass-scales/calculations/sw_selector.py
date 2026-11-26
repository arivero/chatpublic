#!/usr/bin/env python3
"""Singlet selector for the one-flavour Argyres-Douglas locus (notes/sw_selector.md).

Python 3, SymPy (exact rational arithmetic) and mpmath (75 digits).
Every check prints one line; the script stops at the first failure.

Holomorphic conventions (Gorsky-Vainshtein-Yung, hep-th/0004087, eqs. 3, 18, 25):
    curve      y_c^2 = x^3 - U x^2 + (1/4) m L^3 x - L^6/64
    background W0(m, X) = m X - X^2/(4 mu) + mu^2 L^3/(4 X)
    selector   W(S, X)  = y S X - t S - X^2/(4 mu) + mu^2 L^3/(4 X)
L stands for Lambda.  Run:  python -I calculations/sw_selector.py
"""
import sympy as sp
import mpmath as mp

x, r, L, mu, y, t, m, U, X, S, zeta = sp.symbols('x r Lambda mu y t m U X S zeta', nonzero=True)
n = [0]


def check(label, cond):
    n[0] += 1
    assert cond, label
    print(f"[{n[0]:2d}] ok  {label}")


def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


# ------------------------------------------------ 1. curve and background meson
f = x**3 - U * x**2 + sp.Rational(1, 4) * m * L**3 * x - L**6 / 64
x0 = L**2 * r / 4
m_r = L * (r**2 / 4 + 1 / (2 * r))
U_r = L**2 * (r / 2 + 1 / (4 * r**2))
check("double root: f(x0) = 0 on (m(r), U(r))", zero(f.subs({m: m_r, U: U_r}).subs(x, x0)))
check("double root: f'(x0) = 0 on (m(r), U(r))", zero(sp.diff(f, x).subs({m: m_r, U: U_r}).subs(x, x0)))
sol = sp.solve([f.subs(x, x0), sp.diff(f, x).subs(x, x0)], [m, U], dict=True)
check("(m, U) solving the double-root equations is unique and equals eq. (2)",
      len(sol) == 1 and zero(sol[0][m] - m_r) and zero(sol[0][U] - U_r))
check("r = 1: curve is (x - L^2/4)^3, m = 3L/4, U = 3L^2/4",
      zero(f.subs({m: m_r, U: U_r}).subs(r, 1) - (x - L**2 / 4)**3)
      and zero(m_r.subs(r, 1) - 3 * L / 4) and zero(U_r.subs(r, 1) - 3 * L**2 / 4))
W0 = m * X - X**2 / (4 * mu) + mu**2 * L**3 / (4 * X)
X_r = mu * L / r
check("meson F-term dW0/dX = 0 at X = mu L / r on m = m(r)", zero(sp.diff(W0, X).subs({m: m_r, X: X_r})))
check("dU/dm = L/r = X/mu along the family", zero(sp.diff(U_r, r) / sp.diff(m_r, r) - L / r))
check("W0 at the stationary point equals mu U", zero(W0.subs({m: m_r, X: X_r}) - mu * U_r))

# ------------------------------------------------ 2. the promoted model
W = y * S * X - t * S - X**2 / (4 * mu) + mu**2 * L**3 / (4 * X)
sols = sp.solve([sp.diff(W, S), sp.diff(W, X)], [S, X], dict=True)
check("F-terms have a unique finite solution", len(sols) == 1)
Xs, Ss = sols[0][X], sols[0][S]
zeta_of_t = t / (y * mu * L)
m_star = sp.simplify(y * Ss)
check("X* = zeta mu L with zeta = t/(y mu L)", zero(Xs - zeta_of_t * mu * L))
check("m*/L = zeta/2 + 1/(4 zeta^2)  (eq. 6)",
      zero((m_star / L).subs(t, zeta * y * mu * L) - (zeta / 2 + 1 / (4 * zeta**2))))
H = sp.hessian(W, (S, X))
check("holomorphic Hessian determinant = -y^2", zero(H.det() + y**2))
# condensates from source derivatives at fixed independent (t, y)
Wst = W.subs({S: Ss, X: Xs})
U_star = sp.simplify(sp.diff(W, mu).subs({S: Ss, X: Xs}))
G_star = sp.simplify((L / 3 * sp.diff(W, L)).subs({S: Ss, X: Xs}))
check("envelope: d W*/d mu at fixed (t, y) = partial_mu W at the vacuum",
      zero(sp.diff(Wst, mu) - U_star))
Uz = sp.simplify((U_star / L**2).subs(t, zeta * y * mu * L))
Gz = sp.simplify(G_star.subs(t, zeta * y * mu * L))
check("U*/L^2 = zeta^2/4 + 1/(2 zeta)  (eq. 8)", zero(Uz - (zeta**2 / 4 + 1 / (2 * zeta))))
check("G* = mu L^2 / (4 zeta)  (eq. 8)", zero(Gz - mu * L**2 / (4 * zeta)))
# regression: substituting t = y zeta mu L before differentiating measures another operator
W_wrong = W.subs(t, y * zeta * mu * L)
U_wrong = sp.simplify((sp.diff(W_wrong, mu).subs({S: Ss, X: Xs}) / L**2).subs(t, zeta * y * mu * L))
check("regression: d/d mu at fixed zeta differs from eq. (8) by -zeta m*/L "
      "(it adds the derivative of the imposed tadpole)",
      not zero(U_wrong - Uz) and zero(U_wrong - Uz + zeta * (zeta / 2 + 1 / (4 * zeta**2))))
mz = zeta / 2 + 1 / (4 * zeta**2)
check("eq. (9a): m*/L - 3/4 = (zeta-1)^2 (2 zeta+1) / (4 zeta^2)",
      zero(mz - sp.Rational(3, 4) - (zeta - 1)**2 * (2 * zeta + 1) / (4 * zeta**2)))
check("eq. (9b): U*/L^2 - 3/4 = (zeta-1)^2 (zeta+2) / (4 zeta)",
      zero(Uz - sp.Rational(3, 4) - (zeta - 1)**2 * (zeta + 2) / (4 * zeta)))
check("eq. (10): U*/L^2 - m*/L = (zeta-1)^3 (zeta+1) / (4 zeta^2)",
      zero(Uz - mz - (zeta - 1)**3 * (zeta + 1) / (4 * zeta**2)))
eta = sp.Symbol('eta')
check("expansions at zeta = 1 + eta: 3 eta^2/4, 3 eta^2/4, eta^3/2; G*/G*(1) = 1 - eta + O(eta^2)",
      sp.series((mz - sp.Rational(3, 4)).subs(zeta, 1 + eta), eta, 0, 3).removeO() == 3 * eta**2 / 4
      and sp.series((Uz - sp.Rational(3, 4)).subs(zeta, 1 + eta), eta, 0, 3).removeO() == 3 * eta**2 / 4
      and sp.series((Uz - mz).subs(zeta, 1 + eta), eta, 0, 4).removeO() == eta**3 / 2
      and sp.series((Gz / Gz.subs(zeta, 1)).subs(zeta, 1 + eta), eta, 0, 2).removeO() == 1 - eta)
a_ = mz - sp.Rational(3, 4)
b_ = Uz - mz
check("input-eliminated check: b^2/a^3 = 4 zeta^2 (zeta+1)^2/(2 zeta+1)^3 -> 16/27",
      zero(b_**2 / a_**3 - 4 * zeta**2 * (zeta + 1)**2 / (2 * zeta + 1)**3)
      and sp.limit(b_**2 / a_**3, zeta, 1) == sp.Rational(16, 27))
zp = sp.Symbol('zp', positive=True)
check("for real zeta > 0 both shifts in (9) are >= 0 with equality only at zeta = 1",
      sp.solve(sp.Eq((zp - 1)**2 * (2 * zp + 1), 0), zp) == [1]
      and sp.solve(sp.Eq((zp - 1)**2 * (zp + 2), 0), zp) == [1])

# ------------------------------------------------ 3. local response to F -> F + tau f
tau = sp.Symbol('tau')
F2, F3, f1, f2 = sp.symbols('F2 F3 f1 f2')
S0, X0 = 3 * L / (4 * y), mu * L
s1, s2, x1, x2 = sp.symbols('s1 s2 x1 x2')
Sexp = S0 + s1 * tau + s2 * tau**2
Xexp = X0 + x1 * tau + x2 * tau**2
dS = Sexp - S0
Fp = -y * mu * L + F2 * dS + F3 * dS**2 / 2         # F'(S) near S0, with F'(S0) = -y mu L
fp = f1 + f2 * dS                                    # f'(S) near S0
eqS = y * Xexp + Fp + tau * fp
eqX = y * Sexp - Xexp / (2 * mu) - mu**2 * L**3 / (4 * Xexp**2)
c = []
for k in (1, 2):
    c += [sp.expand(sp.series(eqS, tau, 0, 3).removeO()).coeff(tau, k),
          sp.expand(sp.series(eqX, tau, 0, 3).removeO()).coeff(tau, k)]
so = sp.solve(c, [s1, x1, s2, x2], dict=True)[0]
check("S'(0) = 0 and X'(0) = -f'(S0)/y", zero(so[s1]) and zero(so[x1] + f1 / y))
m_tau = sp.expand(sp.series((y * Sexp).subs(so), tau, 0, 3).removeO())
check("m(tau)/L - 3/4 = (3/4) (tau f'(S0)/(y mu L))^2 + O(tau^3), independent of F''",
      zero(m_tau / L - sp.Rational(3, 4) - sp.Rational(3, 4) * (tau * f1 / (y * mu * L))**2))
# general deformation tau H(S, X): m'(0) = -H_X(S0, X0)
HS, HX = sp.symbols('H_S H_X')
s1g, x1g = sp.symbols('s1g x1g')
eqS1 = y * x1g + F2 * s1g + HS
eqX1 = y * s1g - x1g * (1 / (2 * mu) - mu**2 * L**3 / (2 * X0**3)) + HX
sg = sp.solve([eqS1, eqX1], [s1g, x1g], dict=True)[0]
check("general tau H(S,X): m'(0) = y S'(0) = -H_X(S0, X0)", zero(y * sg[s1g] + HX))

# ------------------------------------------------ 4. weak-Higgs regime numbers
mu_p, L_p, y_p = sp.symbols('mu_p Lambda_p y_p', positive=True)
LSQCD = (mu_p**2 * L_p**3 / 4)**sp.Rational(1, 5)
check("q/Lambda_SQCD = 4^(1/5) (mu/Lambda)^(1/10) with q = sqrt(mu Lambda)",
      zero(sp.sqrt(mu_p * L_p) / LSQCD - 4**sp.Rational(1, 5) * (mu_p / L_p)**sp.Rational(1, 10)))
Xc, Xb = sp.symbols('X_c X_b', positive=True)
Kmetric = sp.diff(2 * sp.sqrt(Xc * Xb), Xc, Xb)
check("K = 2 sqrt(X Xbar) gives K_{X Xbar} = 1/(2|X|)", zero(Kmetric - 1 / (2 * sp.sqrt(Xc * Xb))))
# canonical coordinates at zeta = 1: S canonical, delta X = sqrt(2 X*) chi  (K_{X Xbar} = 1/(2 X*))
Hc = sp.hessian(W, (S, X)).subs({t: y * mu * L, X: mu * L})
Jc = sp.diag(1, sp.sqrt(2 * mu * L))
Mc = sp.simplify(Jc * Hc * Jc)
check("canonical fermion mass matrix at zeta = 1 is [[0, y sqrt(2 mu L)], [y sqrt(2 mu L), 0]] (W_XX = 0)",
      zero(Mc[0, 0]) and zero(Mc[1, 1]) and zero(Mc[0, 1] - y * sp.sqrt(2 * mu * L)) and zero(Mc[1, 0] - Mc[0, 1]))
Mp = Mc.subs({y: y_p, mu: mu_p, L: L_p})
check("both light multiplets have mass squared 2 |y|^2 mu Lambda at this order (positive mu, Lambda)",
      all(zero(ev - 2 * y_p**2 * mu_p * L_p) for ev in (Mp * Mp.T).eigenvals()))

# ------------------------------------------------ 5. the 3/2 cusp of the fixed-m family
sv = sp.Symbol('s')
mser = sp.series((m_r / L).subs(r, 1 + sv), sv, 0, 5).removeO()
user = sp.series((U_r / L**2).subs(r, 1 + sv), sv, 0, 5).removeO()
check("m/L = 3/4 + 3s^2/4 - s^3/2 + ...,  U/L^2 = 3/4 + 3s^2/4 - s^3 + ...",
      zero(mser - (sp.Rational(3, 4) + 3 * sv**2 / 4 - sv**3 / 2 + sv**4 / 2))
      and zero(user - (sp.Rational(3, 4) + 3 * sv**2 / 4 - sv**3 + sp.Rational(5, 4) * sv**4)))
mp.mp.dps = 75
target = 8 / (3 * mp.sqrt(3))
print("     eps        DeltaU/(L^2 eps^1.5)                     ratio (15)")
last = None
for k in range(2, 8):
    eps = mp.mpf(10)**(-k)
    g = lambda rr: rr**2 / 4 + 1 / (2 * rr) - (mp.mpf(3) / 4 + eps)
    rp = mp.findroot(g, 1 + 2 / mp.sqrt(3) * mp.sqrt(eps) + 4 * eps / 9)
    rm = mp.findroot(g, 1 - 2 / mp.sqrt(3) * mp.sqrt(eps) + 4 * eps / 9)
    assert rp > 1 > rm > 0, "branches must stay separate and positive"
    Uf = lambda rr: rr / 2 + 1 / (4 * rr**2)
    Xf = lambda rr: 1 / rr                      # X/(mu L)
    dU = Uf(rm) - Uf(rp)
    dX = Xf(rm) - Xf(rp)
    ratio = 3 * dU / (2 * eps * dX)            # eq. (15) with mu = L = 1
    print(f"   1e-{k}   {mp.nstr(dU / eps**1.5, 18):<40} {mp.nstr(ratio, 18)}")
    last = (dU / eps**1.5, ratio)
check("Delta U/(L^2 eps^1.5) -> 8/(3 sqrt 3) = 1.539600717839002 (|diff| < 1e-6 at eps = 1e-7)",
      abs(last[0] - target) < 1e-6)
check("ratio (15) -> 1 (|diff| < 1e-7 at eps = 1e-7)", abs(last[1] - 1) < 1e-7)
rpser = 1 + 2 / sp.sqrt(3) * sp.sqrt(sv) + sp.Rational(4, 9) * sv
check("r_+ = 1 + (2/sqrt3) sqrt(eps) + (4/9) eps + O(eps^1.5) solves m(r)/L = 3/4 + eps",
      sp.simplify(sp.series((m_r / L).subs(r, rpser) - sp.Rational(3, 4) - sv, sv, 0, sp.Rational(3, 2)).removeO()) == 0)
# ------------------------------------------------ 6. a candidate tadpole sector
# A second gauge group SU(N') with N' flavours Q', Qt' and W' = lam S Q' Qt' (all flavours, mass lam S).
# UV scale Lp with b' = 3N' - N' = 2N'.  Integrating out the flavours and condensing gauginos gives
# Lambda_L^{3N'} = det(lam S) Lp^{2N'} and W_eff = N' Lambda_L^3 = N' w lam S Lp^2, w^{N'} = 1.
lam, Lp = sp.symbols('lambda Lambda_p', nonzero=True)
ok = True
for N in (2, 3, 5):
    for k in range(N):
        w_k = sp.exp(2 * sp.pi * sp.I * k / N)
        ok &= zero(sp.expand((w_k * lam * S * Lp**2)**N - (lam * S)**N * Lp**(2 * N)))
check("N' = 2, 3, 5: Lambda_L^3 = w lam S Lp^2 solves Lambda_L^{3N'} = (lam S)^{N'} Lp^{2N'} for all N' roots w",
      ok)
w, Np = sp.symbols('omega Nprime', nonzero=True)
Wc = y * S * X + Np * w * lam * Lp**2 * S - X**2 / (4 * mu) + mu**2 * L**3 / (4 * X)
check("the condensed sector is exactly a linear tadpole: t = -N' w lam Lp^2, no X dependence",
      zero(sp.diff(Wc, S, 2)) and zero(sp.diff(Wc, S, X) - y)
      and zero(Wc - W.subs(t, -Np * w * lam * Lp**2)))
solc = sp.solve([sp.diff(Wc, S), sp.diff(Wc, X)], [S, X], dict=True)
zeta_c = -Np * w * lam * Lp**2 / (y * mu * L)
check("coupled F-terms: unique vacuum with zeta = -N' w lam Lp^2/(y mu L), m*/L = zeta/2 + 1/(4 zeta^2)",
      len(solc) == 1 and zero(solc[0][X] - zeta_c * mu * L)
      and zero(y * solc[0][S] / L - (zeta_c / 2 + 1 / (4 * zeta_c**2))))
check("second-sector condensate G' = (Lp/(2N')) dW/dLp = w lam S Lp^2 (= Lambda_L^3)",
      zero(Lp / (2 * Np) * sp.diff(Wc, Lp) - w * lam * S * Lp**2))
# vary the surviving coupling lam -> lam0 (1 + d) at fixed y, mu, L, Lp, N', w, starting at zeta = 1
d = sp.Symbol('delta')
lam0 = -y * mu * L / (Np * w * Lp**2)                  # the value that gives zeta = 1
sub = {lam: lam0 * (1 + d)}
Sv, Xv = solc[0][S].subs(sub), solc[0][X].subs(sub)
m_d = sp.simplify(y * Sv / L)
U_d = sp.simplify(sp.diff(Wc, mu).subs({S: solc[0][S], X: solc[0][X]}).subs(sub) / L**2)
G_d = sp.simplify((L / 3 * sp.diff(Wc, L)).subs({S: solc[0][S], X: solc[0][X]}).subs(sub))
Gp_d = sp.simplify((w * lam * S * Lp**2).subs({S: solc[0][S]}).subs(sub))
ser = lambda e, o: sp.expand(sp.series(e, d, 0, o).removeO())
check("lam -> lam0 (1+delta): zeta = 1 + delta, m*/L - 3/4 = 3 delta^2/4, U*/L^2 - 3/4 = 3 delta^2/4 + O(delta^3)",
      zero(zeta_c.subs(sub) - 1 - d)
      and zero(ser(m_d - sp.Rational(3, 4), 3) - 3 * d**2 / 4)
      and zero(ser(U_d - sp.Rational(3, 4), 3) - 3 * d**2 / 4))
check("first-order responses: G*/G*(0) = 1 - delta, G'/G'(0) = 1 + delta (+ O(delta^2))",
      zero(ser(G_d / G_d.subs(d, 0), 2) - (1 - d)) and zero(ser(Gp_d / Gp_d.subs(d, 0), 2) - (1 + d)))
print(f"all {n[0]} checks passed")
