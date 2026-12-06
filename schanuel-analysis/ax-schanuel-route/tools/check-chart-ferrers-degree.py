#!/usr/bin/env python3
"""Verify the closed polynomial-degree function of the chart Ferrers region."""


def actual_maximum_degree(L: int, chart_power: int, layer: int):
    maximum = -1
    witness = None
    block = 2 * L + 1
    for i in range(L + 1):
        for j in range(L + 1):
            boundary = L + i - j
            exponent = i + j - L + chart_power
            for first_order in range(block):
                p_values = (0,) if first_order == 0 else range(first_order, layer // 2 + 1)
                for p in p_values:
                    k = layer - boundary - 2 * p
                    if k < 0:
                        continue
                    if exponent >= 0 and k > exponent:
                        continue
                    degree = k + p
                    if degree > maximum:
                        maximum = degree
                        witness = (i, j, first_order, boundary, exponent, k, p)
    return maximum, witness


def ferrers_degree(chart_power: int, layer: int):
    return min(
        layer,
        max(layer - chart_power - 1, (layer + chart_power) // 2),
    )


if __name__ == "__main__":
    checked = 0
    for L in range(1, 10):
        for chart_power in range(L):
            for layer in range(4 * L + 1):
                actual, witness = actual_maximum_degree(L, chart_power, layer)
                predicted = ferrers_degree(chart_power, layer)
                assert actual == predicted, (
                    L,
                    chart_power,
                    layer,
                    actual,
                    predicted,
                    witness,
                )
                checked += 1
    print(f"PASS: {checked} exact chart Ferrers degree cases through L=9")
