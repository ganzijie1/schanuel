"""Exact audits for Note 1788: the cardinal/hypergeometric ladder.

This checker deliberately separates the proved terminating-sum algebra from
the still-open identification with the projective collision leakage.
"""

from fractions import Fraction
from math import comb, factorial

import sympy as s


def coefficient(n, r, k):
    return Fraction(
        factorial(n + 1) ** 2
        * factorial(n - 1 - r)
        * factorial(n + 2),
        factorial(n - 1)
        * factorial(n + 1 - r)
        * factorial(r - k)
        * factorial(n + 2 - k)
        * factorial(n + 1 - r + k)
        * factorial(k),
    )


def positive_polynomial(n, r, b):
    return sum(s.Rational(coefficient(n, r, k).numerator,
                          coefficient(n, r, k).denominator) * b**k
               for k in range(r + 1))


if __name__ == "__main__":
    b = s.symbols("b")
    theta = lambda f: s.expand(b * s.diff(f, b))

    for n in range(2, 13):
        clear = factorial(n + 2) ** 6
        polynomials = [positive_polynomial(n, r, b) for r in range(n)]
        for r, polynomial in enumerate(polynomials):
            # One denominator clears the complete triangular array.
            assert all((clear * coefficient(n, r, k)).denominator == 1
                       for k in range(r + 1))

            # The factorial sum and the terminating 2F1 agree termwise.
            prefactor = Fraction(comb(n + 1, r) ** 2, comb(n - 1, r))
            hyper_coefficient = prefactor
            for k in range(r + 1):
                if k:
                    hyper_coefficient *= Fraction(
                        (-r + k - 1) * (-n - 2 + k - 1),
                        (n + 2 - r + k - 1) * k,
                    )
                assert hyper_coefficient == coefficient(n, r, k)

            # Chu--Vandermonde is the b=1 boundary value.
            chu = Fraction(1)
            for j in range(r):
                chu *= Fraction(2 * n + 4 - r + j, n + 2 - r + j)
            assert sum(coefficient(n, r, k) for k in range(r + 1)) \
                == prefactor * chu

            if r:
                for k in range(1, r + 1):
                    observed = coefficient(n, r, k) / coefficient(n, r, k - 1)
                    expected = Fraction((r - k + 1) * (n + 3 - k),
                                        k * (n + 1 - r + k))
                    assert observed == expected

        # The differential ladder is a coefficientwise identity.  Its
        # missing highest coefficient is supplied separately by the formula.
        for r in range(n - 1):
            left = (n - 1 - r) * ((r + 1) * polynomials[r + 1]
                                   - theta(polynomials[r + 1]))
            right = (n + 1 - r) * ((n + 1 - r) * polynomials[r]
                                    + theta(polynomials[r]))
            assert s.expand(left - right) == 0
            top = s.expand(polynomials[r]).coeff(b, r)
            expected_top = (s.Rational(comb(n + 1, r) ** 2,
                                       comb(n - 1, r))
                            * s.Rational(n + 2, n + 2 - r))
            assert top == expected_top

    # Consecutive-node cardinal identities used by the desired geometric
    # bridge.  These do not assert that the bridge itself has been proved.
    x = s.symbols("x")
    for n in range(1, 9):
        cardinals = [
            s.prod((x - j) / (a - j) for j in range(n + 1) if j != a)
            for a in range(n + 1)
        ]
        for degree in range(n + 1):
            polynomial = x**degree
            reproduced = sum(cardinals[a] * polynomial.subs(x, a)
                             for a in range(n + 1))
            assert s.expand(reproduced - polynomial) == 0
            assert s.expand(s.diff(reproduced - polynomial, x)) == 0
        for a in range(n):
            ratio_identity = s.expand(
                (a + 1) * (x - a - 1) * cardinals[a + 1]
                + (n - a) * (x - a) * cardinals[a]
            )
            assert ratio_identity == 0

    print("PASS: terminating sum, Chu boundary, differential ladder, and cardinal identities")
