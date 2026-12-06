#!/usr/bin/env python3
"""Exact small-order checks for Note 1822."""

import argparse

from itertools import combinations
from math import factorial, gcd, log as real_log

from sympy import Matrix, exp, log, series, symbols


t = symbols("t")
E = exp(2 * t)
G = -log(1 - t)


def derivative_jets(f, count):
    s = series(f, t, 0, count).removeO().expand()
    return [s.coeff(t, n) * factorial(n) for n in range(count)]


def h_functions(a, b):
    return [(E - 1) ** i * G**j for i in range(a + 1) for j in range(b + 1)]


def columns(functions, count):
    return [derivative_jets(f, count) for f in functions]


def matrix_from_columns(cols, rows):
    return Matrix(len(rows), len(cols), lambda i, j: cols[j][rows[i]])


def check_mu_and_integrality():
    p0 = 2 - E
    p1 = E - 1
    assert derivative_jets(p0, 2)[0] == 1
    assert derivative_jets(p1, 2) == [0, 2]
    for h in h_functions(2, 2):
        assert derivative_jets(1 + p1 * h, 1)[0] == 1
        assert all(x.is_Integer for x in derivative_jets(p0 * h, 9))


def check_shifted_ranks():
    for d in range(3):
        n = (d + 1) ** 2
        hs = h_functions(d, d)
        p0 = columns([(2 - E) * h for h in hs], n)
        assert matrix_from_columns(p0, list(range(n))).rank() == n
        p1 = columns([(E - 1) * h for h in hs], n + 1)
        assert matrix_from_columns(p1, list(range(1, n + 1))).rank() == n
        assert matrix_from_columns(p1, list(range(n))).rank() == n - 1


def check_monomial_solution():
    p = E - 1
    hs = h_functions(1, 1)
    count = 5
    m = matrix_from_columns(columns([p * h for h in hs], count), list(range(1, count)))
    target = Matrix([-x for x in derivative_jets(G**2, count)[1:]])
    sol = m.inv() * target
    total = G**2 + sum(c * p * h for c, h in zip(sol, hs))
    assert derivative_jets(total, count) == [0] * count


def check_width_one_cofactor():
    for p, mu, v in [(2 - E, 0, 0), (E - 1, 1, 1)]:
        hs = h_functions(1, 1)
        n, w = 4, 1
        total_order = mu + n + w
        funcs = [p * h for h in hs] + [G**v, G ** (v + 1)]
        full = matrix_from_columns(columns(funcs, total_order), list(range(mu, total_order)))
        assert full.rows == 5 and full.cols == 6 and full.rank() == 5
        without_q0 = full[:, list(range(n)) + [n + 1]]
        assert without_q0.det() != 0


def check_endpoint_factor():
    for r in (0.6, 0.75, 0.9):
        assert 0 < real_log(2 * r) < real_log(2)


def gcd_maximal_minors(matrix):
    value = 0
    for selected in combinations(range(matrix.cols), matrix.rows):
        value = gcd(value, abs(int(matrix[:, selected].det())))
    return value


def check_fixed_b_saturation(extended=False):
    # Full-order B=1 interpolation for p=2-E.  Rational solvability holds,
    # but the minimal clearing coefficient can jump.
    expected = {1: 1, 2: 423911}
    if extended:
        expected[3] = 195160300966438410006737928984812683
    for d, wanted in expected.items():
        n = (d + 1) ** 2
        hs = h_functions(d, d)
        m = matrix_from_columns(columns([(2 - E) * h for h in hs], n), list(range(n)))
        b = Matrix(derivative_jets(1, n))
        index_h = gcd_maximal_minors(m)
        index_augmented = gcd_maximal_minors(m.row_join(b))
        assert index_h // index_augmented == wanted


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--extended",
        action="store_true",
        help="also reproduce the 16-by-16, d=3 saturation index",
    )
    args = parser.parse_args()
    check_mu_and_integrality()
    check_shifted_ranks()
    check_monomial_solution()
    check_width_one_cofactor()
    check_endpoint_factor()
    check_fixed_b_saturation(args.extended)
    print("Note 1822 relation-adapted auxiliary audit: PASS")
    print("mu=0 and positive-mu branches verified")
    print("small mixed jet matrices have full shifted rank")
    print("monomial and width-one cofactor conditions verified")
    print("integral derivatives and the T log(2r) reward verified")
    if args.extended:
        print(
            "fixed-B saturation orders checked: 1, 423911, and "
            "195160300966438410006737928984812683"
        )
    else:
        print("fixed-B saturation orders checked: 1 and 423911")


if __name__ == "__main__":
    main()
