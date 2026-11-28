"""Exact finite RE-1--RE-5 proxy for a varying-(q,T) edge pair."""

from __future__ import annotations

from math import gcd, lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_fixed_q_prequotient_transfer_obstruction import rank_mod_prime
from check_t4_global_bridge_annihilator_criterion import p_smith_exponents
from check_t4_global_zerowindow_bridge_multifamily import (
    family_data,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-VARYING-QT-RATIONAL-EDGE-CORRESPONDENCE-AUDIT.md"


def layer(q: int, T: int, B: int):
    return global_sum_basis(hasse_basis(q, B, T + 1).inv(), T + 1)


def identity(size: int) -> fmpq_mat:
    return fmpq_mat(
        [[1 if row == column else 0 for column in range(size)] for row in range(size)]
    )


def lattice_coordinates(target, linear_map: fmpq_mat, source) -> fmpq_mat:
    return (
        target[0]
        * fmpq_mat(target[1].transpose()).solve(
            linear_map * fmpq_mat(source[1].transpose()) / source[0]
        )
    )


def edge_matrix(upper, lower, size: int) -> fmpz_mat:
    return integral_matrix(lattice_coordinates(upper, identity(size), lower))


def falling_matrix(size: int) -> fmpz_mat:
    polynomials = [[1]]
    for order in range(1, size):
        previous = polynomials[-1]
        current = [0] * (order + 1)
        for degree, coefficient in enumerate(previous):
            current[degree] -= (order - 1) * coefficient
            current[degree + 1] += coefficient
        polynomials.append(current)
    return fmpz_mat(
        [
            [
                polynomials[column][row]
                if row < len(polynomials[column])
                else 0
                for column in range(size)
            ]
            for row in range(size)
        ]
    )


def newton_offset(target_size: int, source_size: int, offset: int) -> fmpq_mat:
    shift = fmpz_mat(
        [
            [
                1 if row == column + offset else 0
                for column in range(source_size)
            ]
            for row in range(target_size)
        ]
    )
    return (
        fmpq_mat(falling_matrix(target_size))
        * fmpq_mat(shift)
        * fmpq_mat(falling_matrix(source_size)).inv()
    )


def matrix_denominator(matrix) -> int:
    denominator = 1
    for row in range(matrix.nrows()):
        for column in range(matrix.ncols()):
            denominator = lcm(denominator, int(matrix[row, column].q))
    return denominator


def primitive_common_denominator(*matrices) -> tuple[int, int, int]:
    denominator = 1
    for matrix in matrices:
        denominator = lcm(denominator, matrix_denominator(matrix))
    content = 0
    for matrix in matrices:
        for row in range(matrix.nrows()):
            for column in range(matrix.ncols()):
                content = gcd(content, abs(int(matrix[row, column] * denominator)))
    primitive = denominator // gcd(denominator, content)
    return primitive, denominator, content


def row_pullback(row: list[int], matrix) -> list:
    return [
        sum(row[index] * matrix[index, column] for index in range(len(row)))
        for column in range(matrix.ncols())
    ]


def kernel_basis_mod_prime(matrix, prime: int) -> fmpz_mat:
    rows, columns = matrix.nrows(), matrix.ncols()
    data = [
        [int(matrix[row, column]) % prime for column in range(columns)]
        for row in range(rows)
    ]
    pivots = []
    pivot_row = 0
    for column in range(columns):
        selected = next(
            (row for row in range(pivot_row, rows) if data[row][column]), None
        )
        if selected is None:
            continue
        data[pivot_row], data[selected] = data[selected], data[pivot_row]
        inverse = pow(data[pivot_row][column], -1, prime)
        data[pivot_row] = [value * inverse % prime for value in data[pivot_row]]
        for row in range(rows):
            if row != pivot_row and data[row][column]:
                multiple = data[row][column]
                data[row] = [
                    (left - multiple * right) % prime
                    for left, right in zip(data[row], data[pivot_row])
                ]
        pivots.append(column)
        pivot_row += 1
    free = [column for column in range(columns) if column not in pivots]
    vectors = []
    for free_column in free:
        vector = [0] * columns
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -data[row][free_column] % prime
        vectors.append(vector)
    return fmpz_mat(
        [
            [vectors[column][row] for column in range(len(vectors))]
            for row in range(columns)
        ]
    )


def build_pair():
    target = (8, 27, 7)
    source = (9, 22, 6)
    q_t, T_t, B_t = target
    q_s, T_s, B_s = source
    target_upper = layer(q_t, T_t, B_t)
    target_lower = layer(q_t, T_t, B_t + 1)
    source_upper = layer(q_s, T_s, B_s)
    source_lower = layer(q_s, T_s, B_s + 1)
    X_t = edge_matrix(target_upper, target_lower, T_t)
    X_s = edge_matrix(source_upper, source_lower, T_s)
    _, _, w_t = family_data(q_t, B_t, T_t, 2)
    _, _, w_s = family_data(q_s, B_s, T_s, 2)
    return (
        target,
        source,
        target_upper,
        target_lower,
        source_upper,
        source_lower,
        X_t,
        X_s,
        w_t,
        w_s,
    )


def check_newton_failures(pair) -> None:
    (
        target,
        source,
        target_upper,
        target_lower,
        source_upper,
        source_lower,
        X_t,
        X_s,
        w_t,
        w_s,
    ) = pair
    T_t, T_s = target[1], source[1]
    expected_contents = (48, 192, 192, 384, 384, 384)
    for offset, expected_content in enumerate(expected_contents):
        coefficient_map = newton_offset(T_t, T_s, offset)
        upper = lattice_coordinates(target_upper, coefficient_map, source_upper)
        lower = lattice_coordinates(target_lower, coefficient_map, source_lower)
        assert upper * X_s == X_t * lower
        pullback = row_pullback(w_t, upper)
        denominator = 1
        for entry in pullback:
            denominator = lcm(denominator, int(entry.q))
        numerators = [int(entry * denominator) for entry in pullback]
        content = 0
        for value in numerators:
            content = gcd(content, abs(value))
        assert denominator == 1
        assert content == expected_content
        assert all(value % 2 == 0 for value in numerators)
        assert [value % 2 for value in numerators] != [value % 2 for value in w_s]


def check_rank_one_correspondence(pair) -> None:
    (
        target,
        source,
        target_upper,
        target_lower,
        source_upper,
        source_lower,
        X_t,
        X_s,
        w_t,
        w_s,
    ) = pair
    T_t, T_s = target[1], source[1]
    assert p_smith_exponents(X_t, 2) == (1,) * 8
    assert p_smith_exponents(X_s, 2) == (1,) * 7
    assert [(index, value) for index, value in enumerate(w_t) if value % 2] == [(9, 1)]
    assert [(index, value) for index, value in enumerate(w_s) if value % 2] == [(11, 1)]

    A = fmpz_mat(
        [
            [1 if row == 9 and column == 11 else 0 for column in range(T_s)]
            for row in range(T_t)
        ]
    )
    C = integral_matrix(fmpq_mat(X_t).inv() * fmpq_mat(A) * fmpq_mat(X_s))
    assert A * X_s == X_t * C
    assert sum(bool(C[row, column]) for row in range(T_t) for column in range(T_s)) == 10
    assert [int(value) for value in row_pullback(w_t, A)] == w_s
    assert [int(A[row, 11]) for row in range(T_t)] == [
        1 if row == 9 else 0 for row in range(T_t)
    ]

    augmented = fmpz_mat(
        [
            [int(X_t[row, column]) for column in range(T_t)]
            + [int(A[row, column]) for column in range(T_s)]
            for row in range(T_t)
        ]
    )
    assert rank_mod_prime(augmented, 2) - rank_mod_prime(X_t, 2) == 1

    source_tor = kernel_basis_mod_prime(X_s, 2)
    target_tor = kernel_basis_mod_prime(X_t, 2)
    assert (source_tor.ncols(), target_tor.ncols()) == (7, 8)
    assert rank_mod_prime(C * source_tor, 2) == 1
    assert rank_mod_prime(X_t * (C * source_tor), 2) == 0

    def coefficient_map(target_layer, coordinate_map, source_layer):
        target_basis = fmpq_mat(target_layer[1].transpose()) / target_layer[0]
        source_basis = fmpq_mat(source_layer[1].transpose()) / source_layer[0]
        return target_basis * fmpq_mat(coordinate_map) * source_basis.inv()

    monomial_upper = coefficient_map(target_upper, A, source_upper)
    monomial_lower = coefficient_map(target_lower, C, source_lower)
    target_newton = fmpq_mat(falling_matrix(T_t))
    source_newton = fmpq_mat(falling_matrix(T_s))
    newton_upper = target_newton.inv() * monomial_upper * source_newton
    newton_lower = target_newton.inv() * monomial_lower * source_newton

    assert primitive_common_denominator(fmpq_mat(A), fmpq_mat(C)) == (1, 1, 1)
    assert primitive_common_denominator(monomial_upper, monomial_lower) == (192, 192, 1)
    assert primitive_common_denominator(newton_upper, newton_lower) == (192, 192, 1)
    assert matrix_denominator(newton_upper) == matrix_denominator(newton_lower) == 192
    assert sum(
        bool(newton_upper[row, column])
        for row in range(T_t)
        for column in range(T_s)
    ) == 286
    assert sum(
        bool(newton_lower[row, column])
        for row in range(T_t)
        for column in range(T_s)
    ) == 286


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ALL_SIX_NEWTON_OFFSETS_STRICT_MARK: FALSE",
        "FINITE_RE1_CHAIN_CORRESPONDENCE: PROVED",
        "FINITE_RE2_STRICT_MARKED_CYCLES: PROVED",
        "FINITE_RE3_MARKED_TOR_CONTROL_AT_p2: PROVED",
        "FINITE_RE4_FULL_MARKED_FITTING_SHIFT_AT_p2: PROVED",
        "FINITE_RE5_PRIMITIVE_DENOMINATOR: 192",
        "UNIFORM_RE1_RE5_TOWER: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    pair = build_pair()
    check_newton_failures(pair)
    check_rank_one_correspondence(pair)
    check_report_contract()
    print("T4_VARYING_QT_RATIONAL_EDGE_CORRESPONDENCE=PASS")
    print("ALL_SIX_NEWTON_OFFSETS_STRICT_MARK=FALSE")
    print("FINITE_RE1_RE5_PROXY=PASS")
    print("PRIMITIVE_NEWTON_CONSUMER_DENOMINATOR=192")
    print("UNIFORM_RE1_RE5_TOWER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
