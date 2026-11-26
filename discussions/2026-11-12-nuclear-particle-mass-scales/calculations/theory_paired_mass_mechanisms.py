"""Exact algebra for the paired Skyrme–duality and scalar–coupling examples."""
import sympy as sp


def charge_checks():
    nn, cross, pp = sp.symbols("g_nn g_np g_pp", real=True)
    gram = sp.Matrix([[nn, cross], [cross, pp]])

    def squared(q):
        return (q.T * gram * q)[0].expand()

    tin, helium = sp.Matrix([82, 50]), sp.Matrix([2, 2])
    plus, minus = tin + 25 * helium, tin - 25 * helium
    assert sp.Matrix([[1, 1], [0, 1]]).det() == 1
    assert minus == sp.Matrix([32, 0])
    assert sp.expand(squared(plus) + squared(minus) - 2*squared(tin) - 1250*squared(helium)) == 0
    assert squared(sp.Matrix([2, 1])) - squared(sp.Matrix([1, 2])) == 3 * (nn - pp)

    scale = sp.symbols("scale", positive=True)
    x, real, imag = sp.symbols("x real imag", real=True)
    energy = sp.sqrt((scale + x * real / 2)**2 + (x * imag / 2)**2)
    assert sp.simplify(energy.diff(x, 2).subs(x, 0) / 2 - imag**2 / (8*scale)) == 0


def scalar_checks():
    chi, s, r, coupling = sp.symbols("chi s r lambda_s", positive=True)
    potential = coupling * (s**2 - r**2 * chi**2)**2 / 4
    hessian = sp.hessian(potential, (chi, s)).subs(s, r*chi)
    assert (hessian * sp.Matrix([1, r])).applyfunc(sp.simplify) == sp.zeros(2, 1)
    assert sp.simplify(hessian.trace() - 2*coupling*chi**2*r**2*(1+r**2)) == 0

    # Pure-scalar one-loop beta polynomials, with 16 pi² absorbed.
    ls, lc, portal = sp.symbols("lambda_s lambda_chi portal", positive=True)
    tree = (ls*s**4 + lc*chi**4 - 2*portal*s**2*chi**2) / 4
    beta_s, beta_c = 18*ls**2 + 2*portal**2, 18*lc**2 + 2*portal**2
    beta_p = 6*portal*(ls + lc) - 8*portal**2
    flow = tree.diff(ls)*beta_s + tree.diff(lc)*beta_c + tree.diff(portal)*beta_p
    assert sp.expand(flow - (sp.hessian(tree, (chi, s))**2).trace()/2) == 0
    determinant_flow = ls*beta_c + lc*beta_s - 2*portal*beta_p
    assert sp.simplify((determinant_flow - 8*portal**2*(ls+lc+2*portal)).subs(lc, portal**2/ls)) == 0

    a, b, c, g, k, y = sp.symbols("a b c g k y", positive=True)
    beta_g = -b * g**3
    beta_y = y * (a*y**2 - c*g**2)
    residual = (beta_y.subs(y, k*g) - k*beta_g) / (k*g**3)
    assert sp.simplify(residual - (a*k**2 - c + b)) == 0
    ell, A, B, C, D = sp.symbols("ell A B C D", real=True)
    beta_quartic = g**4 * (A*ell**2 + B*ell - C*k**4 + D)
    assert sp.simplify((beta_quartic - 2*ell*g*beta_g)/g**4 - (A*ell**2 + (B+2*b)*ell + D-C*k**4)) == 0

    exponent = sp.Rational(2, 27)
    assert sp.Rational(7, 9) + 3*exponent == 1
    mc, light = sp.symbols("m L", positive=True)
    confinement = r**(3*exponent)
    ratio = (mc*r + light*confinement)/confinement
    charm_share = mc*r/(mc*r + light*confinement)
    assert sp.simplify(r*ratio.diff(r)/ratio - sp.Rational(7, 9)*charm_share) == 0


if __name__ == "__main__":
    charge_checks()
    scalar_checks()
    print(1, 1)
