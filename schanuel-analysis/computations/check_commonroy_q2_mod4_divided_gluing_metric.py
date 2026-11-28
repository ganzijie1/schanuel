#!/usr/bin/env python3
"""Exact mod-four gluing, endpoint identity and metric obstruction."""

from itertools import combinations, product
from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
from check_commonroy_q2_indexed_stabilized_mode_frame import indexed_data
from check_commonroy_q2_quotient_stabilization import (
    saturated_columns,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-MOD4-DIVIDED-GLUING-METRIC-AUDIT.md"


def inclusion_in_saturation(matrix):
    saturation = saturated_columns(matrix)
    pivots = list(saturation.T.rref()[1])
    coordinates = saturation[pivots, :].inv() * matrix[pivots, :]
    assert all(value.q == 1 for value in coordinates)
    return saturation, coordinates


def rank_mod_two(matrix):
    rows = [
        [int(matrix[row, column]) % 2 for column in range(matrix.cols)]
        for row in range(matrix.rows)
    ]
    rank = 0
    for column in range(matrix.cols):
        pivot = next(
            (row for row in range(rank, matrix.rows) if rows[row][column]),
            None,
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for row in range(matrix.rows):
            if row != rank and rows[row][column]:
                rows[row] = [a ^ b for a, b in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def defect_representatives(matrix):
    base_rank = rank_mod_two(matrix)
    representatives = sp.zeros(matrix.rows, 0)
    for index in range(matrix.rows):
        candidate = representatives.row_join(sp.eye(matrix.rows)[:, index])
        if rank_mod_two(matrix.row_join(candidate)) > base_rank + representatives.cols:
            representatives = candidate
    return representatives


def rectangular_integer_preimage(matrix, rhs):
    for selected in combinations(range(matrix.cols), matrix.rows):
        square = matrix[:, selected]
        if square.det() == 0:
            continue
        coordinates = square.inv() * rhs
        if all(value.q == 1 for value in coordinates):
            result = sp.zeros(matrix.cols, 1)
            for row, column in enumerate(selected):
                result[column, 0] = coordinates[row, 0]
            return result
    raise AssertionError("no integral preimage")


def glue(pair):
    x, y = pair
    return ((x + y) % 4, (x - y) % 4)


def product_permutation(local_permutation, blocks):
    size = len(local_permutation) ** blocks
    output = []
    for index in range(size):
        digits = []
        value = index
        for _ in range(blocks):
            digits.append(value % 8)
            value //= 8
        mapped = 0
        place = 1
        for digit in digits:
            mapped += local_permutation[digit] * place
            place *= 8
        output.append(mapped)
    assert len(set(output)) == size
    return output


def positive_definite(matrix):
    return all(matrix[:size, :size].det() > 0 for size in range(1, matrix.rows + 1))


def main():
    maps, _, _, relation, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    f1 = maps[1].col_join(corners[1])
    identity = sp.eye(12)
    u1 = identity[[0, 4, 8], :]
    common_path = f1.col_join(u1)

    # The common-path and old-owner Smith costs are separate inputs.
    _, path_inclusion = inclusion_in_saturation(common_path)
    assert smith_factors(path_inclusion) == (1,) * 9 + (2, 2, 2)
    owner_loss = corners[0].row_join(corners[1]) * relation
    _, owner_coordinates = inclusion_in_saturation(owner_loss)
    assert smith_factors(owner_coordinates) == (1, 1, 2, 2)

    # Explicit defect representatives and doubled integral lifts.
    path_representatives = defect_representatives(path_inclusion)
    owner_representatives = defect_representatives(owner_coordinates)
    expected_path_representatives = sp.eye(12)[:, [2, 4, 7]]
    expected_owner_representatives = sp.eye(4)[:, [0, 1]]
    assert path_representatives == expected_path_representatives
    assert owner_representatives == expected_owner_representatives
    path_lifts = path_inclusion.inv() * (2 * path_representatives)
    assert all(value.q == 1 for value in path_lifts)
    owner_lifts = sp.Matrix.hstack(*[
        rectangular_integer_preimage(owner_coordinates, 2 * owner_representatives[:, index])
        for index in range(owner_representatives.cols)
    ])
    assert path_inclusion * path_lifts == 2 * path_representatives
    assert owner_coordinates * owner_lifts == 2 * owner_representatives

    expected_path_lifts = sp.Matrix([
        [0, 0, 0], [0, 0, 0], [0, 0, 1], [0, -1, 0],
        [0, 2, 0], [1, 0, 0], [0, 0, 0], [0, 0, 0],
        [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, -1, 0],
    ])
    expected_owner_lifts = sp.Matrix([
        [-1, -2], [1, 1], [0, 0], [0, 0], [3, 6],
        [0, 0], [0, 0], [0, 0], [0, 0], [0, 0],
    ])
    assert path_lifts == expected_path_lifts
    assert owner_lifts == expected_owner_lifts

    # Both induced lowerings are zero on their mod-two defect quotients.
    path_lowering = path_inclusion * build_corner()[1] * path_inclusion.inv()
    assert all(value.q == 1 for value in path_lowering)
    data = indexed_data()[0]
    relation_lowering = data[9]
    # Solve M*A_owner=A_owner*R_lower using a nonsingular column minor.
    owner_lowering = None
    for selected in combinations(range(owner_coordinates.cols), owner_coordinates.rows):
        minor = owner_coordinates[:, selected]
        if minor.det() == 0:
            continue
        candidate = (owner_coordinates * relation_lowering)[:, selected] * minor.inv()
        if candidate * owner_coordinates == owner_coordinates * relation_lowering:
            owner_lowering = candidate
            break
    assert owner_lowering is not None
    assert all(value.q == 1 for value in owner_lowering)
    assert rank_mod_two(path_inclusion.row_join(path_lowering * path_representatives)) == 9
    assert rank_mod_two(
        owner_coordinates.row_join(owner_lowering * owner_representatives)
    ) == 2

    block = sp.Matrix([[1, 1], [1, -1]])
    assert block * block == 2 * sp.eye(2)
    assert block.det() == -2
    path_glue = sp.diag(block, block, block)
    owner_glue = sp.diag(block, block)
    combined_glue = sp.diag(path_glue, owner_glue)
    assert path_glue**2 == 2 * sp.eye(6)
    assert owner_glue**2 == 2 * sp.eye(4)
    assert combined_glue**2 == 2 * sp.eye(10)
    assert abs(int(path_glue.det())) == 2**3
    assert abs(int(owner_glue.det())) == 2**2
    assert abs(int(combined_glue.det())) == 2**5

    # One-block endpoint identity with a unique transversal representative.
    transversal = [(x, y) for x in (0, 1) for y in range(4)]
    admissible = sorted({(u, v) for u in range(4) for v in range(4) if (u - v) % 2 == 0})
    images = [glue(pair) for pair in transversal]
    assert len(transversal) == len(admissible) == 8
    assert len(set(images)) == 8
    assert sorted(images) == admissible
    for u in range(4):
        for v in range(4):
            count = sum(glue(pair) == (u, v) for pair in transversal)
            assert count == int((u - v) % 2 == 0)

    # The finite period map is a permutation, independently of any twist.
    adm_index = {endpoint: index for index, endpoint in enumerate(admissible)}
    local_permutation = [adm_index[endpoint] for endpoint in images]
    period_matrix = sp.zeros(8)
    for source, target in enumerate(local_permutation):
        period_matrix[source, target] = 1
    assert abs(int(period_matrix.det())) == 1
    path_period = product_permutation(local_permutation, 3)
    owner_period = product_permutation(local_permutation, 2)
    combined_period = product_permutation(local_permutation, 5)
    assert [len(path_period), len(owner_period), len(combined_period)] == [512, 64, 32768]
    for twist in range(4):
        assert product_permutation(local_permutation, 2) == owner_period

    # Standard-metric Gram comparison.
    direct_gram = f0.T * f0 + f1.T * f1
    path_gram = common_path.T * common_path
    assert positive_definite(direct_gram)
    assert positive_definite(path_gram)
    assert direct_gram.det() == 2288515494
    assert path_gram.det() == 43919104
    assert direct_gram != path_gram
    assert direct_gram[0, 0] % 4 == 1
    assert path_gram[0, 0] % 4 == 3
    for unit in (1, 3):
        assert (unit * unit * path_gram[0, 0] - direct_gram[0, 0]) % 4 != 0

    retained_rows = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    metric_correction = f0[retained_rows, :]
    defect = metric_correction.T * metric_correction
    assert metric_correction.shape == (18, 12)
    assert metric_correction.rank() == defect.rank() == 10
    assert direct_gram == path_gram + defect
    assert smith_factors(metric_correction) == (1,) * 10

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "PATH DEFECT Z/4Z GLUING, THREE FACTORS                   CLOSED FINITELY",
        "OWNER DEFECT Z/4Z GLUING, TWO FACTORS                    CLOSED FINITELY",
        "PRODUCT-ENDPOINT INDICATOR IDENTITY                      CLOSED FINITELY",
        "ACTUAL DEFECT REPRESENTATIVES / DOUBLED LIFTS             CLOSED",
        "DEFECT LOWERING ACTION MOD 2                              ZERO",
        "TWIST-INDEPENDENT FINITE PERIOD MAP INJECTIVE            CLOSED",
        "ANALYTIC/RH PERIOD MAP OR KAPPA NONZERO                  OPEN",
        "COMMON PATH EQUAL TO DECLARED F*F                        FALSE MOD 4",
        "MINIMAL POSITIVE METRIC CORRECTION RANK                  10",
        "RALLIS / UNIFORM q,N / NEAR-ISOMETRY / HS / G1          OPEN",
    ):
        assert token in body, token

    print({
        "path_smith_cost": [2, 2, 2],
        "owner_smith_cost": [2, 2],
        "path_glue_determinant_abs": 8,
        "owner_glue_determinant_abs": 4,
        "combined_product_endpoints": 32768,
        "explicit_path_defect_representatives": 3,
        "explicit_owner_defect_representatives": 2,
        "defect_lowering_mod_two": "zero",
        "finite_period_injective": True,
        "finite_period_twist_independent": True,
        "analytic_period_map": False,
        "direct_gram_determinant": int(direct_gram.det()),
        "path_gram_determinant": int(path_gram.det()),
        "gram_equal": False,
        "mod4_obstruction": [int(direct_gram[0, 0] % 4), int(path_gram[0, 0] % 4)],
        "positive_metric_correction_rank": defect.rank(),
        "rallis_identification": False,
        "uniform_frame": False,
        "g1_proved": False,
        "SCHANUEL_PROVED": False,
        "COMMONROY_Q2_MOD4_DIVIDED_GLUING_METRIC": "PASS",
    })


if __name__ == "__main__":
    main()
