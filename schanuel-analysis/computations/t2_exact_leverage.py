"""Exact small-parameter audit of the lifted selector leverage.

The lifted matrix is generally tall and rank deficient on its row side, so
the relevant quantity is e^T (Phi Phi^T)^+ e, equivalently the squared norm
of the minimum-Euclidean-norm solution of Phi x = e.  This script computes
that solution over Q without forming symbolic minors or a Smith form.
"""

from fractions import Fraction
from math import log

from flint import fmpq, fmpq_mat, fmpz_mat

from distributed_selector_right_inverse import linearized_matrix, target_vector


def cardinal_coefficients(B, target):
    """Monomial coefficients of L_target(z) on nodes 1,2,...,2^B."""
    coefficients = [Fraction(1)]
    denominator = 1
    target_node = 2**target
    for color in range(B + 1):
        if color == target:
            continue
        node = 2**color
        updated = [Fraction(0) for _ in range(len(coefficients) + 1)]
        for degree, value in enumerate(coefficients):
            updated[degree] -= node * value
            updated[degree + 1] += value
        coefficients = updated
        denominator *= target_node - node
    return [value / denominator for value in coefficients]


def check_cardinal_orientation(maximum_B=8):
    """Guard against transposing the geometric Vandermonde inverse."""
    for B in range(maximum_B + 1):
        for target in range(B + 1):
            coefficients = cardinal_coefficients(B, target)
            for color in range(B + 1):
                node = 2**color
                value = sum(
                    coefficient * node**degree
                    for degree, coefficient in enumerate(coefficients)
                )
                assert value == (1 if color == target else 0)
    print({"cardinal_orientation_check": True, "maximum_B": maximum_B})


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), fmpq(0))


def exact_leverage(A, B, L, K, q, color, derivative):
    rows = linearized_matrix(A, B, L, K, q)
    target = target_vector(A, B, q, color, derivative)
    integer_matrix = fmpz_mat(rows)
    augmented_integer = fmpz_mat(
        [row + [target[index]] for index, row in enumerate(rows)]
    )
    rank = integer_matrix.rank()
    if augmented_integer.rank() != rank:
        return {
            "parameters": (A, B, L, K, q, color, derivative),
            "shape": (len(rows), len(rows[0])),
            "rank": rank,
            "solvable": False,
        }

    augmented = fmpq_mat(
        [row + [target[index]] for index, row in enumerate(rows)]
    )
    reduced, augmented_rank = augmented.rref()
    assert augmented_rank == rank
    variable_count = len(rows[0])
    pivots = []
    for row in range(rank):
        pivot = next(
            column
            for column in range(variable_count)
            if reduced[row, column]
        )
        pivots.append(pivot)
    pivot_set = set(pivots)
    free = [column for column in range(variable_count) if column not in pivot_set]

    particular = [fmpq(0) for _ in range(variable_count)]
    for row, pivot in enumerate(pivots):
        particular[pivot] = reduced[row, variable_count]

    kernel = []
    for free_column in free:
        vector = [fmpq(0) for _ in range(variable_count)]
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row, free_column]
        kernel.append(vector)

    if kernel:
        gram = fmpq_mat(
            [[dot(left, right) for right in kernel] for left in kernel]
        )
        rhs = fmpq_mat([[-dot(vector, particular)] for vector in kernel])
        parameters = gram.solve(rhs)
        solution = [
            particular[index]
            + sum(
                (
                    parameters[basis, 0] * kernel[basis][index]
                    for basis in range(len(kernel))
                ),
                fmpq(0),
            )
            for index in range(variable_count)
        ]
    else:
        solution = particular

    leverage = dot(solution, solution)
    leverage_float = float(leverage)
    return {
        "parameters": (A, B, L, K, q, color, derivative),
        "shape": (len(rows), variable_count),
        "rank": rank,
        "nullity": variable_count - rank,
        "solvable": True,
        "leverage": leverage_float,
        "log_leverage": log(leverage_float),
        "numerator_bits": int(leverage.p).bit_length(),
        "denominator_bits": int(leverage.q).bit_length(),
    }


def scan():
    # Exhaustive all-target checks are deliberately kept small.  Larger
    # instances are expensive because the exact orthogonal projection solves
    # a rational Gram system of dimension equal to the column nullity.
    cases = (
        (1, 1),
        (2, 1),
        (2, 2),
        (3, 1),
        (3, 2),
    )
    for A, B in cases:
        L = 2 * (B + 1)
        K = A + 1
        q = A // 2
        results = []
        for color in range(B + 1):
            for derivative in range(A + 1):
                result = exact_leverage(A, B, L, K, q, color, derivative)
                results.append(result)
                print(result, flush=True)
        solvable = [result for result in results if result["solvable"]]
        print(
            {
                "summary": (A, B, L, K, q),
                "solvable_targets": len(solvable),
                "all_targets": len(results),
                "maximum_log_leverage": max(
                    (result["log_leverage"] for result in solvable),
                    default=None,
                ),
            },
            flush=True,
        )


if __name__ == "__main__":
    check_cardinal_orientation()
    scan()
