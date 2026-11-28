"""Exact low-memory audit of other quadratic-gauge inverse-order strata."""

from __future__ import annotations

import pickle
from pathlib import Path

import sympy as sp


CACHE = Path(__file__).with_name("t2_joint_third_shear_coeff_cache.pkl")


def order_at_infinity(value: sp.Expr, variable: sp.Symbol) -> int:
    numerator, denominator = sp.fraction(sp.cancel(value))
    if numerator == 0:
        return -10**9
    return sp.degree(numerator, variable) - sp.degree(denominator, variable)


def inverse_order(matrix: sp.Matrix, variable: sp.Symbol) -> int:
    inverse = matrix.inv(method="DM")
    return max(order_at_infinity(entry, variable) for entry in inverse)


def main() -> None:
    with CACHE.open("rb") as source:
        data = pickle.load(source)
    a, c, d = (data[key] for key in ("A1p", "A0p", "Am1p"))
    candidate_y1, candidate_y2 = (
        data["Y1quad"], data["Y2quad"]
    )

    # The two highest necessary equations form the 140-dimensional linear
    # family AY2=0, A^2Y1+ACY2=0.
    variables = sp.symbols("x0:200")
    symbolic_y1 = sp.Matrix(10, 10, variables[:100])
    symbolic_y2 = sp.Matrix(10, 10, variables[100:])
    top_matrix, top_rhs = sp.linear_eq_to_matrix(
        list(a * symbolic_y2)
        + list(a * a * symbolic_y1 + a * c * symbolic_y2),
        variables,
    )
    assert all(entry == 0 for entry in top_rhs)
    assert top_matrix.to_DM().rank() == 60
    top_basis = top_matrix.nullspace()
    assert len(top_basis) == 140

    # A deterministic rational point in the top family.  The coefficient
    # recipe is stated explicitly so the witness does not depend on a PRNG.
    witness_vector = sum(
        (
            (((37 * index * index + 17 * index + 11) % 13) - 6)
            * basis_vector
            for index, basis_vector in enumerate(top_basis)
        ),
        sp.zeros(200, 1),
    )
    order_zero_y1 = sp.Matrix(10, 10, list(witness_vector[:100, 0]))
    order_zero_y2 = sp.Matrix(10, 10, list(witness_vector[100:, 0]))
    assert order_zero_y2.rank() == 6
    assert a * order_zero_y2 == sp.zeros(10)
    assert (
        a * a * order_zero_y1 + a * c * order_zero_y2 == sp.zeros(10)
    )

    e = sp.symbols("e")
    order_zero_gauge = (
        sp.eye(10) + e * order_zero_y1 + e**2 * order_zero_y2
    )
    order_zero_determinant = sp.Poly(
        order_zero_gauge.det(method="domain-ge"), e
    )
    assert order_zero_determinant.degree() == 14
    assert inverse_order(order_zero_gauge, e) == 0

    # Since rank(Y2)=dim ker(A)=6, the second exact layer is soluble.  The
    # third layer is a 20-by-20 block image condition, independent by target
    # column.  It fails by exactly one rank at this point.
    second_rhs = a * order_zero_y1 + c * order_zero_y2
    assert order_zero_y2.row_join(second_rhs).rank() == 6

    def third_layer_blocks(
        y1: sp.Matrix, y2: sp.Matrix
    ) -> tuple[sp.Matrix, sp.Matrix]:
        coefficient = y2.row_join(sp.zeros(10)).col_join(
            (y1 - 4 * y2).row_join(y2)
        )
        rhs = (a * y1 + c * y2).col_join(a + c * y1 + d * y2)
        return coefficient, rhs

    order_zero_coefficient, order_zero_rhs = third_layer_blocks(
        order_zero_y1, order_zero_y2
    )
    assert order_zero_coefficient.rank() == 14
    assert order_zero_coefficient.row_join(order_zero_rhs).rank() == 16

    candidate_coefficient, candidate_rhs = third_layer_blocks(
        candidate_y1, candidate_y2
    )
    assert candidate_coefficient.rank() == 13
    assert candidate_coefficient.row_join(candidate_rhs).rank() == 13

    # A global no-go on the complete affine line joining the known order-one
    # three-layer point to the order-zero top-family point.  Every soluble
    # third layer makes both recorded 15-minors vanish.  Their gcd is t^6,
    # so the only common zero, even over an algebraic closure, is t=0.
    t = sp.symbols("t")
    line_y1 = candidate_y1 + t * (order_zero_y1 - candidate_y1)
    line_y2 = candidate_y2 + t * (order_zero_y2 - candidate_y2)
    line_coefficient, line_rhs = third_layer_blocks(line_y1, line_y2)
    line_augmented = line_coefficient.row_join(line_rhs)
    rows = [2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18]
    first_columns = list(range(14)) + [20]
    second_columns = list(range(13)) + [14, 20]
    first_minor = sp.Poly(
        line_augmented.extract(rows, first_columns).det(method="domain-ge"),
        t,
    )
    second_minor = sp.Poly(
        line_augmented.extract(rows, second_columns).det(method="domain-ge"),
        t,
    )
    minor_gcd = sp.gcd(first_minor, second_minor).monic()
    assert minor_gcd.as_expr() == t**6

    # Integer bases in ker(A) intersect ker(AC) give explicit witnesses in
    # every lower rank.  With Y1=0 they automatically satisfy both top
    # equations.  Each gauge is globally real-invertible and has inverse
    # order two, but each selected point fails the second exact layer.
    common_kernel_vectors = [
        sp.Matrix([0, 0, 38, -69, 0, 51, 0, 0, 0, 0]),
        sp.Matrix([0, 0, -54, 73, 0, 0, 17, 0, 0, 0]),
        sp.Matrix([0, 0, 84, -106, 0, 0, 0, 17, 0, 0]),
        sp.Matrix([0, 0, -96, 143, 0, 0, 0, 0, 102, 0]),
        sp.Matrix([0, 0, -60, 83, 0, 0, 0, 0, 0, 51]),
    ]
    common_kernel = sp.Matrix.hstack(*common_kernel_vectors)
    assert common_kernel.rank() == 5
    assert a * common_kernel == sp.zeros(10, 5)
    assert a * c * common_kernel == sp.zeros(10, 5)

    expected_second_augmented_ranks = {1: 2, 2: 4, 3: 4, 4: 6, 5: 6}
    expected_determinants = {
        1: sp.Integer(1),
        2: sp.Integer(1),
        3: 84 * e**2 + 1,
        4: 1836 * e**4 + 227 * e**2 + 1,
        5: 1836 * e**4 + 227 * e**2 + 1,
    }
    lower_rank_results: dict[int, dict[str, object]] = {}
    for rank in range(1, 6):
        selector = sp.zeros(rank, 10)
        for index in range(rank):
            selector[index, index] = 1
        lower_y2 = common_kernel[:, :rank] * selector
        lower_gauge = sp.eye(10) + e**2 * lower_y2
        lower_second_rhs = c * lower_y2
        augmented_rank = lower_y2.row_join(lower_second_rhs).rank()

        assert lower_y2.rank() == rank
        assert a * lower_y2 == sp.zeros(10)
        assert a * c * lower_y2 == sp.zeros(10)
        assert sp.factor(lower_gauge.det()) == expected_determinants[rank]
        assert inverse_order(lower_gauge, e) == 2
        assert augmented_rank == expected_second_augmented_ranks[rank]
        assert augmented_rank > rank
        lower_rank_results[rank] = {
            "inverse_order": 2,
            "determinant": str(expected_determinants[rank]),
            "second_layer_ranks": (rank, augmented_rank),
            "reaches_third_layer": False,
        }

    # The first witness is the especially transparent square-zero case.
    rank_one_y2 = common_kernel[:, :1] * sp.eye(1, 10)
    assert rank_one_y2**2 == sp.zeros(10)
    assert (sp.eye(10) + e**2 * rank_one_y2).inv() == (
        sp.eye(10) - e**2 * rank_one_y2
    )

    print({
        "highest_layer_rank_nullity": (60, 140),
        "rank_y2_upper_bound": 6,
        "order_zero_top_witness": {
            "ranks_y1_y2": (order_zero_y1.rank(), order_zero_y2.rank()),
            "determinant_degree": order_zero_determinant.degree(),
            "inverse_order": 0,
            "second_layer_solvable": True,
            "third_layer_common_image_ranks": (14, 16),
        },
        "known_order_one_candidate_third_layer_ranks": (13, 13),
        "joining_line_third_layer_minor_gcd": "t^6",
        "joining_line_only_three_layer_point": "t=0",
        "order_two_lower_rank_top_witnesses": lower_rank_results,
        "rank_one_witness_square_zero": True,
        "full_140_dimensional_family_classified": False,
        "gate_e_closed": False,
    })


if __name__ == "__main__":
    main()
