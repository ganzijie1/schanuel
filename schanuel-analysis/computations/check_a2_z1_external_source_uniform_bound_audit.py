"""Counterexample to an edgewise bound and the exact completion replacement."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_support_age_defect_extension.py"
REPORT = ROOT / "A2-Z1-EXTERNAL-SOURCE-UNIFORM-BOUND-AUDIT.md"

spec = importlib.util.spec_from_file_location("support_age", SOURCE)
support_age = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(support_age)

two_sided = support_age.two_sided

TARGET = (
    ((2, 2),),
    ((3, 0), (3, 1), (4, 0), (5, 0)),
)
EXTERNAL_SOURCE = (
    ((0, 1),),
    ((3, 0), (3, 2), (4, 0), (4, 1)),
)


def forced_assignment(core_order: int):
    rows, columns, costs = support_age.generalized_costs(core_order + 4, TARGET)
    base, row_potentials, column_potentials = two_sided.robust_dual(costs)
    forced_row = rows.index((core_order - 1, 0))
    forced_column = columns.index((4, 1))
    forced_cost = costs[forced_row][forced_column]
    assert forced_cost is not None
    reduced_cost = (
        forced_cost
        - row_potentials[forced_row]
        - column_potentials[forced_column]
    )

    residual_rows = [i for i in range(len(rows)) if i != forced_row]
    residual_columns = [j for j in range(len(columns)) if j != forced_column]
    residual = np.asarray(
        [
            [
                two_sided.INF if costs[i][j] is None else costs[i][j]
                for j in residual_columns
            ]
            for i in residual_rows
        ],
        dtype=np.int64,
    )
    row_indices, column_indices = linear_sum_assignment(residual)
    residual_value = sum(
        int(residual[i, j]) for i, j in zip(row_indices, column_indices)
    )
    assert residual_value < two_sided.INF
    matching = [(forced_row, forced_column)] + [
        (residual_rows[i], residual_columns[j])
        for i, j in zip(row_indices, column_indices)
    ]
    old_columns = {
        columns[j] for i, j in matching if rows[i][0] < core_order
    }
    source = support_age.source_from_old_columns(core_order, old_columns)
    return base, reduced_cost, forced_cost + residual_value, source


def source_factor_bases(core_order: int):
    _, _, source_costs = support_age.generalized_costs(
        core_order, EXTERNAL_SOURCE
    )
    source_base = two_sided.scipy_optimum(source_costs)
    target_columns = set(
        support_age.generalized_columns(core_order + 4, TARGET)
    )
    shifted_source = {
        (m + 4, k)
        for m, k in support_age.generalized_columns(
            core_order, EXTERNAL_SOURCE
        )
    }
    assert shifted_source <= target_columns
    bottom_columns = sorted(target_columns - shifted_source)
    bottom_rows = [
        (j, a)
        for j in range(core_order, core_order + 4)
        for a in support_age.K
    ]
    bottom_costs = [
        [
            j * m
            if support_age.expanded.bit(m, a)
            & support_age.expanded.bit(j, k)
            else None
            for m, k in bottom_columns
        ]
        for j, a in bottom_rows
    ]
    bottom_base = two_sided.scipy_optimum(bottom_costs)
    assert source_base is not None and bottom_base is not None
    return source_base, bottom_base


def expected_bases(n: int):
    target = 32 * n**3 + 408 * n**2 + 1647 * n + 2172
    source = 32 * n**3 + 312 * n**2 + 923 * n + 870
    bottom = 268 * n + 778
    return target, source, bottom


def check_edge_counterexample_and_completion() -> None:
    # Three consecutive instances establish exact finite certificates.  The
    # displayed polynomial continuation is recorded as an observed template,
    # not used as an all-order proof.
    for n, core_order in enumerate((10, 14, 18)):
        target_base, reduced_cost, forced_base, source = forced_assignment(
            core_order
        )
        source_base, bottom_base = source_factor_bases(core_order)
        assert source == EXTERNAL_SOURCE
        assert reduced_cost == 3
        assert forced_base - target_base == 16
        assert (target_base, source_base, bottom_base) == expected_bases(n)
        row_shift = 6 * core_order * (core_order - 1)
        assert source_base + row_shift + bottom_base == forced_base


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "edgewise external reduced-cost bound >=4                 FALSE",
        "forced complete-source gap                                  16",
        "correct replacement invariant                 COMPLETION GAP",
        "all-order external-source degree bound                       OPEN",
        "PBH                                                    NOT CLAIMED",
        "Schanuel                                               NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_edge_counterexample_and_completion()
    check_report_contract()
    print(
        "A2 external-source audit passed: an external edge has reduced "
        "cost 3, but its exact forced completion is the same external "
        "corner and has normalized gap 16 at r=10,14,18."
    )


if __name__ == "__main__":
    main()
