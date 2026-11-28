#!/usr/bin/env python3
"""Low-memory exact checks for the Lambert-edge jet-colour no-go."""

from fractions import Fraction
from itertools import product
from math import factorial


def falling(k, i):
    if i > k:
        return 0
    return factorial(k) // factorial(k - i)


def jet_row(additive_degree, spectral_degree, k):
    return [
        falling(k, i) * (j ** (k - i)) if i <= k else 0
        for i in range(additive_degree + 1)
        for j in range(spectral_degree + 1)
    ]


def matrix_rank(rows):
    if not rows:
        return 0
    data = [[Fraction(value) for value in row] for row in rows]
    row_count, column_count = len(data), len(data[0])
    cursor = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(cursor, row_count) if data[row][column]),
            None,
        )
        if pivot is None:
            continue
        data[cursor], data[pivot] = data[pivot], data[cursor]
        scale = data[cursor][column]
        data[cursor] = [entry / scale for entry in data[cursor]]
        for row in range(row_count):
            if row != cursor and data[row][column]:
                scale = data[row][column]
                data[row] = [
                    entry - scale * pivot_entry
                    for entry, pivot_entry in zip(data[row], data[cursor])
                ]
        cursor += 1
        if cursor == row_count:
            break
    return cursor


def literal_row_range_bound():
    for additive_degree in range(1, 5):
        for spectral_degree in range(1, 5):
            dimension = (additive_degree + 1) * (spectral_degree + 1)
            for k in range(0, 12):
                row = jet_row(additive_degree, spectral_degree, k)
                row_l1 = sum(abs(value) for value in row)
                bound = (
                    dimension
                    * max(1, k) ** additive_degree
                    * max(1, spectral_degree) ** k
                )
                assert row_l1 <= bound


def exact_colour_refinement_model():
    additive_degree, spectral_degree, side, last_jet = 1, 2, 2, 2
    dimension = (additive_degree + 1) * (spectral_degree + 1)
    rows = [
        jet_row(additive_degree, spectral_degree, k)
        for k in range(last_jet + 1)
    ]
    fibres = {}
    for point in product(range(side + 1), repeat=dimension):
        # An arbitrary pre-existing two-colour partition, then exact jets.
        analytic_colour = sum(point) % 2
        jets = tuple(sum(a * x for a, x in zip(row, point)) for row in rows)
        fibres.setdefault((analytic_colour, jets), []).append(point)

    largest = max(fibres.values(), key=len)
    base = largest[0]
    differences = [
        [point[index] - base[index] for index in range(dimension)]
        for point in largest[1:]
    ]
    affine_dimension = matrix_rank(differences)
    occupied_colours = len(fibres)
    lower_size = (side + 1) ** dimension / occupied_colours
    assert len(largest) >= lower_size
    assert len(largest) <= (side + 1) ** affine_dimension
    for difference in differences:
        assert all(
            sum(a * x for a, x in zip(row, difference)) == 0 for row in rows
        )
    assert affine_dimension > 0


def active_exponent_ledger():
    additive = Fraction(6, 5)
    spectral = Fraction(3, 5)
    delta = Fraction(1, 1)
    smallness = Fraction(27, 20)
    packet = Fraction(3, 5)
    ambient_dimension = additive + spectral
    source_entropy = ambient_dimension + delta
    analytic_colours = 2 * smallness
    edge_window_colours = packet + smallness
    edge_window_codimension = edge_window_colours - delta
    base_codimension = analytic_colours - delta

    assert ambient_dimension == Fraction(9, 5)
    assert source_entropy == Fraction(14, 5)
    assert analytic_colours == Fraction(27, 10) < source_entropy
    assert edge_window_colours == Fraction(39, 20) < analytic_colours
    assert edge_window_codimension == Fraction(19, 20)
    assert base_codimension == Fraction(17, 10)
    assert edge_window_codimension < base_codimension < ambient_dimension
    assert additive + smallness < 2 * smallness
    assert delta + smallness < 2 * smallness


def supercritical_ratio_growth():
    # On the exact cofinal scale log N=2^level (constant log bases do not
    # affect asymptotics), log log N is proportional to level and the
    # normalized extra entropy is proportional to level^2/2^level.
    levels = (5, 6, 7, 8, 9, 10)
    ratios = list(levels)
    entropy_ratios = [Fraction(level * level, 2**level) for level in levels]
    assert all(later > earlier for earlier, later in zip(ratios, ratios[1:]))
    assert all(
        later < earlier for earlier, later in zip(entropy_ratios, entropy_ratios[1:])
    )


def main():
    literal_row_range_bound()
    exact_colour_refinement_model()
    active_exponent_ledger()
    supercritical_ratio_growth()
    print("literal exponential-jet range bound: PASS")
    print("exact colour refinement and affine dimension: PASS")
    print("Lambert-window active exponent ledger: PASS")
    print("supercritical contact ratio: PASS")
    print("all low-memory checks: PASS")


if __name__ == "__main__":
    main()
