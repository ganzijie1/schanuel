"""Precision-six rho=2 special-orbit and renormalization audit."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-PRECISION6-RHO2-RENORMALIZATION-AUDIT.md"
PRECISION = 6
MASK = (1 << PRECISION) - 1
CUTOFF = 5
RECORD_DIGEST = "c1ed5c96c3288219930c9be0ad9c6dac08f0eaca843d7246549580361b7626d4"
X_DIGEST = "31fdff7221937e68d099a019aaca742ef087c3c893168cdd32532666ca80fc08"
ELL_DIGEST = "ae35edae617be069f2f7696c68d81ff496ee3a8ba7153507f55a0844e6d48a67"


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "computations" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


p5 = load("a2_precision6_base", "check_a2_z1_precision5_anchor_return_audit.py")
base = p5.base
support = p5.support
four_step = p5.four_step


def multiply(left: int, right: int) -> int:
    answer = 0
    for degree in range(PRECISION):
        if (left >> degree) & 1:
            answer ^= (right << degree) & MASK
    return answer


def cutoff_sources(target, target_data, phase: int):
    """Exact gap-at-most-five bottom envelope; no width-18 assumption."""
    target_order, rows, columns, costs, target_optimum, u, v = base.closure.closed_potentials(
        2, target, target_data, phase
    )
    source_order = target_order - 4
    bottom_rows = [i for i, (j, _) in enumerate(rows) if j >= source_order]
    candidates = sorted({
        q for i in bottom_rows for q, entry in enumerate(costs[i])
        if entry is not None and entry - u[rows[i]] - v[columns[q]] <= CUTOFF
    })
    assert 17 <= len(candidates) <= 20

    # The all-order cohort certificate: no cohort after the first can enter
    # the cutoff-five envelope.
    r0, _, _, _, _, old_u, _ = target_data
    c0, row_errors, column_errors, _, high = base.closure.core.age_band.TEMPLATES[2]
    er = {(j, a): value for j, a, value in row_errors}
    ec = {(q, k): value for q, k, value in column_errors}
    for s in range(4):
        j0 = r0 - 4 + s
        for a in range(3):
            for t in range(4):
                for k in range(3):
                    if not (support.expanded.bit((2 + t) % 4, a) & support.expanded.bit(j0, k)):
                        continue
                    b = 4 * j0 + 4 * t + 24 - c0
                    common = (
                        -c0 - er.get((j0, a), 0) - high[3 * t + k]
                        + j0 * r0 + j0 * t + 4 * j0 + 4 * t
                        - old_u[(j0, a)] + 16
                    )
                    assert base.closure.quadratic_minimum(8, b, common, lower=1) > CUTOFF
                    assert base.closure.quadratic_minimum(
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


def digest_records(records) -> str:
    payload = [
        [repr(target), repr(source), gamma, coefficient, internal]
        for target, source, gamma, coefficient, internal in records
    ]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


def vector(order: int, states):
    return tuple(support.determinant_series(order, state)[1] & MASK for state in states)


def recompute() -> None:
    p5.PRECISION = PRECISION
    p5.MASK = MASK
    base.CUTOFF = CUTOFF
    base.MASK = MASK
    family = set(support.finite_closure()[0]) | set(base.NEW_STATES)
    states = sorted(family, key=repr)
    index = {state: position for position, state in enumerate(states)}
    assert len(states) == 133
    cache = {state: base.closure.anchor_dual(2, state) for state in family}
    source_anchor_optimum = {}
    phase_records = []
    external_by_phase = []

    for phase in (1, 2, 3):
        records = []
        for target in states:
            source_order, target_optimum, sources = cutoff_sources(target, cache[target], phase)
            for source, bottom_base in sources.items():
                if source not in source_anchor_optimum:
                    source_anchor_optimum[source] = base.closure.anchor_dual(2, source)[4]
                source_base = base.source_optimum(
                    2, source, source_anchor_optimum[source], phase - 1
                )
                gamma = source_base + 6 * source_order * (source_order - 1) + bottom_base - target_optimum
                if gamma > CUTOFF:
                    continue
                coefficient = base.coefficient(
                    source_order, target, source, bottom_base, gamma
                )
                if coefficient:
                    records.append((target, source, gamma, coefficient, source in family))
        assert digest_records(records) == RECORD_DIGEST
        phase_records.append(records)
        external = sorted({source for _, source, _, _, internal in records if not internal}, key=repr)
        assert len(external) == 5
        source_order = 14 + 4 * (phase - 1)
        assert all((support.determinant_series(source_order, source)[1] & 1) == 0 for source in external)
        external_by_phase.append(external)

    assert phase_records[0] == phase_records[1] == phase_records[2]
    assert external_by_phase[0] == external_by_phase[1] == external_by_phase[2]
    counts = Counter(("internal" if internal else "external", gamma)
                     for _, _, gamma, _, internal in phase_records[0])
    assert counts == Counter({
        ("internal", 0): 95, ("internal", 1): 40,
        ("internal", 2): 88, ("internal", 3): 109,
        ("internal", 4): 310, ("internal", 5): 114,
        ("external", 5): 38,
    })

    x0, x1, x2 = (vector(order, states) for order in (14, 18, 22))
    assert p5.digest_vector(x0, states) == X_DIGEST
    assert p5.histogram(x0) == (0, 2, 60, 21, 12, 3, 35)
    assert x1 == tuple((value << 1) & MASK for value in x0)
    assert x2 == tuple((value << 2) & MASK for value in x0)

    bases = {state: support.determinant_series(14, state)[0] for state in states}
    h_base, h0 = p5.full_hasse(18)
    ell = p5.output_functional(14, states, bases, h_base)
    assert len(ell) == 9
    assert p5.digest_functional(ell) == ELL_DIGEST
    assert p5.dot(ell, x0, index) == h0 == 1 << 4
    assert p5.dot(ell, x1, index) == 1 << 5
    assert p5.dot(ell, x2, index) == 0


def check_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "cutoff-five general 133-state closure                    FALSE",
        "external contribution to actual orbit mod q^6            ZERO",
        "actual-orbit x_(14+4j)=q^j x_14 mod q^6              PROVED",
        "H_22 normalized q^5 coefficient                     NONZERO",
        "variable-precision leading-form recurrence               OPEN",
        "BinaryDoubleHasseStrictness                              OPEN",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--recompute", action="store_true")
    args = parser.parse_args()
    check_contract()
    if args.recompute:
        recompute()
    print("A2 precision-six rho=2 renormalization audit: PASS")


if __name__ == "__main__":
    main()
