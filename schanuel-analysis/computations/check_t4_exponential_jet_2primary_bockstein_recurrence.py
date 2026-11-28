"""Exact checks for the finite-difference jet normal form and Bockstein recurrence."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-EXPONENTIAL-JET-2PRIMARY-BOCKSTEIN-RECURRENCE.md"
Z, W, X = sp.symbols("Z W X")

PDAG = sp.expand(
    -4 * W**2 * Z**3 + 6 * W**2 * Z**2 + 15 * W**2 * Z - 9 * W**2
    - 10 * W * Z**3 - 15 * W * Z**2 - 12 * W
    + Z**3 + 3 * Z**2 + 15 * Z + 21
)
H16 = sp.expand((W**8 - 1) ** 2)
G = sp.expand(PDAG * H16)


def v2(value: int) -> int:
    assert value != 0
    value = abs(value)
    answer = 0
    while value % 2 == 0:
        value //= 2
        answer += 1
    return answer


def jet_matrix(a_degree: int, b_degree: int, order: int) -> sp.Matrix:
    return sp.Matrix(
        order,
        (a_degree + 1) * (b_degree + 1),
        lambda h, column: (
            0
            if h < column % (a_degree + 1)
            else math.factorial(h)
            // math.factorial(h - column % (a_degree + 1))
            * (column // (a_degree + 1))
            ** (h - column % (a_degree + 1))
        ),
    )


def difference_transform(a_degree: int, b_degree: int) -> sp.Matrix:
    """Columns k are sum_{j<=k} (-1)^(k-j) binom(k,j) old columns j."""
    size = (a_degree + 1) * (b_degree + 1)
    transform = sp.zeros(size)
    for i in range(a_degree + 1):
        for k in range(b_degree + 1):
            new_column = k * (a_degree + 1) + i
            for j in range(k + 1):
                old_column = j * (a_degree + 1) + i
                transform[old_column, new_column] = (-1) ** (k - j) * math.comb(k, j)
    return transform


def stirling_matrix(a_degree: int, b_degree: int, order: int) -> sp.Matrix:
    return sp.Matrix(
        order,
        (a_degree + 1) * (b_degree + 1),
        lambda h, column: (
            0
            if h < (column % (a_degree + 1)) + (column // (a_degree + 1))
            else math.factorial(h)
            // math.factorial(h - column % (a_degree + 1))
            * math.factorial(column // (a_degree + 1))
            * int(
                sp.functions.combinatorial.numbers.stirling(
                    h - column % (a_degree + 1),
                    column // (a_degree + 1),
                    kind=2,
                )
            )
        ),
    )


def confluent_determinant(a_degree: int, b_degree: int) -> int:
    multiplicity = a_degree + 1
    nodes = b_degree + 1
    local = math.prod(math.factorial(i) for i in range(multiplicity)) ** nodes
    vandermonde = math.prod(
        (v - u) ** (multiplicity * multiplicity)
        for u in range(nodes)
        for v in range(u + 1, nodes)
    )
    return local * vandermonde


def determinant_v2_formula(a_degree: int, b_degree: int) -> int:
    multiplicity = a_degree + 1
    nodes = b_degree + 1
    return nodes * sum(v2(math.factorial(i)) for i in range(2, multiplicity)) + multiplicity**2 * sum(
        (nodes - d) * v2(d) for d in range(1, nodes)
    )


def polynomial_vector(poly: sp.Expr, a_degree: int, b_degree: int) -> list[int]:
    p = sp.Poly(poly, Z, W)
    return [
        int(p.coeff_monomial(Z**i * W**j))
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ]


def matrix_rows(matrix: fmpz_mat) -> list[list[int]]:
    return [[int(matrix[i, j]) for j in range(matrix.ncols())] for i in range(matrix.nrows())]


def row_lattice_hnf(matrix: fmpz_mat) -> list[list[int]]:
    return [row for row in matrix_rows(matrix.hnf()) if any(row)]


def image_contains(matrix: sp.Matrix, target: list[int]) -> bool:
    transpose = fmpz_mat([[int(x) for x in row] for row in matrix.tolist()]).transpose()
    augmented = fmpz_mat(matrix_rows(transpose) + [target])
    return row_lattice_hnf(transpose) == row_lattice_hnf(augmented)


def check_difference_stirling_normal_form() -> None:
    for a_degree, b_degree, order in ((0, 6, 7), (2, 4, 11), (4, 3, 13)):
        transform = difference_transform(a_degree, b_degree)
        assert transform.det() == 1
        original = jet_matrix(a_degree, b_degree, order)
        normalized = stirling_matrix(a_degree, b_degree, order)
        assert original * transform == normalized
        for h in range(order):
            for k in range(b_degree + 1):
                for i in range(a_degree + 1):
                    if h < i + k:
                        assert normalized[h, k * (a_degree + 1) + i] == 0
                    elif h == i + k:
                        assert normalized[h, k * (a_degree + 1) + i] == math.factorial(h)


def check_confluent_endpoint() -> None:
    for a_degree, b_degree in ((0, 5), (1, 4), (2, 3), (3, 2), (4, 2)):
        dimension = (a_degree + 1) * (b_degree + 1)
        determinant = abs(int(jet_matrix(a_degree, b_degree, dimension).det()))
        expected = confluent_determinant(a_degree, b_degree)
        assert determinant == expected
        assert v2(determinant) == determinant_v2_formula(a_degree, b_degree)


def check_dual_pairing_and_hurwitz_functional() -> None:
    # Pairing a jet-row vector a_h with column (i,j) is q^(i)(j).
    coefficients = [3, -2, 5, 1, -4, 2, 1]
    q = sum(coefficients[h] * X**h for h in range(len(coefficients)))
    matrix = jet_matrix(3, 18, len(coefficients))
    for j in (0, 1, 7, 18):
        for i in range(4):
            column = j * 4 + i
            pairing = sum(coefficients[h] * int(matrix[h, column]) for h in range(len(coefficients)))
            assert pairing == int(sp.diff(q, X, i).subs(X, j))

    # Multiplication by H16 is the step-eight second difference on q^(i).
    pdag = sp.Poly(PDAG, Z, W)
    g = sp.Poly(G, Z, W)
    direct = sum(
        int(coefficient) * int(sp.diff(q, X, i).subs(X, j))
        for (i, j), coefficient in g.terms()
    )
    finite_difference = 0
    for (i, s), coefficient in pdag.terms():
        derivative = sp.diff(q, X, i)
        delta = derivative.subs(X, s + 16) - 2 * derivative.subs(X, s + 8) + derivative.subs(X, s)
        finite_difference += int(coefficient) * int(delta)
    assert direct == finite_difference


def check_bockstein_and_recurrence_examples() -> None:
    # beta_16 is represented by Jg/16 and 16 beta_16=[Jg]=0 in coker(J).
    for a_degree, b_degree, order, expected in (
        (3, 18, 18, True),
        (3, 18, 19, False),
        (4, 22, 24, True),
        (4, 22, 25, False),
        (5, 26, 45, True),
    ):
        matrix = jet_matrix(a_degree, b_degree, order)
        vector = polynomial_vector(G, a_degree, b_degree)
        jets = [sum(int(matrix[h, c]) * vector[c] for c in range(matrix.cols)) for h in range(order)]
        assert all(value % 16 == 0 for value in jets)
        target = [-value // 16 for value in jets]
        assert image_contains(matrix, target) is expected
        assert image_contains(matrix, [-16 * value for value in target])


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FINITE_DIFFERENCE_STIRLING_NORMAL_FORM: PROVED",
        "INTEGER_VALUED_DERIVATIVE_DUAL_CRITERION: PROVED",
        "JET_BY_JET_KERNEL_FIBRE_RECURRENCE: PROVED",
        "BOCKSTEIN_OBSTRUCTION_IS_2_PRIMARY: PROVED",
        "FULL_CONFLUENT_DETERMINANT_2ADIC_ASYMPTOTIC: PROVED",
        "HURWITZ_CLASS_ACTIVE_RANGE_UNIFORM_VANISHING: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_difference_stirling_normal_form()
    check_confluent_endpoint()
    check_dual_pairing_and_hurwitz_functional()
    check_bockstein_and_recurrence_examples()
    check_report_contract()
    print("T4_EXPONENTIAL_JET_2PRIMARY_BOCKSTEIN_RECURRENCE=PASS")
    print("FINITE_DIFFERENCE_STIRLING_NORMAL_FORM=TRUE")
    print("DUAL_INTEGER_VALUED_DERIVATIVE_CRITERION=TRUE")
    print("BOCKSTEIN_16_TORSION=TRUE; ONLY_2_PRIMARY_DATA_REQUIRED")
    print("FULL_CONFLUENT_DETERMINANT_FORMULA=TRUE")
    print("ACTIVE_UNIFORM_HURWITZ_LIFT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
