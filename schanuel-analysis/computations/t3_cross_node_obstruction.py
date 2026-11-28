"""Small exact witnesses for the first raw cross-node T3 class.

For one original column c, append S c to the full integral column lattice.
If the rational rank is unchanged, the quotient of top determinantal
divisors is the exact order of [S c] in the cokernel.  Only two bounded cases
are used; this is evidence locating the obstruction, not an asymptotic scan.
"""

from flint import fmpz_mat

from t3_primitive_selector_index import determinant_divisor, linearized


def cross_node_order(A, B, m, k, h):
    L = 2 * (B + 1)
    K = 2 * A + 2 * B + 2
    q = max(1, A // 2)
    matrix, _ = linearized(A, B, L, K, q, (B, A))
    equations = [
        (j, r, t)
        for j in range(B + 1)
        for r in range(A + 1)
        for t in range(A + q + 1)
    ]
    column = ((m * K + k) * (q + 1) + h)
    s_column = [j * int(matrix[i, column]) for i, (j, _, _) in enumerate(equations)]
    augmented = fmpz_mat(
        [
            [int(matrix[i, c]) for c in range(matrix.ncols())] + [s_column[i]]
            for i in range(matrix.nrows())
        ]
    )
    rank0, divisor0, _ = determinant_divisor(matrix)
    rank1, divisor1, _ = determinant_divisor(augmented)
    assert rank0 == rank1
    assert divisor0 % divisor1 == 0
    return divisor0 // divisor1


if __name__ == "__main__":
    witnesses = {
        (2, 3, 0, 0, 1): 4,
        (3, 3, 0, 0, 1): 8,
        (3, 3, 1, 0, 0): 2,
    }
    for parameters, expected in witnesses.items():
        actual = cross_node_order(*parameters)
        assert actual == expected
        print({"parameters": parameters, "order": actual})
