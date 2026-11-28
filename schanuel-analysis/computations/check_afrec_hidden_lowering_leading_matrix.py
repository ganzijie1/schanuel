"""Exact low-memory audit of AFREC hidden lowering and leading matrices."""

from fractions import Fraction
from itertools import combinations, product
from math import factorial
from pathlib import Path

from check_afrec_actual_image_rees_first_arrow import (
    degree_four_monomials,
    determinant,
    linear,
    rank_q,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AFREC-HIDDEN-LOWERING-LEADING-MATRIX-AUDIT.md"


DATA = [
    [(1, 0, 3, 0), (0, 1, 0, 3), (0, 1, 3, 3), (0, 0, 0, 3),
     (1, 0, 6, 0), (0, 1, 0, 6), (0, 1, 6, 6), (0, 0, 0, 6)],
    [(0, 0, 0, 0), (0, 1, 0, 3), (0, 0, 0, 0), (0, 0, 0, 3),
     (0, 1, 0, 6), (0, 1, 0, 6), (0, 0, 0, 6), (0, 0, 0, 6)],
    [(0, 1, 0, 3), (1, 0, 3, 0), (0, 0, 0, 3), (0, 1, 3, 3),
     (0, 1, 0, 6), (1, 0, 6, 0), (0, 0, 0, 6), (0, 1, 6, 6)],
    [(0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0),
     (0, 0, 0, 0), (0, 1, 0, 6), (0, 0, 0, 0), (0, 0, 0, 6)],
]


def packet_rows():
    matrix = [[linear(entry) for entry in row] for row in DATA]
    monomials = degree_four_monomials()
    rows, labels, polynomials = [], [], []
    for columns in combinations(range(8), 4):
        polynomial = determinant([[matrix[i][j] for j in columns] for i in range(4)])
        if polynomial:
            rows.append([polynomial.get(monomial, 0) for monomial in monomials])
            labels.append(columns)
            polynomials.append(polynomial)
    assert len(rows) == 53
    return monomials, rows, labels, polynomials


def bareiss_det(matrix):
    work = [row[:] for row in matrix]
    n = len(work)
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((r for r in range(k, n) if work[r][k]), None)
        assert pivot is not None
        if pivot != k:
            work[k], work[pivot] = work[pivot], work[k]
            sign *= -1
        value = work[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                work[i][j] = (work[i][j] * value - work[i][k] * work[k][j]) // previous
        previous = value
    return sign * work[-1][-1]


def check_linear_leading_pivot():
    for bound in range(8):
        matrix = [[(2**j) * (j**k) for j in range(bound + 1)] for k in range(bound + 1)]
        expected = 2 ** (bound * (bound + 1) // 2)
        for r in range(1, bound + 1):
            expected *= factorial(r)
        assert bareiss_det(matrix) == expected
        if bound >= 1:
            assert expected % (2 ** (bound * (bound + 1) // 2)) == 0
            assert abs(expected) > 1


def add_scaled(target, source, scale):
    for exponent, coefficient in source.items():
        target[exponent] = target.get(exponent, 0) + scale * coefficient
        if target[exponent] == 0:
            del target[exponent]


def check_explicit_hidden_lowering():
    monomials, rows, labels, polynomials = packet_rows()
    lookup = {label: polynomial for label, polynomial in zip(labels, polynomials)}
    combination = [
        ((0, 1, 2, 5), 6),
        ((0, 1, 2, 7), -2),
        ((0, 1, 4, 5), 2),
        ((0, 1, 5, 6), 4),
        ((0, 1, 6, 7), 1),
    ]
    result = {}
    for label, coefficient in combination:
        polynomial = lookup[label]
        assert max(e[1] + e[3] for e in polynomial) == 4
        add_scaled(result, polynomial, coefficient)

    expected = {
        (0, 0, 2, 2): 324,
        (0, 2, 2, 0): -18,
        (1, 0, 1, 2): 216,
        (1, 2, 1, 0): -12,
        (2, 0, 0, 2): 36,
        (2, 2, 0, 0): -2,
    }
    assert result == expected
    assert {e[1] + e[3] for e in result} == {2}

    weights = [e[1] + e[3] for e in monomials]
    total_rank = rank_q(rows)
    assert total_rank == 18
    expected_table = {2: (5, 0, 5), 3: (13, 4, 9), 4: (18, 18, 0)}
    for h, expected_row in expected_table.items():
        low = [j for j, weight in enumerate(weights) if weight <= h]
        high = [j for j, weight in enumerate(weights) if weight > h]
        projected_high = [[row[j] for j in high] for row in rows]
        induced = total_rank - (rank_q(projected_high) if high else 0)
        eligible = [
            row for row in rows
            if max(weights[j] for j, value in enumerate(row) if value) <= h
        ]
        source = rank_q([[row[j] for j in low] for row in eligible]) if eligible else 0
        assert (induced, source, induced - source) == expected_row


def span_mod(vectors, prime):
    basis = {}
    for vector in vectors:
        row = [x % prime for x in vector]
        for pivot in sorted(basis):
            if row[pivot]:
                scale = row[pivot]
                row = [(x - scale * y) % prime for x, y in zip(row, basis[pivot])]
        support = next((i for i, x in enumerate(row) if x), None)
        if support is not None:
            inverse = pow(row[support], -1, prime)
            basis[support] = [(x * inverse) % prime for x in row]
    return tuple(tuple(basis[p]) for p in sorted(basis))


def check_adjacent_projection_regression():
    # Exhaust all 3x3 matrices over F_2.  For the degree filtration on target
    # rows, compare projected im(M) intersections with im(B) intersections.
    prime = 2
    for entries in product(range(prime), repeat=9):
        matrix = [list(entries[3 * i:3 * i + 3]) for i in range(3)]
        domain = list(product(range(prime), repeat=3))
        image = [
            tuple(sum(matrix[i][j] * x[j] for j in range(3)) % prime for i in range(3))
            for x in domain
        ]
        boundary = [value[1:] for value in image]
        for h in (0, 1):
            # F_h R uses the first h+1 boundary coordinates.
            left = [value[1:] for value in image if all(value[j] == 0 for j in range(h + 2, 3))]
            right = [value for value in boundary if all(value[j] == 0 for j in range(h + 1, 2))]
            assert span_mod(left, prime) == span_mod(right, prime)


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "G_i[(m,n,k),j]=m^i (2^m 3^n)^j j^k",
        "6 Delta_0125 - 2 Delta_0127 + 2 Delta_0145",
        "UNIFORM HIDDEN-LOWERING VANISHING                     FALSE",
        "ADJACENT PROJECTION STRICTNESS, QUOTIENT FILTRATION   PROVED",
        "CONTROLLED MULTILEVEL LOWERING COMPLEX                OPEN",
        "FINITE-CUTOFF FREA                                    OPEN",
        "SCHANUEL                                              NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main():
    check_linear_leading_pivot()
    check_explicit_hidden_lowering()
    check_adjacent_projection_regression()
    check_report_scope()
    print("PASS: AFREC hidden-lowering leading-matrix audit")


if __name__ == "__main__":
    main()
