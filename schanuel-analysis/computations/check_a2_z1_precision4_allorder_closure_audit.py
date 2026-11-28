"""All-order coefficient closure at precision q^5 for the A2 z=1 system."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-PRECISION4-ALLORDER-CLOSURE-AUDIT.md"
CUTOFF = 4
MASK = (1 << 5) - 1


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "computations" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


closure = load("a2_precision4_closure_base", "check_a2_z1_all_order_transition_closure.py")
support = closure.support
four_step = support.four_step


NEW_STATES = {
    (((1, 1),), ((3, 0), (3, 2), (4, 0), (5, 2))),
    (((1, 2),), ((3, 0), (3, 1), (4, 0), (5, 2))),
    (((2, 0),), ((3, 0), (3, 1), (4, 0), (4, 1))),
    (((2, 0),), ((3, 0), (3, 1), (4, 0), (4, 2))),
    (((2, 0),), ((3, 0), (3, 1), (4, 0), (5, 2))),
    (((2, 0),), ((3, 0), (3, 1), (4, 1), (5, 1))),
    (((2, 0),), ((3, 0), (3, 1), (4, 1), (5, 2))),
    (((2, 0),), ((3, 0), (3, 1), (4, 2), (5, 2))),
    (((2, 0),), ((3, 0), (3, 2), (4, 1), (4, 2))),
    (((2, 0),), ((3, 0), (3, 2), (4, 1), (5, 1))),
    (((2, 0),), ((3, 1), (3, 2), (4, 0), (4, 1))),
    (((2, 0),), ((3, 1), (3, 2), (4, 0), (4, 2))),
    (((2, 1),), ((3, 0), (3, 2), (4, 1), (4, 2))),
    (((2, 1),), ((3, 0), (3, 2), (4, 2), (5, 0))),
}

EXPECTED_GRAPH = {
    0: (887, "57a23d5122d0682c1a13f79136ab0c9159a5b26e6edc38a38d30b18f6df8e23a"),
    1: (962, "410cc8c3b0517126df0a9c9b32f20853602b5399d599732a7bc325c5f4d34f99"),
    2: (569, "6cbdfd42d59075bf563bbbfc082f2cd9275aef79d8dee049998b87cd1f87d661"),
    3: (2101, "23abafd3fdc04373182a138a9e02813bae598d3be4c18af854903cefac3a8556"),
}
EXPECTED_CANDIDATES = {0: 1077, 1: 2911, 2: 2448, 3: 3126}
EXPECTED_PREPERIOD = {
    0: Counter({"ordinary": 1077}),
    1: Counter({"ordinary": 2911}),
    2: Counter({"ordinary": 2448}),
    3: Counter({"ordinary": 2889, "rho3_preperiod": 237}),
}


def graph_digest(graph) -> str:
    payload = [
        [repr(target), repr(source), gamma, coefficient]
        for (target, source), (gamma, coefficient) in sorted(graph.items(), key=repr)
    ]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


def source_optimum(rho: int, state, anchor_optimum: int, lifts: int) -> int:
    r = closure.core.ANCHOR[rho]
    answer = anchor_optimum
    for _ in range(lifts):
        answer += (
            4 * sum(m for m, _ in support.generalized_columns(r, state))
            + 18 * r + closure.core.D[rho]
        )
        r += 4
    return answer


def cutoff_sources(rho: int, target, target_data, n: int):
    """Finite bottom matching envelope at r=r0+4(n-1)."""
    target_order, rows, columns, costs, target_optimum, u, v = closure.closed_potentials(
        rho, target, target_data, n
    )
    source_order = target_order - 4
    bottom_rows = [i for i, (j, _) in enumerate(rows) if j >= source_order]
    candidates = sorted({
        q for i in bottom_rows for q, entry in enumerate(costs[i])
        if entry is not None and entry - u[rows[i]] - v[columns[q]] <= CUTOFF
    })
    assert len(candidates) <= 18

    # Any cohort after the first has f>=1.  The exact bottom-edge slack is
    # the displayed quadratic from the all-order dual certificate.
    r0, rows0, _, _, _, old_u, _ = target_data
    c0, row_errors, column_errors, _, high = closure.core.age_band.TEMPLATES[rho]
    er = {(j, a): value for j, a, value in row_errors}
    ec = {(q, k): value for q, k, value in column_errors}
    for s in range(4):
        j0 = r0 - 4 + s
        for a in range(3):
            for t in range(4):
                for k in range(3):
                    if not (support.expanded.bit((rho + t) % 4, a) & support.expanded.bit(j0, k)):
                        continue
                    b = 4 * j0 + 4 * t + 24 - c0
                    common = (
                        -c0 - er.get((j0, a), 0) - high[3 * t + k]
                        + j0 * r0 + j0 * t + 4 * j0 + 4 * t
                        - old_u[(j0, a)] + 16
                    )
                    assert closure.quadratic_minimum(8, b, common, lower=1) > CUTOFF
                    assert closure.quadratic_minimum(
                        8, b, common - ec.get((t - 3, k), 0), lower=1
                    ) > CUTOFF

    dp = {0: (0, 0)}
    for i in bottom_rows:
        next_dp = {}
        for mask, (reduced0, raw0) in dp.items():
            for local, q in enumerate(candidates):
                if mask & (1 << local) or costs[i][q] is None:
                    continue
                reduced = costs[i][q] - u[rows[i]] - v[columns[q]]
                if reduced0 + reduced > CUTOFF:
                    continue
                new_mask = mask | (1 << local)
                pair = (reduced0 + reduced, raw0 + costs[i][q])
                if new_mask not in next_dp or pair[1] < next_dp[new_mask][1]:
                    next_dp[new_mask] = pair
        dp = next_dp
    all_indices = set(range(len(columns)))
    answer = {}
    for mask, (_, raw) in dp.items():
        used = {candidates[local] for local in range(len(candidates)) if mask & (1 << local)}
        old_columns = {columns[q] for q in all_indices - used}
        source = support.source_from_old_columns(source_order, old_columns)
        answer[source] = min(answer.get(source, 10**30), raw)
    return source_order, target_optimum, answer


def coefficient(source_order: int, target, source, bottom_base: int, gamma: int) -> int:
    shifted = {(m + 4, k) for m, k in support.generalized_columns(source_order, source)}
    bottom = sorted(set(support.generalized_columns(source_order + 4, target)) - shifted)
    assert len(bottom) == 12
    checked_base, series = four_step.determinant_series(
        range(source_order, source_order + 4), bottom
    )
    assert checked_base == bottom_base
    return (series << gamma) & MASK


def direct_preperiod_closure(family) -> None:
    """Exact finite audit of all source orders before the four anchors."""
    base_cache = {}
    for r in range(7, 14):
        for target in family:
            rows, columns, costs = support.generalized_costs(r + 4, target)
            dual = support.two_sided.robust_dual(costs)
            if dual is None:
                continue
            target_optimum, u0, v0 = dual
            u = dict(zip(rows, u0))
            v = dict(zip(columns, v0))
            bottom_rows = [i for i, (j, _) in enumerate(rows) if j >= r]
            candidates = sorted({
                q for i in bottom_rows for q, entry in enumerate(costs[i])
                if entry is not None and entry - u[rows[i]] - v[columns[q]] <= CUTOFF
            })
            dp = {0: (0, 0)}
            for i in bottom_rows:
                next_dp = {}
                for mask, (z0, raw0) in dp.items():
                    for local, q in enumerate(candidates):
                        if mask & (1 << local) or costs[i][q] is None:
                            continue
                        z = costs[i][q] - u[rows[i]] - v[columns[q]]
                        if z0 + z <= CUTOFF:
                            key = mask | (1 << local)
                            pair = (z0 + z, raw0 + costs[i][q])
                            if key not in next_dp or pair[1] < next_dp[key][1]:
                                next_dp[key] = pair
                dp = next_dp
            all_indices = set(range(len(columns)))
            for mask, (_, bottom_base) in dp.items():
                used = {candidates[local] for local in range(len(candidates)) if mask & (1 << local)}
                old_columns = {columns[q] for q in all_indices - used}
                source = support.source_from_old_columns(r, old_columns)
                if source in family:
                    continue
                key = (r, source)
                if key not in base_cache:
                    base_cache[key] = support.two_sided.scipy_optimum(
                        support.generalized_costs(r, source)[2]
                    )
                source_base = base_cache[key]
                if source_base is None:
                    continue
                gamma = source_base + 6 * r * (r - 1) + bottom_base - target_optimum
                if gamma <= CUTOFF:
                    assert coefficient(r, target, source, bottom_base, gamma) == 0


def main() -> None:
    original = set(support.finite_closure()[0])
    assert len(original) == 119
    family = original | NEW_STATES
    assert len(family) == 133
    assert Counter(len(state[0]) for state in family) == Counter({0: 84, 1: 48, 2: 1})

    direct_preperiod_closure(family)
    witnessed_new = set()

    for rho in range(4):
        target_cache = {state: closure.anchor_dual(rho, state) for state in family}
        for state, data in target_cache.items():
            closure.certify_closed_dual(rho, state, data)
            closure.certify_primal(rho, state, data)

        source_data = {}
        source_kind = Counter()
        phase_candidates = []
        phase_graphs = []
        phase_external = []
        for n in (1, 2, 3):
            candidate_states = set()
            graph = {}
            external_assignment_edges = 0
            for target in family:
                source_order, target_optimum, sources = cutoff_sources(
                    rho, target, target_cache[target], n
                )
                for source, bottom_base in sources.items():
                    candidate_states.add(source)
                    if source not in source_data:
                        data = closure.anchor_dual(rho, source)
                        closure.certify_closed_dual(rho, source, data)
                        source_kind[closure.certify_primal(rho, source, data)] += 1
                        source_data[source] = data[4]
                    source_base = source_optimum(
                        rho, source, source_data[source], n - 1
                    )
                    gamma = (
                        source_base + 6 * source_order * (source_order - 1)
                        + bottom_base - target_optimum
                    )
                    if gamma > CUTOFF:
                        continue
                    value = coefficient(
                        source_order, target, source, bottom_base, gamma
                    )
                    if source not in family:
                        external_assignment_edges += 1
                        assert value == 0
                    elif value:
                        graph[(target, source)] = (gamma, value)
                        if target in original and source not in original:
                            witnessed_new.add(source)
            phase_candidates.append(candidate_states)
            phase_graphs.append(graph)
            phase_external.append(external_assignment_edges)

        assert phase_candidates[0] == phase_candidates[1] == phase_candidates[2]
        assert len(phase_candidates[0]) == EXPECTED_CANDIDATES[rho]
        assert source_kind == EXPECTED_PREPERIOD[rho]
        assert phase_graphs[0] == phase_graphs[1] == phase_graphs[2]
        expected_count, expected_digest = EXPECTED_GRAPH[rho]
        assert len(phase_graphs[0]) == expected_count
        actual_digest = graph_digest(phase_graphs[0])
        assert actual_digest == expected_digest, (rho, actual_digest, expected_digest)
        assert phase_external[0] == phase_external[1] == phase_external[2]

    assert witnessed_new == NEW_STATES

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "minimal coefficient-closed family                    133 STATES",
        "all-order post-anchor precision-four closure              PROVED",
        "finite preperiod r=7..13 closure                          PROVED",
        "assignment-support closure                                  FALSE",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text
    print("A2 precision-four all-order 133-state coefficient closure: PASS")


if __name__ == "__main__":
    main()
