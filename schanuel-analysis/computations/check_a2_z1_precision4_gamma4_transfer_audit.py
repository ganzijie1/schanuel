"""Exact r=22->26 transfer over F2[q]/(q^5), including Gamma=4 sources."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-PRECISION4-GAMMA4-TRANSFER-AUDIT.md"
PRECISION = 5
MASK = (1 << PRECISION) - 1
CUTOFF = 4


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "computations" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


closure = load("a2_transition_closure_precision4", "check_a2_z1_all_order_transition_closure.py")
support = closure.support
four_step = support.four_step


EXTERNAL_STATES = (
    (((1, 1),), ((3, 0), (3, 2), (4, 0), (5, 2))),
    (((2, 1),), ((3, 0), (3, 2), (4, 1), (4, 2))),
    (((2, 1),), ((3, 0), (3, 2), (4, 2), (5, 0))),
)


def polynomial_multiply(left: int, right: int) -> int:
    answer = 0
    for degree in range(PRECISION):
        if (left >> degree) & 1:
            answer ^= (right << degree) & MASK
    return answer


def valuation(value: int) -> int:
    return PRECISION if not value else (value & -value).bit_length() - 1


def cutoff_sources(target, target_data):
    """All r=22 sources whose bottom reduced cost can be at most four."""
    target_order, rows, columns, costs, target_optimum, u, v = closure.closed_potentials(
        2, target, target_data, 3
    )
    assert target_order == 26
    source_order = 22
    bottom_rows = [i for i, (j, _) in enumerate(rows) if j >= source_order]
    candidates = sorted({
        q for i in bottom_rows for q, entry in enumerate(costs[i])
        if entry is not None and entry - u[rows[i]] - v[columns[q]] <= CUTOFF
    })
    assert len(candidates) <= 18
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
    return target_optimum, answer, len(candidates)


def digest_entries(entries) -> str:
    payload = [
        [repr(target), repr(source), gamma, coefficient]
        for target, source, gamma, coefficient in sorted(entries, key=repr)
    ]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


EXPECTED_ENTRY_DIGEST = "25fb9dfdd264cf01e13b4b2a52153cd515cc5bb0a30034610854c118b17d7bf6"
EXPECTED_OUTPUT_DIGEST = "90024140bb6f9aa3c022be601904abc034967a067af6d86f609c3efac64e94e6"


def main() -> None:
    family = sorted(support.finite_closure()[0], key=repr)
    family_set = set(family)
    assert len(family) == 119
    target_cache = {state: closure.anchor_dual(2, state) for state in family}

    candidate_records = []
    candidate_states = set()
    maximum_width = 0
    for target in family:
        target_optimum, sources, width = cutoff_sources(target, target_cache[target])
        maximum_width = max(maximum_width, width)
        candidate_records.append((target, target_optimum, sources))
        candidate_states.update(sources)
    assert len(candidate_states) == 2445
    assert maximum_width == 18

    # Assignment values only: scipy's rectangular assignment is much faster
    # here than retaining thousands of Hungarian dual matrices.
    source_bases = {
        state: support.two_sided.scipy_optimum(
            support.generalized_costs(22, state)[2]
        )
        for state in candidate_states
    }
    assert all(value is not None for value in source_bases.values())

    raw_edges = []
    gamma_histogram = Counter()
    for target, target_optimum, sources in candidate_records:
        for source, bottom_base in sources.items():
            gamma = (
                source_bases[source] + 6 * 22 * 21
                + bottom_base - target_optimum
            )
            if gamma <= CUTOFF:
                raw_edges.append((target, source, gamma, bottom_base))
                gamma_histogram[gamma] += 1
    assert gamma_histogram == Counter({0: 126, 1: 53, 2: 140, 3: 147, 4: 596})
    assert len(raw_edges) == 1062
    actual_external = tuple(sorted({source for _, source, _, _ in raw_edges if source not in family_set}, key=repr))
    assert actual_external == EXTERNAL_STATES
    assert Counter(source for _, source, _, _ in raw_edges if source not in family_set) == Counter({
        EXTERNAL_STATES[0]: 1,
        EXTERNAL_STATES[1]: 33,
        EXTERNAL_STATES[2]: 4,
    })
    assert all(gamma == 4 for _, source, gamma, _ in raw_edges if source not in family_set)

    active_sources = sorted({source for _, source, _, _ in raw_edges}, key=repr)
    assert len(active_sources) == 28
    source_series = {}
    for source in active_sources:
        base, series = support.determinant_series(22, source)
        assert base == source_bases[source]
        source_series[source] = series & MASK
    assert tuple(source_series[state] for state in EXTERNAL_STATES) == (0b10000, 0, 0)

    entries = []
    internal_output = {target: 0 for target in family}
    external_output = {target: 0 for target in family}
    nonzero_entry_counts = Counter()
    for target, source, gamma, bottom_base in raw_edges:
        shifted_source = {
            (m + 4, k) for m, k in support.generalized_columns(22, source)
        }
        bottom_columns = sorted(
            set(support.generalized_columns(26, target)) - shifted_source
        )
        assert len(bottom_columns) == 12
        checked_base, bottom_series = four_step.determinant_series(
            range(22, 26), bottom_columns
        )
        assert checked_base == bottom_base
        coefficient = (bottom_series << gamma) & MASK
        if not coefficient:
            continue
        entries.append((target, source, gamma, coefficient))
        kind = "internal" if source in family_set else "external"
        nonzero_entry_counts[(kind, gamma)] += 1
        term = polynomial_multiply(coefficient, source_series[source])
        if kind == "internal":
            internal_output[target] ^= term
        else:
            external_output[target] ^= term

    assert nonzero_entry_counts == Counter({
        ("internal", 0): 76,
        ("internal", 1): 32,
        ("internal", 2): 69,
        ("internal", 3): 93,
        ("internal", 4): 223,
        ("external", 4): 13,
    })
    assert len(entries) == 506
    assert all(value == 0 for value in external_output.values())
    output = {
        target: internal_output[target] ^ external_output[target]
        for target in family
    }
    leading = tuple(sorted((state for state, series in output.items() if valuation(series) == 4), key=repr))
    expected_leading = (
        (((2, 1),), ((3, 0), (3, 2), (4, 0), (5, 0))),
        (((2, 2),), ((3, 0), (3, 1), (4, 0), (5, 0))),
    )
    assert leading == expected_leading
    assert all(output[state] == 0b10000 for state in leading)
    assert Counter(valuation(value) for value in output.values()) == Counter({4: 2, 5: 117})

    # Two direct 78x78 eliminations independently verify the surviving terms.
    for state in leading:
        base, series = support.determinant_series(26, state)
        assert base == target_cache[state][4] + sum(
            4 * sum(m for m, _ in support.generalized_columns(r, state))
            + 18 * r + closure.core.D[2]
            for r in (14, 18, 22)
        )
        assert series & MASK == 0b10000

    entry_digest = digest_entries(entries)
    output_digest = hashlib.sha256(
        json.dumps([[repr(state), output[state]] for state in family], separators=(",", ":")).encode("ascii")
    ).hexdigest()
    if EXPECTED_ENTRY_DIGEST == "TO_FILL":
        print("entry digest", entry_digest)
        print("output digest", output_digest)
    else:
        assert entry_digest == EXPECTED_ENTRY_DIGEST
        assert output_digest == EXPECTED_OUTPUT_DIGEST

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "exact r=22 -> 26 transfer over F_2[q]/(q^5)       PROVED",
        "external Gamma=4 source states                         THREE",
        "external contribution through degree four               ZERO",
        "rho=2 fourth-order first term at r=26             NONZERO",
        "all-order 133-state coefficient closure        PROVED SUBSEQUENTLY",
        "Schanuel                                          NOT CLAIMED",
    ):
        assert token in text
    print("A2 precision-four Gamma=4 transfer at r=22->26: PASS")


if __name__ == "__main__":
    main()
