#!/usr/bin/env python3
"""Finite exact search for Note 1443's mismatched Hasse shapes."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def simplex(D):
    return tuple((a, b) for a in range(D + 1) for b in range(D + 1 - a))


def truncated_poly_mul(left, right, degree):
    out = [Fraction(0) for _ in range(degree + 1)]
    for a, x in enumerate(left):
        for b, y in enumerate(right):
            if a + b <= degree:
                out[a + b] += x * y
    return out


def log_coefficients(degree):
    return [Fraction(0)] + [Fraction((-1) ** (n + 1), n) for n in range(1, degree + 1)]


def entry(row, column, degree, powers):
    beta, s = row
    i, j = column
    if beta > i:
        return Fraction(0)
    k = i - beta
    one_plus_t = [Fraction(comb(j, n)) if n <= j else Fraction(0)
                  for n in range(degree + 1)]
    product = truncated_poly_mul(powers[k], one_plus_t, degree)
    return Fraction(comb(i, beta)) * product[s]


def determinant(matrix):
    """Exact Gaussian determinant over Fraction."""
    n = len(matrix)
    if n == 0:
        return Fraction(1)
    A = [row[:] for row in matrix]
    answer = Fraction(1)
    for column in range(n):
        pivot = next((r for r in range(column, n) if A[r][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            A[column], A[pivot] = A[pivot], A[column]
            answer = -answer
        value = A[column][column]
        answer *= value
        for j in range(column, n):
            A[column][j] /= value
        for r in range(column + 1, n):
            factor = A[r][column]
            if not factor:
                continue
            for j in range(column, n):
                A[r][j] -= factor * A[column][j]
    return answer


def extraction(rows):
    return sum(s for _, s in rows)


def collision(rows):
    counts = Counter(beta for beta, _ in rows)
    return sum(comb(count, 2) for count in counts.values())


def exact_search(D):
    labels = simplex(D)
    degree = D
    logarithm = log_coefficients(degree)
    powers = [[Fraction(1)] + [Fraction(0)] * degree]
    for _ in range(D):
        powers.append(truncated_poly_mul(powers[-1], logarithm, degree))
    full = [[entry(r, c, degree, powers) for c in labels] for r in labels]

    total = nonzero = zero = 0
    denominator_histogram = Counter()
    surplus_histogram = Counter()
    maximum_denominator = 1
    maximum_denominator_examples = []
    best_surplus = None
    best_surplus_examples = []

    N = len(labels)
    for size in range(1, N + 1):
        index_sets = list(combinations(range(N), size))
        for row_indices in index_sets:
            rows = tuple(labels[k] for k in row_indices)
            S = extraction(rows)
            C = collision(rows)
            surplus = C - S
            assert surplus <= 0
            for column_indices in index_sets:
                if row_indices == column_indices:
                    continue  # Note 1441's matched unit packet.
                total += 1
                minor = [[full[r][c] for c in column_indices]
                         for r in row_indices]
                value = determinant(minor)
                if not value:
                    zero += 1
                    continue
                nonzero += 1
                denominator = value.denominator
                denominator_histogram[denominator] += 1
                surplus_histogram[surplus] += 1
                if denominator > maximum_denominator:
                    maximum_denominator = denominator
                    maximum_denominator_examples = [(rows, tuple(labels[k] for k in column_indices), value)]
                elif denominator == maximum_denominator and len(maximum_denominator_examples) < 3:
                    maximum_denominator_examples.append((rows, tuple(labels[k] for k in column_indices), value))
                if best_surplus is None or surplus > best_surplus:
                    best_surplus = surplus
                    best_surplus_examples = [(rows, tuple(labels[k] for k in column_indices), value)]
                elif surplus == best_surplus and len(best_surplus_examples) < 3:
                    best_surplus_examples.append((rows, tuple(labels[k] for k in column_indices), value))

    assert total == comb(2 * N, N) - 2 ** N
    assert nonzero + zero == total
    return {
        "D": D,
        "N": N,
        "total": total,
        "nonzero": nonzero,
        "zero": zero,
        "maximum_denominator": maximum_denominator,
        "maximum_denominator_examples": maximum_denominator_examples,
        "best_surplus": best_surplus,
        "best_surplus_examples": best_surplus_examples,
        "denominator_histogram": denominator_histogram,
        "surplus_histogram": surplus_histogram,
    }


def mixed_radix_control(D):
    columns = simplex(D)
    L = D + 1
    rows = tuple((0, i * L + j) for i, j in columns)
    degree = max(s for _, s in rows)
    logarithm = log_coefficients(degree)
    powers = [[Fraction(1)] + [Fraction(0)] * degree]
    for _ in range(D):
        powers.append(truncated_poly_mul(powers[-1], logarithm, degree))
    matrix = [[entry(r, c, degree, powers) for c in columns] for r in rows]
    value = determinant(matrix)
    return value, extraction(rows), collision(rows)


def main():
    results = [exact_search(D) for D in range(1, 4)]
    # Fixed regression values make the claimed finite tables reproducible.
    expected = {
        1: (12, 5, 7, 1, 0),
        2: (860, 286, 574, 2, 0),
        3: (183732, 42100, 141632, 12, 0),
    }
    for result in results:
        D = result["D"]
        observed = (result["total"], result["nonzero"], result["zero"],
                    result["maximum_denominator"], result["best_surplus"])
        assert observed == expected[D], (D, observed)

    controls = {D: mixed_radix_control(D) for D in range(1, 4)}
    expected_controls = {
        1: (Fraction(-1, 2), 3, 3),
        2: (Fraction(-11, 12960), 16, 15),
        3: (Fraction(-169193, 3650222112768000000), 50, 45),
    }
    assert controls == expected_controls, controls

    print("PASS: exhaustive mismatched-shape search on triangular universes D<=3")
    for result in results:
        print("  D={D}, N={N}: cases={total}, nonzero={nonzero}, zero={zero}, "
              "max denominator={maximum_denominator}, best C-S={best_surplus}".format(**result))
        print("    denominators:", dict(sorted(result["denominator_histogram"].items())))
    for D, (value, S, C) in controls.items():
        print(f"  excluded mixed-radix D={D}: det={value}, S={S}, C={C}, C-S={C-S}")


if __name__ == "__main__":
    main()
