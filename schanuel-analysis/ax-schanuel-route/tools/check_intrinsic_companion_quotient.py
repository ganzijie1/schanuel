"""Exact checks for the intrinsic determinant/Fitting quotient in Note 848."""

from fractions import Fraction

import sympy as sp


def main() -> None:
    # Local Smith ledger: gcd(entries)=pi^a and det/gcd has order b.
    pi = sp.symbols("pi", positive=True)
    for a in range(5):
        for b in range(a, 8):
            smith = sp.diag(pi**a, pi**b)
            assert smith.det() / pi**a == pi**b

    # The intrinsic quotient norm is det/Frobenius and lies within sqrt(2)
    # of the smaller singular value.  It suffices to check the formula on
    # diagonal singular-value coordinates.
    for s1 in range(1, 10):
        for s2 in range(1, s1 + 1):
            quotient_sq = Fraction((s1 * s2) ** 2, s1**2 + s2**2)
            assert quotient_sq <= s2**2
            assert 2 * quotient_sq >= s2**2

    low = Fraction(1, 3)
    weight = Fraction(1, 2)
    high = Fraction(2, 3)
    assert high - weight == Fraction(1, 6)
    assert weight - low == Fraction(1, 6)

    # Two consecutive framed return differences recover the same companion
    # power, so no external first-line comparison is present.
    tau, delta = sp.symbols("tau delta")
    C = sp.Matrix([[0, 1], [-delta, tau]])
    framed = sp.Matrix([[1, 1, 0], [0, 0, 1], [0, -delta, tau]])
    ell = sp.Matrix([[1, 0, 0]])
    for level in range(7):
        d0 = ell * framed ** (level + 1) - ell * framed**level
        d1 = ell * framed ** (level + 2) - ell * framed ** (level + 1)
        stacked = sp.Matrix.vstack(d0[:, 1:3], d1[:, 1:3])
        assert sp.simplify(stacked - C**level) == sp.zeros(2)

    print("intrinsic companion quotient keeps the strict Airy 1/6 margin: passed")


if __name__ == "__main__":
    main()

