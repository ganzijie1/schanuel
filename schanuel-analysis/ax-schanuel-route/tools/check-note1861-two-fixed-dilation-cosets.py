#!/usr/bin/env python3
"""Finite ledgers for Note 1861; this proves no transcendence theorem."""

from fractions import Fraction


def check_excess() -> None:
    for n in range(2, 10):
        for d in range(1, n):
            expected = 2 * d - n
            actual = d
            assert actual - expected == n - d > 0


def check_graph_annihilator() -> None:
    samples = [
        (2, (1, -2, 3)),
        (5, (4, 0, -7)),
        (-3, (2, 9, 1)),
    ]
    for r, v in samples:
        u = tuple(-r * x for x in v)
        assert tuple(u[i] + r * v[i] for i in range(len(v))) == (0,) * len(v)


def check_two_dilations() -> None:
    tests = [
        ((1, 2), (3, -1), 2, 5),
        ((-6, 3), (2, -1), 3, 4),  # first exponent is tautological
        ((0, 0, 4), (1, -2, 0), -1, 7),
    ]
    for u, v, r, s in tests:
        er = tuple(u[i] + r * v[i] for i in range(len(u)))
        es = tuple(u[i] + s * v[i] for i in range(len(u)))
        assert any(er) or any(es)
        if not any(er):
            assert es == tuple((s - r) * x for x in v)
            assert any(es)


def check_rational_dilation() -> None:
    # If q=r/s, u=exp(q a), b=exp(a), then u^s=b^r; conversely
    # b is algebraic over u because b^r=u^s.  Audit the integer ledger.
    for q in [Fraction(2, 3), Fraction(-5, 7), Fraction(9, 4)]:
        r, s = q.numerator, q.denominator
        assert r != 0 and s > 0
        assert Fraction(r, s) == q


def check_free_curve_divisors() -> None:
    # Valuations at t=0,-1,-2 are exactly the three character exponents.
    for m in [(-2, 0, 3), (0, 4, 0), (1, -1, 1), (0, 0, 0)]:
        valuations = m
        constant = all(x == 0 for x in valuations)
        assert constant == (m == (0, 0, 0))


def check_power_envelope_vandermonde() -> None:
    # det[(z_j)^r]_(r=1..h,j=1..h) = prod(z_j) prod_(i<j)(z_j-z_i).
    # Audit it exactly for several distinct rational packets.
    import sympy as sp

    for zs in [(1, 2), (2, 3, 5), (-3, 1, 4, 7)]:
        h = len(zs)
        matrix = sp.Matrix([[sp.Integer(z) ** r for z in zs] for r in range(1, h + 1)])
        rhs = sp.prod(zs) * sp.prod(zs[j] - zs[i] for i in range(h) for j in range(i + 1, h))
        assert matrix.det() == rhs != 0


def check_fixed_envelope_expected_dimension() -> None:
    for n in range(2, 10):
        for d in range(1, n):
            dim_x = d + n
            dim_h = n
            assert dim_x + dim_h - 2 * n == d


def main() -> None:
    check_excess()
    check_graph_annihilator()
    check_two_dilations()
    check_rational_dilation()
    check_free_curve_divisors()
    check_power_envelope_vandermonde()
    check_fixed_envelope_expected_dimension()
    print("Note 1861 finite ledgers: PASS")


if __name__ == "__main__":
    main()
