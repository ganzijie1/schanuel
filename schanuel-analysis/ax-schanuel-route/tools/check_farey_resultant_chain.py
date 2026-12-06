"""Exact and asymptotic regressions for the Farey resultant chain."""

from __future__ import annotations

import math
from fractions import Fraction


def cusp_fractions(height: int, epsilon: float):
    return sorted(
        (Fraction(m, n), m, n)
        for n in range(1, height + 1)
        for m in range(1, min(n, math.ceil(epsilon * n)))
        if math.gcd(m, n) == 1
    )


def main() -> None:
    target_chain = 5 / (8 * math.pi**2)
    target_degree = 3 / (4 * math.pi**2)
    for height, epsilon in ((100, 0.2), (200, 0.1), (400, 0.05)):
        fractions = cusp_fractions(height, epsilon)
        chain_exponent = 0
        for left, right in zip(fractions, fractions[1:]):
            _left_value, m, n = left
            _right_value, other_m, other_n = right
            assert other_m * n - m * other_n == 1
            assert math.gcd(n, other_n) == math.gcd(m, other_m) == 1
            exponent = m * other_n
            first_resultant = 2**exponent
            second_resultant = 2 * 3**exponent
            assert first_resultant * second_resultant == 2 * 6**exponent
            chain_exponent += exponent
        degree_sum = sum(m * n for _value, m, n in fractions)
        normalized_chain = chain_exponent / (epsilon**2 * height**4)
        normalized_degree = degree_sum / (epsilon**2 * height**4)
        assert abs(normalized_chain - target_chain) < 0.003
        assert abs(normalized_degree - target_degree) < 0.003
        assert 0.80 < chain_exponent / degree_sum < 0.86
        print(
            f"H={height} eps={epsilon:g} edges={len(fractions)-1} "
            f"chain/(eps^2 H^4)={normalized_chain:.8f} "
            f"degree/(eps^2 H^4)={normalized_degree:.8f} "
            f"ratio={chain_exponent/degree_sum:.8f}"
        )
    print("Farey resultant chain: accepted")


if __name__ == "__main__":
    main()

