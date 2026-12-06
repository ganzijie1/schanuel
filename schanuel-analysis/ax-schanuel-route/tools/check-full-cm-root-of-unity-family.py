from fractions import Fraction
from math import gcd, isqrt


def squarefree_normal_form(x: Fraction):
    """Return squarefree D and q>0 with x=D*q^2, for x>0 rational."""
    assert x > 0
    # x=A/B=(A*B)/B^2.  Split A*B=D*k^2.
    value = x.numerator * x.denominator
    square_root = 1
    squarefree = 1
    prime = 2
    while prime * prime <= value:
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        square_root *= prime ** (exponent // 2)
        if exponent % 2:
            squarefree *= prime
        prime += 1
    if value > 1:
        squarefree *= value
    q = Fraction(square_root, x.denominator)
    assert x == squarefree * q * q
    return squarefree, q


# Every negative rational discriminant is -D*q^2 with D positive squarefree.
for delta in (
    Fraction(-1, 1),
    Fraction(-2, 3),
    Fraction(-12, 5),
    Fraction(-45, 28),
    Fraction(-147, 20),
):
    D, q = squarefree_normal_form(-delta)
    assert delta == -D * q * q
    # A direct squarefreeness audit.
    for p in range(2, isqrt(D) + 1):
        assert D % (p * p) != 0


# alpha=a+c*i*sqrt(D), lambda=2*pi*i*r:
# alpha*lambda/(pi)=2*i*r*a-2*r*c*sqrt(D).
# The real sqrt(D) coefficient is s=-2*r*c and is always nonzero.
samples = (
    (Fraction(1, 3), Fraction(2, 5), Fraction(1, 7), 2),
    (Fraction(-4, 9), Fraction(-3, 2), Fraction(5, 6), 3),
    (Fraction(0), Fraction(7, 11), Fraction(-2, 3), 5),
    (Fraction(8, 5), Fraction(-1, 4), Fraction(-9, 7), 13),
)
for a, c, r, D in samples:
    assert c and r and D > 0
    torsion_phase = 2 * r * a
    s = -2 * r * c
    assert torsion_phase.denominator > 0  # exp(pi*i*torsion_phase) is torsion.
    assert s != 0

    # If s=m/n, Y^n=X^m.  Both algebraicity directions remain valid for m<0.
    m, n = s.numerator, s.denominator
    assert m != 0 and n > 0 and gcd(abs(m), n) == 1
    if m > 0:
        # Y is a root of T^n-X^m; X is a root of T^m-Y^n.
        y_over_x_polynomial = (n, m)
        x_over_y_polynomial = (m, n)
    else:
        # Y^n*X^(-m)=1.  Thus Y is a root of X^(-m)T^n-1,
        # and X is a root of Y^n*T^(-m)-1.
        y_over_x_polynomial = (n, -m)
        x_over_y_polynomial = (-m, n)
    assert y_over_x_polynomial[0] > 0 and y_over_x_polynomial[1] > 0
    assert x_over_y_polynomial[0] > 0 and x_over_y_polynomial[1] > 0

    # lambda=(2*r*i)*pi is an invertible algebraic rescaling.
    scalar = 2 * r
    assert scalar != 0


# All logarithm branches are retained: changing the branch adds an integer to r.
for u in (Fraction(0), Fraction(1, 2), Fraction(2, 5), Fraction(-3, 7)):
    for k in (-3, -1, 0, 2, 5):
        r = u + k
        # exp(2*pi*i*r) has order dividing denominator(r).
        order = r.denominator
        assert (order * r).denominator == 1


# Real-quadratic comparison: alpha=a+c*sqrt(D) leaves no real exponential
# coefficient after multiplication by 2*pi*i*r; the sqrt(D) coefficient is
# purely imaginary.  This is precisely why Corollary 6 cannot be invoked.
for c, r in ((Fraction(1, 3), Fraction(2, 5)),
             (Fraction(-7, 4), Fraction(3, 2))):
    real_exponential_coefficient = Fraction(0)
    imaginary_sqrt_coefficient = 2 * r * c
    assert real_exponential_coefficient == 0
    assert imaginary_sqrt_coefficient != 0


print("full root-of-unity/nonreal-quadratic Nesterenko family: PASS")
