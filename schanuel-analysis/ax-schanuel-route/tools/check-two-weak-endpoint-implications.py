"""Finite logical/algebraic checks for Note 1773.

This checks only the displayed implication ledger.  It proves no new
transcendence theorem.
"""

from fractions import Fraction


def rational_affine_approximant(r: Fraction, p: int, q: int):
    """If p/q approximates z, return an approximant to r-z."""
    return r.numerator * q - r.denominator * p, r.denominator * q


def main():
    # If x+y and xy are algebraic, x,y solve T^2-(x+y)T+xy.
    # The coefficient identity is the only algebra used in (5.1).
    x, y = 7, 11
    s, p = x + y, x * y
    assert x * x - s * x + p == 0
    assert y * y - s * y + p == 0

    # Rational affine changes preserve the approximation exponent: the
    # denominator changes only by the fixed denominator of r.
    r = Fraction(5, 7)
    num, den = rational_affine_approximant(r, 13, 17)
    assert Fraction(num, den) == r - Fraction(13, 17)
    assert den == 7 * 17

    # Reciprocal parametrization of xy=q.
    q, s0 = Fraction(15, 1), Fraction(5, 2)
    root_q = 3.0 ** 0.5 * 5.0 ** 0.5
    xx, yy = root_q * float(s0), root_q / float(s0)
    assert abs(xx * yy - float(q)) < 1e-12

    # The radial product scales by t^2, so X1*X2=q is not fixed along the
    # orbit unless t^2=1; the augmented equation X1*X2-q*T^2 is fixed.
    for t in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2)):
        assert t * t * q != q
        assert (t * t * q) - q * t * t == 0

    print("Two weak-endpoint implication checks: ok")


if __name__ == "__main__":
    main()
