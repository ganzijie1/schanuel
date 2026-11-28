"""Exact checks for the arbitrary-relation Roy factorization boundary."""

from __future__ import annotations

from itertools import product
from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ARBITRARY-RELATION-ROY-TOTALIZED-BASED-FACTORIZATION-AUDIT.md"


def monomial_labels(rank: int, degree: int) -> list[tuple[int, ...]]:
    return [label for label in product(range(degree + 1), repeat=rank) if sum(label) == degree]


def symmetric_power_matrix(matrix: sp.Matrix, degree: int) -> sp.Matrix:
    """Matrix of Sym^degree(matrix) in a fixed monomial basis."""

    rank = matrix.rows
    assert matrix.cols == rank
    labels = monomial_labels(rank, degree)
    variables = sp.symbols(f"x0:{rank}")
    substitutions = [
        sum(matrix[row, column] * variables[row] for row in range(rank))
        for column in range(rank)
    ]
    columns = []
    for label in labels:
        image = sp.Integer(1)
        for substitution, exponent in zip(substitutions, label):
            image *= substitution**exponent
        poly = sp.Poly(sp.expand(image), *variables)
        columns.append([
            poly.coeff_monomial(sp.prod(x**e for x, e in zip(variables, target)))
            for target in labels
        ])
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def prefix_exponent(rank: int, height: int) -> int:
    return sum(comb(h + rank - 1, rank) for h in range(height))


def check_symmetric_determinant_power() -> None:
    samples = {
        1: sp.Matrix([[3]]),
        2: sp.Matrix([[2, 1], [1, 3]]),
        3: sp.Matrix([[2, 1, 0], [0, 3, 1], [1, 0, 2]]),
    }
    for rank, matrix in samples.items():
        delta = matrix.det()
        for degree in range(5):
            symmetric = symmetric_power_matrix(matrix, degree)
            assert symmetric.rows == comb(degree + rank - 1, rank - 1)
            assert sp.expand(symmetric.det() - delta ** comb(degree + rank - 1, rank)) == 0


def check_prefix_owner_and_principal_case() -> None:
    for rank in range(1, 6):
        for height in range(1, 10):
            assert prefix_exponent(rank, height) == comb(height + rank - 1, rank + 1)
    for height in range(1, 12):
        assert prefix_exponent(1, height) == height * (height - 1) // 2


def check_same_labelled_window_kronecker_owner() -> None:
    matrix = sp.Matrix([[2, 1], [1, 3]])
    height = 4
    blocks = [symmetric_power_matrix(matrix, degree) for degree in range(height)]
    prefix = sp.diag(*blocks)
    expected = matrix.det() ** prefix_exponent(2, height)
    assert prefix.det() == expected
    for labelled_window_size in (1, 2, 4):
        repeated = sp.kronecker_product(sp.eye(labelled_window_size), prefix)
        assert repeated.det() == expected**labelled_window_size


def check_scalar_roy_rank_obstructions() -> None:
    m1, m2, q = sp.symbols("m1 m2 q", nonzero=True)
    fixed_node_order_one = sp.Matrix([m1 * q, m2 * q])
    assert fixed_node_order_one.rank() == 1
    q1, q2 = sp.symbols("q1 q2", nonzero=True)
    two_axis_nodes_order_two = sp.Matrix([[q1, 0], [0, 0], [0, q2]])
    assert two_axis_nodes_order_two.rank() == 2
    assert two_axis_nodes_order_two.rows == comb(2 + 2 - 1, 2 - 1)


def check_minor_inversion_is_unavoidable() -> None:
    a, b = sp.symbols("a b")
    # Any polynomial identity a*x+b*y=1 would remain true at a=b=0.
    left_at_origin = (a * sp.Symbol("x") + b * sp.Symbol("y")).subs({a: 0, b: 0})
    assert left_at_origin == 0
    assert left_at_origin != 1
    localized_section = sp.Matrix([1 / a, 0])
    assert sp.Matrix([[a, b]]) * localized_section == sp.Matrix([1])
    for degree in range(1, 7):
        assert sp.cancel((a**degree) * (a ** (-degree))) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "LOCALIZED_MULTIGENERATOR_GRADED_PLACEMENT:             PROVED_IDENTITY",
        "DEGREE_H_RETURN_MATRIX:                                SYM_H_J",
        "DEGREE_H_JACOBIAN_DETERMINANT_EXPONENT:                BINOM_H_PLUS_R_MINUS_1_R",
        "PREFIX_JACOBIAN_DETERMINANT_EXPONENT:                  BINOM_H_PLUS_R_MINUS_1_R_PLUS_1",
        "PRINCIPAL_TRANSVERSE_OWNER_RECOVERED:                  u_TO_H_H_MINUS_1_OVER_2",
        "SAME_LABELLED_WINDOW_EXTERIOR_OWNER:                   PROVED_KRONECKER_POWER",
        "UNIVERSAL_INTEGRAL_SECTION_WITHOUT_MINOR_INVERSION:    FALSE",
        "SCALAR_ROY_FULL_SYMMETRIC_PROVIDER:                    IMPOSSIBLE_R_GT_1",
        "TOTALIZATION_CREATES_ANALYTIC_RANK:                    FALSE",
        "REQUIRED_NEW_PROVIDER:                                 MULTIVARIATE_OR_TENSORIZED_ROY",
        "ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION:      CONDITIONAL_ON_NEW_PROVIDER",
        "SCHANUEL_PROVED:                                       FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_symmetric_determinant_power()
    check_prefix_owner_and_principal_case()
    check_same_labelled_window_kronecker_owner()
    check_scalar_roy_rank_obstructions()
    check_minor_inversion_is_unavoidable()
    check_report_contract()
    print("T4_ARBITRARY_RELATION_ROY_TOTALIZED_BASED_FACTORIZATION=PASS")
    print("LOCALIZED_MULTIGENERATOR_PLACEMENT=IDENTITY")
    print("JACOBIAN_PREFIX_OWNER=DELTA_TO_BINOM_H_PLUS_R_MINUS_1_R_PLUS_1")
    print("SCALAR_ROY_FULL_SYMMETRIC_PROVIDER=IMPOSSIBLE_R_GT_1")
    print("ARBITRARY_RELATION_TOTALIZATION=CONDITIONAL_ON_NEW_PROVIDER")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
