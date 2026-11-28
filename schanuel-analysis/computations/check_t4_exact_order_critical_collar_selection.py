#!/usr/bin/env python3
"""Low-memory checks for critical-collar exact-order selection."""

from fractions import Fraction
from itertools import product
from math import e, floor, lgamma, log


def rank(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    cursor = 0
    for col in range(n):
        pivot = next((i for i in range(cursor, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[cursor], a[pivot] = a[pivot], a[cursor]
        scale = a[cursor][col]
        a[cursor] = [x / scale for x in a[cursor]]
        for i in range(m):
            if i != cursor and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[cursor])]
        cursor += 1
        if cursor == m:
            break
    return cursor


def lambert_w_positive(x):
    """Positive real Lambert W by monotone Newton iteration."""
    value = log(x) - log(log(x))
    for _ in range(20):
        exponential = e**value
        correction = (value * exponential - x) / (
            exponential * (value + 1.0)
            - (value + 2.0) * (value * exponential - x) / (2.0 * value + 2.0)
        )
        value -= correction
        if abs(correction) < 1e-13 * value:
            break
    assert abs(value * e**value / x - 1.0) < 1e-12
    return value


def last_cauchy_forced_index(u, radius):
    """Largest k for which log(k!)-k log(radius)-u is negative."""
    estimate = u / lambert_w_positive(u / (e * radius))
    k = max(0, floor(estimate) - 10)
    phi = lambda index: lgamma(index + 1) - index * log(radius) - u
    while phi(k) >= 0:
        k -= 1
    while phi(k + 1) < 0:
        k += 1
    assert phi(k) < 0 <= phi(k + 1)
    return k, estimate


def active_cauchy_collar():
    epsilon = 0.25
    ratios = []
    for power in (3, 4, 5, 6, 7, 8):
        n = 10**power
        u = 2.0 * n ** (27.0 / 20.0)
        radius = 1.0 + n ** (33.0 / 50.0)
        packet_r = floor(n ** (3.0 / 5.0))
        t_cons = floor(u / (2.0 * log(u)))
        t_forced = floor((1.0 - epsilon) * u / log(u / radius))
        assert t_forced > t_cons
        assert t_forced - t_cons > packet_r
        endpoint_bound = lgamma(t_forced + 1) - t_forced * log(radius) - u
        assert endpoint_bound < 0
        cauchy_edge, lambert_estimate = last_cauchy_forced_index(u, radius)
        assert cauchy_edge > t_forced
        assert cauchy_edge - t_forced > packet_r
        assert abs(cauchy_edge - lambert_estimate) < 10
        ratios.append((t_forced - t_cons) / packet_r)
    assert all(later > earlier for earlier, later in zip(ratios, ratios[1:]))


def order(vector):
    return next((i for i, value in enumerate(vector) if value), len(vector))


def minimum_order_generator_identity():
    generators = [
        [0, 0, 0, 2, 1, 0, 0],
        [0, 0, 0, 3, 0, 1, 0],
        [0, 0, 0, -5, 0, 0, 1],
    ]
    generator_minimum = min(order(row) for row in generators)
    assert generator_minimum == 3
    for coefficients in product(range(-2, 3), repeat=len(generators)):
        if not any(coefficients):
            continue
        combination = [
            sum(coefficients[i] * generators[i][j] for i in range(3))
            for j in range(7)
        ]
        if any(combination):
            assert order(combination) >= generator_minimum
    # Cancellation can raise, but not lower, the exact order.
    cancellation = [generators[1][j] * 2 - generators[0][j] * 3 for j in range(7)]
    assert order(cancellation) > generator_minimum


def sharp_affine_fibre_model():
    ambient, colour_depth, x_max = 7, 3, 2
    fibres = {}
    for point in product(range(x_max + 1), repeat=ambient):
        fibres.setdefault(point[:colour_depth], []).append(point)
    all_differences = []
    for points in fibres.values():
        base = points[0]
        differences = [
            [point[j] - base[j] for j in range(ambient)] for point in points[1:]
        ]
        assert len(points) == (x_max + 1) ** (ambient - colour_depth)
        assert rank(differences) == ambient - colour_depth
        all_differences.extend(differences)
    assert rank(all_differences) == ambient - colour_depth
    assert all(all(row[j] == 0 for j in range(colour_depth)) for row in all_differences)
    assert any(row[colour_depth] for row in all_differences)


def sharp_flagged_slope_model():
    ambient, exceptional = 9, 4
    short_rows = []
    for coordinate in range(exceptional, ambient):
        row = [0] * ambient
        row[coordinate] = 1
        short_rows.append(row)
    assert rank(short_rows) == ambient - exceptional
    assert min(order(row) for row in short_rows) == exceptional

    # The first exceptional diagonal lengths may absorb an arbitrary total
    # determinant without changing any short vector.
    for long_scale in (10, 10**3, 10**6):
        gram_diagonal = [long_scale**2] * exceptional + [1] * (ambient - exceptional)
        determinant = 1
        for value in gram_diagonal:
            determinant *= value
        assert determinant == long_scale ** (2 * exceptional)
        assert all(
            sum(gram_diagonal[j] * row[j] ** 2 for j in range(ambient)) == 1
            for row in short_rows
        )


def fibonacci_affine_extension():
    fib = [0, 1]
    for _ in range(2, 15):
        fib.append(fib[-1] + fib[-2])
    n = 12
    a, b = fib[n], fib[n - 1]
    # Cassini supplies an exact Bezout lift of size F_(n-2).
    x0, y0 = ((-1) ** (n - 1)) * fib[n - 2], ((-1) ** n) * fib[n - 1]
    assert a * x0 + b * y0 == 1
    best = min(
        max(abs(x0 + t * b), abs(y0 - t * a)) for t in range(-5, 6)
    )
    assert best >= fib[n - 2]

    # Extra coordinates give arbitrarily many unit homogeneous directions
    # but cannot shorten the nonzero affine quotient lift.
    extra = 8
    unit_kernel_rows = []
    for j in range(extra):
        row = [0] * (2 + extra)
        row[2 + j] = 1
        unit_kernel_rows.append(row)
    assert rank(unit_kernel_rows) == extra


def main():
    active_cauchy_collar()
    minimum_order_generator_identity()
    sharp_affine_fibre_model()
    sharp_flagged_slope_model()
    fibonacci_affine_extension()
    print("forced Cauchy collar, T_cons separation, and Lambert edge: PASS")
    print("minimum exact order is achieved by a generator: PASS")
    print("sharp affine-fibre first-pivot model: PASS")
    print("sharp flagged-slope/determinant obstruction: PASS")
    print("Fibonacci affine-extension obstruction: PASS")
    print("all low-memory checks: PASS")


if __name__ == "__main__":
    main()
