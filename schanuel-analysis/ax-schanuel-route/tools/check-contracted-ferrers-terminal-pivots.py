#!/usr/bin/env python3
"""Check the all-cutoff endpoint pivots of contracted Ferrers survivors."""

from __future__ import annotations


def terminal_order(L: int) -> int:
    return (8 * L * L + 11 * L + 4) // 4


def survivor_c(H: int) -> int:
    if H <= 3:
        return 0
    return H - 1 - 2 * ((H - 1) // 3)


def relation_power(c: int, H: int) -> int:
    mu = min(H, max(H - c - 1, (H + c) // 2))
    return mu + 1


def survivor_r(H: int) -> int:
    return relation_power(survivor_c(H), H)


def active(L: int, T: int, exhaustive: bool):
    B = 2 * L + 1
    out = []
    H = 0
    while True:
        rr = survivor_r(H)
        shifts = T - B * rr
        if shifts <= 0 and H > 3:
            break
        if exhaustive:
            q_values = range(max(shifts, 0))
        elif shifts > 0:
            q_values = sorted({0, shifts // 2, shifts - 1})
        else:
            q_values = ()
        for q in q_values:
            R = q + B * rr
            out.append((H, q, R, H - L - R, "lower"))
            out.append((H, q, R, L + R - H, "upper"))
        H += 1
    return out


def expected_count(L: int, T: int) -> int:
    B = 2 * L + 1
    result = 4 * max(T - B, 0)
    r = 2
    while r * B < T:
        result += 2 * (T - r * B)
        if r >= 3 and r % 2:
            result += 2 * (T - r * B)
        r += 1
    return result


def active_count(L: int, T: int) -> int:
    B = 2 * L + 1
    total = 0
    H = 0
    while True:
        shifts = T - B * survivor_r(H)
        if shifts <= 0 and H > 3:
            break
        total += 2 * max(shifts, 0)
        H += 1
    return total


def check_case(L: int, T: int):
    exhaustive = L <= 12
    states = active(L, T, exhaustive)
    assert active_count(L, T) == expected_count(L, T), (L, T)
    pivots = [(R, n) for _, _, R, n, _ in states]
    assert len(pivots) == len(set(pivots)), (L, T)
    for H, q, R, n, chart in states:
        assert R < T
        assert H < L + R
        assert (n < 0) == (chart == "lower")
        c = survivor_c(H)
        assert c < L - 1 or L == 1, (L, T, H, c)
        assert q == R - (2 * L + 1) * survivor_r(H)


def main():
    cases = 0
    for L in range(1, 201):
        Q = terminal_order(L)
        cutoffs = {1, 2 * L + 1, Q}
        cutoffs.update(range(max(1, Q - 4), Q + 1))
        for T in sorted(cutoffs):
            check_case(L, T)
            cases += 1
    print(
        f"PASS: {cases} contracted Ferrers pivot/count checks through L=200 "
        "(all shifts through L=12; endpoint/midpoint shifts thereafter)"
    )


if __name__ == "__main__":
    main()
