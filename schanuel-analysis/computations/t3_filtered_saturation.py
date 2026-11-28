"""Bounded checks for the filtered-saturation obstruction in T3.

The uniform identity checked here is

    N^* h = A! (1-pi_top),

where (h eta)_(r+1)=A! eta_r/(r+1).  Together with
D_(m+1)-D_m=-N^*, this is the one-factorial curvature contraction.

The second check compares the selected primitive index after successively
adding lower ordinary-jet layers.  Equality is evidence for a saturated lift
of the selected top relation; it is not a proof of the general inclusion.
"""

from math import factorial

from flint import fmpz_mat

from t3_primitive_selector_index import determinant_divisor, linearized


def n_star_jet(vec, A):
    return [(r + 1) * vec[r + 1] if r < A else 0 for r in range(A + 1)]


def curvature_homotopy(vec, A):
    out = [0] * (A + 1)
    scale = factorial(A)
    for r in range(A):
        assert scale % (r + 1) == 0
        out[r + 1] = scale * vec[r] // (r + 1)
    return out


def top_projection(vec, A):
    return [0] * A + [vec[A]]


def verify_curvature_contraction(A):
    # Basis-vector verification proves the matrix identity over Z.
    scale = factorial(A)
    for s in range(A + 1):
        vec = [int(r == s) for r in range(A + 1)]
        lhs = n_star_jet(curvature_homotopy(vec, A), A)
        top = top_projection(vec, A)
        rhs = [scale * (x - y) for x, y in zip(vec, top)]
        assert lhs == rhs
    return {"A": A, "scale": scale, "status": "ok"}


def falling(n, r):
    out = 1
    for i in range(r):
        out *= n - i
    return out


def falling_evaluation_smith(B):
    """Smith exponent of evaluation in the integral falling basis."""
    evaluation = fmpz_mat(
        [[falling(j, r) for r in range(B + 1)] for j in range(B + 1)]
    )
    smith = evaluation.snf()
    diagonal = [abs(int(smith[i, i])) for i in range(B + 1)]
    assert diagonal == [factorial(r) for r in range(B + 1)]
    return diagonal[-1]


def translation_anomaly(A, a):
    """Coefficient-basis anomaly u_a and its ordinary-jet embedding."""
    from math import comb

    coefficients = [
        (-1) ** (A - r) * comb(A + 1, r) * a ** (A + 1 - r)
        for r in range(A + 1)
    ]
    ordinary = [factorial(r) * coefficients[r] for r in range(A + 1)]
    assert all(ordinary[r] % factorial(r) == 0 for r in range(A + 1))
    return coefficients, ordinary


def endpoint_schur_extension_check(B, copies0=2, copies1=3):
    """Check the rank-free two-level endpoint Smith bound with a dense X."""
    base = [[falling(j, r) for r in range(B + 1)] for j in range(B + 1)]
    size = B + 1

    def block_diagonal(copies):
        out = [[0] * (copies * size) for _ in range(copies * size)]
        for block in range(copies):
            for i in range(size):
                for j in range(size):
                    out[block * size + i][block * size + j] = base[i][j]
        return out

    e0 = block_diagonal(copies0)
    e1 = block_diagonal(copies1)
    n0, n1 = len(e0), len(e1)
    # The off-diagonal block is deliberately dense and has no special signs.
    cross = [[((i + 2) * (j + 3) + i * j) % 11 - 5 for j in range(n1)]
             for i in range(n0)]
    matrix = fmpz_mat(
        [e0[i] + cross[i] for i in range(n0)]
        + [[0] * n0 + e1[i] for i in range(n1)]
    )
    smith = matrix.snf()
    exponent = abs(int(smith[matrix.nrows() - 1, matrix.ncols() - 1]))
    assert factorial(B) ** 2 % exponent == 0
    return exponent


def stirling2(n, k):
    table = [[0] * (k + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            table[i][j] = table[i - 1][j - 1] + j * table[i - 1][j]
    return table[n][k] if k <= n else 0


def endpoint_write_factorization(A, B, extra_degree=0):
    """Factor polynomial color values through the falling evaluation map."""
    evaluation = [
        [falling(j, s) for s in range(B + 1)] for j in range(B + 1)
    ]
    # Translation anomaly band r has color degree A+1-r.  Multiplication by
    # an extra integer color polynomial in a Duhamel word only raises it.
    values = []
    coefficients = []
    for r in range(A + 1):
        degree = A + 1 - r + extra_degree
        values.append([j**degree for j in range(B + 1)])
        coefficients.append([stirling2(degree, s) for s in range(B + 1)])
    for r in range(A + 1):
        reconstructed = [
            sum(evaluation[j][s] * coefficients[r][s] for s in range(B + 1))
            for j in range(B + 1)
        ]
        assert reconstructed == values[r]
    return {"A": A, "B": B, "extra_degree": extra_degree, "status": "ok"}


def selected_layer_index(A, B, rmin):
    L = 2 * (B + 1)
    K = 2 * A + 2 * B + 2
    q = max(1, A // 2)
    full, _ = linearized(A, B, L, K, q, (B, A))
    equations = [
        (j, r, t)
        for j in range(B + 1)
        for r in range(A + 1)
        for t in range(A + q + 1)
    ]
    keep = [i for i, (_, r, _) in enumerate(equations) if r >= rmin]
    target_row = keep.index(equations.index((B, A, 0)))
    rows = [[int(full[i, c]) for c in range(full.ncols())] for i in keep]
    matrix = fmpz_mat(rows)
    rest = fmpz_mat(rows[:target_row] + rows[target_row + 1 :])
    rank_full, divisor_full, _ = determinant_divisor(matrix)
    rank_rest, divisor_rest, _ = determinant_divisor(rest)
    assert rank_full == rank_rest + 1
    assert divisor_full % divisor_rest == 0
    return divisor_full // divisor_rest


def bounded_layer_scan():
    cases = {}
    for A, B in ((2, 2), (3, 2), (3, 3), (4, 2)):
        indices = [selected_layer_index(A, B, rmin) for rmin in range(A, -1, -1)]
        cases[(A, B)] = indices
        assert len(set(indices)) == 1
        assert factorial(A) * factorial(B) ** 2 % indices[-1] == 0
    return cases


if __name__ == "__main__":
    for A in range(1, 17):
        verify_curvature_contraction(A)
        for a in range(0, 8):
            translation_anomaly(A, a)
    for B in range(0, 13):
        assert falling_evaluation_smith(B) == factorial(B)
    for B in range(0, 7):
        endpoint_schur_extension_check(B)
    for A in range(0, 9):
        for B in range(0, 9):
            for extra_degree in (0, 1, 3):
                endpoint_write_factorization(A, B, extra_degree)
    for case, indices in bounded_layer_scan().items():
        print({"case": case, "top_to_full_indices": indices})
    print(
        "curvature/translation checks passed for A <= 16; "
        "falling-evaluation Smith forms passed for B <= 12; "
        "two-level Schur checks passed for B <= 6; "
        "Stirling endpoint write maps passed for A,B <= 8; "
        "bounded layer scan passed"
    )
