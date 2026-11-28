"""Complete low-degree two-sided signature graph for the A=2,z=1 core.

The enumeration is deliberately split at the twelve new rows.  Their
reduced-cost <= 3 neighbourhood has at most eighteen columns in the audited
range, so a subset dynamic program replaces an exponential scan of all
Laplace subsets.  Every surviving bottom-column set determines the two-sided
signature uniquely; a rectangular assignment then checks its old-row
complement.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_four_step_good_sector_defect.py"
REPORT = ROOT / "A2-Z1-TWO-SIDED-SIGNATURE-COCYCLE.md"

spec = importlib.util.spec_from_file_location("four_step_defect", SOURCE)
four_step = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(four_step)

expanded = four_step.expanded
K = range(3)
INF = 10**9
MAX_DEGREE = 3


def scipy_optimum(costs: list[list[int | None]]) -> int | None:
    """Exact assignment optimum, with an explicit infeasibility check."""
    matrix = np.asarray(
        [[INF if entry is None else entry for entry in row] for row in costs],
        dtype=np.int64,
    )
    row_indices, column_indices = linear_sum_assignment(matrix)
    value = sum(int(matrix[i, j]) for i, j in zip(row_indices, column_indices))
    return None if value >= INF else value


def robust_dual(costs: list[list[int | None]]):
    """Guard the legacy Hungarian routine against structurally singular input."""
    optimum = scipy_optimum(costs)
    if optimum is None:
        return None
    dual = expanded.assignment_potentials(costs)
    assert dual is not None and dual[0] == optimum
    return dual


def signature_key(core_order: int, state, insertion_used, shifted_used):
    bottom_rows = tuple((j % 4, a) for j in range(core_order, core_order + 4) for a in K)
    insertion_residues = tuple((m % 4, k) for m, k in insertion_used)
    shifted_residues = tuple((m % 4, k) for m, k in shifted_used)
    return (
        core_order % 4,
        tuple(state),
        tuple(insertion_used),
        tuple(shifted_used),
        bottom_rows,
        insertion_residues,
        shifted_residues,
    )


def reachable_signatures(core_order: int, state):
    """All and only Laplace signatures of assignment excess at most three."""
    rows, columns, costs = four_step.core_costs(core_order + 4, state)
    dual = robust_dual(costs)
    if dual is None:
        return {}, None
    global_base, row_potentials, column_potentials = dual

    insertion = set(
        [column for column in expanded.WINDOW if column not in state]
        + [(6, k) for k in K]
    )
    shifted_old = set(columns) - insertion
    bottom_rows = [i for i, (j, _) in enumerate(rows) if j >= core_order]
    old_rows = [i for i, (j, _) in enumerate(rows) if j < core_order]

    # Every matching of total reduced cost <= 3 uses only these columns on
    # the bottom rows.  In the audited graph this set has size at most 18.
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

    # mask -> minimum reduced cost for matching the processed bottom rows.
    dp = {0: 0}
    for i in bottom_rows:
        next_dp: dict[int, int] = {}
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
                next_dp[new_mask] = min(next_dp.get(new_mask, INF), new_cost)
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
        old_reduced_costs = [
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
        old_cost = scipy_optimum(old_reduced_costs)
        if old_cost is None or old_cost + bottom_cost > MAX_DEGREE:
            continue

        bottom_columns = {columns[index] for index in bottom_indices}
        insertion_used = tuple(sorted(insertion - bottom_columns))
        shifted_used = tuple(sorted(bottom_columns & shifted_old))
        assert len(shifted_used) == len(insertion_used) + 3
        key = signature_key(core_order, state, insertion_used, shifted_used)
        assert key not in answer
        answer[key] = old_cost + bottom_cost
    return answer, global_base


def graph(core_order: int):
    answer = {}
    bases = {}
    for state in expanded.STATES:
        records, base = reachable_signatures(core_order, state)
        answer.update(records)
        bases[tuple(state)] = base
    return answer, bases


def graph_digest(records) -> str:
    payload = [
        [repr(key), degree]
        for key, degree in sorted(records.items(), key=lambda item: repr(item[0]))
    ]
    return hashlib.sha256(
        json.dumps(payload, separators=(",", ":")).encode("ascii")
    ).hexdigest()


EXPECTED_COUNTS = {
    7: (1767, (238, 261, 196, 1072)),
    8: (1011, (87, 124, 177, 623)),
    9: (664, (95, 18, 93, 458)),
    10: (342, (90, 38, 105, 109)),
    11: (1767, (238, 261, 196, 1072)),
    12: (1011, (87, 124, 177, 623)),
    13: (668, (96, 18, 94, 460)),
    14: (342, (90, 38, 105, 109)),
}

# Filled from the canonical serialization above.  These are graph hashes,
# not random test fixtures: changing any T/I/D/residue/excess field changes
# the digest.
EXPECTED_DIGESTS = {
    7: "7998ef01c0772159d2e78e2d247c4868329f314fa3d132f8a6af240f2d4e0bac",
    8: "a9516225b05b2115c79fe4a7eac4322ce37aeb42fc4bd38581b0d3f59ecc6009",
    9: "3bb78d024b8b1727f4aea562bcebde9a214eb29bc75f7842ca61b27caff0a1de",
    10: "f63858c883ef1a9b66d3e0c900d67720d606d0b4c82632ff56c9b739c8a11eba",
    11: "7998ef01c0772159d2e78e2d247c4868329f314fa3d132f8a6af240f2d4e0bac",
    12: "a9516225b05b2115c79fe4a7eac4322ce37aeb42fc4bd38581b0d3f59ecc6009",
    13: "145b6d9ab2ca78da11691a4cf925345751eb264fa4d5a85861b3b61e3266108b",
    14: "f63858c883ef1a9b66d3e0c900d67720d606d0b4c82632ff56c9b739c8a11eba",
}


def check_complete_graph_and_transition():
    graphs = {}
    bases = {}
    for core_order in range(7, 15):
        records, order_bases = graph(core_order)
        graphs[core_order] = records
        bases[core_order] = order_bases
        expected_count, expected_histogram = EXPECTED_COUNTS[core_order]
        histogram = tuple(Counter(records.values())[degree] for degree in range(4))
        assert (len(records), histogram) == (expected_count, expected_histogram)
        digest = graph_digest(records)
        if EXPECTED_DIGESTS[core_order].startswith("TO_FILL"):
            print(core_order, digest)
        else:
            assert digest == EXPECTED_DIGESTS[core_order]

    # Three residue transitions close literally, including all recorded
    # residues and excesses.  The r=9 transition has exactly four entrants.
    for core_order in (7, 8, 10):
        assert graphs[core_order] == graphs[core_order + 4]
    old_graph = graphs[9]
    new_graph = graphs[13]
    assert set(old_graph).issubset(new_graph)
    entrants = {key: new_graph[key] for key in set(new_graph) - set(old_graph)}
    assert len(entrants) == 4
    target = ((3, 0), (4, 0), (5, 0))
    assert bases[9][target] is None
    assert bases[13][target] == 3676
    assert {key[1] for key in entrants} == {target}
    assert Counter(entrants.values()) == Counter({3: 2, 0: 1, 2: 1})
    return entrants


def laplace_term_series(core_order: int, state, key, global_base: int) -> int:
    insertion_used = set(key[2])
    shifted_used = set(key[3])
    columns = four_step.core_columns(core_order + 4, state)
    insertion = set(
        [column for column in expanded.WINDOW if column not in state]
        + [(6, k) for k in K]
    )
    shifted_old = set(columns) - insertion
    old_columns = sorted((shifted_old - shifted_used) | insertion_used)
    bottom_columns = sorted((insertion - insertion_used) | shifted_used)
    old_base, old_series = four_step.determinant_series(
        range(core_order), old_columns
    )
    bottom_base, bottom_series = four_step.determinant_series(
        range(core_order, core_order + 4), bottom_columns
    )
    assert old_base is not None and bottom_base is not None
    shift = old_base + bottom_base - global_base
    if shift >= four_step.SERIES_PRECISION:
        return 0
    product = expanded.multiply(
        old_series, bottom_series, four_step.SERIES_PRECISION
    )
    return (product << shift) & four_step.SERIES_MASK


def check_coefficient_certificates(entrants) -> None:
    target = ((3, 0), (4, 0), (5, 0))

    # At r=9 the matrix is structurally singular.  At r=13 the four new
    # signatures reproduce every coefficient through normalized degree 3.
    records, base = reachable_signatures(13, target)
    assert records == entrants and base == 3676
    columns = four_step.core_columns(17, target)
    full_base, full_series = four_step.determinant_series(range(17), columns)
    assert (full_base, full_series) == (3676, 0b10100)
    aggregate = 0
    term_series = {}
    for key in records:
        term_series[(key[2], key[3])] = laplace_term_series(13, target, key, base)
        aggregate ^= term_series[(key[2], key[3])]
    assert aggregate == 0b11110100
    assert aggregate & 0b1111 == full_series & 0b1111 == 0b0100
    assert tuple((full_series >> degree) & 1 for degree in range(4)) == (0, 0, 1, 0)

    # The original degree-three 84-sector mismatch at r=7 is repaired by
    # the complete two-sided graph, coefficient by coefficient.
    records, base = reachable_signatures(7, target)
    assert base == 1141
    aggregate = 0
    for key in records:
        aggregate ^= laplace_term_series(7, target, key, base)
    full_base, full_series = four_step.determinant_series(
        range(11), four_step.core_columns(11, target)
    )
    assert (full_base, full_series) == (1141, 0b1010000)
    assert aggregate & 0b1111 == full_series & 0b1111 == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "complete reachable graph r=7..14 through degree three       PROVED",
        "transitions r=7,8,10 -> r+4                           EXACTLY CLOSED",
        "transition r=9 -> 13                             FOUR NEW ENTRANTS",
        "first entrant coefficient at normalized degree two             ONE",
        "finite all-order two-sided cocycle                              OPEN",
        "PBH                                                        NOT CLAIMED",
        "Schanuel                                                   NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    entrants = check_complete_graph_and_transition()
    check_coefficient_certificates(entrants)
    check_report_contract()
    print(
        "A2 two-sided signature check passed: the complete degree<=3 "
        "graphs close for residues 3,0,2, while r=9->13 has four strict "
        "entrants whose F2[[q]] sum has a nonzero normalized q^2 term."
    )


if __name__ == "__main__":
    main()
