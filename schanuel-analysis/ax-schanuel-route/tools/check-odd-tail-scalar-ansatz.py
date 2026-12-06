#!/usr/bin/env python3
"""Classify the one-polynomial odd-tail ansatz through several degrees.

For target odd boundary b, test whether

  P(D)^(b+2) [s^(2b+1)] C(sz) T

can be a sourcewise relation while retaining the extreme b-tail.  The
conditions are exact rational binomial coefficient equations.
"""

import sympy as sp


def classification(target: int):
    assert target >= 1 and target % 2 == 1
    layer = 2 * target + 1
    # Degrees above `layer` cannot affect [s^layer].
    unknown_count = layer + 1
    equations = []
    for boundary in range(target):
        for exponent in range(-boundary, boundary + 1, 2):
            for p in range((layer - boundary) // 2 + 1):
                k = layer - boundary - 2 * p
                z_degree = k + p
                if z_degree <= target + 1:
                    continue
                equations.append(
                    [
                        sp.binomial(exponent, k - index)
                        if 0 <= index <= k
                        else 0
                        for index in range(unknown_count)
                    ]
                )
    matrix = sp.Matrix(equations)
    nullspace = matrix.nullspace()
    target_row = sp.Matrix(
        [[
            sp.binomial(-target, target + 1 - index)
            if index <= target + 1
            else 0
            for index in range(unknown_count)
        ]]
    )
    surviving = [vector for vector in nullspace if (target_row * vector)[0] != 0]
    polynomial = None
    if surviving:
        vector = surviving[0]
        scale = (target_row * vector)[0]
        x = sp.symbols("x")
        polynomial = sp.factor(
            sum(vector[index] / scale * x**index for index in range(unknown_count))
        )
    return {
        "b": target,
        "equations": matrix.rows,
        "rank": matrix.rank(),
        "nullity": len(nullspace),
        "target_surviving_dimension": len(surviving),
        "normalized_polynomial": polynomial,
    }


if __name__ == "__main__":
    results = [classification(target) for target in (1, 3, 5, 7, 9)]
    for result in results:
        print(result)
    assert results[0]["normalized_polynomial"] == 1
    x = sp.symbols("x")
    assert sp.expand(results[1]["normalized_polynomial"] - (1 + x) ** 2) == 0
    assert all(result["target_surviving_dimension"] == 0 for result in results[2:])
    print(
        "PASS: a single scalar C(sz) works for b=1,3 but is impossible "
        "from b=5 onward in the tested exact systems"
    )
