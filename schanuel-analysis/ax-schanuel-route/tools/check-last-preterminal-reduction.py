#!/usr/bin/env python3
"""Combinatorial certificate for the last-preterminal reduction."""

from __future__ import annotations


def terminal_order(L: int) -> int:
    return (8 * L * L + 11 * L + 4) // 4


def check(L: int):
    B = 2 * L + 1
    Q = terminal_order(L)
    cumulative_relations = 0
    formal_rows = 0
    central_rows = 0
    heights = []
    max_r = (Q - 1) // B
    for r in range(max_r + 1):
        if r == 1:
            heights.extend([0, 1])
        elif r >= 2 and r % 2 == 0:
            heights.append(3 * (r // 2) - 1)
        elif r >= 3:
            m = (r - 1) // 2
            heights.extend([3 * m, 3 * m + 1])
        delta = 3 * r + (r & 1)
        c = (3 * r + 1) // 2
        assert heights == list(range(c)), (L, r, heights, c)
        start = r * B
        stop = min(Q, (r + 1) * B)
        width = stop - start
        for q in {start, stop - 1}:
            assert -L - q + c <= L + q - c + 1
            if L <= 20:
                lower = {-L - q + H for H in heights}
                upper = {L + q - H for H in heights}
                assert lower.isdisjoint(upper)
                all_rows = set(range(-L - q, L + q + 1))
                middle = set(range(-L - q + c, L + q - c + 1))
                assert all_rows - lower - upper == middle
        sum_q = (start + stop - 1) * width // 2
        formal_rows += width * B + 2 * sum_q
        cumulative_relations += width * delta
        central_rows += width * (B - delta) + 2 * sum_q
    assert formal_rows == B * Q + Q * (Q - 1)
    assert formal_rows - cumulative_relations == central_rows
    return formal_rows, cumulative_relations, central_rows


def main():
    samples = {}
    for L in range(1, 501):
        ledger = check(L)
        if L <= 5:
            samples[L] = ledger
    print({"L<=5 (formal, Ferrers, central)": samples})
    print("PASS: last-preterminal count and boundary-complement reduction through L=500")


if __name__ == "__main__":
    main()
