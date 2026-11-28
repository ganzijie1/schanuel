#!/usr/bin/env python3
"""Exact exponent audit for the synchronized h=B_N repair."""

from fractions import Fraction


def main() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    rho = t1
    short_codim = 2 * u - 1

    assert rho > Fraction(1, 2)
    rank_exponent = min(t0 + t1, t0 + rho)
    assert rank_exponent == Fraction(9, 5)
    assert rank_exponent - short_codim == Fraction(1, 10)

    # Set h=B_N (or floor(B_N/d) for fixed monic normal degree d) and
    # nu=h+1.  Then the exact local survival threshold nu>=h+1 is met.
    assert rho == t1
    assert rho < s0 and rho < s1 and rho < t0

    top_smith_cost = 2 * rho
    assert top_smith_cost == Fraction(6, 5)
    assert u - top_smith_cost == Fraction(3, 20)
    assert 3 * rho == Fraction(9, 5) > u  # full prefix remains forbidden

    # Roy inequalities are properties of the unchanged five-tuple.
    assert max(1, t0, 2*t1) < min(s0, 2*s1)
    assert max(s0, s1+t1) < u < (1+t0+t1)/2

    print("ROY_FIVE_TUPLE: UNCHANGED_AND_ADMISSIBLE")
    print("SYNCHRONIZED_DEPTH: rho=t1=3/5")
    print("LOCAL_THICKENING_THRESHOLD: nu=h+1")
    print("LIFTED_RANK_EXPONENT: 9/5")
    print("RANK_OVER_SHORT_CODIM_MARGIN: 1/10")
    print("TOP_SMITH_AND_FACTORIAL_EXPONENT: 6/5")
    print("HEIGHT_MARGIN: 3/20")
    print("FULL_PREFIX_EXPONENT: 9/5 > 27/20")
    print("ACTUAL_REES_AUGMENTATION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_SYNCHRONIZED_DEPTH_PARAMETER_REPAIR: PASS")


if __name__ == "__main__":
    main()
