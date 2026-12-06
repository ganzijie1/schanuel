"""Exact symbolic obstruction to the naive even-confluence ECT shortcut."""

from __future__ import annotations

import sympy as sp


def wronskian(functions, variable):
    return sp.factor(
        sp.det(
            sp.Matrix(
                [
                    [sp.diff(function, variable, order) for function in functions]
                    for order in range(len(functions))
                ]
            )
        )
    )


def main() -> None:
    t, a = sp.symbols("t a", positive=True)
    four = [sp.Integer(1), t**2, sp.exp(a * t), t**2 * sp.exp(a * t)]
    expected = 4 * a**2 * (a**2 * t**2 - 3) * sp.exp(2 * a * t)
    assert sp.simplify(wronskian(four, t) - expected) == 0

    expected_factors = {
        1: t**2 - 3,
        2: t * (4 * t**2 - 27),
        3: 48 * t**4 - 520 * t**2 + 315,
    }
    for maximum_frequency, expected_factor in expected_factors.items():
        functions = [
            t ** (2 * degree) * sp.exp(frequency * t)
            for frequency in range(maximum_frequency + 1)
            for degree in range(2)
        ]
        value = wronskian(functions, t)
        exponential = sp.exp(
            2 * sum(range(maximum_frequency + 1)) * t
        )
        quotient = sp.factor(value / exponential)
        ratio = sp.simplify(quotient / expected_factor)
        assert ratio.is_number and ratio != 0
        print(maximum_frequency, quotient)
    print("PASS: even-confluence Wronskians have the declared positive zeros")


if __name__ == "__main__":
    main()

