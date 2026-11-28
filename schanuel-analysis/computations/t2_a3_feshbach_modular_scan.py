"""Modular rank scan for the A=3 endpoint Feshbach compatibility map.

The quotient-rank identity

    rank(W E) = rank([M_bulk, M_full]) - rank(M_bulk)

avoids constructing a basis W of the bulk left kernel.  The scan also tests
whether the top input jet alone generates the endpoint compatibility image.
It is finite evidence, not a characteristic-zero rank proof.
"""

import argparse
from math import comb, factorial

from flint import nmod_mat


PRIME = 1_000_003


def diagonal(entries, modulus):
    size = len(entries)
    matrix = nmod_mat(size, size, modulus)
    for index, value in enumerate(entries):
        matrix[index, index] = value % modulus
    return matrix


def block_color_operator(local_blocks, modulus):
    local_size = local_blocks[0].nrows()
    count = len(local_blocks)
    result = nmod_mat(count * local_size, count * local_size, modulus)
    for color, block in enumerate(local_blocks):
        for row in range(local_size):
            for column in range(local_size):
                result[color * local_size + row,
                       color * local_size + column] = block[row, column]
    return result


def kronecker_identity(color_matrix, local_size, modulus):
    colors = color_matrix.nrows()
    result = nmod_mat(colors * local_size, colors * local_size, modulus)
    for i in range(colors):
        for j in range(colors):
            value = color_matrix[i, j]
            for r in range(local_size):
                result[i * local_size + r, j * local_size + r] = value
    return result


def endpoint_local(A, color, finite, modulus):
    size = A + 1
    L = nmod_mat(size, size, modulus)
    for row in range(1, size):
        L[row, row - 1] = 1
    for row in range(size):
        L[row, row] = (-color) % modulus
    if finite:
        for row in range(size):
            value = ((-1) ** (A - row) * comb(A + 1, row)
                     * color ** (A + 1 - row))
            L[row, A] = (int(L[row, A]) + value) % modulus
    return L


def coefficients(A, B, finite, modulus=PRIME):
    c = B + 1
    local_size = A + 1
    n = c * local_size
    vandermonde = nmod_mat(
        [[pow(2, j * mode, modulus) for mode in range(c)] for j in range(c)],
        modulus,
    )
    color_euler = (
        vandermonde
        * diagonal(range(c), modulus)
        * vandermonde.inv()
    )
    C = kronecker_identity(color_euler, local_size, modulus)
    identity = nmod_mat(n, n, modulus)
    for i in range(n):
        identity[i, i] = 1
    shifted_C = C + c * identity
    D = diagonal(
        [pow(2, c * color, modulus)
         for color in range(c) for _ in range(local_size)],
        modulus,
    )
    D_inverse = D.inv()
    Lambda = block_color_operator(
        [endpoint_local(A, color, finite, modulus) for color in range(c)],
        modulus,
    )
    first = []
    second = []
    for degree in range(A + 1):
        scalar = pow(factorial(degree), -1, modulus)
        first.append(scalar * (Lambda ** degree) * (C ** degree))
        second.append(
            scalar * D * (Lambda ** degree) * (shifted_C ** degree) * D_inverse
        )
    return first, second


def convolution(A, B, finite, modulus=PRIME):
    q = A // 2
    c = B + 1
    n = c * (A + 1)
    coeff = coefficients(A, B, finite, modulus)
    rows = (A + q + 1) * n
    columns = 2 * (q + 1) * n
    result = nmod_mat(rows, columns, modulus)
    for window in range(2):
        for multiplier in range(q + 1):
            for degree in range(A + 1):
                output = multiplier + degree
                block = coeff[window][degree]
                for row in range(n):
                    for column in range(n):
                        result[output * n + row,
                               (window * (q + 1) + multiplier) * n + column] = (
                            block[row, column]
                        )
    return result


def horizontal(matrices, modulus=PRIME):
    rows = matrices[0].nrows()
    data = []
    converted = [matrix.tolist() for matrix in matrices]
    for row in range(rows):
        values = []
        for matrix in converted:
            values.extend(int(value) for value in matrix[row])
        data.append(values)
    return nmod_mat(data, modulus)


def audit(B, modulus=PRIME):
    A = 3
    c = B + 1
    n = 4 * c
    bulk = convolution(A, B, False, modulus)
    full = convolution(A, B, True, modulus)
    difference = full - bulk
    targets = nmod_mat(full.nrows(), n, modulus)
    for index in range(n):
        targets[index, index] = 1

    top_columns = []
    for source in range(difference.ncols()):
        if (source % n) % 4 == 3:
            top_columns.append(source)
    endpoint_top = nmod_mat(
        [[int(difference[row, column]) for column in top_columns]
         for row in range(difference.nrows())],
        modulus,
    )

    def falling(value, degree):
        result = 1
        for shift in range(degree):
            result *= value - shift
        return result % modulus

    # Four top-jet channels: (first,a=0), (first,a=1),
    # (second,a=0), (second,a=1).  Build the candidate falling-band columns
    # from (9) of T2-A3-ENDPOINT-COMPATIBILITY.md.
    falling_columns = []
    layer_columns = [[], [], [], []]
    for channel in range(4):
        degrees = range(1, B) if channel < 2 else range(0, B)
        for degree in degrees:
            vector = []
            for row in range(difference.nrows()):
                vector.append(sum(
                    int(difference[
                        row,
                        channel * n + color * 4 + 3,
                    ]) * falling(color, degree)
                    for color in range(c)
                ) % modulus)
            falling_columns.append(vector)
            layer_columns[channel].append(vector)

    selected_endpoint = nmod_mat(
        [[vector[row] for vector in falling_columns]
         for row in range(difference.nrows())],
        modulus,
    )

    def quotient_rank(columns):
        if not columns:
            return 0
        matrix = nmod_mat(
            [[vector[row] for vector in columns]
             for row in range(difference.nrows())],
            modulus,
        )
        return horizontal([bulk, matrix], modulus).rank() - bulk_rank

    bulk_rank = bulk.rank()
    compatibility_rank = horizontal([bulk, full], modulus).rank() - bulk_rank
    top_rank = horizontal([bulk, endpoint_top], modulus).rank() - bulk_rank
    target_rank = horizontal([bulk, targets], modulus).rank() - bulk_rank
    joint_rank = horizontal([bulk, full, targets], modulus).rank() - bulk_rank
    selected_rank = horizontal([bulk, selected_endpoint], modulus).rank() - bulk_rank
    layer_ranks = [quotient_rank(columns) for columns in layer_columns]

    # The fixed six Ferrers-boundary rows in (12).
    omitted = {
        degree * n + derivative
        for degree, derivative in ((2, 0), (3, 0), (3, 1),
                                   (4, 0), (4, 1), (4, 2))
    }
    augmented = horizontal([bulk, selected_endpoint], modulus)
    square_minor = nmod_mat(
        [[int(augmented[row, column]) for column in range(augmented.ncols())]
         for row in range(augmented.nrows()) if row not in omitted],
        modulus,
    )
    fixed_minor_nonsingular = (
        square_minor.nrows() == square_minor.ncols()
        and square_minor.rank() == square_minor.ncols()
    )

    if B >= 2:
        assert compatibility_rank == 4 * B - 2
        assert target_rank == 4 * B - 3
        assert selected_rank == compatibility_rank
        assert layer_ranks == [B - 1, B - 1, B, B]
        assert fixed_minor_nonsingular
    result = {
        "A": A,
        "B": B,
        "modulus": modulus,
        "bulk_rank": bulk_rank,
        "compatibility_rank": compatibility_rank,
        "top_jet_compatibility_rank": top_rank,
        "projected_target_rank": target_rank,
        "targets_compatible": joint_rank == compatibility_rank,
        "top_jet_generates_compatibility": top_rank == compatibility_rank,
        "falling_layer_ranks": layer_ranks,
        "falling_selected_rank": selected_rank,
        "fixed_six_row_minor_nonsingular": fixed_minor_nonsingular,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=12)
    parser.add_argument("--modulus", type=int, default=PRIME)
    args = parser.parse_args()
    for B in range(1, args.max_b + 1):
        audit(B, args.modulus)
