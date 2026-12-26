"""GLS and deletion tests for unordered Wilson readings in lexicographic order.

The built-in replay uses synthetic covariance, never measured uncertainties.
Use fit(y, cov) on arrays of length 15 and shape (15, 15) in common units.
"""
import numpy as np
from check import A, B, T, edges, holdouts, vertices


def vector(w):
    return np.array([w.get(e, 0) for e in edges], dtype=float)


X = np.array([[float(i in e) for i in vertices] for e in edges])
R = np.array([[float(x) for x in holdouts({f:int(e==f) for f in edges}).values()]
              for e in edges]).T


def fit(y, cov):
    y, cov = np.asarray(y, dtype=float), np.asarray(cov, dtype=float)
    if y.shape != (15,) or cov.shape != (15, 15) or not np.isfinite(y).all():
        raise ValueError("Need 15 readings and their covariance")
    if not np.isfinite(cov).all() or not np.allclose(cov, cov.T, atol=0, rtol=1e-12):
        raise ValueError("Nonfinite or asymmetric covariance")
    np.linalg.cholesky(cov)
    def estimator(mask):
        # mask selects training edges. Predicted mass slopes use training data alone.
        w = np.linalg.solve(cov[np.ix_(mask, mask)], X[mask]).T
        return np.linalg.solve(w@X[mask], w) @ np.eye(15)[mask]
    G = estimator(np.arange(15))
    H = np.array([np.eye(15)[i]-X[i]@estimator(np.delete(np.arange(15), i))
                  for i in range(15)])
    L = np.linalg.solve(X.T@X, X.T)
    rho, V = R@y, R@cov@R.T
    z = np.linalg.solve(np.linalg.cholesky(V), rho)
    c = vector(B)/40 - vector(A)/48
    return dict(release_mass=L@y, release_cov=L@cov@L.T,
                gls=G@y, gls_cov=G@cov@G.T, rho=rho, rho_cov=V,
                whitened=z, chi_square=z@z, deletion=H@y, deletion_cov=H@cov@H.T,
                quadratic_difference=c@y, quadratic_variance=c@cov@c)


if __name__ == "__main__":
    assert np.linalg.matrix_rank(R)==9 and np.allclose(R@X,0)
    y0 = X@np.arange(1,7)
    y = y0+vector(T)/1000
    C = np.eye(15)+0.4*X@X.T+0.03*np.outer(y0,y0)
    f = fit(y, C)
    assert np.allclose(f["gls"], fit(y, np.eye(15))["gls"])
    assert np.isclose(f["chi_square"], 1512e-6)
    assert np.allclose(f["deletion"], (y-X@f["gls"])*5/3)
    assert np.isclose(f["quadratic_difference"], 0)
    C += np.diag(np.arange(15)/8)
    f = fit(y, C)
    d = y-X@f["gls"]
    assert np.isclose(f["chi_square"], d@np.linalg.solve(C,d))
    assert np.linalg.matrix_rank(f["deletion_cov"])==9
    print("Synthetic projection, correlated GLS and 15 holdouts passed")
