"""Non-certified full-domain screen for Veronese pullbacks of the Hata variant.

Under the hypothetical rationality of log(2)log(3), the remaining finite
singularities are the three roots beta of

    16384 z^3 - 50746368 z^2 - 1364688 z - 6561.

After z -> z^d, the punctures are all d-th roots of the beta values and the
conditional coefficient denominator type is at most 6/d.  This script uses
the existing Liouville FEM solver to estimate the universal-cover conformal
radius of the complete 3d-puncture domain.  Its output is a candidate screen,
not a rigorous radius certificate or a complete holonomy inequality.
"""

from __future__ import annotations

import argparse
import cmath
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import structured_pullback_fem as fem  # noqa: E402


def cross_products() -> list[complex]:
    # np.roots expects coefficients in descending order.
    return [
        complex(root)
        for root in np.roots([16384, -50746368, -1364688, -6561])
    ]


def punctures(degree: int) -> list[complex]:
    result = []
    for beta in cross_products():
        modulus = abs(beta) ** (1 / degree)
        argument = cmath.phase(beta)
        for k in range(degree):
            result.append(
                modulus * cmath.exp(1j * (argument + 2 * math.pi * k) / degree)
            )
    return result


def estimate(degree: int, epsilon: float, outer: float, base_area: float):
    marked = punctures(degree)
    original = fem.punctures
    fem.punctures = lambda *_args, **_kwargs: marked
    try:
        args = SimpleNamespace(
            degree=degree,
            mobius_a=None,
            mobius_b=0,
            coordinate_a=None,
            coordinate_b=0,
            epsilon=epsilon,
            outer=outer,
            base_area=base_area,
        )
        return fem.estimate(args)
    finally:
        fem.punctures = original


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[4, 5, 6, 8, 10])
    parser.add_argument("--epsilon", type=float, default=0.025)
    parser.add_argument("--outer", type=float, default=15.0)
    parser.add_argument("--base-area", type=float, default=0.004)
    args = parser.parse_args()
    print("d punctures vertices R logR-tau logR-2tau")
    for degree in args.degrees:
        radius, count, vertices, _ = estimate(
            degree, args.epsilon, args.outer, args.base_area
        )
        tau = 4.5 / degree  # types (0,6/d) for the pair 1,G_c(z^d)
        print(
            f"{degree:2d} {count:9d} {vertices:8d} {radius:12.8f} "
            f"{math.log(radius)-tau:12.8f} {math.log(radius)-2*tau:12.8f}"
        )


if __name__ == "__main__":
    main()
