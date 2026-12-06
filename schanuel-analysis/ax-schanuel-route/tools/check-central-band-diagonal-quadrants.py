#!/usr/bin/env python3
"""Verify the two parity-channel diagonal-quadrant description of central rows."""

from __future__ import annotations


def ceil_half(value):
    return -((-value) // 2)


def terminal_order(L):
    return (8 * L * L + 11 * L + 4) // 4


def central_bounds(L, q):
    B = 2 * L + 1
    c = (3 * (q // B) + 1) // 2
    return -L - q + c, L + q - c, c


def audit(max_L=500):
    total = 0
    for L in range(1, max_L + 1):
        Q = terminal_order(L)
        if L <= 150:
            q_values = range(Q)
        else:
            B = 2 * L + 1
            q_values = sorted({
                q for r in range((Q - 1) // B + 1)
                for q in (r * B, r * B + 1, (r + 1) * B - 1)
                if 0 <= q < Q
            } | {0, Q // 2, Q - 1})
        for q in q_values:
            left, right, c = central_bounds(L, q)
            total += right - left + 1
            for epsilon in (0, 1):
                # First/last central n having q+n parity epsilon.
                first_n = left + ((epsilon - q - left) & 1)
                last_n = right - ((right - epsilon + q) & 1)
                d = ceil_half(c - L + epsilon)
                first_P = (q + first_n + epsilon) // 2
                last_P = (q + last_n + epsilon) // 2
                assert first_P == d
                assert last_P == q + epsilon - d
                assert (last_n - first_n) // 2 + 1 == q + epsilon - 2 * d + 1
    return total


if __name__ == "__main__":
    total = audit()
    print({"degrees": 500, "central_rows_checked": total})
    print("PASS: central band equals two diagonal-quadrant staircases")
