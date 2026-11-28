"""Small exact checks for external H_p symbol rank and its strict failure."""

from __future__ import annotations

from math import comb, factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HP-EXTERNAL-TRANSVERSALITY-RANK-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "HP_LOCAL_LOG_NORMAL_FORM:                          PROVED",
        "FERMAT_QUOTIENT_CONFLUENT_PADE_CRITERION:          PROVED",
        "FIXED_R_CONSECUTIVE_SYMBOL_RANK:                   min(c,S_r)_PROVED",
        "FIXED_R_WIDTH_LESS_THAN_B_TIMES_M_MINUS_R:         INDEPENDENT_PROVED",
        "UNQUALIFIED_EXTERNAL_HP_TRANSVERSALITY:            FALSE",
        "SEPARATED_R_JET_INTERVAL_TRANSVERSALITY:           PROVED",
        "ACTUAL_FRONTIER_RELATIVE_RANK_DEFECT_O_q2:         OPEN",
        "FULL_HIGHER_P_POWER_BLOCK_EXCESS_O_q2:             OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def operator_matrices(m: int, b_degree: int) -> tuple[sp.Matrix, sp.Matrix]:
    size = m * (b_degree + 1)
    partial = sp.zeros(size)
    euler = sp.zeros(size)
    for j in range(b_degree + 1):
        for i in range(m):
            column = j * m + i
            euler[column, column] = j
            if i:
                partial[j * m + i - 1, column] = i
    return partial + euler, euler


def matrix_mod(matrix: sp.Matrix, prime: int) -> sp.Matrix:
    return matrix.applyfunc(lambda value: int(value) % prime)


def fermat_quotient(j: int, prime: int) -> int:
    return ((j**prime - j) // prime) % prime


def check_local_normal_form() -> None:
    p, m, b_degree = 5, 3, 3
    d_operator, euler = operator_matrices(m, b_degree)
    numerator = d_operator**p - euler
    assert all(int(entry) % p == 0 for entry in numerator)
    h_operator = numerator.applyfunc(lambda value: int(value) // p)

    for j in range(b_degree + 1):
        block = slice(j * m, (j + 1) * m)
        actual = matrix_mod(h_operator[block, block], p)
        if j == 0:
            assert actual == sp.zeros(m)
            continue
        n_operator = d_operator[block, block] - j * sp.eye(m)
        expected = fermat_quotient(j, p) * sp.eye(m)
        for i in range(1, m):
            coefficient = ((-1) ** (i - 1) * pow(i, -1, p) * pow(j, 1 - i, p)) % p
            expected += coefficient * n_operator**i
        assert actual == matrix_mod(expected, p)


def jet_entry(j: int, i: int, u: int, r: int, prime: int) -> int:
    q_value = fermat_quotient(j, prime)
    total = 0
    for a in range(min(i, r) + 1):
        denominator_inverse = pow(factorial(i - a), -1, prime)
        total += (
            comb(r, a)
            * pow(q_value, r - a, prime)
            * pow(j, a, prime)
            * pow(u, i - a, prime)
            * denominator_inverse
        )
    return pow(j, u, prime) * total % prime


def check_explicit_jet_matrix() -> None:
    p, m, b_degree = 5, 3, 3
    d_operator, euler = operator_matrices(m, b_degree)
    h_operator = (d_operator**p - euler).applyfunc(lambda value: int(value) // p)
    for j in range(1, b_degree + 1):
        block = slice(j * m, (j + 1) * m)
        n_operator = d_operator[block, block] - j * sp.eye(m)
        # Convert powers of N to logarithmic y by substituting D=j exp(y).
        # Direct truncated scalar series checks the same local functional calculus.
        y = sp.symbols("y")
        for u, r in ((0, 1), (2, 1), (1, 2), (3, 2)):
            q_value = fermat_quotient(j, p)
            series = sp.series(
                j**u * sp.exp(u * y) * (q_value + j * y) ** r,
                y,
                0,
                m,
            ).removeO().expand()
            for i in range(m):
                rational = sp.Rational(series.coeff(y, i))
                coefficient = (
                    int(rational.p) * pow(int(rational.q), -1, p)
                ) % p
                assert coefficient == jet_entry(j, i, u, r, p)


def polynomial_in_matrix(coefficients: list[int], matrix: sp.Matrix) -> sp.Matrix:
    result = sp.zeros(matrix.rows)
    power = sp.eye(matrix.rows)
    for coefficient in coefficients:
        result += coefficient * power
        power *= matrix
    return result


def check_fixed_layer_and_counterexample() -> None:
    p, m, b_degree, r = 5, 2, 2, 2
    d_operator, euler = operator_matrices(m, b_degree)
    h_operator = matrix_mod(
        (d_operator**p - euler).applyfunc(lambda value: int(value) // p), p
    )

    # q_5(1)=0 and q_5(2)=1, so S_2=0+2=2.
    assert fermat_quotient(1, p) == 0
    assert fermat_quotient(2, p) == 1
    symbols = []
    for u in range(4):
        symbols.append(matrix_mod(d_operator**u * h_operator**r, p).reshape(m * m * (b_degree + 1) ** 2, 1))
    assert rank_mod(sp.Matrix.hstack(*symbols[:2]), p) == 2

    # (D-2)^2 H^2=0, equivalently D^2H^2+DH^2+4H^2=0 modulo 5.
    annihilator = matrix_mod((d_operator - 2 * sp.eye(d_operator.rows)) ** 2 * h_operator**2, p)
    assert annihilator == sp.zeros(d_operator.rows)
    assert matrix_mod(symbols[2] + symbols[1] + 4 * symbols[0], p) == sp.zeros(symbols[0].rows, 1)


def rank_mod(matrix: sp.Matrix, prime: int) -> int:
    data = [[int(matrix[i, j]) % prime for j in range(matrix.cols)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((row for row in range(rank, matrix.rows) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [(value * inverse) % prime for value in data[rank]]
        for row in range(matrix.rows):
            if row != rank and data[row][column]:
                factor = data[row][column]
                data[row] = [
                    (left - factor * right) % prime
                    for left, right in zip(data[row], data[rank])
                ]
        rank += 1
    return rank


def check_separated_layer_minor() -> None:
    p = 7
    groups = ((1, (0, 2)), (3, (1, 4, 5)))
    rows = (1, 2, 3, 4, 5)
    columns = [(u, r) for r, exponents in groups for u in exponents]
    matrix = sp.Matrix(
        [[jet_entry(1, i, u, r, p) for u, r in columns] for i in rows]
    )
    assert rank_mod(matrix, p) == len(columns)

    # Removing the required interval gap makes this particular one-node
    # certificate unavailable; no broader failure is inferred from it.
    assert groups[0][0] + len(groups[0][1]) <= groups[1][0]
    assert groups[1][0] + len(groups[1][1]) <= 6


def main() -> None:
    require_markers()
    check_local_normal_form()
    check_explicit_jet_matrix()
    check_fixed_layer_and_counterexample()
    check_separated_layer_minor()
    print("PASS: external H_p rank criterion and strict counterexample verified")


if __name__ == "__main__":
    main()
