#!/usr/bin/env python3
"""Fixed-prime p=59 audit across Q=5,7 and the feasible Q=11 test.

This checker compares only basis-invariant data across levels.  Kernel
vectors are emitted in each level's own packet basis; no cross-Q coordinate
identification is asserted.
"""

from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

from flint import fmpz_mod_ctx, fmpz_mod_mat


HERE = Path(__file__).resolve().parent
P = 59


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


collected = load(
    "collected_q7", "check-q7-p59-sheets12-collected-determinant.py"
)
smith = load("q5_profiles", "check-q5-residual-distribution.py")


def nullspace_mod(matrix):
    rows = [[int(value) % P for value in row] for row in matrix]
    row_count, column_count = len(rows), len(rows[0])
    pivots = []
    rank = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(rank, row_count) if rows[row][column]), None
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, P)
        rows[rank] = [value * inverse % P for value in rows[rank]]
        for row in range(row_count):
            if row != rank and rows[row][column]:
                multiplier = rows[row][column]
                rows[row] = [
                    (left - multiplier * right) % P
                    for left, right in zip(rows[row], rows[rank])
                ]
        pivots.append(column)
        rank += 1
    free = [column for column in range(column_count) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [0] * column_count
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rows[row][free_column] % P
        first = next(value for value in vector if value)
        inverse = pow(first, -1, P)
        basis.append([value * inverse % P for value in vector])
    return rank, basis


def fixed_framing(q, sheets, weight, expected_unit):
    matrix, _, _, _, _ = collected.build_matrix(
        3, (-1, 2), q, sheets, weight
    )
    constant = [
        [int(entry[0]) if len(entry) else 0 for entry in row]
        for row in matrix
    ]
    derivative = [
        [int(entry[1]) if len(entry) > 1 else 0 for entry in row]
        for row in matrix
    ]
    rank, right_basis = nullspace_mod(constant)
    left_rank, left_basis = nullspace_mod([list(row) for row in zip(*constant)])
    assert rank == left_rank == q * q - 2
    assert len(right_basis) == len(left_basis) == 1
    right, left = right_basis[0], left_basis[0]
    pairing = sum(
        left[i] * derivative[i][j] * right[j]
        for i in range(len(left)) for j in range(len(right))
    ) % P
    assert pairing
    complementary_unit = expected_unit * pow(pairing, -1, P) % P
    assert complementary_unit * pairing % P == expected_unit
    return {
        "rank": rank,
        "left": left,
        "right": right,
        "derivative_pairing": pairing,
        "complementary_unit": complementary_unit,
    }


def theta_page_ranks(q):
    size = q * q - 1
    period = (P - 1) // 2
    ranks = []
    page = 1
    while size - page * period > 0:
        ranks.append(size - page * period)
        page += 1
    return ranks


def q11_raw_profiles():
    q, size, p_precision = 11, 120, 7
    modulus = P**p_precision
    results = {}
    for weight in (4, 6):
        raw, _, _, _, _ = collected.build_raw_matrix(
            1, modulus, (-1, 2), q, (1, 2), weight
        )
        lifted = [
            [int(raw[row][column][0]) for column in range(size)]
            for row in range(size)
        ]
        profiles = []
        for precision in (6, 7):
            reduced = [
                [value % (P**precision) for value in row] for row in lifted
            ]
            profiles.append(smith.smith_profile(reduced, P, precision))
        assert profiles[0] == profiles[1]
        results[weight] = profiles[0]
    assert {value: results[4].count(value) for value in set(results[4])} == {
        0: 29, 1: 29, 2: 29, 3: 30, 4: 3
    }
    assert {value: results[6].count(value) for value in set(results[6])} == {
        0: 29, 1: 29, 2: 29, 3: 29, 4: 4
    }
    return results


def q7_hensel_step():
    modulus = P * P
    matrix, _, _, _, _ = collected.build_matrix(
        2, (-1, 2), 7, (1, 2), 4, target_power=2
    )
    context = fmpz_mod_ctx(modulus)

    def determinant_at(parameter):
        rows = []
        for row in matrix:
            rows.append([
                (
                    int(entry[0])
                    + (int(entry[1]) if len(entry) > 1 else 0) * parameter
                ) % modulus
                for entry in row
            ])
        return int(fmpz_mod_mat(rows, context).det())

    value = determinant_at(0)
    derivative = 11
    assert value == 3186 == P * 54
    correction = (-(value // P) * pow(derivative, -1, P)) % P
    assert correction == 38
    shifted_parameter = P * correction
    assert determinant_at(shifted_parameter) == 0
    shifted_lambda = (-pow(2, -1, modulus) + shifted_parameter) % modulus
    assert shifted_lambda == 501
    return value // P % P, derivative, correction, shifted_lambda


def main():
    # Two independent lambda/u precision levels for each collected opening.
    cases = {
        5: ((0, 2), 6, (1, 15), (12, 53)),
        7: ((1, 2), 4, (1, 11), (24, 40)),
    }
    for q, (sheets, weight, fixed_expected, cusp_expected) in cases.items():
        fixed = [
            collected.run(precision, (-1, 2), q, sheets, weight)[0]
            for precision in (8, 16)
        ]
        cusp = [
            collected.run(precision, (0, 1), q, sheets, weight)[0]
            for precision in (32, 64)
        ]
        assert fixed[0] == fixed[1]
        assert cusp[0] == cusp[1]
        assert (fixed[0][0], fixed[0][2]) == fixed_expected
        assert (cusp[0][0], cusp[0][2]) == cusp_expected

    q5_framing = fixed_framing(5, (0, 2), 6, 15)
    q7_framing = fixed_framing(7, (1, 2), 4, 11)
    assert q5_framing["derivative_pairing"] == 4
    assert q5_framing["complementary_unit"] == 48
    assert q7_framing["derivative_pairing"] == 43
    assert q7_framing["complementary_unit"] == 3

    pages = {q: theta_page_ranks(q) for q in (5, 7, 11)}
    assert pages == {5: [], 7: [19], 11: [91, 62, 33, 4]}
    q11 = q11_raw_profiles()
    hensel = q7_hensel_step()

    # A multiplication transition E[Q'] -> E[Q] preserving [Q]P=T needs
    # Q | Q'.  None exists among these pairwise coprime levels.
    assert all(gcd(left, right) == 1 for left, right in ((5, 7), (5, 11), (7, 11)))

    print("p=59 Hasse-theta page ranks:", pages)
    print("Q=5 fixed framing:", q5_framing)
    print("Q=7 fixed framing:", q7_framing)
    print("Q=5: fixed (v_u,unit)=(1,15), cusp (v_lambda,unit)=(12,53)")
    print("Q=7: fixed (v_u,unit)=(1,11), cusp (v_lambda,unit)=(24,40)")
    for weight, profile in q11.items():
        counts = {value: profile.count(value) for value in sorted(set(profile))}
        print(f"Q=11 sheets12 K={weight}: raw Smith counts={counts}, volume={sum(profile)}")
    print(
        "Q=7 Hensel step: D(lambda0)/59=54, D'(lambda0)=11, "
        "a=38, lambda*=501 mod 59^2, D(lambda*)=0 mod 59^2"
    )
    print("No cross-Q kernel-vector comparison made: no packet transition map exists.")


if __name__ == "__main__":
    main()
