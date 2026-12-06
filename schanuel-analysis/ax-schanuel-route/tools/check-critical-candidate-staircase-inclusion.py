#!/usr/bin/env python3
"""Check the finite boundary cases in Note 1294's staircase argument."""

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "critical_staircase",
    HERE / "check-explicit-total-degree-central-staircase.py")
assert spec is not None and spec.loader is not None
STAIR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(STAIR)


def candidates(s, L):
    remaining = 2 * s - L + 2
    a, b = remaining // 2, (remaining + 1) // 2
    answer = set()
    for k in range(a):
        answer.add((0, 1, s + 1, 2 * L - s + k))
        answer.add((0, 1, s, 2 * L - s + 1 + k))
    board = []
    for v in range(L // 2 + 1):
        board.extend((0, 2, u, v)
                     for u in range(2 * L, L + 2 * v - 1, -1))
    answer.update(board[:b])
    return answer


def audit(maximum=7):
    checked = 0
    for L in range(2, maximum + 1):
        _B, _Q, size, _surplus = STAIR.ledger(L)
        chosen = set(STAIR.staircase(L, size))
        for s in range(1, 2 * L - 1):
            if not ((s + 2 + 1) // 2 <= L <= 2 * s + 1):
                continue
            for column in candidates(s, L):
                assert column in chosen, (s, L, column)
                checked += 1
    return checked


if __name__ == "__main__":
    count = audit()
    print(f"PASS: {count} critical candidate staircase memberships")
