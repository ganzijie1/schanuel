"""Exact cross-time binomial resultant regressions for Note 762."""

from __future__ import annotations

import math

import sympy as sp


X = sp.Symbol("X")


def predicted(a: int, power_a: int, b: int, power_b: int, base: int) -> int:
    common = math.gcd(a, b)
    return abs(
        base ** (power_a * (b // common))
        - base ** (power_b * (a // common))
    ) ** common


def main() -> None:
    fractions = [
        (m, n)
        for n in range(1, 8)
        for m in range(1, n + 1)
        if math.gcd(m, n) == 1
    ]
    checked = 0
    for index, (m, n) in enumerate(fractions):
        for other_m, other_n in fractions[index + 1 :]:
            if m * other_n == other_m * n:
                continue
            first = abs(
                int(
                    sp.resultant(
                        X**n - 2**m,
                        X**other_n - 2**other_m,
                        X,
                    )
                )
            )
            assert first == predicted(n, m, other_n, other_m, 2)
            second = abs(
                int(
                    sp.resultant(
                        X**m - 3**n,
                        X**other_m - 3**other_n,
                        X,
                    )
                )
            )
            assert second == predicted(m, n, other_m, other_n, 3)
            checked += 1
    print(f"cross-time binomial resultants: accepted ({checked} pairs)")


if __name__ == "__main__":
    main()

