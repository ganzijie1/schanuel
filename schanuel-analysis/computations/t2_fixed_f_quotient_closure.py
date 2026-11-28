"""Exact support closure of the fixed-F terminal Plucker coordinate.

The colour-frozen regular kernel transfer is reduced to wedge^2(K/W), while
the colour connection is audited in the complete quotient/kernel frame.
Only generic support over Q(e) is claimed; this is not a nonlinear Riccati
or all-boundary transversality theorem.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_fixed_bottom_graph_form import adapted_kernel_basis
from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_local_graph_gauge import UPPER_COL_J
from t2_weighted_kernel_block import polynomial_kernel_solution


def exterior_square(matrix: sp.Matrix) -> tuple[list[tuple[int, int]], sp.Matrix]:
    pairs = list(combinations(range(matrix.rows), 2))
    compound = sp.Matrix(
        len(pairs),
        len(pairs),
        lambda row, column: matrix.extract(
            pairs[row], pairs[column]
        ).det(),
    )
    return pairs, compound


def exterior_derivation(matrix: sp.Matrix) -> tuple[list[tuple[int, int]], sp.Matrix]:
    pairs = list(combinations(range(matrix.rows), 2))
    identity = sp.eye(matrix.rows)
    derivation = sp.Matrix(
        len(pairs),
        len(pairs),
        lambda row, column: (
            matrix[pairs[row][0], pairs[column][0]]
            * identity[pairs[row][1], pairs[column][1]]
            + identity[pairs[row][0], pairs[column][0]]
            * matrix[pairs[row][1], pairs[column][1]]
            - matrix[pairs[row][0], pairs[column][1]]
            * identity[pairs[row][1], pairs[column][0]]
            - identity[pairs[row][0], pairs[column][1]]
            * matrix[pairs[row][1], pairs[column][0]]
        ),
    )
    return pairs, derivation


def backward_closure(matrix: sp.Matrix, seeds: set[int]) -> set[int]:
    closure = set(seeds)
    frontier = list(seeds)
    while frontier:
        row = frontier.pop()
        for column in range(matrix.cols):
            if matrix[row, column] != 0 and column not in closure:
                closure.add(column)
                frontier.append(column)
    return closure


def audit() -> dict:
    e, _, polynomial_kernel, numerator, denominator = polynomial_kernel_solution()
    graph_kernel = kernel_basis()
    assert polynomial_kernel == graph_kernel
    adapted = adapted_kernel_basis()

    kernel_transfer = (adapted.inv() * numerator * adapted / denominator).applyfunc(
        sp.cancel
    )
    # W is invariant.  Extensions can feed quotient vectors into W, but the
    # quotient receives nothing from W.
    assert kernel_transfer[2:, :2] == sp.zeros(6, 2)
    quotient_transfer = kernel_transfer[2:, 2:]
    # One exact regular specialization is enough for a generic-support
    # certificate: a rational entry nonzero at e=10 is not zero in Q(e).
    sample_mode = sp.Integer(10)
    quotient_pairs, quotient_compound = exterior_square(
        quotient_transfer.subs(e, sample_mode)
    )
    terminal = quotient_pairs.index((0, 1))
    regular_closure = backward_closure(quotient_compound, {terminal})

    full_kernel_pairs, full_kernel_compound = exterior_square(
        kernel_transfer.subs(e, sample_mode)
    )
    full_terminal = full_kernel_pairs.index((2, 3))
    full_regular_closure = backward_closure(full_kernel_compound, {full_terminal})
    quotient_pair_indices = {
        full_kernel_pairs.index((left + 2, right + 2))
        for left, right in quotient_pairs
    }
    # The upper-right extension is invisible to the backward terminal
    # covector because its two target indices are both in K/W.
    assert full_regular_closure == quotient_pair_indices

    variable, _, _, section, _, _ = construct_section()
    section = section.subs(variable, sample_mode)
    full_frame = section.row_join(polynomial_kernel * adapted)
    colour_generator = (
        full_frame.inv(method="DM")
        * sp.diag(*UPPER_COL_J)
        * full_frame
    )
    full_pairs, colour_exterior = exterior_derivation(colour_generator)
    assert full_pairs == list(combinations(range(10), 2))
    colour_terminal = full_pairs.index((4, 5))
    first_colour_support = {
        full_pairs[column]
        for column in range(len(full_pairs))
        if colour_exterior[colour_terminal, column] != 0
    }
    colour_closure = backward_closure(colour_exterior, {colour_terminal})

    # Nonzero means nonzero in Q(e).  Hence a proper coordinate packet cannot
    # be invariant for the generic colour connection if the closure is full.
    assert regular_closure == set(range(15))
    assert colour_closure == set(range(45))

    result = {
        "regular_quotient_dimension": 6,
        "regular_quotient_plucker_dimension": 15,
        "terminal_quotient_coordinate": quotient_pairs[terminal],
        "regular_backward_coordinate_closure": len(regular_closure),
        "kernel_extension_enlarges_backward_closure": False,
        "colour_terminal_first_support": tuple(sorted(first_colour_support)),
        "colour_backward_coordinate_closure": len(colour_closure),
        "proper_fixed_coordinate_packet_closed": False,
        "exact_support_specialization": int(sample_mode),
        "claim_scope": "generic ordinary bulk over Q(e)",
        "nonlinear_Riccati_control_claimed": False,
        "all_B_transversality_claimed": False,
    }
    print(result)
    return result


if __name__ == "__main__":
    audit()
