"""Multifamily exact checks for the global zero-window bridge."""

from __future__ import annotations

from math import comb, lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import jet_matrix, valuation
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GLOBAL-ZEROWINDOW-BRIDGE-MULTIFAMILY-AUDIT.md"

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
    (11, 6, 30, 2),
    (11, 10, 46, 3),
    (12, 8, 47, 3),
    (12, 10, 55, 3),
)

EXPECTED = {
    (8, 7, 27, 2): (1,) * 8,
    (9, 6, 22, 2): (1,) * 7,
    (9, 7, 23, 2): (1,) * 8,
    (9, 7, 27, 2): (2,) * 8,
    (9, 8, 28, 2): (1,) * 9,
    (10, 5, 25, 2): (2,) * 6,
    (10, 7, 27, 2): (1,) * 8,
    (10, 7, 33, 2): (2,) * 8,
    (10, 7, 34, 3): (2,) * 8,
    (10, 8, 40, 2): (2,) * 9,
    (10, 8, 35, 3): (2,) * 9,
    (11, 6, 30, 2): (2,) * 7,
    (11, 10, 46, 3): (2,) * 11,
    (12, 8, 47, 3): (1,) * 9,
    (12, 10, 55, 3): (1,) * 9 + (3,) * 11,
}


def hasse_basis(q: int, nodes: int, rank: int) -> fmpz_mat:
    matrix = fmpz_mat(jet_matrix(q - 1, nodes - 1, rank, ordinary=False))
    return column_hnf_basis(matrix, rank)


def difference_matrix(rank: int, power: int) -> fmpz_mat:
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
            for row in range(rank - power)
        ]
    )


def denominator(entry) -> int:
    return int(entry.q) if hasattr(entry, "q") else 1


def integral_matrix(matrix) -> fmpz_mat:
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


def padded_image(inverse, rank: int, power: int) -> fmpq_mat:
    target_rank = rank - 1
    image = difference_matrix(rank, power) * inverse
    image_rank = rank - power
    return fmpq_mat(
        [
            [image[row, column] if row < image_rank else 0 for column in range(rank)]
            for row in range(target_rank)
        ]
    )


def global_sum_basis(inverse, rank: int) -> tuple[int, fmpz_mat]:
    target_rank = rank - 1
    rows = [[] for _ in range(target_rank)]
    for power in range(1, rank):
        image = padded_image(inverse, rank, power)
        for row in range(target_rank):
            rows[row].extend(image[row, column] for column in range(rank))
    common = 1
    for row in rows:
        for entry in row:
            common = lcm(common, denominator(entry))
    integral = fmpz_mat(
        [[int(entry * common) for entry in row] for row in rows]
    )
    return common, column_hnf_basis(integral, target_rank)


def rational_mod(entry, modulus: int) -> int:
    return (
        int(entry.p)
        * pow(int(entry.q) % modulus, -1, modulus)
        % modulus
    )


def congruence_solution(
    matrix: fmpz_mat, right_side: list[int], modulus: int
) -> list[int]:
    equation_count = matrix.nrows()
    unknown_count = matrix.ncols()
    lattice = fmpz_mat(
        [
            [int(matrix[row, column]) for column in range(unknown_count)]
            + [modulus if row == column else 0 for column in range(equation_count)]
            for row in range(equation_count)
        ]
    )
    hnf, transform = lattice.transpose().hnf(transform=True)
    basis = fmpz_mat(
        [
            [hnf[row, column] for column in range(equation_count)]
            for row in range(equation_count)
        ]
    )
    coordinates = basis.transpose().solve(
        fmpz_mat([[value] for value in right_side])
    )
    assert all(coordinates[row, 0].q == 1 for row in range(equation_count))
    full_solution = [
        sum(
            int(transform[row, column]) * int(coordinates[row, 0])
            for row in range(equation_count)
        )
        for column in range(transform.ncols())
    ]
    character = [value % modulus for value in full_solution[:unknown_count]]
    assert all(
        (
            sum(
                int(matrix[row, column]) * character[column]
                for column in range(unknown_count)
            )
            - right_side[row]
        )
        % modulus
        == 0
        for row in range(equation_count)
    )
    return character


def family_data(q: int, B: int, T: int, prime: int):
    rank = T + 1
    target_rank = T
    old_alpha = saturated_characteristic_exponents(q - 1, B - 1, T, prime)[T]
    new_alpha = saturated_characteristic_exponents(q - 1, B, T, prime)[T]
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    eta = old_alpha - new_alpha - baseline
    assert eta > 0
    modulus = prime**eta

    old_basis = hasse_basis(q, B, rank)
    new_basis = hasse_basis(q, B + 1, rank)
    old_inverse = old_basis.inv()
    new_inverse = new_basis.inv()
    old_denominator, old_sum = global_sum_basis(old_inverse, rank)
    new_denominator, new_sum = global_sum_basis(new_inverse, rank)
    inclusion = integral_matrix(
        old_denominator
        * old_sum.transpose().solve(new_sum.transpose())
        / new_denominator
    )
    smith = inclusion.snf()
    exponents = tuple(
        exponent
        for index in range(target_rank)
        if (exponent := valuation(abs(int(smith[index, index])), prime)) > 0
    )

    coordinate_maps = []
    for power in range(1, rank):
        coordinates = integral_matrix(
            old_denominator
            * fmpq_mat(old_sum.transpose()).solve(
                padded_image(old_inverse, rank, power)
            )
        )
        coordinate_maps.append(coordinates)

    endpoint = [
        rational_mod(prime**old_alpha * old_inverse[T, column], modulus)
        for column in range(rank)
    ]
    clearing = 1
    for value in range(1, rank):
        clearing = lcm(clearing, value)
    logarithm = fmpz_mat(
        [
            [
                sum(
                    (-1) ** power
                    * (clearing // (power + 1))
                    * int(coordinate_maps[power][row, column])
                    for power in range(T)
                )
                for column in range(rank)
            ]
            for row in range(target_rank)
        ]
    )
    equations = fmpz_mat(
        [
            [int(inclusion[column, row]) for column in range(target_rank)]
            for row in range(target_rank)
        ]
        + [
            [int(coordinate_maps[0][column, row]) for column in range(target_rank)]
            for row in range(rank)
        ]
        + [
            [int(logarithm[column, row]) for column in range(target_rank)]
            for row in range(rank)
        ]
    )
    character = congruence_solution(
        equations, [0] * target_rank + endpoint + [0] * rank, modulus
    )
    return eta, exponents, character


def check_multifamily_scan() -> None:
    for record in RECORDS:
        q, B, T, prime = record
        eta, exponents, character = family_data(*record)
        assert exponents == EXPECTED[record]
        assert character
        assert max(exponents) <= max(
            exponent
            for exponent in range(1, T + 1)
            if prime**exponent <= T
        )
        assert eta <= max(exponents)


def check_rank_bound_counterexamples() -> None:
    assert len(EXPECTED[(8, 7, 27, 2)]) == 8 > 8 - 1
    assert len(EXPECTED[(12, 10, 55, 3)]) == 20 > 12 - 1
    assert len(EXPECTED[(12, 10, 55, 3)]) == 12 + 10 - 2


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "S_(q,B,T,p)=W^-/W^+",
        "wA_1=r",
        "(12,10,55,3;3)",
        "d_3(S)=20>11=q-1",
        "Q_MINUS_1_GENERATOR_BOUND: FALSE",
        "EXACT_MOVING_CHARACTERS_IN_15_POSITIVE_FAMILIES: CONSTRUCTED",
        "GENERAL_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_BRIDGE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_multifamily_scan()
    check_rank_bound_counterexamples()
    check_report_contract()
    print("T4_GLOBAL_ZEROWINDOW_BRIDGE_MULTIFAMILY=PASS")
    print("EXACT_MOVING_CHARACTERS=CONSTRUCTED_IN_15_FAMILIES")
    print("Q_MINUS_1_GENERATOR_BOUND=FALSE")
    print("SMALLEST_RANK_COUNTEREXAMPLE=q8_B7_T27_p2")
    print("EXTREMAL_ETA3_BRIDGE=PASS")
    print("GENERAL_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_BRIDGE=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
