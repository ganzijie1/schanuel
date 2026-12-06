#!/usr/bin/env python3
"""Verify the endpoint-tail identity for full, unmasked coefficient rows.

Actual wall rows have a q-dependent source-window mask.  For those rows a
window commutator must be added; see Note 1115.  This checker deliberately
audits only the full-row algebra used as one term of that corrected formula.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "boundary", HERE / "check-general-stable-boundary-symbol.py"
)
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def q_matrix(B, level, prime):
    q = nmod_mat(B, B, prime)
    for u in range(B):
        for h in range(min(level, B - 1 - u) + 1):
            q[u + h, u] = BOUNDARY.source_stirling_multiplier(u, h, prime)
    return q


def raw(kind, q, d, u, level, prime):
    k = q - u
    if k < 0:
        return 0
    return sum(
        BOUNDARY.source_stirling_multiplier(u, h, prime)
        * BOUNDARY.coefficient(kind, d, k - h, prime)
        for h in range(min(level, k) + 1)
    ) % prime


def tail(kind, q, d, u, level, B, prime):
    k = q - u
    if k < 0:
        return 0
    return sum(
        BOUNDARY.source_stirling_multiplier(u, h, prime)
        * BOUNDARY.coefficient(kind, d, k - h, prime)
        for h in range(min(level, k) + 1)
        if u + h >= B
    ) % prime


def audit(s, prime):
    B = s * s + 3 * s + 1
    D = 2 * s + 1
    honest = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    types = BOUNDARY.saturated_chart(s, honest)
    for level in range(s + 1):
        qmat = q_matrix(B, level, prime)
        inverse = qmat.inv()
        for q in range(B, B + s + 1):
            for d in range(2, D + 1):
                for kind in types:
                    raw_row = [raw(kind, q, d, u, level, prime) for u in range(B)]
                    tail_row = [tail(kind, q, d, u, level, B, prime) for u in range(B)]
                    # A_level = A_0 Q_level + R_level.
                    for u in range(B):
                        base_times_q = 0
                        for i in range(B):
                            base_times_q += raw(kind, q, d, i, 0, prime) * qmat[i, u]
                        assert raw_row[u] == (int(base_times_q) + tail_row[u]) % prime
                        if u < B - level:
                            assert tail_row[u] == 0
                    # After normalization, only R_level Q_level^-1 remains.
                    for out in range(B):
                        normalized = int(sum(raw_row[i] * inverse[i, out] for i in range(B))) % prime
                        normalized_tail = int(sum(tail_row[i] * inverse[i, out] for i in range(B))) % prime
                        assert normalized == (
                            raw(kind, q, d, out, 0, prime) + normalized_tail
                        ) % prime
    return {"s": s, "B": B, "types": len(types), "prime": prime}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--primes", nargs="+", type=int, default=[1_000_003])
    args = parser.parse_args()
    for prime in args.primes:
        for s in args.pages:
            print(audit(s, prime), flush=True)
    print("PASS: full unmasked rows factor as interior plus endpoint tail (actual wall rows also require the Note 1115 commutator)")
