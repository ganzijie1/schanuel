"""Numerical regression for the cusp-wedge arithmetic ledger in Note 750."""

from __future__ import annotations

import math


def packet(height: int, epsilon: float) -> tuple[int, int, int]:
    count = 0
    degree_sum = 0
    height_sum = 0
    for n in range(1, height + 1):
        for m in range(1, min(height, math.ceil(epsilon * n))):
            if math.gcd(m, n) != 1:
                continue
            count += 1
            degree_sum += m * n
            height_sum += m * m + n * n
    return count, degree_sum, height_sum


def main() -> None:
    node_constant = 3 / math.pi**2
    degree_constant = 3 / (4 * math.pi**2)
    for height, epsilon in ((600, 0.2), (900, 0.1), (1400, 0.05)):
        count, degree_sum, height_sum = packet(height, epsilon)
        normalized_nodes = count / (epsilon * height**2)
        normalized_degree = degree_sum / (epsilon**2 * height**4)
        normalized_height = height_sum / (epsilon * height**4)
        assert abs(normalized_nodes - node_constant) < 0.025
        assert abs(normalized_degree - degree_constant) < 0.012
        assert 0.12 < normalized_height < 0.19
        print(
            f"H={height} eps={epsilon:g} "
            f"nodes/(eps H^2)={normalized_nodes:.6f} "
            f"sum(mn)/(eps^2 H^4)={normalized_degree:.6f} "
            f"sum(m^2+n^2)/(eps H^4)={normalized_height:.6f}"
        )
    print("cusp-wedge ledger: accepted")


if __name__ == "__main__":
    main()
