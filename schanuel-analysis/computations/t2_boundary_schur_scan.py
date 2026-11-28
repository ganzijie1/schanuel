"""Modular scan of a concrete signed-boundary Schur complement.

The positive reference replaces the endpoint r=3 vector by four times the
r=2 TP-core vector.  Each actual endpoint column then differs by
20*u0-10*u1, where u0=(1,2,1), u1=(4,7,3) in s=1,2,3 order.
No symbolic inverse is formed: N X = U is solved over a finite field.
"""

import argparse
from math import factorial

from flint import fmpq, fmpq_mat, nmod_mat

from t2_a3_antimonge_initial import (
    bulk_coefficient,
    finite_coefficient,
    raw_minor,
)


PRIME = 1_000_003


def matrix_rank(entries, modulus):
    if not entries:
        return 0
    return nmod_mat(entries, modulus).rank()


def pivot_columns(entries, modulus):
    work = [row[:] for row in entries]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_row = 0
    pivots = []
    for column in range(columns):
        found = next((row for row in range(pivot_row, rows)
                      if work[row][column] % modulus), None)
        if found is None:
            continue
        work[pivot_row], work[found] = work[found], work[pivot_row]
        inverse = pow(work[pivot_row][column] % modulus, -1, modulus)
        work[pivot_row] = [(value * inverse) % modulus
                           for value in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row or not work[row][column] % modulus:
                continue
            factor = work[row][column] % modulus
            work[row] = [
                (value - factor * pivot) % modulus
                for value, pivot in zip(work[row], work[pivot_row])
            ]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivots


def polynomial_feature_ranks(
    transfer, endpoint_columns, degree, modulus, base
):
    """Test simple value/derivative polynomial models for rowspace(T)."""
    boundary = len(endpoint_columns)
    models = {}
    for name in (
        "values",
        "multiplier_hermite",
        "multiplier_reverse",
        "family_hermite",
        "geometric_values",
        "geometric_multiplier_hermite",
    ):
        features = []
        for power in range(degree + 1):
            row = []
            for family in range(2):
                for _, mode, multiplier, _ in endpoint_columns:
                    node = mode
                    if name.startswith("geometric"):
                        node = pow(base, mode, modulus)
                    derivative = False
                    if name == "multiplier_hermite":
                        derivative = multiplier == 1
                    elif name == "multiplier_reverse":
                        derivative = multiplier == 0
                    elif name == "family_hermite":
                        derivative = family == 1
                    elif name == "geometric_multiplier_hermite":
                        derivative = multiplier == 1
                    if derivative:
                        value = (power * node ** (power - 1)) if power else 0
                    else:
                        value = node**power
                    row.append(value % modulus)
            features.append(row)
        models[name] = {
            "feature_rank": matrix_rank(features, modulus),
            "stacked_rank": matrix_rank(features + transfer, modulus),
        }
    return models


def block_shift_displacement(matrix, endpoint_columns, modulus):
    """Rank of E-ZEZ^T, shifting 2-column mode blocks in each window."""
    size = len(matrix)
    predecessor = [-1] * size
    by_window = [[], []]
    for index, column in enumerate(endpoint_columns):
        _, mode, multiplier, _ = column
        window = 0 if mode < endpoint_columns[-1][1] // 2 else 1
        by_window[window].append((mode, multiplier, index))
    for window in by_window:
        modes = sorted({mode for mode, _, _ in window})
        location = {(mode, multiplier): index
                    for mode, multiplier, index in window}
        for previous_mode, mode in zip(modes, modes[1:]):
            for multiplier in (0, 1):
                predecessor[location[(mode, multiplier)]] = location[
                    (previous_mode, multiplier)
                ]
    displacement = [[0] * size for _ in range(size)]
    for i in range(size):
        pi = predecessor[i]
        for j in range(size):
            pj = predecessor[j]
            shifted = matrix[pi][pj] if pi >= 0 and pj >= 0 else 0
            displacement[i][j] = (matrix[i][j] - shifted) % modulus
    return matrix_rank(displacement, modulus)


def node_displacement(matrix, endpoint_columns, modulus, base, jordan=None):
    """Rank of X E-E Y for geometric nodes and optional 2x2 Jordan blocks."""
    size = len(matrix)
    operator = [[0] * size for _ in range(size)]
    for index, (_, mode, multiplier, _) in enumerate(endpoint_columns):
        operator[index][index] = pow(base, mode, modulus)
        if jordan == "upper" and multiplier == 0:
            operator[index][index + 1] = 1
        if jordan == "lower" and multiplier == 1:
            operator[index][index - 1] = 1

    left = [[0] * size for _ in range(size)]
    right = [[0] * size for _ in range(size)]
    for i in range(size):
        for k, value in enumerate(operator[i]):
            if value:
                for j in range(size):
                    left[i][j] = (left[i][j] + value * matrix[k][j]) % modulus
    transpose_right = jordan == "transpose"
    for k in range(size):
        for j in range(size):
            value = operator[j][k] if transpose_right else operator[k][j]
            if value:
                for i in range(size):
                    right[i][j] = (right[i][j] + matrix[i][k] * value) % modulus
    displacement = [[(left[i][j] - right[i][j]) % modulus
                     for j in range(size)] for i in range(size)]
    return matrix_rank(displacement, modulus)


def scan(B, modulus=PRIME, base=2):
    rows, columns, coefficients, _ = raw_minor(B, modulus)
    size = len(rows)
    endpoint_positions = [
        index for index, column in enumerate(columns) if column[0]
    ]
    endpoint_columns = [columns[index] for index in endpoint_positions]
    boundary_size = len(endpoint_positions)

    actual = [[0] * size for _ in range(size)]
    for i, (_, color, _) in enumerate(rows):
        for j, (_, mode, _, _) in enumerate(columns):
            actual[i][j] = (
                coefficients[i][j] * pow(base, color * mode, modulus)
            ) % modulus

    reference = [row[:] for row in actual]
    u0 = [[0] * boundary_size for _ in range(size)]
    u1 = [[0] * boundary_size for _ in range(size)]
    u0_profile = (0, 1, 2, 1)  # indexed by s; s=0 is unused
    u1_profile = (0, 4, 7, 3)
    endpoint_lookup = {
        position: local for local, position in enumerate(endpoint_positions)
    }

    for row_index, (k, color, output_jet) in enumerate(rows):
        if output_jet != 3:
            continue
        for position in endpoint_positions:
            _, mode, multiplier, _ = columns[position]
            s = k - multiplier
            if not 1 <= s <= 3:
                continue
            local = endpoint_lookup[position]
            common = (
                pow(base, color * mode, modulus)
                * pow(mode, s, modulus)
                * pow(factorial(s), -1, modulus)
            ) % modulus
            u0[row_index][local] = common * u0_profile[s] % modulus
            u1[row_index][local] = common * u1_profile[s] % modulus
            difference = (20 * u0[row_index][local]
                          - 10 * u1[row_index][local]) % modulus
            reference[row_index][position] = (
                actual[row_index][position] - difference
            ) % modulus

    N = nmod_mat(reference, modulus)
    U0 = nmod_mat(u0, modulus)
    U1 = nmod_mat(u1, modulus)
    U = nmod_mat([u0[row] + u1[row] for row in range(size)], modulus)
    input_ranks = [U0.rank(), U1.rank()]
    rank_N = N.rank()
    if rank_N != size:
        result = {"B": B, "size": size, "rank_N": rank_N}
        print(result, flush=True)
        return result

    transfer = N.solve(U)
    # V^T selects each endpoint column twice.
    transfer_rows = [
        [int(transfer[position, column]) for column in range(2 * boundary_size)]
        for position in endpoint_positions
    ]
    total_transfer_rank = matrix_rank(transfer_rows, modulus)
    transfer_pivots = pivot_columns(transfer_rows, modulus)
    transfer_row_pivots = pivot_columns(
        [list(column) for column in zip(*transfer_rows)], modulus
    )
    polynomial_models = polynomial_feature_ranks(
        transfer_rows, endpoint_columns, B, modulus, base
    )
    inv20 = pow(20, -1, modulus)
    inv_minus10 = pow(-10, -1, modulus)
    schur = [[0] * (2 * boundary_size) for _ in range(2 * boundary_size)]
    for family in range(2):
        diagonal = inv20 if family == 0 else inv_minus10
        for row in range(boundary_size):
            target_row = family * boundary_size + row
            schur[target_row] = transfer_rows[row][:]
            schur[target_row][target_row] = (
                schur[target_row][target_row] + diagonal
            ) % modulus

    rank_schur = matrix_rank(schur, modulus)
    bandwidth = max(
        (abs(i - j) for i, row in enumerate(schur)
         for j, value in enumerate(row) if value),
        default=0,
    )

    compressed_size = B + 1
    pivot = list(range(compressed_size))
    core = [[transfer_rows[i][j] for j in pivot] for i in pivot]
    core_matrix = nmod_mat(core, modulus)
    compressed = []
    compressed_bandwidth = None
    compressed_displacement_rank = None
    compressed_inverse_bandwidth = None
    if core_matrix.rank() == compressed_size:
        # K = R + C D^{-1} A, where D^{-1}=J=diag(20,-10).
        for i in pivot:
            row = []
            for j in pivot:
                value = core[i][j]
                for boundary in range(2 * boundary_size):
                    weight = 20 if boundary < boundary_size else -10
                    value += (
                        transfer_rows[i][boundary]
                        * weight
                        * transfer_rows[boundary % boundary_size][j]
                    )
                row.append(value % modulus)
            compressed.append(row)
        compressed_bandwidth = max(
            (abs(i - j) for i, row in enumerate(compressed)
             for j, value in enumerate(row) if value),
            default=0,
        )
        displacement = [[0] * compressed_size for _ in range(compressed_size)]
        for i in range(compressed_size):
            for j in range(compressed_size):
                shifted = compressed[i - 1][j - 1] if i and j else 0
                displacement[i][j] = (compressed[i][j] - shifted) % modulus
        compressed_displacement_rank = matrix_rank(displacement, modulus)
        compressed_matrix = nmod_mat(compressed, modulus)
        if compressed_matrix.rank() == compressed_size:
            inverse = compressed_matrix.inv()
            compressed_inverse_bandwidth = max(
                (abs(i - j) for i in range(compressed_size)
                 for j in range(compressed_size) if inverse[i, j]),
                default=0,
            )

    # Study each r x r transfer block under the natural two-window mode shift.
    displacements = []
    node_displacements = []
    transfer_ranks = []
    for family in range(2):
        block = [
            row[family * boundary_size:(family + 1) * boundary_size]
            for row in transfer_rows
        ]
        transfer_ranks.append(matrix_rank(block, modulus))
        displacements.append(
            block_shift_displacement(block, endpoint_columns, modulus)
        )
        node_displacements.append({
            "diagonal": node_displacement(
                block, endpoint_columns, modulus, base
            ),
            "jordan_upper": node_displacement(
                block, endpoint_columns, modulus, base, "upper"
            ),
            "jordan_lower": node_displacement(
                block, endpoint_columns, modulus, base, "lower"
            ),
        })

    first = sum(1 for column in endpoint_columns if column[1] < B)
    cross_ranks = []
    for family in range(2):
        block = [
            row[family * boundary_size:(family + 1) * boundary_size]
            for row in transfer_rows
        ]
        cross = [row[first:] for row in block[:first]]
        cross_ranks.append(matrix_rank(cross, modulus))

    result = {
        "B": B,
        "size": size,
        "boundary": boundary_size,
        "rank_N": rank_N,
        "input_ranks": input_ranks,
        "rank_S": rank_schur,
        "bandwidth_S": bandwidth,
        "compressed_size": compressed_size,
        "compressed_bandwidth": compressed_bandwidth,
        "compressed_displacement_rank": compressed_displacement_rank,
        "compressed_inverse_bandwidth": compressed_inverse_bandwidth,
        "displacement_ranks": displacements,
        "transfer_ranks": transfer_ranks,
        "total_transfer_rank": total_transfer_rank,
        "transfer_pivots": transfer_pivots,
        "transfer_row_pivots": transfer_row_pivots,
        "polynomial_models": polynomial_models,
        "node_displacement_ranks": node_displacements,
        "cross_window_ranks": cross_ranks,
    }
    print(result, flush=True)
    return result


def exact_rank_scan(B, base=2):
    """Small-B characteristic-zero check of N and transfer-block ranks."""
    rows, columns, _, _ = raw_minor(B, PRIME)
    size = len(rows)
    endpoint_positions = [
        index for index, column in enumerate(columns) if column[0]
    ]
    boundary_size = len(endpoint_positions)
    reference = [[fmpq(0) for _ in range(size)] for _ in range(size)]
    u0 = [[fmpq(0) for _ in range(boundary_size)] for _ in range(size)]
    u1 = [[fmpq(0) for _ in range(boundary_size)] for _ in range(size)]
    profiles = ((0, 1, 2, 1), (0, 4, 7, 3))

    for i, (k, color, output_jet) in enumerate(rows):
        for j, (is_endpoint, mode, multiplier, source_jet) in enumerate(columns):
            shift = k - multiplier
            if not 0 <= shift <= 3:
                continue
            coefficient = bulk_coefficient(
                color, shift, source_jet, output_jet
            )
            if is_endpoint:
                coefficient = finite_coefficient(
                    color, shift, source_jet, output_jet
                ) - coefficient
            reference[i][j] = fmpq(
                coefficient * mode**shift * base ** (color * mode),
                factorial(shift),
            )

    for local, position in enumerate(endpoint_positions):
        _, mode, multiplier, _ = columns[position]
        for i, (k, color, output_jet) in enumerate(rows):
            shift = k - multiplier
            if output_jet != 3 or not 1 <= shift <= 3:
                continue
            common = fmpq(
                mode**shift * base ** (color * mode), factorial(shift)
            )
            u0[i][local] = profiles[0][shift] * common
            u1[i][local] = profiles[1][shift] * common
            difference = 20 * u0[i][local] - 10 * u1[i][local]
            reference[i][position] -= difference

    N = fmpq_mat(reference)
    U = fmpq_mat([u0[row] + u1[row] for row in range(size)])
    rank_N = N.rank()
    transfer_ranks = []
    if rank_N == size:
        transfer = N.solve(U)
        selected = fmpq_mat([
            [transfer[position, column]
             for column in range(2 * boundary_size)]
            for position in endpoint_positions
        ])
        transfer_ranks = [
            fmpq_mat([
                [selected[row, family * boundary_size + column]
                 for column in range(boundary_size)]
                for row in range(boundary_size)
            ]).rank()
            for family in range(2)
        ]
        total_transfer_rank = selected.rank()
        compressed_size = B + 1
        core = fmpq_mat([
            [selected[i, j] for j in range(compressed_size)]
            for i in range(compressed_size)
        ])
        compressed_rank = core.rank()
        compressed_schur_rank = 0
        if compressed_rank == compressed_size:
            compressed = fmpq_mat(compressed_size, compressed_size)
            for i in range(compressed_size):
                for j in range(compressed_size):
                    value = core[i, j]
                    for boundary in range(2 * boundary_size):
                        weight = 20 if boundary < boundary_size else -10
                        value += (
                            selected[i, boundary]
                            * weight
                            * selected[boundary % boundary_size, j]
                        )
                    compressed[i, j] = value
            compressed_schur_rank = compressed.rank()
    else:
        total_transfer_rank = 0
        compressed_rank = 0
        compressed_schur_rank = 0
    result = {
        "exact_B": B,
        "size": size,
        "rank_N": rank_N,
        "transfer_ranks": transfer_ranks,
        "total_transfer_rank": total_transfer_rank,
        "compressed_rank": compressed_rank,
        "compressed_schur_rank": compressed_schur_rank,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=6)
    parser.add_argument("--modulus", type=int, default=PRIME)
    parser.add_argument("--exact-max-b", type=int, default=0)
    args = parser.parse_args()
    for value in range(2, args.max_b + 1):
        scan(value, args.modulus)
    for value in range(2, args.exact_max_b + 1):
        exact_rank_scan(value)
