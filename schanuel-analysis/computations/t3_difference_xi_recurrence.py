"""Exact checks for the Xi recurrence in the consecutive-node basis."""

from math import comb

from sympy import Matrix

from t3_primitive_selector_index import linearized


def column_index(K, q, m, k, h):
    return ((m * K + k) * (q + 1) + h)


def difference_column(matrix, K, q, s, k, h):
    out = Matrix.zeros(matrix.rows, 1)
    for m in range(s + 1):
        coefficient = (-1) ** (s - m) * comb(s, m)
        out += coefficient * matrix[:, column_index(K, q, m, k, h)]
    return out


def weighted_difference_column(matrix, K, q, s, k, h):
    out = Matrix.zeros(matrix.rows, 1)
    for m in range(s + 1):
        coefficient = (-1) ** (s - m) * comb(s, m) * m
        out += coefficient * matrix[:, column_index(K, q, m, k, h)]
    return out


def row_value(vec, A, B, q, j, r, t):
    if j < 0 or j > B or r < 0 or r > A or t < 0 or t > A + q:
        return 0
    return vec[(j * (A + 1) + r) * (A + q + 1) + t]


def derivative(vec, A, B, q):
    return Matrix(
        [
            (t + 1) * row_value(vec, A, B, q, j, r, t + 1)
            for j in range(B + 1)
            for r in range(A + 1)
            for t in range(A + q + 1)
        ]
    )


def n_action(vec, A, B, q):
    # In ordinary derivative coordinates, (N f)_r=r f_(r-1).
    return Matrix(
        [
            r * row_value(vec, A, B, q, j, r - 1, t)
            for j in range(B + 1)
            for r in range(A + 1)
            for t in range(A + q + 1)
        ]
    )


def s_action(vec, A, B, q):
    return Matrix(
        [
            j * row_value(vec, A, B, q, j, r, t)
            for j in range(B + 1)
            for r in range(A + 1)
            for t in range(A + q + 1)
        ]
    )


def verify(A, B):
    L = 2 * (B + 1)
    K_window = 2 * A + 2 * B + 2
    # Keep one extra J-column solely to represent the truncation endpoint.
    K = K_window + 1
    q = max(1, A // 2)
    raw, _ = linearized(A, B, L, K, q, (B, A))
    matrix = Matrix(
        [[int(raw[i, j]) for j in range(raw.ncols())] for i in range(raw.nrows())]
    )

    for s in range(1, B + 1):
        for k in (0, min(2, K - 2)):
            for h in range(q + 1):
                ds = difference_column(matrix, K, q, s, k, h)
                dprev = difference_column(matrix, K, q, s - 1, k, h)
                assert weighted_difference_column(matrix, K, q, s, k, h) == s * (
                    ds + dprev
                )
                lower = (
                    difference_column(matrix, K, q, s, k, h - 1)
                    if h else Matrix.zeros(matrix.rows, 1)
                )
                # d/dU d_s = h d_(s,h-1)+s N(d_s+d_(s-1)).
                assert derivative(ds, A, B, q) == (
                    h * lower + s * n_action(ds + dprev, A, B, q)
                )

                xi = s_action(ds, A, B, q)
                xiprev = s_action(dprev, A, B, q)
                jshift = difference_column(matrix, K, q, s, k + 1, h)
                jshift_prev = difference_column(matrix, K, q, s - 1, k + 1, h)
                rhs = (
                    s * jshift
                    - derivative(ds, A, B, q)
                    + h * lower
                    + s * jshift_prev
                    - s * xiprev
                )
                assert s * xi == rhs

        # The weighted node difference of the first omitted J-column is
        # exactly the two-column endpoint in the finite K_window rectangle.
        for h in range(q + 1):
            endpoint = weighted_difference_column(matrix, K, q, s, K_window, h)
            expected = s * (
                difference_column(matrix, K, q, s, K_window, h)
                + difference_column(matrix, K, q, s - 1, K_window, h)
            )
            assert endpoint == expected

    # The base obstruction is a column shift plus a strictly N-raising term.
    for k in (0, min(2, K - 2)):
        for h in range(q + 1):
            d0 = difference_column(matrix, K, q, 0, k, h)
            jshift0 = difference_column(matrix, K, q, 0, k + 1, h)
            assert s_action(d0, A, B, q) == jshift0 - n_action(d0, A, B, q)
    return {"A": A, "B": B, "status": "ok"}


if __name__ == "__main__":
    for A in range(1, 5):
        for B in range(1, 5):
            print(verify(A, B))
