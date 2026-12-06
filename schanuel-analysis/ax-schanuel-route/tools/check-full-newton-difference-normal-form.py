#!/usr/bin/env python3
"""Full Newton/Ferrers normal forms for horizontal finite differences.

This constructs T_(D,r)=E_(D-r)^(-1)d_K^r E_D without a dense inverse.
The target Groebner relations are triangular in the central Newton basis.
"""

from __future__ import annotations

from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from math import comb, factorial, lcm

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def cutoff(D: int) -> tuple[int, int]:
    h = ceil_two_thirds(D) + 1
    return h, tau(D) - h


def central_order(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        return [d] + [x for j in range(1, d + 1) for x in (d - j, d + j)]
    d = (D - 1) // 2
    return [x for j in range(d + 1) for x in (d - j, d + 1 + j)]


def lengths(D: int) -> list[int]:
    return [(s + 1) * (D - s + 1) for s in central_order(D)]


def monomials(D: int) -> list[tuple[int, int]]:
    return [(q, v) for v, width in enumerate(lengths(D)) for q in range(width)]


def high_monomials(D: int) -> list[tuple[int, int]]:
    _, T = cutoff(D)
    return [(q, v) for q, v in monomials(D) if q + v >= T]


def trim(a: list[Fraction]) -> list[Fraction]:
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a: list[Fraction], b: list[Fraction], scale: Fraction = Fraction(1)) -> list[Fraction]:
    out = a[:] + [Fraction(0)] * max(0, len(b) - len(a))
    for i, x in enumerate(b):
        out[i] += scale * x
    return trim(out)


def mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def divmod_monic(a: list[Fraction], divisor: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    remainder = a[:]
    quotient = [Fraction(0)] * max(1, len(a) - len(divisor) + 1)
    while len(remainder) >= len(divisor) and any(remainder):
        degree = len(remainder) - len(divisor)
        coefficient = remainder[-1]
        quotient[degree] += coefficient
        for i, x in enumerate(divisor):
            remainder[i + degree] -= coefficient * x
        trim(remainder)
    return trim(quotient), trim(remainder)


def q_polynomial(D: int, s: int) -> list[Fraction]:
    answer = [Fraction(1)]
    for k in range(s + 1):
        for _ in range(D - s + 1):
            answer = mul(answer, [Fraction(-k), Fraction(1)])
    return answer


def newton_polynomials(order: list[int], shift: int = 0) -> list[list[Fraction]]:
    answer = [[Fraction(1)]]
    for node in order[:-1]:
        node += shift
        answer.append(mul(answer[-1], [Fraction(-node), Fraction(1)]))
    return answer


def newton_value(order: list[int], v: int, w: int) -> int:
    answer = 1
    for ell in range(v):
        answer *= order[w] - order[ell]
    return answer


@cache
def groebner_relations(D: int) -> tuple[tuple[tuple[Fraction, ...], ...], ...]:
    """Relations G_v=sum_(w>=v) c_(v,w)(K) N_w(S)."""
    order = central_order(D)
    qs = [q_polynomial(D, s) for s in range(D + 1)]
    relations = []
    for v in range(D + 1):
        coeffs: dict[int, list[Fraction]] = {v: qs[order[v]]}
        for w in range(v + 1, D + 1):
            value = [Fraction(0)]
            for u in range(v, w):
                value = add(value, coeffs[u], Fraction(newton_value(order, u, w)))
            _, remainder = divmod_monic(value, qs[order[w]])
            denominator = newton_value(order, w, w)
            coeffs[w] = [-x / denominator for x in remainder]
        relations.append(tuple(tuple(coeffs[w]) for w in range(v, D + 1)))
    return tuple(relations)


@cache
def ordinary_power_in_newton(D: int, shift: int, v: int) -> tuple[Fraction, ...]:
    """Normal form of S^v in N_0,...,N_D for nodes shift,...,shift+D."""
    order = central_order(D)
    bases = newton_polynomials(order, shift)
    vertical = mul(bases[-1], [Fraction(-(order[-1] + shift)), Fraction(1)])
    power = [Fraction(0)] * v + [Fraction(1)]
    _, remainder = divmod_monic(power, vertical)
    answer = [Fraction(0)] * (D + 1)
    for w in range(min(v, D), -1, -1):
        coefficient = remainder[w]
        answer[w] = coefficient
        remainder = add(remainder, bases[w], -coefficient)
    assert not any(remainder)
    assert all(x.denominator == 1 for x in answer)
    return tuple(answer)


def forward_difference_monomial(q: int, r: int) -> list[Fraction]:
    polynomial = [Fraction(0)] * q + [Fraction(1)]
    for _ in range(r):
        shifted = [Fraction(0)] * len(polynomial)
        for degree, coefficient in enumerate(polynomial):
            for j in range(degree + 1):
                shifted[j] += coefficient * comb(degree, j)
        polynomial = add(shifted, polynomial, Fraction(-1))
    return trim(polynomial)


def reduced_newton_layers(
    D: int, r: int, q: int, v: int, source_newton: bool = False
) -> dict[int, list[Fraction]]:
    """Normal form layers in the shifted target Newton basis."""
    target_D = D - r
    layers: dict[int, list[Fraction]] = {}
    delta = forward_difference_monomial(q, r)
    if source_newton:
        source_polynomial = newton_polynomials(central_order(D))[v]
        expansion = [Fraction(0)] * (target_D + 1)
        for ordinary_degree, scalar in enumerate(source_polynomial):
            if not scalar:
                continue
            for w, coefficient in enumerate(
                ordinary_power_in_newton(target_D, r, ordinary_degree)
            ):
                expansion[w] += scalar * coefficient
    else:
        expansion = list(ordinary_power_in_newton(target_D, r, v))
    for w, coefficient in enumerate(expansion):
        if coefficient:
            layers[w] = [coefficient * x for x in delta]

    relations = groebner_relations(target_D)
    for w in range(target_D + 1):
        polynomial = layers.get(w, [Fraction(0)])
        relation = relations[w]
        divisor = list(relation[0])
        quotient, remainder = divmod_monic(polynomial, divisor)
        layers[w] = remainder
        if any(quotient):
            for u in range(w + 1, target_D + 1):
                layers[u] = add(
                    layers.get(u, [Fraction(0)]),
                    mul(quotient, list(relation[u - w])),
                    Fraction(-1),
                )

    return {w: polynomial for w, polynomial in layers.items() if any(polynomial)}


def full_normal_form(D: int, r: int, q: int, v: int) -> dict[tuple[int, int], Fraction]:
    """Normal form of Delta_K^r(K^q S^v) in ordinary target monomials."""
    target_D = D - r
    layers = reduced_newton_layers(D, r, q, v)

    bases = newton_polynomials(central_order(target_D), r)
    answer: dict[tuple[int, int], Fraction] = {}
    for w, polynomial in layers.items():
        assert len(polynomial) - 1 < lengths(target_D)[w]
        for k_degree, coefficient in enumerate(polynomial):
            if not coefficient:
                continue
            for s_degree, scalar in enumerate(bases[w]):
                if scalar:
                    key = (k_degree, s_degree)
                    answer[key] = answer.get(key, Fraction(0)) + coefficient * scalar
    return {key: value for key, value in answer.items() if value}


def primitive_integer_column(values: list[Fraction]) -> tuple[list[int], int]:
    """Clear denominators only; do not divide content by unsafe large primes."""
    denominator = 1
    for value in values:
        denominator = lcm(denominator, value.denominator)
    integers = [int(value * denominator) for value in values]
    return integers, denominator


def high_matrix(D: int, r: int) -> tuple[list[tuple[int, int]], list[tuple[int, int]], sp.Matrix, list[int]]:
    source = high_monomials(D)
    target = high_monomials(D - r)
    target_index = {monomial: i for i, monomial in enumerate(target)}
    columns = []
    scales = []
    for q, v in source:
        normal = full_normal_form(D, r, q, v)
        rational = [Fraction(0)] * len(target)
        for monomial, coefficient in normal.items():
            if monomial in target_index:
                rational[target_index[monomial]] = coefficient
        integer, scale = primitive_integer_column(rational)
        columns.append(integer)
        scales.append(scale)
    matrix = sp.Matrix(len(target), len(source), lambda i, j: columns[j][i])
    return source, target, matrix, scales


def newton_high_matrix(D: int, r: int) -> tuple[list[tuple[int, int]], list[tuple[int, int]], sp.Matrix, list[int]]:
    """High matrix in central Newton bases on both source and target."""
    source = high_monomials(D)
    target = high_monomials(D - r)
    target_index = {monomial: i for i, monomial in enumerate(target)}
    columns = []
    scales = []
    for q, v in source:
        layers = reduced_newton_layers(D, r, q, v, source_newton=True)
        rational = [Fraction(0)] * len(target)
        for w, polynomial in layers.items():
            for k_degree, coefficient in enumerate(polynomial):
                monomial = (k_degree, w)
                if monomial in target_index:
                    rational[target_index[monomial]] = coefficient
        integer, scale = primitive_integer_column(rational)
        columns.append(integer)
        scales.append(scale)
    matrix = sp.Matrix(len(target), len(source), lambda i, j: columns[j][i])
    return source, target, matrix, scales


def dense_transport(D: int, r: int) -> tuple[list[tuple[int, int]], list[tuple[int, int]], sp.Matrix]:
    source = monomials(D)
    target = monomials(D - r)
    vertices = [(s, k, j) for s in range(D + 1) for k in range(s + 1) for j in range(D - s + 1)]
    targets = [(s, k, j) for s in range(r, D + 1) for k in range(s - r + 1) for j in range(D - s + 1)]

    def evaluation(mons, data):
        return sp.Matrix([
            [0 if q < j else factorial(q) // factorial(q - j) * k ** (q - j) * s**v for q, v in mons]
            for s, k, j in data
        ])

    E = evaluation(source, vertices)
    Et = evaluation(target, targets)
    index = {label: i for i, label in enumerate(vertices)}
    incidence = sp.zeros(len(targets), len(vertices))
    for row, (s, k, j) in enumerate(targets):
        for t in range(r + 1):
            incidence[row, index[s, k + t, j]] = (-1) ** (r - t) * comb(r, t)
    return source, target, Et.inv() * incidence * E


def audit_dense_agreement(through_D: int) -> None:
    for D in range(1, through_D + 1):
        for r in range(1, D + 1):
            source, target, dense = dense_transport(D, r)
            for column, (q, v) in enumerate(source):
                normal = full_normal_form(D, r, q, v)
                actual = {target[row]: Fraction(dense[row, column]) for row in range(len(target)) if dense[row, column]}
                assert normal == actual, (D, r, q, v)


def audit_denominators(through_D: int) -> None:
    for D in range(2, through_D + 1):
        for r in range(1, min(D, 3) + 1):
            source, target, matrix, scales = high_matrix(D, r)
            for scale in scales:
                residue = abs(scale)
                for prime in list(sp.factorint(residue)):
                    assert prime <= D, (D, r, scale, prime)
            assert matrix.rows == len(target) and matrix.cols == len(source)


def audit_sparsity_no_go() -> None:
    # The first non-interval support occurs already at D=2,r=1 in both
    # ordinary and central-Newton high coordinates.
    expected = {
        False: ((3, 0), [(0, 0), (1, 1)]),
        True: ((3, 0), [(0, 0), (1, 0), (1, 1)]),
    }
    for use_newton, (source_label, support_labels) in expected.items():
        source, target, matrix, _ = (
            newton_high_matrix(2, 1) if use_newton else high_matrix(2, 1)
        )
        column = source.index(source_label)
        support = [target[i] for i in range(matrix.rows) if matrix[i, column]]
        assert support == support_labels

    # A genuinely nontrivial Newton column already fills the entire target
    # high window at D=3,r=2.  Hence no D-independent narrow bandwidth can
    # contain all columns in these coordinates.
    source, target, matrix, _ = newton_high_matrix(3, 2)
    column = source.index((3, 1))
    assert len(target) == 4
    assert all(matrix[i, column] for i in range(matrix.rows))

    # Exact QQ ranks (not modular guesses): D=8 is the first failure of
    # maximal rank for the first-difference intrinsic high-window matrix.
    ranks = []
    for D in range(2, 9):
        _, _, matrix, _ = newton_high_matrix(D, 1)
        ranks.append((D, matrix.rows, matrix.cols, DomainMatrix.from_Matrix(matrix).rank()))
    assert ranks == [
        (2, 4, 9, 4),
        (3, 9, 17, 9),
        (4, 17, 20, 17),
        (5, 20, 23, 20),
        (6, 23, 28, 23),
        (7, 28, 29, 28),
        (8, 29, 28, 27),
    ]


def matrix_profile(D: int, r: int, use_newton: bool) -> tuple[int, ...]:
    source, target, matrix, scales = (
        newton_high_matrix(D, r) if use_newton else high_matrix(D, r)
    )
    nnz = sum(value != 0 for value in matrix)
    nonzero_columns = sum(any(matrix[i, j] for i in range(matrix.rows)) for j in range(matrix.cols))
    return (
        D,
        r,
        len(source),
        len(target),
        nnz,
        nonzero_columns,
        DomainMatrix.from_Matrix(matrix).rank(),
        max((sum(matrix[i, j] != 0 for i in range(matrix.rows)) for j in range(matrix.cols)), default=0),
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--dense-through-D", type=int, default=3)
    parser.add_argument("--profile-through-D", type=int, default=5)
    args = parser.parse_args()
    audit_dense_agreement(args.dense_through_D)
    audit_denominators(args.profile_through_D)
    audit_sparsity_no_go()
    print("profiles (basis,D,r,source,target,nnz,nonzero_columns,rank,max_column_support)")
    for D in range(3, args.profile_through_D + 1):
        for r in range(1, min(3, D) + 1):
            print("ordinary", matrix_profile(D, r, False))
            print("newton  ", matrix_profile(D, r, True))
    print("PASS: triangular Newton Groebner normal form equals dense transport")
    print("PASS: high-window matrices are integral after D-smooth denominator clearing")
    print("PASS: interval support fails at D=2 and a Newton column fills its target at D=3")
    print("PASS: exact maximal rank first fails at D=8, where rank is 27<28")


if __name__ == "__main__":
    main()
