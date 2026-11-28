"""Low-memory all-order closure certificate for the 119 A2 corner states."""

from __future__ import annotations

import importlib.util
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "computations" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


support = load("support_age_closure", "check_a2_z1_support_age_defect_extension.py")
core = load("core_periodic_closure", "check_a2_z1_all_order_core_periodic_certificate.py")
expanded = support.expanded
MAX_DEGREE = 3
REPORT = ROOT / "A2-Z1-ALL-ORDER-TRANSITION-CLOSURE.md"


def quadratic_minimum(a: int, b: int, c: int, lower: int = 0) -> int:
    assert a > 0
    vertex = (-b) // (2 * a)
    candidates = {lower, max(lower, vertex - 1), max(lower, vertex), max(lower, vertex + 1), max(lower, vertex + 2)}
    return min(a * x * x + b * x + c for x in candidates)


def anchor_dual(rho: int, state):
    r0 = core.ANCHOR[rho]
    rows, columns, costs = support.generalized_costs(r0, state)
    dual = expanded.assignment_potentials(costs)
    assert dual is not None
    optimum, u, v = dual
    return r0, rows, columns, costs, optimum, dict(zip(rows, u)), dict(zip(columns, v))


def certify_closed_dual(rho: int, state, data) -> None:
    """Check the age-polynomial inequalities without SymPy or growing matrices."""
    r0, rows, columns, costs, _, old_u, old_v = data
    c0, row_errors, column_errors, top, high = core.age_band.TEMPLATES[rho]
    er = {(j, a): value for j, a, value in row_errors}
    ec = {(q, k): value for q, k, value in column_errors}

    # Anchor/anchor slacks are constant after the first lift.
    for i, (j, a) in enumerate(rows):
        for q, (m, k) in enumerate(columns):
            if costs[i][q] is None:
                continue
            slack = j * m - old_u[(j, a)] - old_v[(m, k)] - er.get((j, a), 0) - ec.get((m - r0 - 3, k), 0)
            assert slack >= 0

    # Anchor row / born column.  Write f=n-1-e>=0.  The two cases are
    # e=0 and e>0; after substitution the current age n cancels exactly.
    for j, a in rows:
        for t in range(4):
            for k in range(3):
                if not (expanded.bit((rho + t) % 4, a) & expanded.bit(j, k)):
                    continue
                b = 4 * j + 4 * t + 24 - c0
                common = (
                    -c0 - er.get((j, a), 0) - high[3 * t + k]
                    + j * r0 + j * t + 4 * j + 4 * t
                    - old_u[(j, a)] + 16
                )
                for born_correction in (0, ec.get((t - 3, k), 0)):
                    assert quadratic_minimum(8, b, common - born_correction) >= 0

    # Born row / anchor column.  Write f=n-1-d>=0 and split d=0/d>0.
    for s in range(4):
        for a in range(3):
            for m, k in columns:
                if not (expanded.bit(m, a) & expanded.bit(s, k)):
                    continue
                b = c0 - 4 * m + 4 * r0 - 4 * s + 8
                common = (
                    c0 - ec.get((m - r0 - 3, k), 0)
                    + m * s - 4 * m - r0 * s + 4 * r0
                    - top[3 * s + a] - old_v[(m, k)]
                )
                for born_correction in (0, er.get((s, a), 0)):
                    assert quadratic_minimum(8, b, common - born_correction) >= 0


def closed_potentials(rho: int, state, data, n: int):
    """Potentials at r=r0+4n from the proved cohort formulas."""
    assert n >= 1
    r0, rows0, columns0, _, optimum0, old_u, old_v = data
    c0, row_errors, column_errors, top, high = core.age_band.TEMPLATES[rho]
    er = {(j, a): value for j, a, value in row_errors}
    ec = {(q, k): value for q, k, value in column_errors}
    r = r0 + 4 * n
    u = {}
    v = {}
    for j, a in rows0:
        u[(j + 4 * n, a)] = old_u[(j, a)] + n * (4 * r0 + c0) + 8 * n * (n - 1) + er.get((j, a), 0)
    for d in range(n):
        for s in range(4):
            for a in range(3):
                value = s * r - 4 * s * (d + 1) + top[3 * s + a] + 4 * d * r - 8 * d * d + (c0 - 8) * d
                if d:
                    value += er.get((s, a), 0)
                u[(s + 4 * d, a)] = value
    for m, k in columns0:
        v[(m, k)] = old_v[(m, k)] + n * (4 * m - 4 * r0 - c0) - 8 * n * (n - 1) + ec.get((m - r0 - 3, k), 0)
    for e in range(n):
        for t in range(4):
            for k in range(3):
                value = high[3 * t + k] + e * (4 * t - c0) - 8 * e * (e - 1)
                if e:
                    value += ec.get((t - 3, k), 0)
                v[(r - 4 * e + t, k)] = value
    rows, columns, costs = support.generalized_costs(r, state)
    assert set(rows) == set(u) and set(columns) == set(v)
    # The objective identity is the recurrence, iterated n times.
    optimum = optimum0
    rr = r0
    for _ in range(n):
        optimum += 4 * sum(m for m, _ in support.generalized_columns(rr, state)) + 18 * rr + core.D[rho]
        rr += 4
    assert sum(u.values()) + sum(v.values()) == optimum
    return r, rows, columns, costs, optimum, u, v


def bottom_sources(rho: int, target, data, phase: int):
    """All bottom-column subsets of reduced cost <=3 in phase n=1 or n=2."""
    n = 1 + phase
    target_order, rows, columns, costs, target_optimum, u, v = closed_potentials(rho, target, data, n)
    source_order = target_order - 4
    bottom = [i for i, (j, _) in enumerate(rows) if j >= source_order]
    candidates = sorted({
        q for i in bottom for q, entry in enumerate(costs[i])
        if entry is not None and entry - u[rows[i]] - v[columns[q]] <= MAX_DEGREE
    })
    assert len(candidates) <= 18

    # Every later born-column cohort has f>=1.  Its exact slack polynomial
    # has minimum >3, both at birth and after its one-time correction.
    r0, rows0, _, _, _, old_u, _ = data
    c0, row_errors, column_errors, _, high = core.age_band.TEMPLATES[rho]
    er = {(j, a): value for j, a, value in row_errors}
    ec = {(q, k): value for q, k, value in column_errors}
    for s in range(4):
        j0 = r0 - 4 + s
        for a in range(3):
            for t in range(4):
                for k in range(3):
                    if not (expanded.bit((rho + t) % 4, a) & expanded.bit(j0, k)):
                        continue
                    b = 4 * j0 + 4 * t + 24 - c0
                    common = -c0 - er.get((j0, a), 0) - high[3 * t + k] + j0 * r0 + j0 * t + 4 * j0 + 4 * t - old_u[(j0, a)] + 16
                    assert quadratic_minimum(8, b, common, lower=1) > MAX_DEGREE
                    assert quadratic_minimum(8, b, common - ec.get((t - 3, k), 0), lower=1) > MAX_DEGREE

    # mask -> (minimum reduced cost, corresponding raw cost).
    dp = {0: (0, 0)}
    for i in bottom:
        next_dp = {}
        for mask, (reduced0, raw0) in dp.items():
            for local, q in enumerate(candidates):
                if mask & (1 << local) or costs[i][q] is None:
                    continue
                reduced = costs[i][q] - u[rows[i]] - v[columns[q]]
                new_reduced = reduced0 + reduced
                if new_reduced > MAX_DEGREE:
                    continue
                new_mask = mask | (1 << local)
                pair = (new_reduced, raw0 + costs[i][q])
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
    return source_order, target_optimum, answer, len(candidates)


def apply_rule(r: int, matching, rule):
    removed, added = rule
    lifted = {(j + 4, a, m, k) for j, a, m, k in matching}
    absolute_removed = {(j, a, r + offset, k) for j, a, offset, k in removed}
    if not absolute_removed <= lifted:
        return None
    lifted.difference_update(absolute_removed)
    lifted.update((j, a, r + offset, k) for j, a, offset, k in added)
    return lifted


def certify_primal(rho: int, state, data) -> str:
    r0, _, _, _, optimum, _, _ = data
    matching = core.optimal_matching(r0, state)
    assert sum(j * m for j, _, m, _ in matching) == optimum
    ordinary = core.PRIMAL[rho]
    first_rule = ordinary
    lifted = apply_rule(r0, matching, ordinary)
    kind = "ordinary"
    if lifted is None:
        assert rho == 3
        first_rule = core.PRIMAL_RHO3_AGE2
        lifted = apply_rule(r0, matching, first_rule)
        assert lifted is not None
        kind = "rho3_preperiod"
    core.check_matching(r0 + 4, state, lifted)
    assert sum(j * m for j, _, m, _ in lifted) == optimum + 4 * sum(m for m, _ in support.generalized_columns(r0, state)) + 18 * r0 + core.D[rho]
    # After at most one exceptional rho=3 rewrite, the ordinary signature
    # reproduces itself and therefore iterates for every later lift.
    for step in range(1, 4):
        next_matching = apply_rule(r0 + 4 * step, lifted, ordinary)
        assert next_matching is not None
        core.check_matching(r0 + 4 * (step + 1), state, next_matching)
        lifted = next_matching
    return kind


def main() -> None:
    family = set(support.finite_closure()[0])
    assert len(family) == 119
    all_candidates = {}
    finite_records = {}
    max_candidate_columns = 0

    # The two phases are exhaustive: n=1 is the first cohort at birth;
    # n>=2 has the first cohort corrected and all later cohorts excluded by
    # the symbolic f>=1 inequalities in bottom_sources().
    target_data = {}
    for rho in range(4):
        candidates = set()
        records = []
        for target in sorted(family, key=repr):
            data = anchor_dual(rho, target)
            target_data[(rho, target)] = data
            certify_closed_dual(rho, target, data)
            for phase in (0, 1):
                source_order, target_optimum, sources, width = bottom_sources(rho, target, data, phase)
                max_candidate_columns = max(max_candidate_columns, width)
                candidates.update(sources)
                records.append((phase, target, source_order, target_optimum, sources))
        all_candidates[rho] = candidates
        finite_records[rho] = records

    # Every possible source corner gets an all-order primal/dual recurrence
    # certificate.  This includes the external corners, so their finite
    # positive gap cannot later fall into degree <=3.
    source_data = {}
    preperiod = Counter()
    for rho, candidates in all_candidates.items():
        for state in sorted(candidates, key=repr):
            data = anchor_dual(rho, state)
            source_data[(rho, state)] = data
            certify_closed_dual(rho, state, data)
            preperiod[(rho, certify_primal(rho, state, data))] += 1

    edge_counts = Counter()
    outside_edges = []
    minimum_external_gap = {}
    for rho, records in finite_records.items():
        for phase, target, source_order, target_optimum, sources in records:
            for source, bottom_raw in sources.items():
                data = source_data[(rho, source)]
                source_optimum = data[4]
                if phase:
                    source_optimum += 4 * sum(m for m, _ in support.generalized_columns(data[0], source)) + 18 * data[0] + core.D[rho]
                gamma = source_optimum + 6 * source_order * (source_order - 1) + bottom_raw - target_optimum
                if source not in family:
                    key = (rho, phase)
                    minimum_external_gap[key] = min(minimum_external_gap.get(key, 10**30), gamma)
                if gamma <= MAX_DEGREE:
                    edge_counts[(rho, phase)] += 1
                    if source not in family:
                        outside_edges.append((rho, phase, target, source, gamma))

    assert not outside_edges
    assert max_candidate_columns == 18
    assert {rho: len(states) for rho, states in all_candidates.items()} == {0: 541, 1: 1727, 2: 1172, 3: 1527}
    assert edge_counts == Counter({(0, 0): 1451, (0, 1): 1451, (1, 0): 952, (1, 1): 952, (2, 0): 466, (2, 1): 466, (3, 0): 2411, (3, 1): 2411})
    assert all(value >= 4 for value in minimum_external_gap.values())
    assert preperiod[(3, "rho3_preperiod")] == 117
    report = REPORT.read_text(encoding="utf-8")
    for token in (
        "all-order closure of the 119 transition family        PROVED",
        "external-source Gamma>=4                               PROVED, SHARP",
        "minimal state enlargement                              NONE",
        "internal 119-state parity/coefficient transfer         OPEN",
        "Schanuel                                                NOT CLAIMED",
    ):
        assert token in report
    print("candidate-state counts", {rho: len(states) for rho, states in all_candidates.items()})
    print("edge counts", dict(sorted(edge_counts.items())))
    print("minimum external gaps", dict(sorted(minimum_external_gap.items())))
    print("primal preperiod counts", dict(sorted(preperiod.items())))
    print("A2 all-order 119-state transition closure: PASS")


if __name__ == "__main__":
    main()
