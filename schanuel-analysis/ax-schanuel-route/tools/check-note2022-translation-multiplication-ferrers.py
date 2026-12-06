#!/usr/bin/env python3
"""Exact finite audit for Note 2022's translated Ferrers moment minors."""

from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, log


def subfactorial(n):
    if n == 0:
        return 1
    previous_previous, previous = 1, 0
    for k in range(2, n + 1):
        previous_previous, previous = (
            previous, (k - 1) * (previous + previous_previous))
    return previous


def moment_pair(k):
    """Constant and s coefficients of Lambda_s(x^k)."""
    return ((-1) ** (k + 1) * factorial(k),
            (-1) ** k * subfactorial(k))


def entry_pair(i, translation, j):
    constant = 0
    slope = 0
    for q in range(i + 1):
        coefficient = comb(i, q) * translation ** (i - q)
        b, a = moment_pair(q + j)
        constant += coefficient * b
        slope += coefficient * a
    return (constant, slope)


def poly_multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def determinant_polynomial(matrix):
    n = len(matrix)
    result = [0]
    for permutation in permutations(range(n)):
        term = [1]
        for row in range(n):
            term = poly_multiply(term, matrix[row][permutation[row]])
        if len(result) < len(term):
            result += [0] * (len(term) - len(result))
        sign = permutation_sign(permutation)
        for degree, coefficient in enumerate(term):
            result[degree] += sign * coefficient
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return tuple(result)


def primitive(polynomial):
    nonzero = [abs(x) for x in polynomial if x]
    if not nonzero:
        return tuple(polynomial), 0
    content = reduce(gcd, nonzero)
    return tuple(x // content for x in polynomial), content


def arctan_interval(x, terms):
    partial = sum(((-1) ** k) * x ** (2 * k + 1) / (2 * k + 1)
                  for k in range(terms))
    next_term = ((-1) ** terms) * x ** (2 * terms + 1) / (2 * terms + 1)
    return (min(partial, partial + next_term),
            max(partial, partial + next_term))


def e_plus_pi_interval():
    # Exact e interval from a positive Taylor partial sum and a geometric
    # bound for its remaining factorial tail.
    terms = 24
    e_lower = sum(Fraction(1, factorial(k)) for k in range(terms + 1))
    first_omitted = Fraction(1, factorial(terms + 1))
    e_tail = first_omitted / (1 - Fraction(1, terms + 2))
    e_upper = e_lower + e_tail

    # Machin: pi = 16 atan(1/5) - 4 atan(1/239).
    a_low, a_high = arctan_interval(Fraction(1, 5), 30)
    b_low, b_high = arctan_interval(Fraction(1, 239), 10)
    pi_lower = 16 * a_low - 4 * b_high
    pi_upper = 16 * a_high - 4 * b_low
    return e_lower + pi_lower, e_upper + pi_upper


def interval_multiply(left, right):
    products = [left[0] * right[0], left[0] * right[1],
                left[1] * right[0], left[1] * right[1]]
    return min(products), max(products)


def polynomial_interval(polynomial, x_interval):
    value = (Fraction(0), Fraction(0))
    for coefficient in reversed(polynomial):
        value = interval_multiply(value, x_interval)
        value = (value[0] + coefficient, value[1] + coefficient)
    return value


def absolute_interval(value):
    low, high = value
    if low <= 0 <= high:
        return Fraction(0), max(-low, high)
    return min(abs(low), abs(high)), max(abs(low), abs(high))


def packet(i_set, j_set, translations):
    matrix = [[entry_pair(i_set[r], translations[r], j_set[c])
               for c in range(len(j_set))]
              for r in range(len(i_set))]
    raw = determinant_polynomial(matrix)
    reduced, content = primitive(raw)
    return matrix, raw, reduced, content


def canonical_box(rank, max_degree, s_interval):
    total = 0
    valid = 0
    positive = []
    best = None
    midpoint = (s_interval[0] + s_interval[1]) / 2
    for i_set in combinations(range(max_degree + 1), rank):
        for j_set in combinations(range(max_degree + 1), rank):
            for translations in product((0, 1), repeat=rank):
                total += 1
                _, _, reduced, content = packet(i_set, j_set, translations)
                if content == 0 or sum(x != 0 for x in reduced) <= 1:
                    continue
                valid += 1
                value_interval = polynomial_interval(reduced, s_interval)
                abs_interval = absolute_interval(value_interval)
                record = (i_set, j_set, translations, reduced, content,
                          abs_interval)
                midpoint_value = abs(sum(Fraction(coefficient) *
                                         midpoint ** degree
                                         for degree, coefficient
                                         in enumerate(reduced)))
                if best is None or midpoint_value < best[0]:
                    best = (midpoint_value, record)
                if abs_interval[1] < 1:
                    positive.append(record)
                else:
                    assert abs_interval[0] >= 1
    return total, valid, positive, best[1]


def canonical_search():
    s_interval = e_plus_pi_interval()
    expected = {
        (1, 8): (162, 157, 1, (11, -2)),
        (2, 8): (5184, 5184, 0, (-2, 1)),
        (3, 6): (9800, 9800, 0, (-12, 70, -35, 4)),
        (4, 5): (3600, 3600, 0,
                 (-9936, 57684, -46919, 13080, -1152)),
    }
    records = {}
    for parameters, target in expected.items():
        result = canonical_box(*parameters, s_interval)
        total, valid, positive, best = result
        assert (total, valid, len(positive)) == target[:3]
        assert best[3] == target[3]
        records[parameters] = result

    scalar = records[(1, 8)][2][0]
    assert scalar[:5] == ((5,), (0,), (1,), (11, -2), 4)
    return s_interval


def enlarged_rank_two_box(s_interval):
    total = valid = 0
    positive = []
    for i_set in combinations(range(4), 2):
        for j_set in combinations(range(4), 2):
            for translations in product(range(-3, 4), repeat=2):
                total += 1
                matrix, raw, reduced, content = packet(
                    i_set, j_set, translations)
                if content == 0 or sum(x != 0 for x in reduced) <= 1:
                    continue
                valid += 1
                abs_interval = absolute_interval(
                    polynomial_interval(reduced, s_interval))
                if abs_interval[1] < 1:
                    positive.append((i_set, j_set, translations,
                                     matrix, raw, reduced, content))
                else:
                    assert abs_interval[0] >= 1
    assert (total, valid, len(positive)) == (1764, 1764, 1)
    record = positive[0]
    i_set, j_set, translations, matrix, raw, reduced, content = record
    assert (i_set, j_set, translations) == ((1, 3), (0, 2), (3, 3))
    assert matrix == [[(-2, 3), (0, 1)], [(-12, 34), (12, 10)]]
    assert raw == (-24, 28, -4)
    assert reduced == (-6, 7, -1)
    assert content == 4

    # The primitive determinant is -(s-1)(s-6), and both factors occur as
    # scalar translated multiplication entries.
    assert entry_pair(1, 1, 1) == (-1, 1)
    assert entry_pair(1, -4, 1) == (-6, 1)


def sorting_sign():
    i_set = (1, 3)
    translations = (3, 3)
    _, raw_sorted, _, _ = packet(i_set, (0, 2), translations)
    _, raw_reversed, _, _ = packet(i_set, (2, 0), translations)
    assert raw_reversed == tuple(-x for x in raw_sorted)


def height_and_gain_ledger(s_interval):
    midpoint = float((s_interval[0] + s_interval[1]) / 2)
    scalar_value = abs(11 - 2 * midpoint)
    determinant_value = abs(-midpoint ** 2 + 7 * midpoint - 6)
    scalar_gain = -log(scalar_value)
    determinant_gain = -log(determinant_value)
    assert 0 < scalar_gain < log(2)
    assert 0 < determinant_gain < 2 * log(2)
    assert scalar_gain < log(11)
    assert determinant_gain < log(7)


def main():
    s_interval = canonical_search()
    enlarged_rank_two_box(s_interval)
    sorting_sign()
    height_and_gain_ledger(s_interval)
    print("Note 2022 translation/multiplication Ferrers audit: PASS")


if __name__ == "__main__":
    main()
