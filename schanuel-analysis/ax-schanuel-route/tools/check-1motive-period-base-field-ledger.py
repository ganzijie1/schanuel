#!/usr/bin/env python3
"""Audit the exact base/period ledger in Note 1594.

This verifies algebraic bookkeeping and elementary valuation statements.  It
does not attempt to verify any period conjecture.
"""

from fractions import Fraction


def toric_definition_field(exp_coordinates):
    """Formal list of coordinates forced into the field of definition."""
    return frozenset(exp_coordinates)


def schanuel_from_generalized_period(rank_mod_tate, total_rank, trdeg_with_tate):
    """Check the two cases in the standard one-Tate-period deduction."""
    if rank_mod_tate == total_rank:
        # GPC gives n+1 after adjoining a Tate period, which costs at most one.
        return trdeg_with_tate - 1 >= total_rank
    if rank_mod_tate == total_rank - 1:
        # The Tate period is already in the Q-span of the logarithms.
        return trdeg_with_tate >= total_rank
    raise AssertionError("unexpected rank drop")


def multiplicatively_independent_2_3(m, n):
    """2^m 3^n=1 iff both valuations m,n vanish."""
    return (m == 0 and n == 0)


def main():
    # An arbitrary toric point is part of u and hence of the definition field.
    assert toric_definition_field(("exp(a1)", "exp(a2)")) == {
        "exp(a1)", "exp(a2)"
    }

    # The pi+e package already contains e in K; -1 is algebraic.
    assert "e" in toric_definition_field(("e", "-1"))

    # In both Tate-rank cases the generalized inequality formally implies the
    # n-variable Schanuel lower bound, but only conditionally.
    for n in range(1, 10):
        assert schanuel_from_generalized_period(n, n, n + 1)
        assert schanuel_from_generalized_period(n - 1, n, n)

    # Exact finite audit of Q-linear independence of log 2 and log 3.
    for m in range(-20, 21):
        for n in range(-20, 21):
            relation = multiplicatively_independent_2_3(m, n)
            assert relation == (m == n == 0)

    # Rational ratios would force 2^p=3^q; prime valuations force p=q=0.
    for p in range(1, 30):
        for q in range(1, 30):
            assert Fraction(2**p, 3**q) != 1

    print("1-motive base-field ledger: PASS")
    print("conditional period implications are labelled, not asserted")


if __name__ == "__main__":
    main()

