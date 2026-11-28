"""Show that the scalar T_1 adjoint homotopy does not preserve other nodes."""

from sympy import Matrix

from t3_primitive_selector_index import linearized


def apply_T1(vec, A, B, q):
    # Equation ordering is (j,r,t), t=0..A+q.
    top = A + q
    out = []
    at = lambda j, r, t: vec[(j * (A + 1) + r) * (top + 1) + t]
    for j in range(B + 1):
        for r in range(A + 1):
            for t in range(top + 1):
                out.append(j * at(j, r, t) + (t * at(j, r, t - 1) if t else 0))
    return Matrix(out)


def column_indices(L, K, q, m, k_limit):
    # Unknown/column ordering is (m,k,h).
    return [((m * K + k) * (q + 1) + h) for k in range(k_limit) for h in range(q + 1)]


def run(A, B, L, K, q):
    full, _ = linearized(A, B, L, K, q, (B, A))
    M = Matrix([[int(full[i, j]) for j in range(full.ncols())] for i in range(full.nrows())])
    left_kernel = M.T.nullspace()
    print(dict(shape=M.shape, left_nullity=len(left_kernel)))
    for n, lam in enumerate(left_kernel):
        tlam = apply_T1(lam, A, B, q)
        residuals = {}
        for m in range(L):
            cols = column_indices(L, K, q, m, K - 1)
            vals = [(tlam.T * M[:, c])[0] for c in cols]
            residuals[m] = max((abs(int(x)) for x in vals), default=0)
        print(dict(kernel_vector=n, max_residual_by_node=residuals))


if __name__ == "__main__":
    run(1, 1, 4, 6, 1)
    run(2, 2, 6, 3, 1)
    run(2, 2, 6, 10, 1)
