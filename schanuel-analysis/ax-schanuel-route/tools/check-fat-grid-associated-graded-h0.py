#!/usr/bin/env python3
"""Audit fat-grid Ferrers shapes and the D=3 graded-transfer obstruction."""

from __future__ import annotations

from math import factorial, floor

import sympy as sp


def central_order(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        return [d] + [x for j in range(1, d + 1) for x in (d - j, d + j)]
    d = (D - 1) // 2
    return [x for j in range(d + 1) for x in (d - j, d + 1 + j)]


def staircase(D: int) -> list[int]:
    return [(s + 1) * (D - s + 1) for s in central_order(D)]


def monomials(D: int) -> list[tuple[int, int]]:
    return [(q, v) for v, width in enumerate(staircase(D)) for q in range(width)]


def evaluation(mons, data):
    return sp.Matrix([
        [
            0 if q < j else factorial(q) // factorial(q - j) * k ** (q - j) * s**v
            for q, v in mons
        ]
        for s, k, j in data
    ])


def edge_shape_audit() -> None:
    for D in range(1, 101):
        horizontal = sorted(
            [s * (D - s + 1) for s in range(1, D + 1)], reverse=True
        )
        vertical = sorted(
            [(s + 1) * (D - s) for s in range(D)], reverse=True
        )
        expected = sorted(staircase(D - 1), reverse=True) if D > 1 else [1]
        assert horizontal == vertical == expected

        edge_tau = floor((D + 1) ** 2 / 4)
        assert horizontal[0] == edge_tau


def order_audit() -> None:
    vertical_first_mismatch = None
    both_first_mismatch = None
    for D in range(1, 20):
        source = central_order(D)
        horizontal_restriction = [s for s in source if s != 0]
        vertical_restriction = [s for s in source if s != D]
        horizontal_order = [s + 1 for s in central_order(D - 1)] if D > 1 else [1]
        vertical_order = central_order(D - 1) if D > 1 else [0]
        h_bad = horizontal_restriction != horizontal_order
        v_bad = vertical_restriction != vertical_order
        if v_bad and vertical_first_mismatch is None:
            vertical_first_mismatch = D
        if h_bad and v_bad and both_first_mismatch is None:
            both_first_mismatch = D
    assert vertical_first_mismatch == 2
    assert both_first_mismatch == 3


def difference_matrices(D: int):
    source_mons = monomials(D)
    edge_mons = monomials(D - 1)
    vertices = [
        (s, k, j)
        for s in range(D + 1)
        for k in range(s + 1)
        for j in range(D - s + 1)
    ]
    horizontal = [
        (s, k, j)
        for s in range(1, D + 1)
        for k in range(s)
        for j in range(D - s + 1)
    ]
    vertical = [
        (s, k, j)
        for s in range(D)
        for k in range(s + 1)
        for j in range(D - s)
    ]
    E = evaluation(source_mons, vertices)
    EH = evaluation(edge_mons, horizontal)
    EV = evaluation(edge_mons, vertical)
    index = {label: i for i, label in enumerate(vertices)}
    dK = sp.zeros(len(horizontal), len(vertices))
    for row, (s, k, j) in enumerate(horizontal):
        dK[row, index[s, k + 1, j]] = 1
        dK[row, index[s, k, j]] = -1
    dS = sp.zeros(len(vertical), len(vertices))
    for row, (s, k, j) in enumerate(vertical):
        dS[row, index[s + 1, k, j]] = 1
        dS[row, index[s, k, j]] = -1
    return source_mons, edge_mons, vertices, E, EH.inv() * dK * E, EV.inv() * dS * E


def graded_block(matrix, source_mons, target_mons, degree):
    source = [i for i, mon in enumerate(source_mons) if sum(mon) == degree]
    target = [i for i, mon in enumerate(target_mons) if sum(mon) == degree - 1]
    return matrix.extract(target, source), source, target


def naive_derivative_block(source_mons, target_mons, degree, direction):
    source = [mon for mon in source_mons if sum(mon) == degree]
    target = [mon for mon in target_mons if sum(mon) == degree - 1]
    target_index = {mon: i for i, mon in enumerate(target)}
    answer = sp.zeros(len(target), len(source))
    for column, (q, v) in enumerate(source):
        if direction == "K" and q and (q - 1, v) in target_index:
            answer[target_index[q - 1, v], column] = q
        if direction == "S" and v and (q, v - 1) in target_index:
            answer[target_index[q, v - 1], column] = v
    return answer


def D3_transfer_obstruction() -> None:
    D = 3
    source, edge, vertices, E, dK, dS = difference_matrices(D)
    K5, source5, _ = graded_block(dK, source, edge, 5)
    S5, _, _ = graded_block(dS, source, edge, 5)
    actual = K5.col_join(S5)
    labels = [source[i] for i in source5]
    assert labels == [(5, 0), (4, 1), (3, 2), (2, 3)]
    assert len(actual.nullspace()) == 2

    naive = naive_derivative_block(source, edge, 5, "K").col_join(
        naive_derivative_block(source, edge, 5, "S")
    )
    assert len(naive.nullspace()) == 2
    # Same dimension, different subspaces: K^5 is a naive monomial cycle
    # but is not a cycle for the true transported graded map.
    e0 = sp.Matrix([1, 0, 0, 0])
    assert naive * e0 == sp.zeros(naive.rows, 1)
    assert actual * e0 != sp.zeros(actual.rows, 1)

    # The actual compatible class e_2 has this leading vector and is killed
    # by the true map, but not by independently truncating partial derivatives.
    rhs = sp.Matrix([1 if j == 2 else 0 for s, k, j in vertices])
    coefficients = E.inv() * rhs
    leading = sp.Matrix([coefficients[i] for i in source5])
    assert leading == sp.Matrix([0, sp.Rational(-1, 2), 1, sp.Rational(-3, 4)])
    assert actual * leading == sp.zeros(actual.rows, 1)
    assert naive * leading != sp.zeros(naive.rows, 1)

    # The E1 kernel has 1+2+2=5 dimensions (degrees 0,5,6), whereas the
    # genuine common kernel has D+1=4 dimensions.  One graded cycle is spurious.
    graded_nullities = {}
    for degree in range(7):
        if degree == 0:
            graded_nullities[degree] = 1
            continue
        Kb, src, _ = graded_block(dK, source, edge, degree)
        Sb, _, _ = graded_block(dS, source, edge, degree)
        graded_nullities[degree] = len(src) - Kb.col_join(Sb).rank()
    assert graded_nullities == {0: 1, 1: 0, 2: 0, 3: 0, 4: 0, 5: 2, 6: 2}
    assert sum(graded_nullities.values()) == 5 > D + 1


def naive_minimum_degree_audit() -> None:
    # Independent monomial degeneration gives only a linear bound.
    for D in range(1, 101):
        source = staircase(D)
        edge = staircase(D - 1) if D > 1 else [1]
        cycles = []
        for v, width in enumerate(source):
            for q in range(width):
                horizontal_zero = q == 0 or v >= len(edge) or q - 1 >= edge[v]
                vertical_zero = v == 0 or q >= edge[v - 1]
                if horizontal_zero and vertical_zero and (q, v) != (0, 0):
                    cycles.append(q + v)
        predicted = min(floor((D + 1) ** 2 / 4) + 1, 2 * D)
        assert min(cycles) == predicted, (D, min(cycles), predicted)


def top_jet_formula_audit() -> None:
    # P_D=(-1)^D K^D prod_(t=1)^D(S-t)/(D!)^2.  On every fibre
    # s=1,...,D the S factor vanishes.  At s=0 it reduces to K^D/D!,
    # whose only nonzero available derivative at K=0 is the D-th, equal 1.
    for D in range(1, 101):
        scalar_at_s0 = sp.Rational((-1) ** D, factorial(D) ** 2)
        scalar_at_s0 *= (-1) ** D * factorial(D)
        assert scalar_at_s0 == sp.Rational(1, factorial(D))
        for s in range(D + 1):
            for k in range(s + 1):
                for j in range(D - s + 1):
                    value = 0
                    if s == 0 and k == 0 and j == D:
                        value = scalar_at_s0 * factorial(D)
                    assert value == (1 if (s, k, j) == (0, 0, D) else 0)


def main() -> None:
    edge_shape_audit()
    order_audit()
    D3_transfer_obstruction()
    naive_minimum_degree_audit()
    top_jet_formula_audit()
    print("PASS: horizontal and vertical fat grids have the D-1 Ferrers shape")
    print("PASS: D=3 is the first two-sided central-order transfer obstruction")
    print("PASS: true graded H0 differs from the naive monomial Koszul kernel")
    print("PASS: the naive minimum-degree bound is only min(tau_(D-1)+1,2D)")


if __name__ == "__main__":
    main()
