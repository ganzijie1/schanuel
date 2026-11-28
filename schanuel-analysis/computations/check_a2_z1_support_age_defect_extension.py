"""Support-age and generalized-corner extension of the A2 four-step graph."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_two_sided_signature_cocycle.py"
REPORT = ROOT / "A2-Z1-SUPPORT-AGE-DEFECT-EXTENSION.md"

spec = importlib.util.spec_from_file_location("two_sided", SOURCE)
two_sided = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(two_sided)

expanded = two_sided.expanded
four_step = two_sided.four_step
K = range(3)
MAX_DEGREE = 3


def generalized_columns(core_order: int, state):
    """Columns of G_r(E,H), where |H|=|E|+3."""
    low_columns, holes = state
    bulk = {(m, k) for m in range(3, core_order + 4) for k in K}
    low_columns = set(low_columns)
    holes = set(holes)
    assert all(m < 3 for m, _ in low_columns)
    assert holes <= bulk
    assert len(holes) == len(low_columns) + 3
    columns = sorted(low_columns | (bulk - holes))
    assert len(columns) == 3 * core_order
    return columns


def generalized_costs(core_order: int, state):
    rows = [(j, a) for j in range(core_order) for a in K]
    columns = generalized_columns(core_order, state)
    costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in columns
        ]
        for j, a in rows
    ]
    return rows, columns, costs


def source_from_old_columns(core_order: int, old_columns):
    """Invert the four-column shift and return the exact source corner."""
    shifted_down = {(m - 4, k) for m, k in old_columns}
    bulk = {(m, k) for m in range(3, core_order + 4) for k in K}
    low_columns = tuple(sorted(column for column in shifted_down if column[0] < 3))
    holes = tuple(sorted(bulk - shifted_down))
    assert not {column for column in shifted_down if column[0] > core_order + 3}
    assert len(holes) == len(low_columns) + 3
    return low_columns, holes


def outgoing(core_order: int, target):
    """All source corners entering target through assignment degree <= 3."""
    rows, columns, costs = generalized_costs(core_order + 4, target)
    dual = two_sided.robust_dual(costs)
    if dual is None:
        return {}, None
    global_base, row_potentials, column_potentials = dual

    # Columns below seven are precisely the nine-column insertion corner for
    # every admissible (E,H); all other columns form the shifted-old side.
    insertion_indices = {
        index for index, (m, _) in enumerate(columns) if m < 7
    }
    assert len(insertion_indices) == 9
    bottom_rows = [i for i, (j, _) in enumerate(rows) if j >= core_order]
    old_rows = [i for i, (j, _) in enumerate(rows) if j < core_order]
    candidates = sorted(
        {
            column_index
            for i in bottom_rows
            for column_index, entry in enumerate(costs[i])
            if entry is not None
            and entry - row_potentials[i] - column_potentials[column_index]
            <= MAX_DEGREE
        }
    )
    assert len(candidates) <= 18

    dp = {0: 0}
    for i in bottom_rows:
        next_dp = {}
        for mask, cost in dp.items():
            for local_index, column_index in enumerate(candidates):
                if mask & (1 << local_index):
                    continue
                entry = costs[i][column_index]
                if entry is None:
                    continue
                reduced = entry - row_potentials[i] - column_potentials[column_index]
                new_cost = cost + reduced
                if new_cost > MAX_DEGREE:
                    continue
                new_mask = mask | (1 << local_index)
                next_dp[new_mask] = min(next_dp.get(new_mask, two_sided.INF), new_cost)
        dp = next_dp

    answer = {}
    all_indices = set(range(len(columns)))
    for mask, bottom_cost in dp.items():
        bottom_indices = {
            candidates[local_index]
            for local_index in range(len(candidates))
            if mask & (1 << local_index)
        }
        old_indices = sorted(all_indices - bottom_indices)
        old_cost = two_sided.scipy_optimum(
            [
                [
                    None
                    if costs[i][column_index] is None
                    else costs[i][column_index]
                    - row_potentials[i]
                    - column_potentials[column_index]
                    for column_index in old_indices
                ]
                for i in old_rows
            ]
        )
        if old_cost is None or old_cost + bottom_cost > MAX_DEGREE:
            continue
        old_columns = {columns[index] for index in old_indices}
        source = source_from_old_columns(core_order, old_columns)
        answer[source] = min(answer.get(source, two_sided.INF), old_cost + bottom_cost)
    return answer, global_base


STANDARD_STATES = {((), tuple(state)) for state in expanded.STATES}


def finite_closure(seed=STANDARD_STATES):
    """Close a seed under the first stable residue cycle."""
    family = set(seed)
    frontier = set(seed)
    cache = {}
    generations = []
    witnesses = {}
    while frontier:
        new_states = set()
        for target in frontier:
            for core_order in range(7, 11):
                records, base = outgoing(core_order, target)
                cache[(core_order, target)] = (records, base)
                for source, degree in records.items():
                    if source not in family:
                        new_states.add(source)
                        witnesses.setdefault(source, (core_order, target, degree))
        generations.append(new_states)
        family.update(new_states)
        frontier = new_states
    return family, generations, witnesses, cache


def transition_graph(core_order: int, family, cache=None):
    records = {}
    bases = {}
    for target in family:
        cached = None if cache is None else cache.get((core_order, target))
        if cached is None:
            cached = outgoing(core_order, target)
        outgoing_records, base = cached
        bases[target] = base
        for source, degree in outgoing_records.items():
            records[(target, source)] = degree
    return records, bases


def digest(records) -> str:
    payload = [
        [repr(edge), degree]
        for edge, degree in sorted(records.items(), key=lambda item: repr(item[0]))
    ]
    return hashlib.sha256(
        json.dumps(payload, separators=(",", ":")).encode("ascii")
    ).hexdigest()


EXPECTED_DIGESTS = {
    7: "369836eb4d12315feb0389f40f99e0f8e19366570e12b36506ca42e1d309483e",
    8: "395c3ebc1f670acb77e58c2f03c8d9c0aa4732d097f0e568b2fb162351d0943c",
    9: "208b78c7601f2470614bb715d8a5ecad7c099d0c374e1331f489925f639fce28",
    10: "ab54ed2a1fbb3c8e365ff7d71020ef987ac7c0a349bce1ca4fc9457bb7916f86",
}


def check_family_and_graphs():
    family, generations, witnesses, cache = finite_closure()
    assert [len(generation) for generation in generations] == [32, 3, 0]
    assert len(family) == 119
    assert Counter(len(low) for low, _ in family) == Counter({0: 84, 1: 34, 2: 1})
    level_two = [state for state in family if len(state[0]) == 2]
    assert level_two == [
        (
            ((1, 1), (2, 1)),
            ((3, 0), (3, 1), (3, 2), (4, 0), (4, 2)),
        )
    ]

    graphs = {}
    bases = {}
    for core_order in range(7, 11):
        graph, graph_bases = transition_graph(core_order, family, cache)
        graphs[core_order] = graph
        bases[core_order] = graph_bases
        graph_digest = digest(graph)
        if EXPECTED_DIGESTS[core_order].startswith("TO_FILL"):
            print(core_order, len(graph), graph_digest)
        else:
            assert graph_digest == EXPECTED_DIGESTS[core_order]

    exceptional_target = ((), ((3, 0), (4, 0), (5, 0)))
    assert bases[9][exceptional_target] is None

    # E alone (and therefore a scalar defect age) is insufficient: this
    # target creates the unique level-two source, while another target with
    # the same E at the same order does not.
    creating_target = (
        ((2, 1),),
        ((3, 0), (3, 2), (4, 0), (5, 0)),
    )
    source_two = level_two[0]
    assert graphs[10][(creating_target, source_two)] == 3
    same_e_noncreator = next(
        target
        for target in family
        if target[0] == creating_target[0]
        and target != creating_target
        and (target, source_two) not in graphs[10]
    )
    assert same_e_noncreator[1] != creating_target[1]
    return family, graphs, bases, witnesses, creating_target, source_two


def check_symbolic_support_translation(family, graphs) -> None:
    """Check the r-independent set formula behind every audited edge."""
    four_level_corner = {(m, k) for m in range(3, 7) for k in K}
    for core_order, graph in graphs.items():
        for target, source in graph:
            target_low, target_holes = map(set, target)
            source_low, source_holes = map(set, source)
            shifted_source = {
                (m + 4, k)
                for m, k in generalized_columns(core_order, source)
            }
            target_columns = set(generalized_columns(core_order + 4, target))
            assert shifted_source <= target_columns
            actual_bottom = target_columns - shifted_source
            target_corner = target_low | (four_level_corner - target_holes)
            expected_bottom = (
                target_corner - {(m + 4, k) for m, k in source_low}
            ) | {(m + 4, k) for m, k in source_holes}
            assert actual_bottom == expected_bottom
            assert len(expected_bottom) == 12

    # The 119 states are a degree-filtered family, not an untruncated support
    # closure.  This explicit Laurent-corner source is a genuine
    # support edge at r=7 but lies outside the family; its assignment gap is
    # seventeen, hence it is harmless only after the degree-three filter.
    target = ((), ((3, 0), (4, 0), (5, 0)))
    external = (
        ((-1, 1),),
        ((3, 0), (3, 1), (3, 2), (4, 0)),
    )
    assert external not in family
    core_order = 7
    target_columns = set(generalized_columns(core_order + 4, target))
    shifted_external = {
        (m + 4, k) for m, k in generalized_columns(core_order, external)
    }
    assert shifted_external <= target_columns
    bottom_columns = sorted(target_columns - shifted_external)
    _, _, source_costs = generalized_costs(core_order, external)
    source_base = two_sided.scipy_optimum(source_costs)
    bottom_rows = [(j, a) for j in range(core_order, core_order + 4) for a in K]
    bottom_costs = [
        [
            j * m if expanded.bit(m, a) & expanded.bit(j, k) else None
            for m, k in bottom_columns
        ]
        for j, a in bottom_rows
    ]
    bottom_base = two_sided.scipy_optimum(bottom_costs)
    _, _, target_costs = generalized_costs(core_order + 4, target)
    target_base = two_sided.scipy_optimum(target_costs)
    assert (source_base, bottom_base, target_base) == (343, 563, 1141)
    assert source_base + 6 * core_order * (core_order - 1) + bottom_base - target_base == 17


def determinant_series(core_order: int, state):
    return four_step.determinant_series(
        range(core_order), generalized_columns(core_order, state)
    )


def edge_series(core_order: int, target, source, target_base: int):
    source_columns = generalized_columns(core_order, source)
    old_columns = sorted((m + 4, k) for m, k in source_columns)
    target_columns = generalized_columns(core_order + 4, target)
    bottom_columns = sorted(set(target_columns) - set(old_columns))
    assert len(bottom_columns) == 12
    source_base, source_series = determinant_series(core_order, source)
    bottom_base, bottom_series = four_step.determinant_series(
        range(core_order, core_order + 4), bottom_columns
    )
    assert source_base is not None and bottom_base is not None
    row_shift = 6 * core_order * (core_order - 1)
    shift = source_base + row_shift + bottom_base - target_base
    if shift >= four_step.SERIES_PRECISION:
        return 0
    product = expanded.multiply(
        source_series, bottom_series, four_step.SERIES_PRECISION
    )
    return (product << shift) & four_step.SERIES_MASK


def check_coefficient_routing(graphs, bases, creating_target, source_two):
    target = ((), ((3, 0), (4, 0), (5, 0)))
    entrant_sources = {
        ((), ((3, 0), (3, 1), (4, 0))),
        ((), ((3, 0), (4, 0), (4, 1))),
        ((), ((3, 0), (3, 2), (4, 0))),
        (
            ((2, 2),),
            ((3, 0), (3, 1), (3, 2), (4, 0)),
        ),
    }
    entrant_records, entrant_base = outgoing(13, target)
    assert entrant_base == 3676
    actual_sources = set(entrant_records)
    assert actual_sources == entrant_sources

    series = {
        source: edge_series(13, target, source, entrant_base)
        for source in entrant_sources
    }
    standard_sum = 0
    defect_sum = 0
    for source, value in series.items():
        if source[0]:
            defect_sum ^= value
        else:
            standard_sum ^= value
    # All q^2 mass is routed through existing standard 84-sector sources;
    # the sole genuine defect source vanishes through degree seven.
    assert standard_sum & 0b1111 == 0b0100
    assert defect_sum == 0

    full_base, full_series = determinant_series(17, target)
    assert (full_base, full_series & 0b1111) == (3676, 0b0100)

    # The unique level-two state is assignment-visible at degree three but
    # coefficient-invisible through degree three (indeed through degree five).
    value = edge_series(10, creating_target, source_two, bases[10][creating_target])
    assert value == 0b11000000
    assert value & 0b1111 == 0

    # The first coefficient-active genuine defect is the old r=7 q^3 repair.
    old_target = target
    active_defect = (
        ((2, 2),),
        ((3, 0), (3, 1), (4, 0), (4, 2)),
    )
    assert graphs[7][(old_target, active_defect)] == 2
    assert edge_series(7, old_target, active_defect, bases[7][old_target]) & 0b1111 == 0b1000


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "generalized state G_r(E,H)                         DEFINED ALL r",
        "q^2 entrant routed by three standard sources                 PROVED",
        "scalar support-age or E-only extension                        FALSE",
        "minimal audited closed family                         119 STATES",
        "audited closure range                                      r=7..10",
        "all-order closure of the 119-state family                       OPEN",
        "PBH                                                    NOT CLAIMED",
        "Schanuel                                               NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    family, graphs, bases, _, creating_target, source_two = check_family_and_graphs()
    check_symbolic_support_translation(family, graphs)
    check_coefficient_routing(graphs, bases, creating_target, source_two)
    check_report_contract()
    print(
        "A2 support-age/defect extension passed: q^2 is routed by three "
        "standard sources, scalar age is insufficient, and the audited "
        "closure has 119 generalized states with one level-two corner."
    )


if __name__ == "__main__":
    main()
