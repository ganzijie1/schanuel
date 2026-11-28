#!/usr/bin/env python3
"""Checks for the Roy sparse-W-mode/block-exterior audit."""

import sympy as sp


def check_exact_exponents() -> None:
    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    s1 = sp.Rational(33, 50)
    u = sp.Rational(27, 20)

    full_dimension = t0 + t1
    box_loss = 2 * u - 1
    minimum_width = box_loss - t0
    block_slack = t1 - minimum_width
    transverse_slack = 1 + t0 + t1 - 2 * u
    high_mode_growth = s1 + t1
    sparse_capacity = (1 + t0) / 2
    relaxed_width = 2 * high_mode_growth - 1 - t0

    assert full_dimension == sp.Rational(9, 5)
    assert box_loss == sp.Rational(17, 10)
    assert full_dimension - box_loss == sp.Rational(1, 10)
    assert minimum_width == sp.Rational(1, 2)
    assert block_slack == sp.Rational(1, 10)
    assert transverse_slack == sp.Rational(1, 10)
    assert t0 < box_loss
    assert 1 + t0 < 2 * u

    assert high_mode_growth == sp.Rational(63, 50)
    assert sparse_capacity == sp.Rational(11, 10)
    assert high_mode_growth > sparse_capacity
    assert relaxed_width == sp.Rational(8, 25)


def check_block_transverse_conservation() -> None:
    h = sp.symbols("h", nonnegative=True)
    minimum_width = h + sp.Rational(1, 2)
    maximum_blocks = sp.Rational(3, 5) - minimum_width
    assert sp.simplify(maximum_blocks - (sp.Rational(1, 10) - h)) == 0
    assert sp.simplify(h + maximum_blocks) == sp.Rational(1, 10)


def check_repetition_does_not_change_capacity() -> None:
    R, variables, loss = sp.symbols("R variables loss", positive=True)
    repeated_margin = R * variables - R * loss
    assert sp.simplify(repeated_margin - R * (variables - loss)) == 0


def check_direct_sum_determinant_and_norm() -> None:
    a, b, c, d = sp.symbols("a b c d", nonzero=True)
    block1 = sp.diag(a, b)
    block2 = sp.diag(c, d)
    direct_sum = sp.diag(a, b, c, d)

    assert direct_sum.det() == block1.det() * block2.det()

    # For diagonal positive norm multipliers the determinant-line norm is
    # the product, hence logarithms add rather than take a maximum.
    ap, bp, cp, dp = sp.symbols("ap bp cp dp", positive=True)
    determinant_norm = ap * bp * cp * dp
    product_of_block_norms = (ap * bp) * (cp * dp)
    assert determinant_norm == product_of_block_norms


def check_gain_cost_replication() -> None:
    c, u, kappa = sp.symbols("c u kappa", real=True)
    assert sp.simplify((u + c) - (kappa + c)) == u - kappa


def check_two_mode_intersection_proxy() -> None:
    # Current exponents: two-mode dimension N^(6/5), while the only known
    # codimension bound is N^(17/10).  Grassmann's guaranteed lower bound is
    # therefore zero for large N.
    N = sp.symbols("N", positive=True)
    ratio = N ** sp.Rational(6, 5) / N ** sp.Rational(17, 10)
    assert sp.limit(ratio, N, sp.oo) == 0


def main() -> None:
    check_exact_exponents()
    check_block_transverse_conservation()
    check_repetition_does_not_change_capacity()
    check_direct_sum_determinant_and_norm()
    check_gain_cost_replication()
    check_two_mode_intersection_proxy()
    print("PASS: Roy sparse-W-mode/block-exterior no-go identities verified")


if __name__ == "__main__":
    main()
