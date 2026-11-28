"""Exact four-step good sector and the first two-sided defect for A=2,z=1."""

from __future__ import annotations

import importlib.util
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_expanded_boundary_closure_e3.py"
REPORT = ROOT / "A2-Z1-FOUR-STEP-GOOD-SECTOR-DEFECT.md"

spec = importlib.util.spec_from_file_location("expanded_e3", SOURCE)
expanded = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(expanded)

K = range(3)
SERIES_PRECISION = 8
SERIES_MASK = (1 << SERIES_PRECISION) - 1


def core_columns(core_order: int, state):
    return [column for column in expanded.WINDOW if column not in state] + [
        (m, k) for m in range(6, core_order + 4) for k in K
    ]


def core_costs(core_order: int, state):
    rows = [(j, a) for j in range(core_order) for a in K]
    columns = core_columns(core_order, state)
    costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in columns
        ]
        for j, a in rows
    ]
    return rows, columns, costs


def optimum(costs):
    dual = expanded.assignment_potentials(costs)
    assert dual is not None
    return dual[0]


def shifted(columns):
    return [(m + 4, k) for m, k in columns]


def coefficient_columns(state, target_state):
    """The 12 bottom-row columns complementary to shifted C_{r,target}."""
    return (
        [column for column in expanded.WINDOW if column not in state]
        + [(6, k) for k in K]
        + shifted(target_state)
    )


def coefficient_costs(core_order: int, state, target_state):
    rows = [(j, a) for j in range(core_order, core_order + 4) for a in K]
    columns = coefficient_columns(state, target_state)
    costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in columns
        ]
        for j, a in rows
    ]
    return costs


def determinant_series(row_groups, columns):
    """Return assignment base and determinant mask relative to that base."""
    labels = [(j, a) for j in row_groups for a in K]
    costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in columns
        ]
        for j, a in labels
    ]
    dual = expanded.assignment_potentials(costs)
    if dual is None:
        return None, 0
    base, row_potentials, column_potentials = dual
    matrix = []
    for i, row in enumerate(costs):
        reduced_row = []
        for j, entry in enumerate(row):
            if entry is None:
                reduced_row.append(0)
            else:
                degree = entry - row_potentials[i] - column_potentials[j]
                reduced_row.append(
                    1 << degree if degree < SERIES_PRECISION else 0
                )
        matrix.append(reduced_row)

    total = 0
    size = len(matrix)
    for pivot_index in range(size):
        candidates = [
            (expanded.valuation(matrix[i][j]), i, j)
            for i in range(pivot_index, size)
            for j in range(pivot_index, size)
            if matrix[i][j]
        ]
        if not candidates:
            return base, 0
        pivot_value, pivot_row, pivot_column = min(candidates)
        matrix[pivot_index], matrix[pivot_row] = (
            matrix[pivot_row],
            matrix[pivot_index],
        )
        for row in matrix:
            row[pivot_index], row[pivot_column] = (
                row[pivot_column],
                row[pivot_index],
            )
        pivot = matrix[pivot_index][pivot_index]
        for i in range(pivot_index + 1, size):
            if not matrix[i][pivot_index]:
                continue
            factor = expanded.quotient(
                matrix[i][pivot_index], pivot, SERIES_PRECISION
            )
            for j in range(pivot_index, size):
                matrix[i][j] ^= expanded.multiply(
                    factor, matrix[pivot_index][j], SERIES_PRECISION
                )
                matrix[i][j] &= SERIES_MASK
        total += pivot_value
        if total >= SERIES_PRECISION:
            return base, 0
        if pivot_value:
            for j in range(pivot_index, size):
                matrix[pivot_index][j] >>= pivot_value

    unit = 1
    for i in range(size):
        unit = expanded.multiply(unit, matrix[i][i], SERIES_PRECISION)
    return base, (unit << total) & SERIES_MASK


def check_signature_bijection() -> None:
    left = set((3, k) for k in K)
    pairs = set()
    levels = Counter()
    for state in expanded.STATES:
        state_set = set(state)
        removed_left = frozenset(left - state_set)
        inserted_right = frozenset(state_set - left)
        assert len(removed_left) == len(inserted_right)
        pair = (removed_left, inserted_right)
        assert pair not in pairs
        pairs.add(pair)
        levels[len(removed_left)] += 1
    assert len(pairs) == 84
    assert levels == Counter({0: 1, 1: 18, 2: 45, 3: 20})


def check_four_step_partition_and_entry_identity() -> None:
    # This is the index and entry identity behind the all-r good-sector
    # Laplace formula.  Checking four residues is enough for the Hasse mask;
    # the exponent identity is symbolic: j(m+4)=jm+4j.
    for core_order in range(7, 11):
        for state in expanded.STATES:
            old_columns = core_columns(core_order, state)
            new_columns = core_columns(core_order + 4, state)
            insertion = coefficient_columns(state, state)
            assert len(old_columns) == 3 * core_order
            assert len(insertion) == 12
            assert set(shifted(old_columns)).isdisjoint(insertion)
            assert set(shifted(old_columns)) | set(insertion) == set(new_columns)

            for j in range(core_order):
                for a in K:
                    for m, k in old_columns:
                        assert expanded.bit(m + 4, a) == expanded.bit(m, a)
                        if expanded.bit(m, a) & expanded.bit(j, k):
                            assert j * (m + 4) == j * m + 4 * j

        # Every target state gives another good 3r-column subset, and its
        # complement is exactly the advertised 12-column coefficient block.
        state = expanded.STATES[17]
        new_set = set(core_columns(core_order + 4, state))
        for target_state in expanded.STATES:
            good = set(shifted(core_columns(core_order, target_state)))
            bottom = set(coefficient_columns(state, target_state))
            assert good.isdisjoint(bottom)
            assert good | bottom == new_set


def check_first_retained_crossing_and_defect() -> None:
    core_order = 7
    state = ((3, 1), (3, 2), (4, 0))
    _, old_columns, old_costs = core_costs(core_order, state)
    new_rows, new_columns, new_costs = core_costs(core_order + 4, state)
    old_optimum = optimum(old_costs)
    new_optimum = optimum(new_costs)
    row_shift = 4 * sum(j for j in range(core_order) for _ in K)

    image = set(shifted(old_columns))
    leftover = [column for column in new_columns if column not in image]
    bottom_rows = [row for row in new_rows if row[0] >= core_order]
    local_costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in leftover
        ]
        for j, a in bottom_rows
    ]
    local_optimum = optimum(local_costs)
    assert (old_optimum, row_shift, local_optimum) == (360, 252, 547)
    assert new_optimum == 1158
    assert old_optimum + row_shift + local_optimum == new_optimum + 1

    # The full 84-state good sector repairs that one-unit failure at the
    # assignment minimum.
    good_values = []
    for target_state in expanded.STATES:
        _, _, target_costs = core_costs(core_order, target_state)
        good_values.append(
            optimum(target_costs)
            + row_shift
            + optimum(coefficient_costs(core_order, state, target_state))
        )
    assert min(good_values) == new_optimum

    # Nevertheless the good sector is not coefficient-closed through q^3.
    # Force an old row to use the bad insertion column (6,2).  This column is
    # neither in the shifted old core nor among shifted target-state slots.
    forced_row = (6, 2)
    forced_column = (6, 2)
    row_index = new_rows.index(forced_row)
    column_index = new_columns.index(forced_column)
    forced_cost = new_costs[row_index][column_index]
    assert forced_cost == 36
    residual = [
        [entry for j, entry in enumerate(row) if j != column_index]
        for i, row in enumerate(new_costs)
        if i != row_index
    ]
    assert optimum(residual) == 1123
    assert forced_cost + optimum(residual) == new_optimum + 1


def check_actual_coefficient_counterexample() -> None:
    core_order = 7
    state = ((3, 0), (4, 0), (5, 0))
    base, full = determinant_series(
        range(core_order + 4), core_columns(core_order + 4, state)
    )
    assert (base, full) == (1141, 0b1010000)

    row_shift = 6 * core_order * (core_order - 1)
    good = 0
    for target_state in expanded.STATES:
        old_base, old_series = determinant_series(
            range(core_order), core_columns(core_order, target_state)
        )
        coefficient_base, coefficient_series = determinant_series(
            range(core_order, core_order + 4),
            coefficient_columns(state, target_state),
        )
        if old_base is None or coefficient_base is None:
            continue
        degree = old_base + row_shift + coefficient_base - base
        if degree < SERIES_PRECISION:
            product = expanded.multiply(
                old_series, coefficient_series, SERIES_PRECISION
            )
            good ^= (product << degree) & SERIES_MASK
    assert good == 0b0011000
    remainder = full ^ good
    assert remainder == 0b1001000
    assert expanded.valuation(remainder) == 3


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "84-state good-sector Laplace identity                 PROVED ALL r>=3",
        "84-only coefficient cocycle through excess three     FALSE AS STATED",
        "first retained two-sided defect gap                  EXACTLY ONE",
        "first literal 84-sector coefficient mismatch       DEGREE THREE",
        "uniform all-r Hungarian potentials                    OPEN",
        "PBH                                                   NOT CLAIMED",
        "Schanuel                                              NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_signature_bijection()
    check_four_step_partition_and_entry_identity()
    check_first_retained_crossing_and_defect()
    check_actual_coefficient_counterexample()
    check_report_contract()
    print(
        "A2 four-step good-sector/defect check passed: the exact 84-state "
        "Laplace sector exists; a retained excess-one defect defeats "
        "estimates-only deletion, and a separate state gives a literal "
        "coefficient mismatch at relative degree three."
    )


if __name__ == "__main__":
    main()
