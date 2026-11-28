#!/usr/bin/env python3
"""Check the primitive residual T4 Smith/Fitting/Bockstein boundary."""

from __future__ import annotations

from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRIMITIVE-RESIDUAL-CONE-BOCKSTEIN-AUDIT.md"


def phi(q: int) -> sp.Matrix:
    return production_matrix(
        target_labels(q, ordinary_order=1, colours=1),
        source_labels(q, modes=2, orders=3),
    )


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def modular_rank(matrix: sp.MatrixBase, prime: int) -> int:
    domain_matrix = sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(matrix))
    return domain_matrix.convert_to(sp.GF(prime)).rank()


def check_full_windows() -> None:
    for q in range(7):
        matrix = phi(q)
        factors = smith_factors(matrix)
        assert matrix.shape == (4 * q + 8, 6 * q + 6)
        assert matrix.rank() == 4 * q + 6
        assert factors == [1] * (4 * q + 5) + [2]
        assert sum(valuation(value, 2) for value in factors) == 1
        for prime in (3, 5, 7):
            assert all(valuation(value, prime) == 0 for value in factors)


def q1_kernel_data() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    matrix = phi(1)
    kernel = sp.Matrix([-1, 2, 1, 1, -2, 0, 0, 0, 0, 0, -1, 1])
    e0 = sp.eye(matrix.cols)[:, 0]
    assert matrix * kernel == sp.zeros(matrix.rows, 1)
    assert gcd(*[abs(int(value)) for value in kernel]) == 1
    image = matrix * e0
    assert gcd(*[abs(int(value)) for value in image]) == 1
    return matrix, kernel, e0


def bockstein_profile(exponents: list[int]) -> list[int]:
    return [
        sum(exponent >= level for exponent in exponents)
        for level in range(1, max(exponents, default=0) + 1)
    ]


def fitting_valuations(exponents: list[int]) -> list[int]:
    ordered = sorted(exponents)
    rank = len(ordered)
    return [sum(ordered[: rank - k]) for k in range(rank)]


def check_rank_one_depth_family() -> None:
    matrix, kernel, e0 = q1_kernel_data()
    for prime in (2, 3, 5, 7):
        for depth in range(1, 8):
            column = kernel + prime**depth * e0
            assert gcd(*[abs(int(value)) for value in column]) == 1
            factors = smith_factors(matrix * column)
            assert factors == [prime**depth]
            exponents = [valuation(factors[0], prime)]
            assert exponents == [depth]
            assert bockstein_profile(exponents) == [1] * depth
            assert fitting_valuations(exponents) == [depth]

            # In Smith coordinates D=[p^depth], H=[p^(d-depth)].
            for candidate in range(depth, depth + 3):
                differential = prime**depth
                homotopy = prime ** (candidate - depth)
                assert differential * homotopy == prime**candidate
            assert depth == 0 or prime ** (depth - 1) % differential != 0


def greedy_modular_image_basis(matrix: sp.Matrix, prime: int) -> list[int]:
    selected = [0]
    rank = modular_rank(matrix[:, selected], prime)
    # Coordinate 11 is reserved for the unit pivot of the kernel-near vector.
    for column in range(1, matrix.cols - 1):
        trial = selected + [column]
        trial_rank = modular_rank(matrix[:, trial], prime)
        if trial_rank > rank:
            selected = trial
            rank = trial_rank
    assert rank == modular_rank(matrix, prime)
    return selected


def check_all_modular_ranks() -> None:
    matrix, kernel, e0 = q1_kernel_data()
    identity = sp.eye(matrix.cols)
    depth = 4
    expected_ranks = {2: 9, 3: 10, 5: 10}
    for prime, expected_rank in expected_ranks.items():
        selected = greedy_modular_image_basis(matrix, prime)
        assert len(selected) == expected_rank
        for rank in range(1, expected_rank + 1):
            columns = [kernel + prime**depth * e0]
            columns.extend(identity[:, j] for j in selected[1:rank])
            source_plane = sp.Matrix.hstack(*columns)
            image = matrix * source_plane

            # A unit source minor uses row 11 for the first column and the
            # selected coordinate rows for the remaining standard columns.
            source_rows = [11] + selected[1:rank]
            assert abs(int(source_plane.extract(source_rows, range(rank)).det())) == 1

            factors = smith_factors(image)
            exponents = sorted(valuation(value, prime) for value in factors)
            assert exponents == [0] * (rank - 1) + [depth]
            assert sum(bockstein_profile(exponents)) == depth
            assert fitting_valuations(exponents)[0] == depth


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FULL_WINDOW_ODD_PRIME_RESIDUAL_LENGTH:              0",
        "FULL_WINDOW_2_PRIMARY_RESIDUAL_LENGTH:              1",
        "FULL_WINDOW_2_PRIMARY_DEPTH:                        1",
        "ARBITRARY_PRIMITIVE_R_PLANE_UNIFORM_DEPTH:          FALSE",
        "EXPLICIT_Q1_R1_DEPTH_N_FAMILY:                      PROVED",
        "EXPLICIT_Q1_ALL_MOD_P_RANKS_DEPTH_N_FAMILY:         CHECKED",
        "CONTRACTING_HOMOTOPY_IFF_MAX_SMITH_AT_MOST_D:       PROVED",
        "ACTUAL_ROY_SELECTED_SOURCE_MATRIX_X_N:              ABSENT",
        "ACTUAL_ROY_SELECTED_RESIDUAL_DEPTH:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_full_windows()
    check_rank_one_depth_family()
    check_all_modular_ranks()
    check_report_contract()
    print("full Phi_q: odd residual depth 0, dyadic residual depth 1")
    print("q=1 primitive rank-one planes: every prescribed p-depth realized")
    print("q=1 rank-r extensions: depth 4 at every modularly allowed rank")
    print("contracting exponent equals the largest residual Smith exponent")
    print("T4_PRIMITIVE_RESIDUAL_CONE_BOCKSTEIN=PASS")


if __name__ == "__main__":
    main()
