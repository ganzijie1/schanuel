"""Universal-cover bounds for Veronese logarithm-product auxiliaries."""

import argparse
from math import exp, gamma, log, pi, sqrt


A0 = log(3 + 2 * sqrt(2))
B0 = log(2 + sqrt(3))
C_HEMPEL = gamma(0.25) ** 4 / (4 * pi**2)


def hempel_bound(r: int, s: int) -> float:
    """Hempel upper bound using the nearest and farthest residual punctures."""
    difference = abs(r * A0 - s * B0)
    total = r * A0 + s * B0
    log_ratio_minus_one = total + difference + log(
        1 - exp(-(total + difference))
    )
    return 2 ** (1 - s) * exp(-difference) * (
        log_ratio_minus_one + C_HEMPEL
    )


def coarse_bound(r: int, s: int) -> float:
    return 2 ** (1 - s) * (2 * A0 * r + 2 * B0 * s + C_HEMPEL)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-step", type=int, default=100)
    args = parser.parse_args()

    print("A0 =", A0)
    print("B0 =", B0)
    print("C_H =", C_HEMPEL)
    worst = None
    failures = []
    for r in range(1, args.max_step + 1):
        for s in range(1, args.max_step + 1):
            radius = hempel_bound(r, s)
            margin = r + s - log(radius)
            item = (margin, r, s, radius)
            if worst is None or item < worst:
                worst = item
            if margin <= 0:
                failures.append(item)

    print("smallest standard-type margin =", worst)
    print("failures =", failures)
    print("R(1,1) =", hempel_bound(1, 1), "exp(2) =", exp(2))
    print("coarse R(2,1) =", coarse_bound(2, 1), "exp(3) =", exp(3))
    print("coarse R(1,2) =", coarse_bound(1, 2), "exp(3) =", exp(3))


if __name__ == "__main__":
    main()

