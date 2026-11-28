"""Screen the coefficient-limit Hadamard construction for structured logs."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

import numpy as np

from structured_pullback_family import polynomial_coefficients, residue, series


def roots(coefficients: list[int]) -> np.ndarray:
    return np.roots(np.asarray(coefficients[::-1], dtype=float))


def transformed(point: complex, b: int) -> complex:
    return point / (1 + b * point)


def gap(degree: int, b: int = 2) -> tuple[bool, float, float]:
    q, first, a = polynomial_coefficients(degree)
    q_roots, first_roots, a_roots = roots(q), roots(first), roots(a)
    all_roots = np.concatenate((q_roots, first_roots, a_roots))
    feasible = bool(np.max(all_roots.real) < -1 / (2 * b) + 1e-8)
    if not feasible:
        return False, float("nan"), float(np.max(all_roots.real))
    f_singularities = np.concatenate((q_roots, first_roots))
    g_singularities = np.concatenate((q_roots, a_roots))
    nearest = min(
        abs(transformed(point, b))
        for point in np.concatenate((f_singularities, g_singularities))
    )
    cancelled = 1 / (b * b)
    next_product = nearest / b
    return True, next_product / cancelled, float(np.max(all_roots.real))


def transformed_coefficients(
    values: list[Fraction], count: int, b: int
) -> list[Fraction]:
    """Coefficients of (1-bw)^-1 f(w/(1-bw))."""
    result = [Fraction(0)] * count
    for n in range(count):
        result[n] = sum(
            (
                values[k] * math.comb(n, k) * b ** (n - k)
                for k in range(1, n + 1)
            ),
            Fraction(0),
        )
    return result


def denominator_audit(degree: int, count: int, b: int) -> None:
    f, g = series(degree, count + 1)
    u = transformed_coefficients(f, count + 1, b)
    v = transformed_coefficients(g, count + 1, b)
    denominator = 1
    for n in range(count + 1):
        denominator = math.lcm(denominator, (u[n] * v[n]).denominator)
    print(
        f"d={degree} N={count} log(D_N)/N={math.log(denominator)/count:.12f} "
        f"expected={2/degree:.12f}"
    )
    for prime in (101, 103, 107, 109):
        n = degree * prime
        if n > count:
            continue
        value = u[n] * v[n]
        power = 0
        reduced = value.denominator
        while reduced % prime == 0:
            power += 1
            reduced //= prime
        modular = residue(prime * prime * value, prime) if power == 2 else None
        print(f"p={prime} denominator-order={power} residue={modular}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--terms", type=int, default=0)
    parser.add_argument("--degree", type=int, default=5)
    parser.add_argument("--b", type=int, default=2)
    args = parser.parse_args()
    print("d feasible gap-ratio max-real-part")
    for degree in range(2, 13):
        feasible, ratio, maximum_real = gap(degree)
        print(f"{degree:2d} {str(feasible):8s} {ratio:.12f} {maximum_real:.12f}")
    if args.terms:
        denominator_audit(args.degree, args.terms, args.b)


if __name__ == "__main__":
    main()
