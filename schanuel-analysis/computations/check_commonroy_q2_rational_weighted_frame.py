#!/usr/bin/env python3
"""Low-memory exact audit of the minimal q=2 weighted Roy frame."""

from pathlib import Path

import sympy as sp

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-RATIONAL-WEIGHTED-FRAME-AUDIT.md"


def packet():
    rows = target_labels(2, 1, 1)
    columns = source_labels(2, 2, 3)
    phi = production_matrix(rows, columns)
    mode_columns = [
        [index for index, label in enumerate(columns) if label[1] == mode]
        for mode in range(2)
    ]
    blocks = [phi[:, selected] for selected in mode_columns]
    return columns, phi, blocks, mode_columns


def lowering():
    labels = [(s, k) for s in range(3) for k in range(3)]
    index = {label: position for position, label in enumerate(labels)}
    operator = sp.zeros(9)
    for column, (s, k) in enumerate(labels):
        if s and k:
            operator[index[s - 1, k - 1], column] = -s * k
    return labels, operator


def check_typed_obstruction(columns, phi, blocks, mode_columns):
    labels, lower = lowering()
    positions = [
        (row, column)
        for column in range(9)
        for row in range(9)
        if labels[row][0] <= labels[column][0]
    ]
    variables = sp.symbols(f"x:{len(positions)}")
    preconditioner = sp.zeros(9)
    for variable, (row, column) in zip(variables, positions):
        preconditioner[row, column] = variable

    kernel = sp.Matrix.hstack(*phi.nullspace())
    doubled = sp.zeros(18)
    for selected in mode_columns:
        for local_row, global_row in enumerate(selected):
            for local_column, global_column in enumerate(selected):
                doubled[global_row, global_column] = preconditioner[
                    local_row, local_column
                ]

    equations = list(preconditioner * lower - lower * preconditioner)
    equations += list(phi * doubled * kernel)
    coefficient_matrix, _ = sp.linear_eq_to_matrix(equations, variables)
    nullspace = coefficient_matrix.nullspace()
    assert coefficient_matrix.rank() == 43
    assert len(nullspace) == 11

    # Every compatible P restricts to one scalar on W_1 (the first six
    # coordinates).  Checking a basis proves the statement for the full
    # eleven-dimensional solution space.
    for vector in nullspace:
        candidate = preconditioner.subs(dict(zip(variables, vector)))
        scalar = candidate[0, 0]
        assert candidate[:6, :6] == scalar * sp.eye(6)
        assert candidate[6:9, :6] == sp.zeros(3, 6)

    t = sp.symbols("t", positive=True)
    gram = blocks[0].T * blocks[0] + t * blocks[1].T * blocks[1]
    assert [sp.expand(gram[i, i]) for i in range(3)] == [
        10 * t + 2,
        13 * t + 3,
        24 * t + 5,
    ]
    assert sp.expand(gram[2, 2] - sp.Rational(12, 5) * gram[0, 0]) == sp.Rational(1, 5)
    epsilon = sp.Rational(7, 17)
    assert (1 + epsilon) / (1 - epsilon) == sp.Rational(12, 5)


def metric_only_preconditioner():
    return sp.Matrix([
        [sp.Rational(83, 128), -sp.Rational(85, 256), sp.Rational(1, 64), -sp.Rational(1, 256), -sp.Rational(1, 256), -sp.Rational(1, 64), 0, 0, 0],
        [0, sp.Rational(41, 64), -sp.Rational(45, 64), 0, -sp.Rational(1, 256), -sp.Rational(1, 64), 0, 0, 0],
        [0, 0, sp.Rational(87, 128), 0, 0, 0, 0, 0, 0],
        [0, 0, 0, sp.Rational(81, 128), -sp.Rational(43, 128), sp.Rational(1, 64), 0, -sp.Rational(5, 128), -sp.Rational(1, 128)],
        [0, 0, 0, 0, sp.Rational(83, 128), -sp.Rational(85, 128), 0, -sp.Rational(1, 128), -sp.Rational(1, 64)],
        [0, 0, 0, 0, 0, sp.Rational(41, 64), 0, 0, -sp.Rational(1, 128)],
        [0, 0, 0, 0, 0, 0, sp.Rational(85, 128), -sp.Rational(43, 128), sp.Rational(1, 64)],
        [0, 0, 0, 0, 0, 0, 0, sp.Rational(81, 128), -sp.Rational(43, 64)],
        [0, 0, 0, 0, 0, 0, 0, 0, sp.Rational(83, 128)],
    ])


def positive_definite(matrix):
    return all(matrix[:size, :size].det() > 0 for size in range(1, matrix.rows + 1))


def check_metric_only_witness(phi, blocks, mode_columns):
    labels, lower = lowering()
    p = metric_only_preconditioner()
    assert p.det() != 0
    assert sp.ilcm(*[sp.denom(value) for value in p]) == 256
    assert p * lower == lower * p
    assert all(
        p[row, column] == 0
        for row in range(9)
        for column in range(9)
        if labels[row][0] > labels[column][0]
    )

    weights = (sp.Integer(1), sp.Rational(1, 32))
    energies = [
        weight * (block * p).T * (block * p)
        for weight, block in zip(weights, blocks)
    ]
    frame = energies[0] + energies[1]
    assert positive_definite(frame - sp.Rational(4, 5) * sp.eye(9))
    assert positive_definite(sp.Rational(6, 5) * sp.eye(9) - frame)

    hs_second_moment = sum(sp.trace(energy * energy) for energy in energies)
    assert hs_second_moment == sp.Rational(33840972692577, 4398046511104)
    assert hs_second_moment < sp.Rational(324, 25)
    assert sp.trace(frame * frame) < sp.Rational(324, 25)

    doubled = sp.zeros(18)
    for selected in mode_columns:
        for local_row, global_row in enumerate(selected):
            for local_column, global_column in enumerate(selected):
                doubled[global_row, global_column] = p[local_row, local_column]
    kernel = sp.Matrix.hstack(*phi.nullspace())
    assert kernel.shape == (18, 4)
    assert (phi * doubled * kernel).rank() == 4


def check_report_contract():
    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "q=2 RATIONAL METRIC-ONLY NEAR-ISOMETRY                    FINITE WITNESS",
        "q=2 WEIGHTED HS SECOND MOMENT FOR THAT WITNESS             CONTROLLED",
        "RELATION KERNEL OF THAT WITNESS                            NOT PRESERVED",
        "TYPED q=2 EPSILON<7/17 NEAR-ISOMETRY                       REFUTED",
        "INTEGER OWNER-PRESERVING q=2 SUPPLIER                      NOT SUPPLIED",
        "UNIFORM RationalWeightedRoyFrame                           OPEN",
        "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
    ):
        assert token in body, token


def main():
    columns, phi, blocks, mode_columns = packet()
    assert phi.shape == (16, 18) and phi.rank() == 14
    assert [block.rank() for block in blocks] == [9, 9]
    check_typed_obstruction(columns, phi, blocks, mode_columns)
    check_metric_only_witness(phi, blocks, mode_columns)
    check_report_contract()
    print({
        "q2_metric_only_witness": True,
        "metric_only_frame_interval": ["4/5", "6/5"],
        "metric_only_hs_second_moment": "33840972692577/4398046511104",
        "metric_only_relation_kernel_preserved": False,
        "typed_condition_number_lower_bound": ">12/5",
        "typed_epsilon_below_7/17": False,
        "uniform_rational_weighted_roy_frame": "OPEN",
        "SCHANUEL_PROVED": False,
    })


if __name__ == "__main__":
    main()
