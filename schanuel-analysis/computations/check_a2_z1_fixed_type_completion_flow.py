"""Fixed twelve-row min-cost-flow decomposition of the completion gap."""

from __future__ import annotations

import importlib.util
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_support_age_defect_extension.py"
REPORT = ROOT / "A2-Z1-FIXED-TYPE-COMPLETION-FLOW.md"

spec = importlib.util.spec_from_file_location("support_age", SOURCE)
support_age = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(support_age)

two_sided = support_age.two_sided


def coefficient_costs(core_order: int, columns):
    rows = [
        (core_order + offset, derivative)
        for offset in range(4)
        for derivative in support_age.K
    ]
    costs = [
        [
            j * m
            if support_age.expanded.bit(m, derivative)
            & support_age.expanded.bit(j, label)
            else None
            for m, label in columns
        ]
        for j, derivative in rows
    ]
    return rows, costs


def fixed_flow_costs(core_order: int, columns):
    """Remove the row-independent r*m part from every column."""
    rows = [
        (offset, derivative)
        for offset in range(4)
        for derivative in support_age.K
    ]
    costs = [
        [
            offset * m
            if support_age.expanded.bit(m, derivative)
            & support_age.expanded.bit(core_order + offset, label)
            else None
            for m, label in columns
        ]
        for offset, derivative in rows
    ]
    return rows, costs


def completion_data(core_order: int, target, source):
    target_columns = set(
        support_age.generalized_columns(core_order + 4, target)
    )
    shifted_source = {
        (m + 4, label)
        for m, label in support_age.generalized_columns(core_order, source)
    }
    if not shifted_source <= target_columns:
        return None
    bottom_columns = sorted(target_columns - shifted_source)
    assert len(bottom_columns) == 12

    _, full_costs = coefficient_costs(core_order, bottom_columns)
    _, flow_costs = fixed_flow_costs(core_order, bottom_columns)
    full_dual = two_sided.robust_dual(full_costs)
    flow_dual = two_sided.robust_dual(flow_costs)
    if full_dual is None or flow_dual is None:
        return None
    full_base = full_dual[0]
    beta, row_potentials, column_potentials = flow_dual
    column_moment = sum(m for m, _ in bottom_columns)
    assert full_base == core_order * column_moment + beta

    # Explicit 24-variable dual certificate for beta.
    assert beta == sum(row_potentials) + sum(column_potentials)
    for i, row in enumerate(flow_costs):
        for j, entry in enumerate(row):
            if entry is not None:
                assert row_potentials[i] + column_potentials[j] <= entry
    return bottom_columns, column_moment, beta, full_base


def assignment_base(core_order: int, state):
    _, _, costs = support_age.generalized_costs(core_order, state)
    return two_sided.scipy_optimum(costs)


def gamma(core_order: int, target, source):
    data = completion_data(core_order, target, source)
    if data is None:
        return None
    _, moment, beta, _ = data
    source_base = assignment_base(core_order, source)
    target_base = assignment_base(core_order + 4, target)
    if source_base is None or target_base is None:
        return None
    return (
        source_base
        + 6 * core_order * (core_order - 1)
        + core_order * moment
        + beta
        - target_base
    )


def prefix_lengths(holes):
    values = []
    holes = set(holes)
    for base in range(3, 7):
        for label in support_age.K:
            length = 0
            while (base + 4 * length, label) in holes:
                length += 1
            values.append(length)
    return tuple(values)


def check_fixed_flow_identity() -> None:
    examples = (
        (
            ((), ((3, 0), (4, 0), (5, 0))),
            ((), ((3, 0), (3, 1), (4, 0))),
        ),
        (
            (
                ((2, 2),),
                ((3, 0), (3, 1), (4, 0), (5, 0)),
            ),
            (
                ((0, 1),),
                ((3, 0), (3, 2), (4, 0), (4, 1)),
            ),
        ),
        (
            ((), ((3, 1), (3, 2), (4, 2))),
            ((), ((3, 2), (4, 2), (7, 2))),
        ),
    )
    for core_order in (6, 7, 10, 14, 18):
        for target, source in examples:
            data = completion_data(core_order, target, source)
            if data is not None:
                # completion_data checks the full equality and its dual.
                _, moment, beta, full_base = data
                assert full_base == core_order * moment + beta


def check_finite_dangerous_family_audit() -> None:
    family, generations, _, cache = support_age.finite_closure()
    assert [len(generation) for generation in generations] == [32, 3, 0]
    distributions = {}
    for core_order in range(7, 11):
        edge_count = 0
        e_sizes = Counter()
        maximum_prefix = 0
        for target in family:
            records, _ = cache[(core_order, target)]
            for source in records:
                edge_count += 1
                e_sizes[len(source[0])] += 1
                maximum_prefix = max(maximum_prefix, max(prefix_lengths(source[1])))
        distributions[core_order] = (edge_count, e_sizes, maximum_prefix)
    assert distributions == {
        7: (2411, Counter({0: 1602, 1: 809}), 1),
        8: (1451, Counter({0: 857, 1: 594}), 1),
        9: (932, Counter({0: 780, 1: 152}), 1),
        10: (466, Counter({0: 303, 1: 162, 2: 1}), 1),
    }


def check_first_repeated_prefix_example() -> None:
    target = ((), ((3, 1), (3, 2), (4, 2)))
    source = ((), ((3, 2), (4, 2), (7, 2)))
    assert max(prefix_lengths(source[1])) == 2
    # Exact finite certificates in one residue class.  Constancy is not used
    # as an all-order inference.
    assert [gamma(core_order, target, source) for core_order in (6, 10, 14, 18)] == [
        9,
        9,
        9,
        9,
    ]


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "fixed 12-row min-cost flow decomposition             PROVED ALL r",
        "flow dual variables                                            24",
        "ell<=1 and |E|<=2 on r=7..10                      VERIFIED FINITE",
        "ell<=1 and |E|<=2 all-order                              OPEN",
        "repeated-prefix exact gap                                     NINE",
        "PBH                                                   NOT CLAIMED",
        "Schanuel                                              NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_fixed_flow_identity()
    check_finite_dangerous_family_audit()
    check_first_repeated_prefix_example()
    check_report_contract()
    print(
        "A2 fixed-type completion-flow check passed: every coefficient "
        "block splits into r times its column moment plus a fixed 12-row "
        "flow beta; the r=7..10 low-gap family has ell<=1 and |E|<=2."
    )


if __name__ == "__main__":
    main()
