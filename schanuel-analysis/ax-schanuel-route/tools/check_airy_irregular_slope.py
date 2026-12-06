"""Elementary dominant-balance check for Note 821."""

from fractions import Fraction


def main() -> None:
    # If phi ~ c*x^r, then (phi')^2 ~ c^2*r^2*x^(2r-2) = x.
    r = Fraction(3, 2)
    assert 2 * r - 2 == 1
    # c^2*r^2=1, so c=+/-2/3.
    c2 = Fraction(1, 1) / (r * r)
    assert c2 == Fraction(4, 9)
    # Twisting by exp(-x) adds only an exponent of degree 1.  It cannot cancel
    # the Airy exponent of degree 3/2.
    boundary_degree = Fraction(1, 1)
    assert r > boundary_degree
    print("Airy irregular exponent +/-2/3*x^(3/2): passed")
    print("boundary exp(-x) does not cancel Airy irregular type: passed")


if __name__ == "__main__":
    main()
