"""Exact order-one and third-shear obstruction certificate for Gate E.

The expensive Laurent extraction is recorded in
``t2_joint_third_shear_coeff_cache.pkl``.  This lightweight checker verifies
the extracted sparse A1' and A0', the complete linear homological rank, and
the fixed -1/2 eigenvalue obstruction on its four-dimensional affine space.
"""

from __future__ import annotations

import sympy as sp


def sparse(entries):
    matrix = sp.zeros(10)
    for position, value in entries.items():
        matrix[position] = value
    return matrix


def main() -> None:
    a = sparse({
        (2, 0): sp.Rational(1102, 15), (2, 1): sp.Rational(-10376, 15),
        (2, 4): sp.Rational(-2, 3),
        (3, 0): sp.Rational(-51727, 135), (3, 1): sp.Rational(163768, 45),
        (3, 2): -20, (3, 3): -12, (3, 4): sp.Rational(22, 9),
        (3, 5): sp.Rational(-4, 3), (3, 6): -12, (3, 7): 24,
        (3, 8): -2, (3, 9): -4,
        (4, 0): 61, (4, 1): -576,
        (5, 0): sp.Rational(-23, 3), (5, 1): 72,
    })
    c = sparse({
        (1, 0): sp.Rational(7, 6), (1, 1): -11,
        (2, 0): sp.Rational(9703979, 2700), (2, 1): sp.Rational(-7697504, 225),
        (2, 2): 229, (2, 3): sp.Rational(687, 5), (2, 4): sp.Rational(-101, 9),
        (2, 5): sp.Rational(239, 15), (2, 6): sp.Rational(677, 5),
        (2, 7): sp.Rational(-1374, 5), (2, 8): sp.Rational(667, 30),
        (2, 9): sp.Rational(229, 5),
        (3, 0): sp.Rational(1811617, 1620), (3, 1): sp.Rational(-1427972, 135),
        (3, 2): 29, (3, 3): 14, (3, 4): sp.Rational(-133, 18),
        (3, 5): sp.Rational(-11, 3), (3, 6): sp.Rational(97, 3),
        (3, 7): -54, (3, 8): sp.Rational(149, 18), (3, 9): 11,
        (4, 0): sp.Rational(43436, 15), (4, 1): sp.Rational(-137784, 5),
        (4, 2): 180, (4, 3): 108, (4, 4): -10, (4, 5): 12,
        (4, 6): 108, (4, 7): -216, (4, 8): 18, (4, 9): 36,
        (5, 0): sp.Rational(-15547, 60), (5, 1): sp.Rational(12332, 5),
        (5, 2): -15, (5, 3): -9, (5, 4): sp.Rational(-1, 2),
        (5, 5): -2, (5, 6): -9, (5, 7): 18,
        (5, 8): sp.Rational(-3, 2), (5, 9): -3,
        (6, 6): 1, (7, 6): -1, (7, 7): 1,
        (8, 8): 1, (9, 8): 1, (9, 9): 1,
    })
    assert a.rank() == 4
    assert sp.factor(a.charpoly().as_expr()) == sp.Symbol("lambda")**9 * (sp.Symbol("lambda") + 12)
    assert c.rank() == 9

    variables = sp.symbols("y0:100")
    y = sp.Matrix(10, 10, variables)
    equations = list(a * y - y * a) + list(a + c * y - y * c + 2 * y * a)
    coefficient, rhs = sp.linear_eq_to_matrix(equations, variables)
    rank = coefficient.to_DM().rank()
    augmented_rank = coefficient.row_join(rhs).to_DM().rank()
    assert (rank, augmented_rank) == (96, 96)

    y0 = sparse({
        (0, 0): sp.Rational(-1, 2), (1, 1): sp.Rational(-1, 2),
        (2, 2): sp.Rational(-1, 2), (2, 8): sp.Rational(-2, 21),
        (3, 3): sp.Rational(-1, 2), (3, 8): sp.Rational(341, 1764),
        (3, 9): sp.Rational(1, 14), (4, 4): sp.Rational(-1, 2),
        (5, 5): sp.Rational(-1, 2), (6, 6): sp.Rational(-1, 2),
        (6, 8): sp.Rational(-5, 42), (7, 7): sp.Rational(-1, 2),
        (7, 8): sp.Rational(-1, 1764), (7, 9): sp.Rational(5, 42),
    })
    directions = (
        sparse({(3, 6): sp.Rational(1, 7), (7, 6): sp.Rational(5, 21), (9, 6): 1}),
        sparse({
            (2, 6): sp.Rational(4, 21), (3, 6): sp.Rational(-341, 882),
            (3, 7): sp.Rational(1, 7), (6, 6): sp.Rational(5, 21),
            (7, 6): sp.Rational(1, 882), (7, 7): sp.Rational(5, 21),
            (8, 6): -1, (9, 7): 1,
        }),
        sparse({(3, 8): sp.Rational(1, 7), (7, 8): sp.Rational(5, 21), (9, 8): 1}),
        sparse({
            (2, 8): sp.Rational(-4, 21), (3, 8): sp.Rational(341, 882),
            (3, 9): sp.Rational(1, 7), (6, 8): sp.Rational(-5, 21),
            (7, 8): sp.Rational(-1, 882), (7, 9): sp.Rational(5, 21),
            (8, 8): 1, (9, 9): 1,
        }),
    )
    vector = lambda matrix: sp.Matrix(100, 1, list(matrix))
    assert coefficient * vector(y0) == rhs
    assert all(coefficient * vector(direction) == sp.zeros(200, 1) for direction in directions)
    assert sp.Matrix.hstack(*(vector(direction) for direction in directions)).rank() == 4

    parameters = sp.symbols("t0:4")
    family = y0 + sum((p * d for p, d in zip(parameters, directions)), sp.zeros(10))
    assert family[0, 0] == sp.Rational(-1, 2)
    assert all(family[0, j] == 0 for j in range(1, 10))
    assert (family * family)[0, 0] == sp.Rational(1, 4)
    assert sp.factor((sp.eye(10) + 2 * family).det()) == 0
    assert sp.factor((sp.eye(10) + (4 - 2) * family).det()) == 0

    print({
        "rank_A1_prime": a.rank(),
        "charpoly_A1_prime": sp.factor(a.charpoly().as_expr()),
        "rank_A0_prime": c.rank(),
        "third_linear_homological_ranks": (rank, augmented_rank),
        "third_linear_affine_dimension": 4,
        "fixed_eigenvalue_on_affine_family": sp.Rational(-1, 2),
        "Y_square_zero_possible": False,
        "right_gauge_singular_at_e": 2,
        "shifted_left_gauge_singular_at_e": 4,
        "usable_exact_third_shear_in_linear_family": False,
        "general_nonlinear_third_shear_excluded": False,
        "sectorial_or_weighted_metric_claim": False,
    })


if __name__ == "__main__":
    main()
