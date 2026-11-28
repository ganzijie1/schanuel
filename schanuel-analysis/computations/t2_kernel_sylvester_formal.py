"""Formal Laurent audit for the three T2 kernel Sylvester extensions."""

from __future__ import annotations

import sympy as sp

from t2_kernel_invariant_flag import constant_flag_basis
from t2_weighted_kernel_block import polynomial_kernel_solution


def exact_blocks():
    e, _, _, numerator, denominator = polynomial_kernel_solution()
    basis = constant_flag_basis()
    transformed = (basis.inv() * numerator * basis / denominator).applyfunc(
        sp.cancel
    )
    diagonal = [
        transformed[2*i:2*i+2, 2*i:2*i+2] for i in range(4)
    ]
    extensions = [
        transformed[:2, 2*i:2*i+2] for i in range(1, 4)
    ]
    return e, diagonal, extensions


def truncate(expression, variable, order):
    return sp.series(expression, variable, 0, order).removeO().expand()


def formal_solution(left, right, target, e, block_index, low=-4, high=8,
                    checked_through=4):
    t = sp.symbols("t")
    shifted_t = t / (1 - 2*t)
    left_t = left.subs(e, 1/t).applyfunc(
        lambda value: truncate(value, t, checked_through - low + 5)
    )
    right_t = right.subs(e, 1/t).applyfunc(
        lambda value: truncate(value, t, checked_through - low + 5)
    )
    target_t = target.subs(e, 1/t).applyfunc(
        lambda value: truncate(value, t, checked_through - low + 5)
    )

    variables = sp.symbols(
        f"b{block_index}_0:{4*(high-low+1)}"
    )
    coefficients = []
    solution = sp.zeros(2)
    shifted_solution = sp.zeros(2)
    width = high - low + 1
    for row in range(2):
        for column in range(2):
            entry = 0
            shifted_entry = 0
            for offset, exponent in enumerate(range(low, high + 1)):
                variable = variables[(2*row + column)*width + offset]
                entry += variable * t**exponent
                shifted_entry += variable * shifted_t**exponent
            solution[row, column] = entry
            shifted_solution[row, column] = shifted_entry

    residual = left_t * solution - shifted_solution * right_t - target_t
    equations = []
    minimum = low - 2
    for value in residual:
        value = truncate(value, t, checked_through + 1)
        for exponent in range(minimum, checked_through + 1):
            equations.append(value.coeff(t, exponent))
    coefficient_matrix, right_hand_side = sp.linear_eq_to_matrix(
        equations, variables
    )
    assert coefficient_matrix.rank() == coefficient_matrix.row_join(
        right_hand_side
    ).rank()
    solution_set = sp.linsolve(
        (coefficient_matrix, right_hand_side), variables
    )
    solution_tuple = next(iter(solution_set))

    # Choose the zero value for every remaining free parameter.  This gives
    # one canonical truncated particular solution, not a convergent series.
    free = set().union(*(value.free_symbols for value in solution_tuple))
    free -= {t, e}
    specialization = {value: 0 for value in free}
    particular_tuple = [
        sp.cancel(value.subs(specialization)) for value in solution_tuple
    ]
    particular = solution.xreplace(dict(zip(variables, particular_tuple)))
    general = solution.xreplace(dict(zip(variables, solution_tuple)))
    nonzero_orders = []
    for value in particular:
        for exponent in range(low, high + 1):
            if value.coeff(t, exponent) != 0:
                nonzero_orders.append(exponent)
                break
    starting_order = min(nonzero_orders)
    determined_through = low - 1
    for exponent in range(low, checked_through + 1):
        if all(
            not (general[row, column].coeff(t, exponent).free_symbols & free)
            for row in range(2) for column in range(2)
        ):
            determined_through = exponent
        else:
            break

    check = left_t * particular - particular.subs(
        t, shifted_t
    ) * right_t - target_t
    check = check.applyfunc(lambda value: truncate(value, t, checked_through + 1))
    assert all(
        value.coeff(t, exponent) == 0
        for value in check
        for exponent in range(minimum, checked_through + 1)
    )
    return {
        "block": block_index,
        "laurent_window": (low, high),
        "checked_through": checked_through,
        "coefficient_rank": coefficient_matrix.rank(),
        "unknowns": len(variables),
        "free_dimension": len(variables) - coefficient_matrix.rank(),
        "particular_starting_order": starting_order,
        "uniquely_determined_through": determined_through,
        "particular_coefficients": [
            [
                [
                    particular[row, column].coeff(t, exponent)
                    for exponent in range(starting_order, checked_through + 1)
                ]
                for column in range(2)
            ]
            for row in range(2)
        ],
        "truncated_formal_compatibility": True,
    }


def main():
    e, diagonal, extensions = exact_blocks()
    results = [
        formal_solution(diagonal[0], diagonal[index], extensions[index-1],
                        e, index)
        for index in range(1, 4)
    ]
    print(
        {
            "step": "e -> e-2",
            "results": results,
            "truncated_formal_compatibility": True,
            "formal_solution_to_all_orders": False,
            "rational_solution_constructed": False,
            "convergence_claim": False,
            "all_B_projection_claim": False,
        }
    )


if __name__ == "__main__":
    main()
