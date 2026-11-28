"""Exact low-memory scan of the whole constant-target image for T1.

For a multiplier degree q, this compares the image of the coefficientwise
linearization with the image enlarged by every constant coordinate vector.
Thus one rank comparison tests all (color, derivative) targets at once.
"""

from flint import fmpz_mat, nmod_mat

from distributed_selector_right_inverse import linearized_matrix


def all_constant_targets_solvable(A, B, q, K=None):
    L = 2 * (B + 1)
    if K is None:
        K = A + 1
    rows = linearized_matrix(A, B, L, K, q)
    matrix = fmpz_mat(rows)
    base_rank = matrix.rank()
    target_count = (A + 1) * (B + 1)
    augmented_rows = []
    for row_index, row in enumerate(rows):
        output_degree = row_index // target_count
        coordinate = row_index % target_count
        targets = [0] * target_count
        if output_degree == 0:
            targets[coordinate] = 1
        augmented_rows.append(row + targets)
    enlarged_rank = fmpz_mat(augmented_rows).rank()
    return base_rank == enlarged_rank, base_rank, enlarged_rank, matrix.ncols()


def minimum_global_degree(A, B, maximum=None, K=None):
    if maximum is None:
        maximum = A
    for q in range(maximum + 1):
        solved, rank, enlarged_rank, columns = all_constant_targets_solvable(
            A, B, q, K=K
        )
        if solved:
            return q, rank, columns
    return None, enlarged_rank, columns


def all_constant_targets_solvable_mod(A, B, q, prime=1_000_003, K=None):
    """The same whole-target test over one finite field.

    Success is only modular evidence.  Failure certifies failure of the
    corresponding integral rank condition modulo this prime, but by itself
    says nothing about rank over Q if denominators divisible by the prime are
    allowed.
    """
    L = 2 * (B + 1)
    if K is None:
        K = A + 1
    rows = linearized_matrix(A, B, L, K, q)
    target_count = (A + 1) * (B + 1)
    base_rank = nmod_mat(rows, prime).rank()
    augmented_rows = []
    for row_index, row in enumerate(rows):
        output_degree = row_index // target_count
        coordinate = row_index % target_count
        targets = [0] * target_count
        if output_degree == 0:
            targets[coordinate] = 1
        augmented_rows.append(row + targets)
    enlarged_rank = nmod_mat(augmented_rows, prime).rank()
    return base_rank == enlarged_rank, base_rank, enlarged_rank


if __name__ == "__main__":
    for A in range(1, 7):
        for B in range(1, 9):
            q, rank, columns = minimum_global_degree(A, B)
            print(
                {
                    "A": A,
                    "B": B,
                    "L": 2 * (B + 1),
                    "K": A + 1,
                    "global_minimum_degree": q,
                    "floor_A_over_2": A // 2,
                    "rank": rank,
                    "columns": columns,
                },
                flush=True,
            )
