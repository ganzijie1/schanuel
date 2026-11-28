"""Screen explicit nested-exponential disc maps for the corrected d=5 domain.

This is candidate-selection code, not an interval certificate.  A state with
forbidden set S chooses p in S and uses f=p*(1-exp(g)).  The pullback forbidden
set for g consists of log(1-q/p)+2*pi*i*n for q != p.  After finitely many
levels, g=a*z is allowed up to the nearest remaining forbidden point.  The
product of the chosen moduli and that last distance is the derivative at zero.
"""

from __future__ import annotations

import argparse
import cmath
import math

from structured_pullback_fem import coordinate_pullback, original_punctures


def pullback(
    forbidden: list[complex],
    chosen: int,
    branches: int,
    cap: int,
) -> list[complex]:
    base = forbidden[chosen]
    result: list[complex] = []
    for index, point in enumerate(forbidden):
        if index == chosen:
            continue
        ratio = 1 - point / base
        if abs(ratio) < 1e-14:
            continue
        principal = cmath.log(ratio)
        for branch in range(-branches, branches + 1):
            result.append(principal + 2j * math.pi * branch)
    result.sort(key=abs)
    distinct: list[complex] = []
    for point in result:
        if all(abs(point - previous) > 1e-8 for previous in distinct):
            distinct.append(point)
        if len(distinct) >= cap:
            break
    return distinct


def screen(depth: int, beam: int, choices: int, branches: int, cap: int) -> None:
    initial = coordinate_pullback(original_punctures(5), -1, 3)
    states: list[tuple[float, list[complex], list[tuple[int, complex]]]] = [
        (1.0, initial, [])
    ]
    threshold = math.exp(37 / 160)
    print(f"threshold={threshold:.12f}")
    for level in range(1, depth + 1):
        candidates = []
        for product, forbidden, path in states:
            for chosen in range(min(len(forbidden), choices)):
                if abs(forbidden[chosen]) < 1e-12:
                    continue
                transformed = pullback(forbidden, chosen, branches, cap)
                if not transformed:
                    continue
                next_product = product * abs(forbidden[chosen])
                terminal = next_product * min(map(abs, transformed))
                candidates.append(
                    (
                        terminal,
                        next_product,
                        transformed,
                        path + [(chosen, forbidden[chosen])],
                    )
                )
        candidates.sort(key=lambda row: row[0], reverse=True)
        states = [
            (product, forbidden, path)
            for _, product, forbidden, path in candidates[:beam]
        ]
        best = candidates[0]
        path_summary = [(i, round(abs(z), 6)) for i, z in best[3]]
        print(
            f"depth={level} derivative={best[0]:.12f} "
            f"path={path_summary}"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=6)
    parser.add_argument("--beam", type=int, default=120)
    parser.add_argument("--choices", type=int, default=25)
    parser.add_argument("--branches", type=int, default=5)
    parser.add_argument("--cap", type=int, default=100)
    args = parser.parse_args()
    screen(args.depth, args.beam, args.choices, args.branches, args.cap)


if __name__ == "__main__":
    main()
