"""Exact four-face audit for the translated M=2,E=3,R=B=1 defect packet.

The literal synchronized source-column lifts fail already at q=1.  Keeping
the common abstract relation cell instead gives a joint B/R readout whose
all-q Smith exponent is two.  The latter is an exponent statement, not a
bounded-height contraction.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_actual_defect_translation_family import shifted_relation
from t4_actual_production_schur_equations import adjacent_blocks, smith_factors


H_COLOUR = sp.Matrix([[-2, -5], [4, -2]])
H_JET = sp.Matrix([[2, 2], [4, 2]])
J0 = H_COLOUR.col_join(H_JET)
J1 = sp.Matrix([[4, 8], [-2, 0], [-4, -2], [-4, -4]])
J2 = sp.Matrix([[0, 0], [0, 8], [2, -1], [-2, 2]])
Z = sp.symbols("z")
J_SYMBOL = J0 + Z * J1 + Z**2 * J2


def selected_readout(q: int, direction: str) -> sp.Matrix:
    kernel = sp.Matrix.hstack(
        *(
            shifted_relation(q, shift, kind)
            for shift in range(q)
            for kind in range(2)
        )
    )
    _, tail, _, _, _, face, _, _ = adjacent_blocks(
        q, 2, 3, 1, 1, direction
    )
    quotient = face * kernel
    if direction == "B":
        labels = [(degree, 2, jet) for degree in range(q) for jet in range(2)]
    else:
        labels = [(degree, colour, 2) for degree in range(q) for colour in range(2)]
    return quotient[[tail.index(label) for label in labels], :]


def interleaved_joint_readout(q: int) -> sp.Matrix:
    colour = selected_readout(q, "B")
    jet = selected_readout(q, "R")
    blocks = []
    for degree in range(q):
        blocks.extend([colour[2 * degree : 2 * degree + 2, :],
                       jet[2 * degree : 2 * degree + 2, :]])
    return sp.Matrix.vstack(*blocks)


def polynomial_bezout_left_inverse() -> tuple[sp.Matrix, list[sp.Matrix], list[sp.Expr]]:
    """Construct L(z)J(z)=2I from a Bezout identity among maximal minors."""
    row_pairs = list(combinations(range(4), 2))
    minors = [sp.expand(J_SYMBOL[list(pair), :].det()) for pair in row_pairs]
    half_minors = [sp.expand(value / 2) for value in minors]
    weights = [-936, 583, 34, 658, 658, 0]
    assert sp.expand(sum(
        weight * value for weight, value in zip(weights, half_minors)
    )) == 1

    left_inverse = sp.zeros(2, 4)
    for pair, weight in zip(row_pairs, weights):
        selector = sp.zeros(2, 4)
        selector[0, pair[0]] = 1
        selector[1, pair[1]] = 1
        square = selector * J_SYMBOL
        adjugate = sp.Matrix(
            [[square[1, 1], -square[0, 1]],
             [-square[1, 0], square[0, 0]]]
        )
        left_inverse += weight * adjugate * selector
    left_inverse = left_inverse.applyfunc(sp.expand)
    assert (left_inverse * J_SYMBOL).applyfunc(sp.expand) == 2 * sp.eye(2)
    assert max(sp.degree(entry, Z) for entry in left_inverse) == 2
    coefficients = [
        left_inverse.applyfunc(lambda entry: sp.Poly(entry, Z).nth(degree))
        for degree in range(3)
    ]
    return left_inverse, coefficients, half_minors


def block_toeplitz_left_inverse(q: int, coefficients: list[sp.Matrix]) -> sp.Matrix:
    result = sp.zeros(2 * q, 4 * q)
    for row in range(q):
        for column in range(row + 1):
            displacement = row - column
            if displacement < len(coefficients):
                result[
                    2 * row : 2 * row + 2,
                    4 * column : 4 * column + 4,
                ] = coefficients[displacement]
    return result


def literal_source_growth_obstruction(direction: str) -> dict:
    old_rows, tail_rows, _, new_columns, a, b, c, d = adjacent_blocks(
        1, 2, 3, 1, 1, direction, synchronized_source=True
    )
    relations = sp.Matrix.hstack(
        shifted_relation(1, 0, 0), shifted_relation(1, 0, 1)
    )
    source_face = c.col_join(d)
    required = sp.zeros(c.rows, 2).col_join(-b * relations)
    assert source_face.row_join(required).rank() == source_face.rank() + 2

    labels = old_rows + tail_rows
    if direction == "B":
        annihilators = []
        for entries in (
            {
                (0, 0, 0): 48,
                (0, 0, 1): 32,
                (0, 1, 0): -16,
                (0, 2, 0): 1,
            },
            {
                (0, 0, 0): 64,
                (0, 0, 1): 48,
                (0, 1, 0): -16,
                (0, 2, 1): 1,
            },
        ):
            annihilators.append(sp.Matrix([[entries.get(label, 0) for label in labels]]))
        annihilator = sp.Matrix.vstack(*annihilators)
        expected_readout = -H_COLOUR
        expected_ranks = (6, 8)
        expected_smith = ((1, 1, 1, 1, 4, 4),
                          (1, 1, 1, 1, 1, 2, 4, 4))
    else:
        annihilator = sp.zeros(2, len(labels))
        annihilator[0, labels.index((0, 0, 2))] = 1
        annihilator[1, labels.index((1, 0, 2))] = 1
        expected_readout = sp.diag(-1, 1) * H_JET
        expected_ranks = (4, 6)
        expected_smith = ((1, 1, 2, 2), (1, 1, 1, 2, 2, 2))

    assert annihilator * source_face == sp.zeros(2, source_face.cols)
    assert annihilator * required == expected_readout
    assert (source_face.rank(), source_face.row_join(required).rank()) == expected_ranks
    assert smith_factors(source_face) == expected_smith[0]
    assert smith_factors(source_face.row_join(required)) == expected_smith[1]
    return {
        "new_source_labels": new_columns,
        "source_face_shape": source_face.shape,
        "source_face_augmented_ranks": expected_ranks,
        "source_face_smith": expected_smith[0],
        "augmented_smith": expected_smith[1],
        "annihilator_readout": expected_readout,
        "rational_lift_exists": False,
    }


def main() -> None:
    assert smith_factors(H_COLOUR) == (1, 24)
    assert smith_factors(H_JET) == (2, 2)
    assert smith_factors(J0) == (1, 2)
    local_minors = [
        int(J0.extract(rows, [0, 1]).det())
        for rows in combinations(range(4), 2)
    ]
    assert local_minors == [24, 6, 16, 12, 16, -4]
    assert sp.gcd_list(local_minors) == 2
    polynomial_left_inverse, coefficients, half_minor_polynomials = (
        polynomial_bezout_left_inverse()
    )
    left_inverse_row_norm = max(
        sum(
            abs(coefficients[degree][row, column])
            for degree in range(3)
            for column in range(4)
        )
        for row in range(2)
    )
    assert left_inverse_row_norm == 39838
    left_inverse_column_norm = max(
        sum(
            abs(coefficients[degree][row, column])
            for degree in range(3)
            for row in range(2)
        )
        for column in range(4)
    )
    assert left_inverse_column_norm == 16641

    literal = {
        direction: literal_source_growth_obstruction(direction)
        for direction in ("B", "R")
    }

    # Translation gives a bandwidth-two lower block Toeplitz matrix.  Its
    # first source column is zero modulo two, while each second source column
    # has a unique diagonal pivot.  Thus rank mod 2 is exactly q.
    smith_regression = {}
    for q in range(1, 9):
        joint = interleaved_joint_readout(q)
        for row in range(q):
            for column in range(q):
                displacement = row - column
                expected = (
                    (J0, J1, J2)[displacement]
                    if 0 <= displacement <= 2
                    else sp.zeros(4, 2)
                )
                assert joint[
                    4 * row : 4 * row + 4,
                    2 * column : 2 * column + 2,
                ] == expected

        reduced_mod_two = joint.applyfunc(lambda value: int(value) % 2)
        # The first column in every source block is zero mod 2, so at most q
        # source columns survive.  The B-first-row/second-column submatrix is
        # the identity, giving q independent diagonal pivots.
        assert all(
            reduced_mod_two[:, 2 * cell] == sp.zeros(4 * q, 1)
            for cell in range(q)
        )
        pivot_minor = reduced_mod_two[
            [4 * cell for cell in range(q)],
            [2 * cell + 1 for cell in range(q)],
        ]
        assert pivot_minor == sp.eye(q)

        left_inverse = block_toeplitz_left_inverse(q, coefficients)
        assert left_inverse * joint == 2 * sp.eye(2 * q)
        if q <= 6:
            factors = smith_factors(joint)
            assert factors == (1,) * q + (2,) * q
            smith_regression[q] = factors

    print({
        "local_joint_minors": local_minors,
        "local_joint_smith": (1, 2),
        "literal_synchronized_source_growth": literal,
        "translation_symbol": {"J0": J0, "J1": J1, "J2": J2},
        "half_minor_polynomials": half_minor_polynomials,
        "polynomial_bezout_weights": (-936, 583, 34, 658, 658, 0),
        "polynomial_left_inverse": polynomial_left_inverse,
        "polynomial_left_inverse_degree": 2,
        "polynomial_left_inverse_row_l1_bound": left_inverse_row_norm,
        "polynomial_left_inverse_column_l1_bound": left_inverse_column_norm,
        "all_q_integral_left_inverse_identity": "K_q J_q = 2 I_(2q)",
        "all_q_mod_2_rank": "q",
        "all_q_joint_smith": "diag(1^q,2^q)",
        "all_q_torsion_exponent": 2,
        "torsion_rank": "q",
        "left_inverse_height_controlled": True,
        "left_inverse_height_independent_of_q": True,
        "literal_four_face_d_squared_zero": False,
        "abstract_joint_relation_cell_available": True,
        "complete_production_claimed": False,
        "gate_g_closed": False,
        "smith_regression_q_1_to_6": smith_regression,
        "T4_TRANSLATED_DEFECT_FOUR_FACE": "PASS",
    })


if __name__ == "__main__":
    main()
