"""Audit the amplitude-Rees terminal cap and the torus-orbit obstruction."""

from __future__ import annotations

from math import comb


def ceil_root(value: int, power: int) -> int:
    guess = max(0, round(value ** (1 / power)))
    while guess > 0 and (guess - 1) ** power >= value:
        guess -= 1
    while guess**power < value:
        guess += 1
    return guess


def cutoff_data(degree: int) -> tuple[int, int, int]:
    high_depth = ceil_root(degree * degree, 3) + 1
    tau = (degree + 2) ** 2 // 4
    threshold = tau - high_depth
    prefix = max(0, (threshold - 1) // (degree + 1))
    return high_depth, threshold, prefix


def grade_dimension(degree: int, amplitude_order: int) -> int:
    # Nodes (s,k) with 0<=s<=D-i and 0<=k<=s.
    return comb(degree - amplitude_order + 2, 2)


def terminal_cap_dimension(depth: int) -> int:
    return sum(comb(j + 2, 2) for j in range(depth + 1))


def check_translation_degree(maximum_degree: int = 30) -> None:
    # On dual amplitude jets, N sends i to i+1, hence w=D-i to w-1.
    for degree in range(1, maximum_degree + 1):
        for s in range(degree + 1):
            for i in range(degree - s):
                old_weight = degree - i
                new_weight = degree - (i + 1)
                assert new_weight == old_weight - 1


def check_distinct_characters(maximum_degree: int = 30) -> None:
    for degree in range(maximum_degree + 1):
        characters = [
            2 ** (s - k) * 3**k
            for s in range(degree + 1)
            for k in range(s + 1)
        ]
        assert len(characters) == len(set(characters))


def main() -> None:
    check_translation_degree()
    check_distinct_characters()

    first_loss = None
    print("D R cap_depth cap_dim orbit_U1")
    for degree in range(5, 10_001):
        _high_depth, _threshold, prefix = cutoff_data(degree)
        cap_depth = ceil_root(degree, 3)
        cap_dimension = terminal_cap_dimension(cap_depth)
        assert cap_dimension == comb(cap_depth + 3, 3)
        assert cap_dimension <= 21 * degree
        assert prefix < degree - cap_depth
        orbit_u1 = grade_dimension(degree, 1)
        assert orbit_u1 == degree * (degree + 1) // 2
        if prefix and first_loss is None:
            first_loss = (degree, prefix, cap_depth, cap_dimension, orbit_u1)
        if degree in (5, 6, 10, 100, 1000, 10000):
            print(degree, prefix, cap_depth, cap_dimension, orbit_u1)

    assert first_loss == (5, 1, 2, 10, 15)
    print("FIRST_PREFIX_LOSS", first_loss)
    print("PASS: O(D) graded cap is centre-stable but misses the current prefix")


if __name__ == "__main__":
    main()
