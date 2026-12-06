import math

import mpmath as mp
import sympy as sp


def direction_bound(size):
    n = size - 1
    total = 0.0
    for d in range(1, n // 2 + 1):
        shell = 1 if d == 1 else 2 * int(sp.totient(d))
        excess = n // d - 1
        # One same-sign and one opposite-sign family.
        total += shell * excess * d * (math.log(6) + math.log(3))
    return total


def refined_direction_sum(size):
    n = size - 1
    total = 0.0
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if math.gcd(u, v) != 1:
                continue
            d = max(u, v)
            excess = max(n // d - 1, 0)
            if not excess:
                continue
            total += excess * (u * math.log(2) + v * math.log(3))
            total += excess * max(u * math.log(2), v * math.log(3))
    return total


def main():
    threshold = math.log(6) / 3
    asymptotic_constant = math.log(18) / math.pi**2
    assert asymptotic_constant < threshold
    assert threshold - asymptotic_constant > 0.304

    # Exact shell count and the rigorous coarse bound dominate the refined sum.
    for size in [20, 50, 100, 200, 400]:
        coarse = direction_bound(size)
        refined = refined_direction_sum(size)
        assert refined <= coarse + 1e-9

    # The computed coarse ratios approach the asserted safe constant from below
    # or with a vanishing finite-size error.
    ratio = direction_bound(1600) / 1600**3
    assert ratio < asymptotic_constant + 0.003
    assert refined_direction_sum(400) / 400**3 < 0.20

    a = mp.log(2)
    b = mp.log(3)
    sharp = (
        6
        / mp.pi**2
        * (mp.zeta(3) - 1)
        * (a / 2 + b + a**2 / (6 * b))
    )
    sharp = float(sharp)
    assert abs(sharp - 0.18647390513038723) < 1e-14
    noncollinear_budget = math.log(6) / 6 - sharp
    assert abs(noncollinear_budget - 0.1121526730742886) < 1e-14

    print("collinear asymptotic constant:", asymptotic_constant)
    print("sharp collinear constant:", sharp)
    print("non-collinear budget:", noncollinear_budget)
    print("remaining cubic budget:", threshold - asymptotic_constant)
    print("note 2384 checks passed")


if __name__ == "__main__":
    main()
