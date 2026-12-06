#!/usr/bin/env python3
"""Exact all-degree arithmetic for the parity-balanced Ferrers Hall gate.

This checks the explicit central-band matching used in Note 1519.  It is
pure integer arithmetic: no matrix rank is used.
"""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def target_rank(D: int, h: int) -> int:
    return (tau(D) - h - 1) // (D + 1)


def selected_rows(D: int, h: int) -> list[tuple[int, int, int]]:
    """Return (v,s,n_v) in the explicit central Hall band."""
    J = isqrt(h // 2)
    rows: list[tuple[int, int, int]] = []
    if D % 2 == 0:
        d = D // 2
        rows.append((0, d, h))
        for j in range(1, J + 1):
            rows.append((2 * j - 1, d - j, h - (j - 1) ** 2))
            rows.append((2 * j, d + j, h + 1 - (j - 1) ** 2))
    else:
        d = (D - 1) // 2
        for j in range(J + 1):
            rows.append((2 * j, d - j, h - j * (j - 1)))
            rows.append((2 * j + 1, d + 1 + j, h + 1 - j * (j - 1)))
    return rows


def parity_counts(rows: list[tuple[int, int, int]]) -> tuple[int, int]:
    # On gr, K -> s-K acts on degree q by (-1)^q.  Every consecutive
    # n_v-tail therefore contains floor(n_v/2) slots of each character.
    lower = sum(n // 2 for _, _, n in rows)
    upper = sum((n + 1) // 2 for _, _, n in rows)
    return lower, upper


def audit(through_D: int) -> None:
    worst_slack = None
    worst_depth = None
    for D in range(5, through_D + 1):
        h = ceil_two_thirds(D) + 1
        R = target_rank(D, h)
        rows = selected_rows(D, h)
        lower, upper = parity_counts(rows)
        required_lower = R // 2
        required_upper = (R + 1) // 2
        assert lower >= required_upper  # either character may be the larger one
        assert upper >= required_upper
        # Every selected fibre is nonzero and every local chain has the
        # nominal extra nilpotent depth.  Notes 1521 and 1526 show that this
        # capacity alone does not create a same-parity chain map.
        assert all(s > 0 for _, s, _ in rows)
        assert all(D - s + 1 >= R + 1 for _, s, _ in rows)
        assert all(n > 0 for _, _, n in rows)
        slack = lower - required_upper
        depth = min(D - s + 1 - (R + 1) for _, s, _ in rows)
        if worst_slack is None or slack < worst_slack[0]:
            worst_slack = (slack, D, h, R, lower, rows)
        if worst_depth is None or depth < worst_depth[0]:
            worst_depth = (depth, D, h, R, rows)
    print("PASS: parity Hall capacity and nominal extra-step depth", f"5<=D<={through_D}")
    print("minimum parity slack:", worst_slack)
    print("minimum chain-depth slack:", worst_depth)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=10_000)
    args = parser.parse_args()
    audit(args.through_D)


if __name__ == "__main__":
    main()
