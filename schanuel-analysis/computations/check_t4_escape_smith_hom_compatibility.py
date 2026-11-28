"""Exact Smith/Hom checks for finite-window difference escape modules."""

from __future__ import annotations

from math import comb, lcm
from pathlib import Path

from flint import fmpz_mat

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import jet_matrix, valuation
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ESCAPE-SMITH-HOM-COMPATIBILITY-AUDIT.md"


def hasse_basis(q: int, nodes: int, rank: int) -> fmpz_mat:
    matrix = fmpz_mat(jet_matrix(q - 1, nodes - 1, rank, ordinary=False))
    return column_hnf_basis(matrix, rank)


def difference_matrix(rank: int, power: int) -> fmpz_mat:
    target_rank = rank - power
    return fmpz_mat(
        [
            [
                sum(
                    (-1) ** (power - shift)
                    * comb(power, shift)
                    * comb(column, row)
                    * shift ** (column - row)
                    for shift in range(power + 1)
                )
                if row <= column
                else 0
                for column in range(rank)
            ]
            for row in range(target_rank)
        ]
    )


def integer_matrix(matrix) -> fmpz_mat:
    assert all(
        matrix[row, column].q == 1
        for row in range(matrix.nrows())
        for column in range(matrix.ncols())
    )
    return fmpz_mat(
        [
            [int(matrix[row, column]) for column in range(matrix.ncols())]
            for row in range(matrix.nrows())
        ]
    )


def rational_mod(entry, modulus: int) -> int:
    numerator = int(entry.p) % modulus
    denominator = int(entry.q) % modulus
    return numerator * pow(denominator, -1, modulus) % modulus


def escape_presentation(q: int, B: int, T: int, power: int):
    rank = T + 1
    target_rank = rank - power
    source_basis = hasse_basis(q, B, rank)
    short_basis = hasse_basis(q, B - power, target_rank)
    full_basis = hasse_basis(q, B, target_rank)
    escape_map = integer_matrix(
        short_basis
        * difference_matrix(rank, power)
        * source_basis.inv()
    )
    relations = integer_matrix(short_basis * full_basis.inv())
    return source_basis, escape_map, relations


def positive_smith_exponents(matrix: fmpz_mat, prime: int) -> tuple[int, ...]:
    smith = matrix.snf()
    return tuple(
        exponent
        for index in range(min(smith.nrows(), smith.ncols()))
        if (exponent := valuation(abs(int(smith[index, index])), prime)) > 0
    )


def endpoint_row(
    source_basis: fmpz_mat, alpha: int, prime: int, eta: int
) -> list[int]:
    inverse = source_basis.inv()
    modulus = prime**eta
    last = source_basis.nrows() - 1
    return [
        rational_mod(prime**alpha * inverse[last, column], modulus)
        for column in range(source_basis.nrows())
    ]


def normalized_system(
    escape_map: fmpz_mat,
    relations: fmpz_mat,
    endpoint: list[int],
) -> tuple[fmpz_mat, list[int]]:
    source_rank = escape_map.ncols()
    target_rank = escape_map.nrows()
    matrix = fmpz_mat(
        [
            [int(escape_map[column, row]) for column in range(target_rank)]
            for row in range(source_rank)
        ]
        + [
            [int(relations[column, row]) for column in range(target_rank)]
            for row in range(target_rank)
        ]
    )
    return matrix, endpoint + [0] * target_rank


def congruence_solvable(
    matrix: fmpz_mat, right_side: list[int], modulus: int
) -> bool:
    equation_count = matrix.nrows()
    unknown_count = matrix.ncols()
    augmented_lattice = fmpz_mat(
        [
            [int(matrix[row, column]) for column in range(unknown_count)]
            + [modulus if row == column else 0 for column in range(equation_count)]
            for row in range(equation_count)
        ]
    )
    basis = column_hnf_basis(augmented_lattice, equation_count)
    coordinates = basis.transpose().solve(fmpz_mat([[value] for value in right_side]))
    return all(coordinates[row, 0].q == 1 for row in range(equation_count))


RECORDS = (
    (8, 7, 27, 2),
    (9, 6, 22, 2),
    (9, 7, 23, 2),
    (9, 7, 27, 2),
    (9, 8, 28, 2),
    (10, 5, 25, 2),
    (10, 7, 27, 2),
    (10, 7, 33, 2),
    (10, 7, 34, 3),
    (10, 8, 40, 2),
    (10, 8, 35, 3),
)


EXPECTED = {
    (8, 7, 27, 2): ((1, (1,), 1, True), (2, (2,), 1, False), (3, (2,), 1, False), (4, (4, 4, 8, 8), 4, False)),
    (9, 6, 22, 2): ((1, (2,), 1, False), (2, (2,), 1, False), (3, (4,), 1, False)),
    (9, 7, 23, 2): ((1, (1,), 1, True), (2, (2,), 1, False), (3, (2,), 1, False), (4, (4,), 1, False)),
    (9, 7, 27, 2): ((1, (2,), 1, True), (2, (1, 3), 2, False), (3, (1, 2, 3), 3, False), (4, (1, 2, 3, 5, 10), 5, False)),
    (9, 8, 28, 2): ((1, (2,), 1, False), (2, (1, 2), 2, False), (3, (1, 1, 3), 3, False), (4, (1, 1, 2, 3), 4, False), (5, (1, 2, 4, 5, 10), 5, False)),
    (10, 5, 25, 2): ((1, (2,), 2, True), (2, (5, 5), 4, False)),
    (10, 7, 27, 2): ((1, (1,), 1, True), (2, (2,), 1, False), (3, (2,), 1, False), (4, (5, 5), 2, False)),
    (10, 7, 33, 2): ((1, (2,), 1, True), (2, (1, 1, 3), 3, True), (3, (2, 3, 3), 3, False), (4, (2, 3, 8, 10, 15, 15), 6, False)),
    (10, 7, 34, 3): ((1, (2,), 2, True), (2, (3,), 2, False), (3, (3,), 2, False)),
    (10, 8, 40, 2): ((1, (2, 4), 4, False), (2, (2, 4, 4), 6, False), (3, (3, 4, 4, 5), 8, False), (4, (1, 3, 4, 4, 5, 6), 11, False)),
    (10, 8, 35, 3): ((1, (2,), 2, True), (2, (2,), 2, True), (3, (3,), 2, False), (4, (3,), 2, False)),
}


def check_all_small_compatibility_systems() -> None:
    observed = {}
    for q, B, T, prime in RECORDS:
        old = saturated_characteristic_exponents(q - 1, B - 1, T, prime)[T]
        new = saturated_characteristic_exponents(q - 1, B, T, prime)[T]
        baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
        eta = old - new - baseline
        assert eta > 0
        rows = []
        for power in range(1, B):
            target_rank = T - power + 1
            if q * (B - power) < target_rank:
                continue
            source_basis, escape_map, relations = escape_presentation(
                q, B, T, power
            )
            exponents = positive_smith_exponents(relations, prime)
            hom_log_order = sum(min(exponent, eta) for exponent in exponents)
            endpoint = endpoint_row(source_basis, old, prime, eta)
            matrix, right_side = normalized_system(
                escape_map, relations, endpoint
            )
            solvable = congruence_solvable(matrix, right_side, prime**eta)
            rows.append((power, exponents, hom_log_order, solvable))
        observed[(q, B, T, prime)] = tuple(rows)
    assert observed == EXPECTED


def solve_mod_prime(matrix: list[list[int]], right: list[int], prime: int):
    augmented = [
        [entry % prime for entry in row] + [value % prime]
        for row, value in zip(matrix, right)
    ]
    row_count = len(augmented)
    column_count = len(augmented[0]) - 1
    pivot_columns = []
    pivot_row = 0
    for column in range(column_count):
        selected = next(
            (row for row in range(pivot_row, row_count) if augmented[row][column]),
            None,
        )
        if selected is None:
            continue
        augmented[pivot_row], augmented[selected] = (
            augmented[selected],
            augmented[pivot_row],
        )
        inverse = pow(augmented[pivot_row][column], -1, prime)
        augmented[pivot_row] = [
            entry * inverse % prime for entry in augmented[pivot_row]
        ]
        for row in range(row_count):
            if row != pivot_row and augmented[row][column]:
                multiple = augmented[row][column]
                augmented[row] = [
                    (left - multiple * right_entry) % prime
                    for left, right_entry in zip(
                        augmented[row], augmented[pivot_row]
                    )
                ]
        pivot_columns.append(column)
        pivot_row += 1
    assert all(
        any(augmented[row][column] for column in range(column_count))
        or augmented[row][-1] == 0
        for row in range(pivot_row, row_count)
    )
    solution = [0] * column_count
    for row, column in enumerate(pivot_columns):
        solution[column] = augmented[row][-1]
    return solution


def check_explicit_divisibility_witness() -> None:
    q, B, T, prime, power = 9, 7, 23, 2, 2
    source_basis, escape_map, relations = escape_presentation(q, B, T, power)
    source_rank = T + 1
    target_rank = T - power + 1
    z = [int(index in (18, 23)) for index in range(source_rank)]
    t = [int(8 <= index <= 15) for index in range(target_rank)]
    for row in range(target_rank):
        left = sum(int(escape_map[row, column]) * z[column] for column in range(source_rank))
        right = sum(int(relations[row, column]) * t[column] for column in range(target_rank))
        assert (left - right) % prime == 0
    endpoint = endpoint_row(source_basis, alpha=5, prime=prime, eta=1)
    assert sum(left * right for left, right in zip(endpoint, z)) % prime == 1

    # For k=1 the normalized lift exists and one solution is the last row.
    source_basis, escape_map, relations = escape_presentation(q, B, T, 1)
    endpoint = endpoint_row(source_basis, alpha=5, prime=prime, eta=1)
    row = [int(index == escape_map.nrows() - 1) for index in range(escape_map.nrows())]
    assert all(
        sum(row[index] * int(relations[index, column]) for index in range(relations.nrows())) % prime == 0
        for column in range(relations.ncols())
    )
    assert all(
        sum(row[index] * int(escape_map[index, column]) for index in range(escape_map.nrows())) % prime == endpoint[column]
        for column in range(escape_map.ncols())
    )


def check_cleared_log_support_escapes_window() -> None:
    T, B, prime = 23, 7, 2
    clearing = 1
    for value in range(1, T + 1):
        clearing = lcm(clearing, value)
    odd_coefficients = [
        power for power in range(1, T + 1) if (clearing // power) % prime
    ]
    assert odd_coefficients == [16]
    assert all((clearing // power) % prime == 0 for power in range(1, B))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "E_k(T)=I_(B-k)^q(T-k)/I_B^q(T-k)",
        "w Y_k = 0,       w G_k = r",
        "(q,B,T,p,k)=(8,7,27,2,2)",
        "z=e_18+e_23",
        "only at `k=16`",
        "NORMALIZED_MAP_FROM_EVERY_SHORTENED_WINDOW_TO_C_T: FALSE",
        "GLOBAL_ANTIDIFFERENCE_OR_K_GE_B_LOG_BRIDGE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_all_small_compatibility_systems()
    check_explicit_divisibility_witness()
    check_cleared_log_support_escapes_window()
    check_report_contract()
    print("T4_ESCAPE_SMITH_HOM_COMPATIBILITY=PASS")
    print("ESCAPE_SMITH_PRESENTATION=PROVED")
    print("NORMALIZED_COMPATIBILITY_HNF_SYSTEM=PROVED")
    print("NORMALIZED_ALL_WINDOWS_COMMON_PROJECTION=FALSE")
    print("SMALLEST_SCANNED_FAILURE=q8_B7_T27_p2_k2")
    print("LOCAL_CLEARED_LOG_RELATION_CAN_BE_VACUOUS=PROVED")
    print("GLOBAL_K_GE_B_LOG_BRIDGE=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
