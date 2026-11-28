#!/usr/bin/env python3
"""Exact q=2 indexed stabilized mode-frame audit."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

from check_commonroy_q2_quotient_stabilization import (
    build_data,
    filtered_intersection,
    integral_kernel,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-INDEXED-STABILIZED-MODE-FRAME-AUDIT.md"


def indexed_data():
    data = build_data()
    (
        columns, phi, mode_columns, _, _, _, _, _, _, _, _,
        relation, stabilized_phi, stabilized_lowering,
    ) = data
    assignment = ((0, 1, 5), (2, 3, 4))
    selections = [
        mode_columns[mode] + [18 + auxiliary for auxiliary in assignment[mode]]
        for mode in range(2)
    ]
    maps = [stabilized_phi[:, selected] for selected in selections]
    lowerings = [
        stabilized_lowering.extract(selected, selected) for selected in selections
    ]
    levels = [columns[index][0] for index in mode_columns[0]] + [0, 0, 1]
    regrouped_relation = relation[selections[0] + selections[1], :]
    return data, assignment, selections, maps, lowerings, levels, regrouped_relation


def check_indexing(data, assignment, selections, maps, lowerings, levels):
    stabilized_phi = data[12]
    stabilized_lowering = data[13]
    assert assignment == ((0, 1, 5), (2, 3, 4))
    assert maps[0].row_join(maps[1]) == stabilized_phi[:, selections[0] + selections[1]]
    assert lowerings[0] == lowerings[1]
    assert lowerings[0].rank() == 4
    assert lowerings[0] ** 3 == sp.zeros(12)
    for row in range(12):
        for column in range(12):
            if lowerings[0][row, column]:
                assert levels[row] < levels[column]
    assert [mode_map.rank() for mode_map in maps] == [9, 9]
    assert smith_factors(maps[0]) == (1,) * 9
    assert smith_factors(maps[1]) == (1,) * 6 + (2, 2, 2)


def check_common_kernel(data, maps, lowerings, levels, regrouped_relation):
    common_kernel = integral_kernel(maps[0])
    expected = sp.zeros(12, 3)
    expected[0, 0] = expected[9, 0] = 1
    expected[1, 1] = expected[10, 1] = 1
    expected[3, 2] = expected[11, 2] = 1
    expected[4, 2] = -2
    assert common_kernel == expected
    assert maps[1] * common_kernel == sp.zeros(16, 3)
    assert smith_factors(common_kernel) == (1, 1, 1)
    assert [
        filtered_intersection(common_kernel, [(level, 0, 0) for level in levels], level).rank()
        for level in range(3)
    ] == [2, 3, 3]
    induced = sp.Matrix([[0, 0, 2], [0, 0, 0], [0, 0, 0]])
    assert lowerings[0] * common_kernel == common_kernel * induced

    doubled_kernel = sp.diag(common_kernel, common_kernel)
    assert regrouped_relation.row_join(doubled_kernel).rank() == 10
    pivots = list(regrouped_relation.T.rref()[1])
    coordinates = (
        regrouped_relation[pivots, :].inv() * doubled_kernel[pivots, :]
    )
    assert all(value.q == 1 for value in coordinates)
    assert smith_factors(coordinates) == (1,) * 6

    # The first nine coordinates split H integrally and return B_0,B_1.
    complement = sp.eye(12)[:, :9]
    assert abs(common_kernel.row_join(complement).det()) == 1
    assert maps[0] * complement == data[1][:, data[2][0]]
    assert maps[1] * complement == data[1][:, data[2][1]]
    assert (maps[0].T * maps[0] + maps[1].T * maps[1]).rank() == 9
    return common_kernel, doubled_kernel


def check_owner_no_go(regrouped_relation, doubled_kernel):
    # Every endpoint row D retaining R satisfies D R=0.  Since H+H=R X
    # integrally, it also satisfies D(H+H)=0.
    pivots = list(regrouped_relation.T.rref()[1])
    owner_coordinates = (
        regrouped_relation[pivots, :].inv() * doubled_kernel[pivots, :]
    )
    assert regrouped_relation * owner_coordinates == doubled_kernel
    assert owner_coordinates.rank() == 6


def relaxed_corner(maps, common_kernel, regrouped_relation):
    d0 = sp.zeros(2, 12)
    d1 = sp.zeros(2, 12)
    d0[0, 0] = 1
    d0[1, 1] = 1
    d1[0, 3] = 1
    assert sp.Matrix.vstack(d0 * common_kernel, d1 * common_kernel).rank() == 3
    owner_loss = d0.row_join(d1) * regrouped_relation
    assert owner_loss.rank() == 2
    assert smith_factors(owner_loss) == (1, 1)
    enlarged = [maps[0].col_join(d0), maps[1].col_join(d1)]
    gram = enlarged[0].T * enlarged[0] + enlarged[1].T * enlarged[1]
    assert gram.rank() == 12
    assert gram.det() == 145492236
    return enlarged, gram


def rational_metric_witness(enlarged, gram):
    lower, diagonal = gram.LDLdecomposition(hermitian=False)
    scales = []
    for value in diagonal.diagonal():
        approximation = Fraction(float(1 / sp.sqrt(value))).limit_denominator(256)
        scales.append(sp.Rational(approximation.numerator, approximation.denominator))
    preconditioner = lower.T.inv() * sp.diag(*scales)
    denominator = sp.ilcm(*[sp.denom(value) for value in preconditioner])
    assert denominator == 1174906977103920833417663400591311910614876160
    whitened = preconditioner.T * gram * preconditioner

    def positive_definite(matrix):
        return all(matrix[:size, :size].det() > 0 for size in range(1, 13))

    assert positive_definite(whitened - sp.Rational(99, 100) * sp.eye(12))
    assert positive_definite(sp.Rational(101, 100) * sp.eye(12) - whitened)
    energies = [
        (mode_map * preconditioner).T * (mode_map * preconditioner)
        for mode_map in enlarged
    ]
    hs_moment = sum(sp.trace(energy * energy) for energy in energies)
    assert hs_moment < sp.Rational(30603, 2500)
    return preconditioner


def check_metric_witness_not_typed(preconditioner, lowering, levels):
    assert (preconditioner * lowering - lowering * preconditioner).rank() == 7
    violations = sum(
        1 for row in range(12) for column in range(12)
        if levels[row] > levels[column] and preconditioner[row, column]
    )
    assert violations == 15


def check_report():
    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "SIX AUXILIARY DIRECTIONS HAVE CANONICAL MODE LABELS       CLOSED",
        "INDEXED MAPS RECOVER Phi_st AND COMMON T_st               CLOSED",
        "FIXED-OWNER INDEXED FRAME LOWER BOUND                      REFUTED",
        "QUOTIENT BY COMMON H GIVES NEW BYPASS                      FALSE",
        "MINIMAL RANK-ONLY MIXED TARGET DIMENSION                   2",
        "OWNER-RELAXED METRIC/HS WITNESS                            FINITE ONLY",
        "LOWERING/WINDOW-COMPATIBLE MIXED CORNER                    OPEN",
        "UNIFORM RationalWeightedRoyFrame / G1 / CRC-1 / SCHANUEL  OPEN",
    ):
        assert token in body, token


def main():
    indexed = indexed_data()
    data, assignment, selections, maps, lowerings, levels, relation = indexed
    check_indexing(data, assignment, selections, maps, lowerings, levels)
    common_kernel, doubled_kernel = check_common_kernel(
        data, maps, lowerings, levels, relation
    )
    check_owner_no_go(relation, doubled_kernel)
    enlarged, gram = relaxed_corner(maps, common_kernel, relation)
    preconditioner = rational_metric_witness(enlarged, gram)
    check_metric_witness_not_typed(preconditioner, lowerings[0], levels)
    check_report()
    print({
        "canonical_mode_auxiliary_counts": [3, 3],
        "indexed_mode_ranks": [9, 9],
        "common_kernel_rank": 3,
        "fixed_owner_frame": False,
        "minimal_rank_only_mixed_target_dimension": 2,
        "relaxed_corner_gram_determinant": 145492236,
        "relaxed_metric_interval": ["99/100", "101/100"],
        "typed_mixed_corner": "OPEN",
        "SCHANUEL_PROVED": False,
    })


if __name__ == "__main__":
    main()
