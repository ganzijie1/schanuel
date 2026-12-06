#!/usr/bin/env python3
"""Exact dual distributions and minimal classical-AT obstructions."""

from __future__ import annotations

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


PP = load("principal_part", "check-principal-part-andreief-parity.py")


def functional_moment(s: int, m: int, r: int, L: int) -> Fraction:
    """L_r[x^(L-1)] for the exact delta-derivative distribution."""
    rho = PP.rho_table(s, m, r)
    center = Fraction(s, 2)
    answer = Fraction(0)
    for (k, ell), value in rho.items():
        if ell <= L:
            # p^(ell-1)(x)/(ell-1)! for p=x^(L-1).
            divided_derivative = (
                comb(L - 1, ell - 1)
                * (Fraction(k) - center) ** (L - ell)
            )
            answer += value / factorial(r) * divided_derivative
    return answer


def audit_dual_distributions() -> None:
    for s in range(1, 4):
        for m in range(3, 7):
            for r in range(1, m):
                expected = PP.centered_moments(s, m, r, 10)
                actual = [functional_moment(s, m, r, L) for L in range(1, 11)]
                assert actual == expected

    # Already the smallest even example has genuine derivative masses,
    # equivalently poles of order >1 in the Cauchy transforms.
    rho = PP.rho_table(1, 4, 1)
    assert any(ell > 1 and value for (k, ell), value in rho.items())
    assert {k for k, ell in rho if rho[k, ell]} == {0, 1}


def audit_parity_at_obstruction() -> None:
    even = [[functional_moment(1, 4, r, L) for L in (1, 3)] for r in (1, 3)]
    odd = [[functional_moment(1, 5, r, L) for L in (1, 3)] for r in (1, 3)]
    assert even == [[Fraction(20), Fraction(-1)],
                    [Fraction(1, 3), Fraction(1, 12)]]
    assert odd == [[Fraction(-70), Fraction(5, 2)],
                   [Fraction(-5, 3), Fraction(-1, 12)]]

    # After y=x^2, columns L=1,3 are moments 1,y.  A positive base measure
    # and a one-function Chebyshev weight of fixed sign would give two
    # moments with the same row sign.  Both examples violate this.
    assert even[0][0] * even[0][1] < 0
    assert odd[0][0] * odd[0][1] < 0

    # Stronger signature-invariant obstruction for the entire 2 x 2 block.
    for block in (even, odd):
        product = block[0][0] * block[0][1] * block[1][0] * block[1][1]
        assert product < 0


def main() -> None:
    audit_dual_distributions()
    audit_parity_at_obstruction()
    print("PASS: principal moments are delta-derivative functionals")
    print("PASS: reflection splitting does not produce a positive AT moment block")


if __name__ == "__main__":
    main()
