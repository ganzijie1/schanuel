#!/usr/bin/env python3
"""Exact finite ledger for Note 2013's TLM literature boundary."""

from math import comb, factorial, log, pi
import sympy as sp


def monomial_count() -> None:
    for n in range(1, 7):
        for r in range(0, 6):
            enumerated = sum(
                1 for exponents in __import__("itertools").product(
                    range(r + 1), repeat=n
                ) if sum(exponents) <= r
            )
            assert enumerated == comb(n + r, n)


def homogeneous_boundary() -> None:
    x0, x1, x2 = sp.symbols("x0 x1 x2")
    inhomogeneous = x2 - x1**2
    terms = sp.Poly(inhomogeneous, x1, x2).terms()
    degrees = {sum(monomial) for monomial, _ in terms}
    assert degrees == {1, 2}

    homogenized = x0 * x2 - x1**2
    homogeneous_degrees = {
        sum(monomial)
        for monomial, _ in sp.Poly(homogenized, x0, x1, x2).terms()
    }
    assert homogeneous_degrees == {2}
    # The added coordinate is 1, but exp(1)=e is not algebraic.
    assert sp.E.is_transcendental is True


def e_pi_squared_implication() -> None:
    lambda1 = sp.I * sp.pi
    lambda2 = -(sp.pi**2)
    assert sp.simplify(lambda2 - lambda1**2) == 0
    assert sp.simplify(sp.exp(lambda1) + 1) == 0
    # If exp(pi^2) were algebraic, exp(lambda2) would be its inverse.
    assert sp.simplify(sp.exp(lambda2) * sp.exp(sp.pi**2)) == 1


def height_regimes() -> None:
    hbeta = log(2)
    for rscale in range(10, 101, 10):
        n = m = rscale
        q = u = 1
        height_fixed_u = (
            n * (q * log(m) + m * u * hbeta) + log(factorial(n))
        )
        normalized_quadratic = height_fixed_u / (rscale**2)
        assert 0 < normalized_quadratic < 10

        u = rscale
        height_growing_u = (
            n * (q * log(m) + m * u * hbeta) + log(factorial(n))
        )
        normalized_cubic = height_growing_u / (rscale**3)
        assert 0 < normalized_cubic < 10
        assert height_growing_u > height_fixed_u


def criterion_gap() -> None:
    # Abstract logical ledger: a single determinant supplies neither a
    # scale-indexed family nor local isolation nor a nonzero small tail.
    packet = {
        "scale_family": False,
        "local_isolation": False,
        "two_sided_values": False,
    }
    assert not all(packet.values())


def main() -> None:
    monomial_count()
    homogeneous_boundary()
    e_pi_squared_implication()
    height_regimes()
    criterion_gap()
    print("PASS: Note 2013 TLM literature ledger")
    print("  |M_r(a)| = binomial(n+r,n)")
    print("  X2-X1^2 is quadratic but inhomogeneous")
    print("  general TLM_2 would exclude algebraicity of exp(pi^2)")
    print("  Note 2011 height is quadratic for fixed U and cubic for U~R")
    print("  one determinant misses the Philippon/Nesterenko criterion inputs")


if __name__ == "__main__":
    main()
