"""Search moment-cancelled combinations of positive five-term identities."""

from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction

import mpmath as mp
import sympy as sp


mp.mp.dps = 50


def identity(a: int, b: int) -> dict[Fraction, Fraction]:
    A, B = 2**a, 3**b
    raw = [
        (Fraction(1, a * b), Fraction(1 - A, B)),
        (Fraction(1, a * b), Fraction(1 - B, A)),
        (Fraction(-1, a * b), Fraction((1 - A) * (1 - B), A * B)),
        (Fraction(-1, a * b), Fraction(1 - A)),
        (Fraction(-1, a * b), Fraction(1 - B)),
    ]
    result: dict[Fraction, Fraction] = {}
    for coefficient, argument in raw:
        result[argument] = result.get(argument, Fraction(0)) + coefficient
    return {argument: coefficient for argument, coefficient in result.items() if coefficient}


def moment(data: dict[Fraction, Fraction], n: int) -> Fraction:
    return sum((coefficient * argument**n for argument, coefficient in data.items()), Fraction(0))


def solve_weights(
    selected: list[tuple[int, int, dict[Fraction, Fraction]]], order: int
) -> list[Fraction] | None:
    rows = [[sp.Rational(1) for _ in selected]]
    for n in range(1, order + 1):
        rows.append(
            [
                sp.Rational(moment(item[2], n).numerator, moment(item[2], n).denominator)
                for item in selected
            ]
        )
    matrix = sp.Matrix(rows)
    if matrix.det() == 0:
        return None
    solution = matrix.LUsolve(sp.Matrix([1] + [0] * order))
    return [Fraction(int(value.p), int(value.q)) for value in solution]


def combine(
    selected: list[tuple[int, int, dict[Fraction, Fraction]]], weights: list[Fraction]
) -> dict[Fraction, Fraction]:
    result: dict[Fraction, Fraction] = {}
    for item, weight in zip(selected, weights):
        for argument, coefficient in item[2].items():
            result[argument] = result.get(argument, Fraction(0)) + weight * coefficient
    return {argument: coefficient for argument, coefficient in result.items() if coefficient}


def hempel_pair_bound(a: Fraction, b: Fraction, c_h: mp.mpf) -> mp.mpf:
    aa = mp.mpf(a.numerator) / a.denominator
    bb = mp.mpf(b.numerator) / b.denominator
    separation = abs(bb - aa)
    bounds = []
    for point in (aa, bb):
        normalized = abs(point) / separation
        bounds.append(2 * abs(point) * (abs(mp.log(normalized)) + c_h))
    return min(bounds)


def geometry(data: dict[Fraction, Fraction], c_h: mp.mpf) -> tuple[mp.mpf, int, tuple[Fraction, Fraction]]:
    scale = math.lcm(*(argument.denominator for argument in data))
    points = [Fraction(1, scale * argument) for argument in data]
    candidates = [
        (hempel_pair_bound(a, b, c_h), (a, b))
        for a, b in itertools.combinations(points, 2)
    ]
    bound, pair = min(candidates, key=lambda item: item[0])
    return bound, scale, pair


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pool-bound", type=int, default=4)
    parser.add_argument("--max-order", type=int, default=3)
    parser.add_argument("--show", type=int, default=5)
    args = parser.parse_args()

    pool = [
        (a, b, identity(a, b))
        for a in range(1, args.pool_bound + 1)
        for b in range(1, args.pool_bound + 1)
    ]
    c_h = mp.gamma(mp.mpf(1) / 4) ** 4 / (4 * mp.pi**2)

    for order in range(1, args.max_order + 1):
        records = []
        for indices in itertools.combinations(range(len(pool)), order + 1):
            selected = [pool[index] for index in indices]
            weights = solve_weights(selected, order)
            if weights is None:
                continue
            data = combine(selected, weights)
            for n in range(1, order + 1):
                assert moment(data, n) == 0
            leading = next(n for n in range(order + 1, order + 20) if moment(data, n))
            radius_bound, scale, pair = geometry(data, c_h)
            tau = mp.mpf(5) / 9 + mp.mpf(8) / (9 * leading)
            records.append(
                (
                    mp.log(radius_bound) - tau,
                    radius_bound,
                    indices,
                    weights,
                    leading,
                    scale,
                    pair,
                    len(data),
                )
            )

        records.sort(reverse=True, key=lambda row: row[0])
        print(f"K={order}: {len(records)} nonsingular systems")
        for margin, radius, indices, weights, leading, scale, pair, terms in records[: args.show]:
            labels = [(pool[index][0], pool[index][1]) for index in indices]
            print(
                f"  margin_ub={float(margin): .12f} R_ub={float(radius):.12f} "
                f"lead={leading} L={scale} terms={terms} ids={labels} "
                f"weights={weights} pair={pair}"
            )


if __name__ == "__main__":
    main()
