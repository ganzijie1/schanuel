"""High-precision falsification scan for shifted-Bessel density minors.

This is a discovery diagnostic, not a proof.  It samples mixed configurations
of counting-measure atoms and Lebesgue points and reports nonzero determinant
signs for the current reciprocal prefix orders.
"""

from __future__ import annotations

import argparse
import random

import mpmath as mp

try:
    from .explore_reciprocal_ferrers_lambda3 import PAIRS
except ImportError:
    from explore_reciprocal_ferrers_lambda3 import PAIRS


def continuous_density(i: int, c: mp.mpf, u: mp.mpf) -> mp.mpf:
    if i == 0 or u <= 0:
        return mp.mpf("0")
    return mp.sqrt(i * c / u) * mp.besseli(1, 2 * mp.sqrt(i * c * u))


def entry(pair: tuple[int, int], point: tuple[str, mp.mpf | int], c: mp.mpf) -> mp.mpf:
    i, j = pair
    kind, value = point
    if kind == "atom":
        return mp.mpf(1 if j == int(value) else 0)
    tau = mp.mpf(value)
    return continuous_density(i, c, tau + j)


def configuration(rng: random.Random, size: int, maximum_j: int) -> list[tuple[str, mp.mpf | int]]:
    atom_count = rng.randrange(0, min(size, maximum_j + 1) + 1)
    atoms = rng.sample(range(maximum_j + 1), atom_count)
    continuous = []
    for _ in range(size - atom_count):
        # Cover every support threshold -j as well as the positive tail.
        value = mp.mpf(str(rng.uniform(-maximum_j - 0.75, 5.0)))
        continuous.append(("continuous", value))
    points = [("atom", atom) for atom in atoms] + continuous
    return sorted(points, key=lambda point: -int(point[1]) if point[0] == "atom" else float(point[1]))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-prefix", type=int, default=15)
    parser.add_argument("--samples", type=int, default=250)
    parser.add_argument("--seed", type=int, default=745)
    args = parser.parse_args()

    mp.mp.dps = 100
    c = mp.log(2) * mp.log(3)
    rng = random.Random(args.seed)
    for size in range(1, args.maximum_prefix + 1):
        pairs = PAIRS[:size]
        maximum_j = max(j for _i, j in pairs)
        signs: set[int] = set()
        witnesses: dict[int, tuple[list[tuple[str, mp.mpf | int]], mp.mpf]] = {}
        nonzero = 0
        for _ in range(args.samples):
            points = configuration(rng, size, maximum_j)
            matrix = mp.matrix([[entry(pair, point, c) for pair in pairs] for point in points])
            try:
                determinant = mp.det(matrix)
            except (TypeError, ZeroDivisionError):
                determinant = mp.mpf("0")
            scale = max((abs(value) for value in matrix), default=mp.mpf(1))
            threshold = mp.power(10, -70) * max(mp.mpf(1), scale) ** size
            if abs(determinant) > threshold:
                nonzero += 1
                determinant_sign = 1 if determinant > 0 else -1
                signs.add(determinant_sign)
                witnesses.setdefault(determinant_sign, (points, determinant))
        print(f"prefix={size} nonzero_samples={nonzero} signs={sorted(signs)}", flush=True)
        if len(signs) > 1:
            for determinant_sign in sorted(witnesses):
                points, determinant = witnesses[determinant_sign]
                printable = [
                    (kind, int(value) if kind == "atom" else float(value))
                    for kind, value in points
                ]
                print(
                    f"witness sign={determinant_sign:+d} points={printable} "
                    f"det={mp.nstr(determinant, 20)}"
                )
            print(f"shifted-density pointwise sign regularity fails first at prefix {size}")
            break


if __name__ == "__main__":
    main()
