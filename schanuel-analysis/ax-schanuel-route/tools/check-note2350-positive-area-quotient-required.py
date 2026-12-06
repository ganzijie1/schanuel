"""Quantify why an O(M)-rank border cannot repair an O(M^3) Cauchy deficit."""

import math


def cell_weights(size):
    return sorted(
        (i * math.log(2) + j * math.log(3)
         for i in range(1, size + 1) for j in range(1, size + 1)),
        reverse=True,
    )


def main():
    linear_ratios = []
    area_ratios = []
    for size in (20, 40, 80, 160, 320):
        weights = cell_weights(size)
        deficit = math.log(6) * size**3 / 6
        linear_gain = sum(weights[:2 * size])
        area_gain = sum(weights[: size * size // 3])
        linear_ratios.append(linear_gain / deficit)
        area_ratios.append(area_gain / deficit)
    assert linear_ratios[-1] < linear_ratios[0]
    assert linear_ratios[-1] < 0.1
    assert area_ratios[-1] > 1

    print("maximal gain/deficit after deleting 2M cells:", linear_ratios)
    print("maximal gain/deficit after deleting M^2/3 cells:", area_ratios)
    print("PASS: changing the cubic sign requires a positive-area boundary quotient")


if __name__ == "__main__":
    main()
