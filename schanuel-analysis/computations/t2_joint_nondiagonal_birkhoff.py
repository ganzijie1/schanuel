"""Selected-entry audit for the non-diagonal joint-bulk Birkhoff problem.

The script never constructs the 45 by 45 compound matrix.  It computes the
ten-dimensional step lazily, checks only the Laurent strata needed below,
and uses one exact regular specialization to certify coordinate closure.
"""

from __future__ import annotations

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J
from t2_weighted_kernel_block import polynomial_kernel_solution


def order_and_leading(value, variable):
    numerator, denominator = sp.fraction(sp.cancel(value))
    numerator = sp.Poly(numerator, variable)
    denominator = sp.Poly(denominator, variable)
    return (
        numerator.degree() - denominator.degree(),
        sp.cancel(numerator.LC() / denominator.LC()),
    )


def main():
    e, z = sp.symbols("e z", nonzero=True)
    section_variable, _, quotient_action, section, _, _ = construct_section()
    section = section.subs(section_variable, e)
    flag = constant_flag_basis()
    moving = sp.diag(sp.Matrix([[1, 0], [e, 1]]), sp.eye(6))
    frame = section.row_join(kernel_basis() * flag * moving)

    kernel_variable, _, _, numerator, denominator = polynomial_kernel_solution()
    flagged = (
        flag.inv() * numerator.subs(kernel_variable, e) * flag
        / denominator.subs(kernel_variable, e)
    )
    kernel_step = moving.subs(e, e - 2).inv() * flagged * moving
    mode_step = sp.diag(quotient_action, kernel_step)
    output_frame = frame.subs(e, e - 2)

    output_inverse = output_frame.inv(method="DM")
    connections = {
        ray_parameter: output_inverse
        * sp.diag(*[(1 + ray_parameter / e) ** weight
                    for weight in UPPER_COL_J])
        * output_frame
        for ray_parameter in (z, sp.Integer(1))
    }

    def step_entry(row, column, ray_parameter=z):
        connection = connections[ray_parameter]
        return sp.cancel(
            sum(connection[row, middle] * mode_step[middle, column]
                for middle in range(10))
        )

    # These are all entries whose leading order is exactly one.  Higher
    # order strata are checked separately at z=1 below, so H1 is called an
    # order-stratum matrix rather than the coefficient of a full expansion.
    expected_h1 = {
        (1, 0): 5 * z**2 / 2,
        (1, 1): -24 * z**2,
        (2, 4): -2 * z / 3,
        (3, 2): 20 * z**2,
        (3, 3): 12 * z**2,
        (3, 5): 4 * z * (3 * z - 2) / 3,
        (3, 6): 12 * z**2,
        (3, 7): -24 * z**2,
        (3, 8): 2 * z**2,
        (3, 9): 4 * z**2,
        (4, 0): -20 * z,
        (4, 1): 192 * z,
    }
    h1 = sp.zeros(10)
    for position, expected in expected_h1.items():
        order, leading = order_and_leading(step_entry(*position), e)
        assert order == 1 and sp.cancel(leading - expected) == 0
        h1[position] = leading
    spectral_variable = sp.symbols("lambda")
    assert h1.rank() == 3
    assert (h1 * h1).rank() == 2
    expected_charpoly = (
        spectral_variable**8
        * (spectral_variable - 12 * z**2)
        * (spectral_variable + 24 * z**2)
    )
    assert sp.factor(
        h1.charpoly(spectral_variable).as_expr() - expected_charpoly
    ) == 0

    # At one exact nonzero ray, the higher order pieces are nilpotent rank-one
    # strata.  This is a strict specialization statement, not a uniform
    # Birkhoff reduction in z.
    high_strata = {
        3: {(3, 0): sp.Rational(40, 3), (3, 1): -128},
        2: {
            (2, 0): sp.Rational(20, 3),
            (2, 1): -64,
            (5, 0): -10,
            (5, 1): 96,
        },
    }
    high_matrices = {}
    for order_expected, entries in high_strata.items():
        matrix = sp.zeros(10)
        for position, leading_expected in entries.items():
            order, leading = order_and_leading(step_entry(*position, 1), e)
            assert order == order_expected and leading == leading_expected
            matrix[position] = leading
        assert matrix.rank() == 1 and matrix * matrix == sp.zeros(10)
        high_matrices[order_expected] = matrix

    # A nonzero exact specialization proves that every listed rational entry
    # is nonzero.  The resulting directed trees certify that either coordinate
    # 3 or coordinate 9 generates all ten coordinate axes under support
    # closure; no full symbolic support table is retained in memory.
    numeric_output = output_frame.subs(e, 10)
    numeric_mode = mode_step.subs(e, 10)
    numeric_colour = sp.diag(
        *[sp.Rational(11, 10) ** weight for weight in UPPER_COL_J]
    )
    numeric_step = numeric_output.inv() * numeric_colour * numeric_output * numeric_mode
    witness_trees = {
        3: ((0, 3), (1, 3), (2, 3), (4, 3), (5, 3), (7, 3),
            (9, 3), (6, 7), (8, 9)),
        9: ((0, 9), (1, 9), (2, 9), (3, 9), (4, 9), (5, 9),
            (7, 9), (8, 9), (6, 7)),
    }
    for seed, tree in witness_trees.items():
        reached = {seed}
        for target, source in tree:
            assert source in reached and numeric_step[target, source] != 0
            reached.add(target)
        assert reached == set(range(10))

    # Scalar rational gauges cannot absorb an e-factor: for every nonzero
    # rational function r, r(e)/r(e-2) has order zero and limit one.  The
    # displayed gamma factor is recorded only as the exact solution of the
    # scalar graded model.
    gamma_ratio = sp.cancel(
        (24 * z**2) ** -1 * sp.gamma(e / 2) / sp.gamma(e / 2 + 1)
    )
    assert sp.simplify(gamma_ratio - 1 / (12 * z**2 * e)) == 0

    # Exact determinant already obtained from det(colour)*det(mode), without
    # expanding the ten-dimensional step.
    determinant = (
        (e + z) ** 13 * (2 * e - 1) ** 2
        * (e**2 - e + 1) * (2 * e**2 - 2 * e + 1)
        * (3 * e**2 - 3 * e + 2) * (6 * e**2 - 6 * e + 1)
        / (
            e**10 * (e - 2) ** 3 * (2 * e - 3) ** 2
            * (e**2 - 3 * e + 3) * (2 * e**2 - 6 * e + 5)
            * (3 * e**2 - 9 * e + 8) * (6 * e**2 - 18 * e + 13)
        )
    )
    determinant_order, determinant_leading = order_and_leading(determinant, e)
    assert determinant_order == 0 and determinant_leading == 1

    print({
        "joint_ray": "j=e/z, z nonzero",
        "order_three_rank_square": (1, 0),
        "order_two_rank_square": (1, 0),
        "order_one_stratum_rank": h1.rank(),
        "order_one_stratum_square_rank": (h1 * h1).rank(),
        "order_one_nonzero_semisimple_roots": (12 * z**2, -24 * z**2),
        "coordinate_3_forward_closure_dimension": 10,
        "coordinate_9_forward_closure_dimension": 10,
        "determinant_order_and_limit": (determinant_order, determinant_leading),
        "scalar_graded_gamma_ratio": gamma_ratio,
        "full_formal_birkhoff_frame_constructed": False,
        "rational_nondiagonal_frame_constructed": False,
        "sectorial_analytic_frame_with_uniform_bounds_constructed": False,
        "all_B_endpoint_pairing_nonzero_proved": False,
    })


if __name__ == "__main__":
    main()
