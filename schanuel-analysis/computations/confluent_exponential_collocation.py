"""Small exact/high-precision confluent exponential collocation examples."""

from __future__ import annotations

from collections.abc import Iterable

import mpmath as mp


def derivative(i: int, j: int, k: int, z: int) -> mp.mpf:
    return mp.exp(j * z) * sum(
        mp.binomial(k, a)
        * j ** (k - a)
        * mp.factorial(i)
        / mp.factorial(i - a)
        * z ** (i - a)
        for a in range(min(i, k) + 1)
    )


def determinant(a_degree: int, b_degree: int, multiplicities: Iterable[int]) -> mp.mpf:
    columns = [
        (i, j)
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ]
    rows = [
        (node, order)
        for node, multiplicity in enumerate(multiplicities)
        for order in range(multiplicity)
    ]
    assert len(rows) == len(columns)
    matrix = mp.matrix(
        [
            [derivative(i, j, order, node) for i, j in columns]
            for node, order in rows
        ]
    )
    return mp.det(matrix)


def main() -> None:
    mp.mp.dps = 100
    examples = [
        (1, 1, [2, 2]),
        (2, 1, [3, 3]),
        (2, 2, [5, 4]),
        (3, 1, [4, 4]),
        (1, 3, [5, 3]),
    ]
    for a_degree, b_degree, multiplicities in examples:
        value = determinant(a_degree, b_degree, multiplicities)
        print(
            f"A={a_degree} B={b_degree} mult={multiplicities} "
            f"log_abs_det={mp.nstr(mp.log(abs(value)), 18)}"
        )
        assert value > 0


if __name__ == "__main__":
    main()
