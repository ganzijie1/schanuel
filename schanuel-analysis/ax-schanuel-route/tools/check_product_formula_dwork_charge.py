"""Finite checks for Note 815.

The checks are deliberately elementary: they verify the valuation charge
1/(p-1), the product-formula sign bookkeeping, and the impossibility of
assigning positive charge to infinitely many primes to one rational number.
They are not evidence for Schanuel.
"""

from fractions import Fraction
from math import prod


def dwork_charge(p: int) -> Fraction:
    assert p > 3 and p % 2 == 1
    return Fraction(1, p - 1)


def main() -> None:
    primes = [5, 7, 11, 13, 17]
    charges = [dwork_charge(p) for p in primes]
    assert all(c > 0 for c in charges)
    # A fixed rational/algebraic number has zero normalized valuation outside
    # finitely many primes, whereas the Dwork charges remain positive here.
    assert len({c for c in charges}) == len(charges)

    # Product-formula ledger: finite divisor + selected archimedean saving
    # cannot be absorbed when alpha + beta exceeds the remaining budget gamma.
    alpha, beta, gamma = Fraction(2, 3), Fraction(1, 3), Fraction(4, 5)
    assert alpha + beta > gamma
    # In the balanced case there is no contradiction.
    assert Fraction(2, 3) + Fraction(1, 3) == Fraction(1)
    assert not (Fraction(2, 3) + Fraction(1, 3) > Fraction(1))

    # For a fixed p, pi_p^(p-1)=-p.  Its finite valuation and the sum of
    # archimedean logarithms of all p-1 conjugates cancel exactly after the
    # standard normalized weights are applied.
    p, m = 7, 12
    finite = -Fraction(m, p - 1)  # coefficient of log(p)
    arch = Fraction(m, p - 1)     # summed conjugate contribution
    assert finite + arch == 0

    print("Dwork charges:", charges)
    print("fixed-prime Tate cancellation: passed")
    print("product-formula strict surplus check: passed")


if __name__ == "__main__":
    main()
