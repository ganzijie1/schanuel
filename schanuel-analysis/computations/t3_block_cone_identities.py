"""Exact checks for the simultaneous color--node block-cone identities.

The checks use the linearized selector matrix itself.  They do not assume a
full Ferrers rank and therefore also cover anisotropic windows A >> B.
"""

from sympy import Matrix

from t3_primitive_selector_index import linearized


def at(vec, A, q, j, r, t):
    top = A + q
    if j < 0 or r < 0 or t < 0 or r > A or t > top:
        return 0
    return vec[(j * (A + 1) + r) * (top + 1) + t]


def s_star(vec, A, B, q):
    """Adjoint of S: multiplication by the color j."""
    return Matrix(
        [j * at(vec, A, q, j, r, t)
         for j in range(B + 1)
         for r in range(A + 1)
         for t in range(A + q + 1)]
    )


def n_star(vec, A, B, q):
    """Adjoint of N in the ordinary-jet row basis."""
    # Rows are ordinary jets: (N f)_r=r f_(r-1), hence
    # (N^* lambda)_r=(r+1) lambda_(r+1).
    return Matrix(
        [(r + 1) * at(vec, A, q, j, r + 1, t)
         for j in range(B + 1)
         for r in range(A + 1)
         for t in range(A + q + 1)]
    )


def du_star(vec, A, B, q):
    """Adjoint of coefficient differentiation."""
    return Matrix(
        [t * at(vec, A, q, j, r, t - 1)
         for j in range(B + 1)
         for r in range(A + 1)
         for t in range(A + q + 1)]
    )


def j_star(vec, A, B, q):
    return s_star(vec, A, B, q) + n_star(vec, A, B, q)


def t_star(vec, node, A, B, q):
    return node * s_star(vec, A, B, q) + du_star(vec, A, B, q)


def d_star(vec, node, A, B, q):
    return t_star(vec, node, A, B, q) - node * j_star(vec, A, B, q)


def pairing(vec, M, column):
    return (vec.T * M[:, column])[0]


def col(K, q, m, k, h):
    return ((m * K + k) * (q + 1) + h)


def check(A, B, L, K, q):
    M0, _ = linearized(A, B, L, K, q, (B, A))
    M = Matrix([[int(M0[i, j]) for j in range(M0.ncols())]
                for i in range(M0.nrows())])
    # A deterministic integral functional exercises every coefficient row.
    lam = Matrix([1 + (i % 17) for i in range(M.rows)])

    # Operator identities in the common output lattice.
    for m in range(L - 1):
        assert t_star(lam, m + 1, A, B, q) - t_star(lam, m, A, B, q) == s_star(lam, A, B, q)
        assert d_star(lam, m + 1, A, B, q) - d_star(lam, m, A, B, q) == -n_star(lam, A, B, q)

    # On its matching node, D_m is exactly the lower multiplier-boundary map:
    # <D_m lambda,U^h c_(m,k)>=h<lambda,U^(h-1)c_(m,k)>.
    for m in range(L):
        dm = d_star(lam, m, A, B, q)
        for k in range(K):
            for h in range(q + 1):
                lhs = pairing(dm, M, col(K, q, m, k, h))
                rhs = h * pairing(lam, M, col(K, q, m, k, h - 1)) if h else 0
                assert lhs == rhs, (m, k, h, lhs, rhs)

    return dict(A=A, B=B, L=L, K=K, q=q, shape=M.shape, status="ok")


if __name__ == "__main__":
    print(check(2, 2, 6, 10, 1))
    print(check(4, 1, 4, 12, 2))
