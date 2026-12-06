#!/usr/bin/env python3
"""Check Note 1533's Hermite row shift and low-to-high leakage."""

from __future__ import annotations

from argparse import ArgumentParser
from math import comb, factorial

import sympy as sp


def ceil_two_thirds(d: int) -> int:
    value = 0
    while value ** 3 < d ** 2:
        value += 1
    return value


def evaluation_matrix(s: int, m: int) -> sp.Matrix:
    """Monomial coefficients -> nodewise divided Taylor coefficients."""
    n = (s + 1) * m
    rows = []
    for k in range(s + 1):
        for j in range(m):
            rows.append([
                sp.Integer(comb(q, j) * k ** (q - j)) if q >= j else 0
                for q in range(n)
            ])
    matrix = sp.Matrix(rows)
    assert matrix.det() != 0
    return matrix


def local_backward_shift(s: int, m: int) -> sp.Matrix:
    size = (s + 1) * m
    shift = sp.zeros(size)
    for k in range(s + 1):
        offset = k * m
        for j in range(m - 1):
            shift[offset + j, offset + j + 1] = 1
    return shift


def newton_boundary(s: int, m: int) -> sp.Matrix:
    evaluation = evaluation_matrix(s, m)
    return sp.simplify(evaluation.inv() * local_backward_shift(s, m) * evaluation)


def hermite_column(s: int, m: int, r: int) -> sp.Matrix:
    n = (s + 1) * m
    if r >= m:
        return sp.zeros(n, 1)
    jets = sp.zeros(n, 1)
    for k in range(s + 1):
        jets[k * m + r, 0] = sp.Rational(1, factorial(r))
    return evaluation_matrix(s, m).inv() * jets


def check_fibre(s: int, m: int, tail: int) -> None:
    operator = newton_boundary(s, m)
    assert operator * hermite_column(s, m, 0) == sp.zeros((s + 1) * m, 1)
    for r in range(1, m):
        assert operator * hermite_column(s, m, r) == (
            sp.Rational(1, r) * hermite_column(s, m, r - 1)
        )

    # Exact high-block identity B L_r + D C_r = C_(r-1)/r.
    n = (s + 1) * m
    tail = min(max(1, tail), n)
    cut = n - tail
    low_high = operator[cut:n, 0:cut]
    high_high = operator[cut:n, cut:n]
    for r in range(1, m):
        current = hermite_column(s, m, r)
        previous = hermite_column(s, m, r - 1)
        lhs = low_high * current[0:cut, :] + high_high * current[cut:n, :]
        rhs = sp.Rational(1, r) * previous[cut:n, :]
        assert lhs == rhs


def leakage_formula(max_m: int) -> None:
    k = sp.symbols("K")
    for m in range(2, max_m + 1):
        operator = newton_boundary(1, m)
        n = 2 * m
        input_k2 = sp.zeros(n, 1)
        input_k2[2, 0] = 1
        output = operator * input_k2
        h = sum(
            (-1) ** ell * sp.binomial(m + ell - 1, ell) * (k - 1) ** ell
            for ell in range(m)
        )
        expected = sp.Poly(sp.expand(k + k ** m * h), k)
        actual = sp.Poly(sum(output[q, 0] * k ** q for q in range(n)), k)
        # For m=2 the input K^2 is already zero in the jet at K=0;
        # the displayed closed form starts at m=3.
        if m == 2:
            assert actual == sp.Poly(-4 * k ** 3 + 6 * k ** 2, k)
        else:
            assert actual == expected
        assert actual.degree() == 2 * m - 1
        expected_lc = (
            -4 if m == 2 else
            (-1) ** (m - 1) * sp.binomial(2 * m - 2, m - 1)
        )
        assert actual.LC() == expected_lc
        # The low-to-high block is nonzero for the one-column top tail.
        assert operator[n - 1, 2] == actual.LC()


def boundary_window_audit(through_d: int) -> None:
    failures = []
    for d in range(5, through_d + 1):
        h = ceil_two_thirds(d) + 1
        cutoff = (d + 2) ** 2 // 4 - h
        rank = (cutoff - 1) // (d + 1)
        for r in range(1, rank + 1):
            last_plus_one = r * d - r * r + d + 2
            if last_plus_one > cutoff:
                failures.append((d, r))
    expected_small = [(5, 1), (6, 1), (8, 2), (9, 2)]
    assert [item for item in failures if item[0] < 10] == expected_small
    assert not [item for item in failures if item[0] >= 10]


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--max-s", type=int, default=3)
    parser.add_argument("--max-m", type=int, default=6)
    parser.add_argument("--through-D", type=int, default=2000)
    args = parser.parse_args()
    fibres = 0
    for s in range(args.max_s + 1):
        for m in range(2, args.max_m + 1):
            check_fibre(s, m, tail=min(5, (s + 1) * m))
            fibres += 1
    leakage_formula(args.max_m)
    boundary_window_audit(args.through_D)
    print(
        "PASS: Newton boundary is weighted Hermite row shift plus",
        f"nonzero low-to-high leakage ({fibres} fibres)",
    )


if __name__ == "__main__":
    main()
