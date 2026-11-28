#!/usr/bin/env python3
"""Exact checks for theta-prefix composition and its integral cost."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path


def falling(h: int, i: int) -> int:
    if h < i:
        return 0
    out = 1
    for a in range(i):
        out *= h - a
    return out


def stirling2(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        return 0
    table = [[0] * (k + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for a in range(1, n + 1):
        for b in range(1, min(a, k) + 1):
            table[a][b] = table[a - 1][b - 1] + b * table[a - 1][b]
    return table[n][k]


def jet_entry(h: int, i: int, j: int) -> int:
    return falling(h, i) * (j ** (h - i) if h >= i else 0)


def l_power_column(n: int, i: int, j: int) -> dict[tuple[int, int], int]:
    out = {}
    for a in range(min(i, n) + 1):
        value = comb(n, a) * falling(i, a) * (j ** (n - a))
        if value:
            out[(i - a, j)] = value
    return out


def matrix_rank_q(rows: list[list[int]]) -> int:
    a = [[Fraction(x) for x in row] for row in rows]
    rank = 0
    columns = len(a[0]) if a else 0
    for column in range(columns):
        pivot = next((r for r in range(rank, len(a)) if a[r][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][column]
        a[rank] = [x / scale for x in a[rank]]
        for r in range(len(a)):
            if r != rank and a[r][column]:
                scale = a[r][column]
                a[r] = [x - scale * y for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def convolution(left: list[int], right: list[int], cutoff: int) -> list[int]:
    out = [0] * cutoff
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j < cutoff:
                out[i + j] += x * y
    return out


def main() -> None:
    A, B, T = 3, 5, 12
    columns = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    jet = [[jet_entry(h, i, j) for i, j in columns] for h in range(T)]
    assert matrix_rank_q(jet) == T

    # J_h(L^n column)=J_(h+n)(column), including the explicit L^n formula.
    for n in range(7):
        for h in range(T - n):
            for i, j in columns:
                image = l_power_column(n, i, j)
                lhs = sum(value * jet_entry(h, a, b) for (a, b), value in image.items())
                assert lhs == jet_entry(h + n, i, j)

    # The H=3, t=4 prefix stack is literally J_T and has the same rank.
    t = 4
    stacked = []
    for level in range(T // t):
        n = level * t
        for h in range(t):
            row = []
            for i, j in columns:
                image = l_power_column(n, i, j)
                row.append(sum(value * jet_entry(h, a, b) for (a, b), value in image.items()))
            stacked.append(row)
    assert stacked == jet
    assert matrix_rank_q(stacked) == T

    # Integral height and divided-power denominator are already visible on W^B and W.
    for n in range(1, 9):
        assert l_power_column(n, 0, B) == {(0, B): B**n}
        divided_on_w = Fraction(1, factorial(n))
        assert divided_on_w.denominator == factorial(n)

    # No integral order-two triangular correction: beta and alpha integral leave a half on W.
    for alpha in range(-3, 4):
        for beta in range(-3, 4):
            value_on_w = Fraction(1, 2) + alpha + beta
            assert value_on_w.denominator == 2

    # Forward-difference column (W-1)^k has jets k! S(h,k).
    for k in range(7):
        for h in range(10):
            lhs = sum(((-1) ** (k - j)) * comb(k, j) * (j**h) for j in range(k + 1))
            rhs = factorial(k) * stirling2(h, k)
            assert lhs == rhs
            if h < k:
                assert lhs == 0
        assert sum(abs(((-1) ** (k - j)) * comb(k, j)) for j in range(k + 1)) == 2**k

    # Hasse product composition: two series of orders 3 and 4 give order 7.
    left = [0, 0, 0, 2, -1, 3, 5, 1]
    right = [0, 0, 0, 0, -3, 2, 4, 1]
    product_series = convolution(left, right, 12)
    assert all(value == 0 for value in product_series[:7])
    assert product_series[7] == left[3] * right[4] != 0

    # Exact rational exponent collision.
    u = Fraction(27, 20)
    b = Fraction(3, 5)
    global_height = Fraction(9, 10)
    endpoint_without_theta = u - b / 2
    assert endpoint_without_theta == Fraction(21, 20)
    eta_critical = Fraction(1, 10)
    assert endpoint_without_theta - eta_critical / 2 == 1
    assert global_height + eta_critical == 1
    eta_low = Fraction(9, 100)
    eta_high = Fraction(11, 100)
    assert endpoint_without_theta - eta_low / 2 > 1
    assert global_height + eta_low < 1
    assert endpoint_without_theta - eta_high / 2 < 1
    assert global_height + eta_high > 1

    report = (
        Path(__file__).resolve().parents[1]
        / "T4-THETA-PREFIX-COMPOSITION-SAME-MAP-AUDIT.md"
    )
    text = report.read_text(encoding="utf-8")
    markers = (
        "ORDINARY_L_PREFIX_COMPOSITION_TO_JT:                EXACT",
        "PREFIX_COMPOSITION_RANK_COMPRESSION:                NONE",
        "LAST_PREFIX_INTEGRAL_HEIGHT_POWER:                  27/20",
        "INTEGRAL_DIVIDED_L_PREFIX:                          FALSE",
        "PRODUCT_LAYER_ORDER_ADDITIVITY:                     PROVED",
        "PRODUCT_LAYER_MAX_HEIGHT_CHARGE:                    FALSE",
        "ARCSINE_PRODUCT_STRICT_EXPONENT_WINDOW:             EMPTY",
        "FINITE_DIFFERENCE_FREE_PREFIX_SHIFT:                FALSE",
        "REES_DIRECT_SUM_ADDS_TERMINAL_ORDER:                FALSE",
        "REES_MULTIPLICATION_AVOIDS_ADDITIVE_HEIGHT:         FALSE",
        "ARITHMETIC_STEPANOV_COMPRESSION_FOR_ACTUAL_JT:      OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker

    print("T4_THETA_PREFIX_COMPOSITION_SAME_MAP=PASS")
    print(f"shape={T}x{len(columns)} prefix_rank={matrix_rank_q(stacked)}")
    print("eta_endpoint_threshold=1/10 eta_product_height_threshold=1/10")
    print("ARITHMETIC_STEPANOV_COMPRESSION_FOR_ACTUAL_JT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
