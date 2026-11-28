"""Exact global zero-window chain for (q,B,T,p)=(9,7,23,2)."""

from __future__ import annotations

from math import comb, lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import jet_matrix, valuation


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GLOBAL-ZEROWINDOW-ANTIDIFFERENCE-CHAIN-AUDIT.md"
Q, B, T, PRIME = 9, 7, 23, 2
RANK = T + 1
AMBIENT_RANK = T


def hasse_basis(nodes: int) -> fmpz_mat:
    matrix = fmpz_mat(jet_matrix(Q - 1, nodes - 1, RANK, ordinary=False))
    return column_hnf_basis(matrix, RANK)


def difference_matrix(power: int) -> fmpz_mat:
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
                for column in range(RANK)
            ]
            for row in range(RANK - power)
        ]
    )


def derivative_matrix() -> fmpz_mat:
    return fmpz_mat(
        [
            [column if row == column - 1 else 0 for column in range(RANK)]
            for row in range(AMBIENT_RANK)
        ]
    )


def denominator(entry) -> int:
    return int(entry.q) if hasattr(entry, "q") else 1


def image_basis(matrix) -> tuple[int, fmpz_mat]:
    common = 1
    for row in range(matrix.nrows()):
        for column in range(matrix.ncols()):
            common = lcm(common, denominator(matrix[row, column]))
    integral = fmpz_mat(
        [
            [int(matrix[row, column] * common) for column in range(matrix.ncols())]
            for row in range(matrix.nrows())
        ]
    )
    return common, column_hnf_basis(integral, matrix.nrows())


def padded_image(inverse, power: int) -> fmpq_mat:
    image = difference_matrix(power) * inverse
    image_rank = RANK - power
    return fmpq_mat(
        [
            [image[row, column] if row < image_rank else 0 for column in range(RANK)]
            for row in range(AMBIENT_RANK)
        ]
    )


def sum_basis(inverse, last_power: int) -> tuple[int, fmpz_mat]:
    rows = [[] for _ in range(AMBIENT_RANK)]
    for power in range(1, last_power + 1):
        image = padded_image(inverse, power)
        for row in range(AMBIENT_RANK):
            rows[row].extend(image[row, column] for column in range(RANK))
    return image_basis(fmpq_mat(rows))


def inclusion_matrix(
    old_denominator: int,
    old_basis: fmpz_mat,
    new_denominator: int,
    new_basis: fmpz_mat,
) -> fmpz_mat:
    rational = (
        old_denominator
        * old_basis.transpose().solve(new_basis.transpose())
        / new_denominator
    )
    assert all(
        rational[row, column].q == 1
        for row in range(rational.nrows())
        for column in range(rational.ncols())
    )
    return fmpz_mat(
        [
            [int(rational[row, column]) for column in range(rational.ncols())]
            for row in range(rational.nrows())
        ]
    )


def p_smith_exponents(matrix: fmpz_mat) -> tuple[int, ...]:
    smith = matrix.snf()
    return tuple(
        exponent
        for index in range(min(smith.nrows(), smith.ncols()))
        if (exponent := valuation(abs(int(smith[index, index])), PRIME)) > 0
    )


def check_individual_image_chain(old_inverse, new_inverse) -> None:
    for power in range(0, T + 1):
        if power == 0:
            old_denominator, old_basis = image_basis(old_inverse)
            new_denominator, new_basis = image_basis(new_inverse)
        else:
            old_denominator, old_basis = image_basis(
                difference_matrix(power) * old_inverse
            )
            new_denominator, new_basis = image_basis(
                difference_matrix(power) * new_inverse
            )
        inclusion = inclusion_matrix(
            old_denominator, old_basis, new_denominator, new_basis
        )
        assert p_smith_exponents(inclusion) == (1,)


def check_high_image_depth(old_inverse, new_inverse) -> None:
    expected = (
        (10, 11, 12, 12, 14, 14, 15, 15),
        (11, 11, 12, 12, 14, 14, 15, 15),
    )
    observed = []
    for inverse in (old_inverse, new_inverse):
        denominator_value, basis = image_basis(difference_matrix(16) * inverse)
        smith = basis.snf()
        denominator_depth = valuation(denominator_value, PRIME)
        observed.append(
            tuple(
                valuation(abs(int(smith[index, index])), PRIME)
                - denominator_depth
                for index in range(smith.nrows())
            )
        )
    assert tuple(observed) == expected


def solve_mod_two(matrix: list[list[int]], right_side: list[int]) -> list[int]:
    augmented = [
        [entry % 2 for entry in row] + [right % 2]
        for row, right in zip(matrix, right_side)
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
        for row in range(row_count):
            if row != pivot_row and augmented[row][column]:
                augmented[row] = [
                    (left - right) % 2
                    for left, right in zip(augmented[row], augmented[pivot_row])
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


def check_global_sum_and_character(old_basis, new_basis) -> None:
    old_inverse = old_basis.inv()
    new_inverse = new_basis.inv()
    expected_prefixes = {
        1: (1,),
        2: (1, 1),
        4: (1, 1, 1, 1),
        8: (1,) * 8,
        16: (1,) * 8,
        23: (1,) * 8,
    }
    for last_power, expected in expected_prefixes.items():
        old_denominator, old_sum_basis = sum_basis(old_inverse, last_power)
        new_denominator, new_sum_basis = sum_basis(new_inverse, last_power)
        inclusion = inclusion_matrix(
            old_denominator, old_sum_basis, new_denominator, new_sum_basis
        )
        assert p_smith_exponents(inclusion) == expected

    old_denominator, old_sum_basis = sum_basis(old_inverse, T)
    new_denominator, new_sum_basis = sum_basis(new_inverse, T)
    inclusion = inclusion_matrix(
        old_denominator, old_sum_basis, new_denominator, new_sum_basis
    )

    coordinate_maps = []
    for power in range(1, T + 1):
        coordinates = (
            old_denominator
            * fmpq_mat(old_sum_basis.transpose()).solve(
                padded_image(old_inverse, power)
            )
        )
        assert all(
            coordinates[row, column].q == 1
            for row in range(AMBIENT_RANK)
            for column in range(RANK)
        )
        coordinate_maps.append(
            [
                [int(coordinates[row, column]) for column in range(RANK)]
                for row in range(AMBIENT_RANK)
            ]
        )

    endpoint = [
        int((PRIME**5 * old_inverse[T, column]).p)
        * pow(int((PRIME**5 * old_inverse[T, column]).q), -1, PRIME)
        % PRIME
        for column in range(RANK)
    ]
    clearing = 1
    for value in range(1, T + 1):
        clearing = lcm(clearing, value)
    assert [power for power in range(1, T + 1) if (clearing // power) % 2] == [16]

    logarithm = [
        [
            sum(
                (-1) ** power
                * (clearing // (power + 1))
                * coordinate_maps[power][row][column]
                for power in range(T)
            )
            for column in range(RANK)
        ]
        for row in range(AMBIENT_RANK)
    ]

    equations = []
    right_side = []
    for column in range(AMBIENT_RANK):
        equations.append(
            [int(inclusion[row, column]) for row in range(AMBIENT_RANK)]
        )
        right_side.append(0)
    for column in range(RANK):
        equations.append(
            [coordinate_maps[0][row][column] for row in range(AMBIENT_RANK)]
        )
        right_side.append(endpoint[column])
    for column in range(RANK):
        equations.append([logarithm[row][column] for row in range(AMBIENT_RANK)])
        right_side.append(0)

    character = solve_mod_two(equations, right_side)
    assert character == [int(index == 10) for index in range(AMBIENT_RANK)]
    actions = []
    for coordinate_map in coordinate_maps:
        row = [
            sum(
                character[index] * coordinate_map[index][column]
                for index in range(AMBIENT_RANK)
            )
            % 2
            for column in range(RANK)
        ]
        actions.append("rho" if row == endpoint else "zero" if not any(row) else "other")
    assert actions == ["rho", "zero", "rho"] + ["zero"] * 20

    # Verify the exact operator identity before taking coordinates modulo 2.
    exact_log = fmpz_mat(AMBIENT_RANK, RANK)
    for power in range(1, T + 1):
        padded = fmpz_mat(
            [
                [
                    difference_matrix(power)[row, column]
                    if row < RANK - power
                    else 0
                    for column in range(RANK)
                ]
                for row in range(AMBIENT_RANK)
            ]
        )
        exact_log += (-1) ** (power - 1) * (clearing // power) * padded
    assert exact_log == clearing * derivative_matrix()


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "S=(Z/2)^8",
        "M_k^-=Delta^k P_-",
        "Q_k=Z/2 for every 0<=k<=23",
        "w=e_10",
        "wA_k = r for k=1,3",
        "psi(L_23 D f)=0",
        "GENERAL_GLOBAL_ANTIDIFFERENCE_BRIDGE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    old_basis = hasse_basis(B)
    new_basis = hasse_basis(B + 1)
    old_inverse = old_basis.inv()
    new_inverse = new_basis.inv()
    check_individual_image_chain(old_inverse, new_inverse)
    check_high_image_depth(old_inverse, new_inverse)
    check_global_sum_and_character(old_basis, new_basis)
    check_report_contract()
    print("T4_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_CHAIN=PASS")
    print("INDIVIDUAL_IMAGE_QUOTIENTS=Z_MOD_2_FOR_ALL_K")
    print("GLOBAL_SUM_QUOTIENT=(Z_MOD_2)^8")
    print("GLOBAL_TERMINAL_CHARACTER=w_e10")
    print("TERMINAL_RECOVERY_FROM_DELTA=PROVED_FOR_SAMPLE")
    print("CLEARED_LOG_KILLED=PROVED_FOR_SAMPLE")
    print("GENERAL_GLOBAL_ANTIDIFFERENCE_BRIDGE=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
