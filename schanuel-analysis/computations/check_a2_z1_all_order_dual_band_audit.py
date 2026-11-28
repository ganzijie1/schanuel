"""Held-out period and low-reduced-cost band audit for A=2, z=1."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_expanded_boundary_closure_e3.py"
REPORT = ROOT / "A2-Z1-ALL-ORDER-DUAL-BAND-AUDIT.md"

spec = importlib.util.spec_from_file_location("expanded_e3", SOURCE)
expanded = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(expanded)


def core_costs(core_order: int, state):
    total_order = core_order + 4
    columns = [column for column in expanded.WINDOW if column not in state]
    columns += [
        (m, k)
        for m in range(6, total_order)
        for k in range(3)
    ]
    labels = [(j, a) for j in range(core_order) for a in range(3)]
    costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in columns
        ]
        for j, a in labels
    ]
    return labels, columns, costs


def check_held_out_cycle() -> None:
    expected_counts = {
        15: (3, 3, 0, 15),
        16: (1, 1, 0, 3),
        17: (1, 0, 0, 4),
        18: (1, 1, 0, 3),
    }
    for core_order in range(15, 19):
        signature = expanded.near_signature(core_order)
        assert signature == expanded.EXPECTED[core_order - 8]
        assert tuple(sum(e == degree for e, _ in signature) for degree in range(4)) == (
            expected_counts[core_order]
        )


def check_held_out_dual_bands() -> None:
    expected_bands = {
        15: (0, 6),
        16: (0, 6),
        17: (-1, 7),
        18: (-1, 6),
    }
    for core_order, expected in expected_bands.items():
        lower, upper = 10**6, -10**6
        for state in expanded.STATES:
            labels, columns, costs = core_costs(core_order, state)
            dual = expanded.assignment_potentials(costs)
            assert dual is not None
            _, row_potentials, column_potentials = dual
            for i, (j, _) in enumerate(labels):
                for column_index, (m, _) in enumerate(columns):
                    cost = costs[i][column_index]
                    if cost is None:
                        continue
                    reduced = cost - row_potentials[i] - column_potentials[column_index]
                    assert reduced >= 0
                    if reduced <= 3:
                        offset = j + m - core_order
                        lower = min(lower, offset)
                        upper = max(upper, offset)
        assert (lower, upper) == expected


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "dual low-excess deletion lemma                         PROVED ALL SIZES",
        "held-out typed cycle r=15..18 -> lists at r=7..10     EXACT",
        "strict counterexample in first held-out period       NOT FOUND",
        "uniform all-r dual potentials                           OPEN",
        "all-order ExpandedBoundaryClosure(3)                     OPEN",
        "Schanuel                                           NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_held_out_cycle()
    check_held_out_dual_bands()
    check_report_contract()
    print(
        "A2 all-order dual-band audit passed: the independent r=15..18 "
        "cycle preserves all typed states and every reduced-cost<=3 edge "
        "lies in the certified fixed-width bands; all-order transfer open."
    )


if __name__ == "__main__":
    main()
