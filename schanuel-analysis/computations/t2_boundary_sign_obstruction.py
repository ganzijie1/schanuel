"""Check whether the exact T2 boundary matrix is diagonally signable.

A matrix that is diagonally sign-equivalent to an entrywise nonnegative
matrix must have consistent signs on every nonzero 4-cycle of its bipartite
support graph.  Failure rules out a direct totally-nonnegative planar-network
interpretation in these coordinates.  It says nothing about a non-diagonal
change of basis.
"""

from t2_toeplitz_boundary import boundary_data


def sign(value):
    return 1 if value > 0 else -1 if value < 0 else 0


def first_bad_cycle(matrix):
    rows, columns = matrix.shape
    for r1 in range(rows):
        for r2 in range(r1 + 1, rows):
            common = [column for column in range(columns)
                      if matrix[r1, column] and matrix[r2, column]]
            for index, c1 in enumerate(common):
                for c2 in common[index + 1:]:
                    product = (
                        sign(matrix[r1, c1]) * sign(matrix[r1, c2])
                        * sign(matrix[r2, c1]) * sign(matrix[r2, c2])
                    )
                    if product < 0:
                        return (r1, r2, c1, c2)
    return None


if __name__ == "__main__":
    for parameters in ((1, 1, 0), (2, 1, 1), (3, 1, 1), (2, 2, 1)):
        matrix = boundary_data(*parameters)["boundary"]
        cycle = first_bad_cycle(matrix)
        print({
            "parameters": parameters,
            "shape": matrix.shape,
            "diagonally_signable_nonnegative": cycle is None,
            "first_negative_sign_cycle": cycle,
        }, flush=True)
