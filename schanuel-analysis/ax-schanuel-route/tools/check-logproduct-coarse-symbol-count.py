#!/usr/bin/env python3
"""Verify the exact coarse Newton-symbol count from note 66."""

from __future__ import annotations

import argparse
from collections import Counter


def check(degree: int) -> dict[str, int]:
    multiplicities: Counter[tuple[int, int]] = Counter()
    for difference in range(-degree, degree + 1):
        for minimum in range(degree - abs(difference) + 1):
            for first_frequency in range(2 * degree + 1):
                for second_frequency in range(2 * degree + 1):
                    exponents = (
                        degree + difference + minimum + 2 * first_frequency,
                        degree - difference + minimum + 2 * second_frequency,
                    )
                    multiplicities[exponents] += 1

    columns = (degree + 1) ** 2 * (2 * degree + 1) ** 2
    predicted_distinct = 17 * degree**2 + 6 * degree + 1
    predicted_maximum = (degree + 1) * (degree + 2) // 2
    result = {
        "L": degree,
        "columns": columns,
        "distinct_symbols": len(multiplicities),
        "predicted_distinct": predicted_distinct,
        "maximum_collision": max(multiplicities.values()),
        "predicted_maximum": predicted_maximum,
    }
    assert result["distinct_symbols"] == predicted_distinct, result
    assert result["maximum_collision"] == predicted_maximum, result
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=12)
    args = parser.parse_args()
    for degree in range(1, args.max_degree + 1):
        print(check(degree))


if __name__ == "__main__":
    main()
