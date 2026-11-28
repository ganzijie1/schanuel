#!/usr/bin/env python3
"""Marked endpoint-cofactor content without enumerating maximal minors."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import comb, gcd, log

from flint import fmpz_mat
from sympy import factorint


ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-MARKED-ENDPOINT-COFACTOR-CONTENT-EXPERIMENT.md"


def falling(h: int, r: int) -> int:
    if r > h:
        return 0
    value = 1
    for k in range(r):
        value *= h - k
    return value


def endpoint_system(s: int) -> tuple[list[list[int]], list[int]]:
    order = s * s // 2
    matrix = [
        [falling(h, r) * j ** (h - r) if h >= r else 0
         for j in range(s) for r in range(s)]
        for h in range(order)
    ]
    endpoint = [s**h for h in range(order)]
    return matrix, endpoint


def saturated_kernel_rows(matrix: list[list[int]]) -> list[list[int]]:
    a = fmpz_mat(matrix)
    hnf, transform = a.transpose().hnf(transform=True)
    assert hnf == transform * a.transpose()
    rank = a.rank()
    rows = [
        [int(transform[r, c]) for c in range(transform.ncols())]
        for r in range(rank, transform.nrows())
    ]
    assert len(rows) == a.ncols() - rank
    for row in rows:
        assert all(x == 0 for x in (a * fmpz_mat([[v] for v in row])).entries())
    return rows


def smith_factors(matrix: list[list[int]]) -> list[int]:
    normal = fmpz_mat(matrix).snf()
    factors = [
        abs(int(normal[i, i]))
        for i in range(min(normal.nrows(), normal.ncols()))
        if normal[i, i]
    ]
    for left, right in zip(factors, factors[1:]):
        assert right % left == 0
    return factors


def product(values) -> int:
    answer = 1
    for value in values:
        answer *= value
    return answer


def content_data(s: int) -> dict:
    old, endpoint = endpoint_system(s)
    augmented = [row + [value] for row, value in zip(old, endpoint)]
    old_factors = smith_factors(old)
    augmented_factors = smith_factors(augmented)
    assert len(old_factors) == len(old)
    assert old_factors == augmented_factors, "endpoint is not in the old column lattice"
    delta = product(old_factors)

    kernel = saturated_kernel_rows(augmented)
    endpoint_coordinates = [row[-1] for row in kernel]
    assert reduce(gcd, (abs(x) for x in endpoint_coordinates)) == 1
    old_projection = [row[:-1] for row in kernel]
    projection_factors = smith_factors(old_projection)
    assert len(projection_factors) == len(kernel)
    relative = product(projection_factors)

    central = comb(s, s // 2) ** (s // 2)
    return {
        "s": s,
        "order": len(old),
        "old_columns": len(old[0]),
        "kernel_rank": len(kernel),
        "delta": delta,
        "delta_factors": factorint(delta),
        "relative": relative,
        "relative_factors": factorint(relative),
        "projection_smith_nonunits": [x for x in projection_factors if x != 1],
        "central": central,
        "log_relative_over_s2": log(relative) / (s * s) if relative > 1 else 0.0,
        "log_central_over_s2": log(central) / (s * s),
    }


def direct_minor_gcd(matrix: list[list[int]]) -> int:
    rows = len(matrix)
    columns = len(matrix[0])
    values = []
    full = fmpz_mat(matrix)
    for selection in combinations(range(columns), rows):
        square = fmpz_mat([[int(full[i, j]) for j in selection] for i in range(rows)])
        values.append(abs(int(square.det())))
    return reduce(gcd, values)


def check_complementary_minor_identity_small() -> None:
    # Tiny systems only: direct enumeration here certifies the module shortcut.
    for s in (2, 3):
        old, endpoint = endpoint_system(s)
        augmented = [row + [value] for row, value in zip(old, endpoint)]
        delta = direct_minor_gcd(old)
        endpoint_index = len(augmented[0]) - 1
        order = len(augmented)
        marked_values = []
        full = fmpz_mat(augmented)
        for old_selection in combinations(range(endpoint_index), order - 1):
            selection = old_selection + (endpoint_index,)
            square = fmpz_mat(
                [[int(full[i, j]) for j in selection] for i in range(order)]
            )
            marked_values.append(abs(int(square.det())))
        marked = reduce(gcd, marked_values)

        kernel = saturated_kernel_rows(augmented)
        projected = [row[:-1] for row in kernel]
        relative = product(smith_factors(projected))
        assert marked == delta * relative
        print(
            f"small s={s}: direct marked gcd={marked}, delta={delta}, "
            f"kernel relative={relative} PASS"
        )


def main() -> None:
    check_complementary_minor_identity_small()
    expected_delta_factors = {
        4: {2: 4},
        5: {2: 18, 3: 3},
        6: {2: 52, 3: 9},
        7: {2: 102, 3: 24},
        8: {2: 192, 3: 62, 5: 7},
    }
    print(
        "s order cols krank delta_factorization relative_factorization "
        "projection_nonunits logR/s2 logCentral/s2"
    )
    for s in range(4, 9):
        data = content_data(s)
        assert data["delta_factors"] == expected_delta_factors[s]
        assert data["relative"] == 1
        assert data["projection_smith_nonunits"] == []
        print(
            data["s"],
            data["order"],
            data["old_columns"],
            data["kernel_rank"],
            data["delta_factors"],
            data["relative_factors"],
            data["projection_smith_nonunits"],
            f'{data["log_relative_over_s2"]:.12f}',
            f'{data["log_central_over_s2"]:.12f}',
        )
    report = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ALL_S_PROJECTED_KERNEL_PRIMITIVE:                    PROVED",
        "SMALL_HEIGHT_BEZOUT_COMBINATION:                     NOT_PROVED",
        "ANCHORED_LOG_HEIGHT_LITTLE_O_S2:                     OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in report, marker
    print("ALL_MARKED_ENDPOINT_COFACTOR_CONTENT_CHECKS_PASS")


if __name__ == "__main__":
    main()
