"""Verify the endpoint Gauss--Manin boundary and its index-two lattice."""

from fractions import Fraction
from itertools import combinations
from math import gcd


# Coefficients of the six S3 transforms of 2 A^2 - A B in
# the ordered basis (A^2, AB, B^2).
quadratics = [
    (2, -1, 0),
    (0, -1, 2),
    (1, 1, 0),
    (0, 1, 1),
    (1, -3, 2),
    (2, -3, 1),
]

# At t=1 for A(t)=log(1-t/2), B(t)=log(1-t/4):
# A=-x, B=y-2x, A'=-1, B'=-1/3, where x=log 2, y=log 3.
A = (Fraction(-1), Fraction(0))
B = (Fraction(-2), Fraction(1))
dA = Fraction(-1)
dB = Fraction(-1, 3)


def add(*vectors: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return tuple(sum(entries) for entries in zip(*vectors))  # type: ignore[return-value]


def scale(scalar: Fraction,
          vector: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return tuple(scalar * entry for entry in vector)  # type: ignore[return-value]


def endpoint_derivative(q: tuple[int, int, int]
                        ) -> tuple[Fraction, Fraction]:
    """Coefficients in (x,y) of d(c A^2+d AB+e B^2)/dt at t=1."""
    c, d, e = q
    return add(
        scale(2 * c * dA, A),
        scale(d * dA, B),
        scale(d * dB, A),
        scale(2 * e * dB, B),
    )


derivatives = [endpoint_derivative(q) for q in quadratics]
assert derivatives == [
    (Fraction(5, 3), Fraction(1)),
    (Fraction(1, 3), Fraction(-1, 3)),
    (Fraction(13, 3), Fraction(-1)),
    (Fraction(11, 3), Fraction(-5, 3)),
    (Fraction(-7, 3), Fraction(5, 3)),
    (Fraction(-5, 3), Fraction(7, 3)),
]

# Clear only the endpoint-speed denominator.  The order-three deck orbit is
# identity, 1/(1-lambda), and (lambda-1)/lambda.
integral_derivatives = [
    tuple(int(3 * entry) for entry in derivative)
    for derivative in derivatives
]
cyclic_rows = [integral_derivatives[i] for i in (0, 3, 4)]
assert cyclic_rows == [(5, 3), (11, -5), (-7, 5)]


def determinant(u: tuple[int, int], v: tuple[int, int]) -> int:
    return u[0] * v[1] - u[1] * v[0]


# Smith factors of the 3 by 2 cyclic boundary matrix are (1,2).
entry_gcd = gcd(*(abs(entry) for row in cyclic_rows for entry in row))
minor_gcd = gcd(*(abs(determinant(u, v))
                   for u, v in combinations(cyclic_rows, 2)))
assert (entry_gcd, minor_gcd // entry_gcd) == (1, 2)

# Equivalently, its image is exactly the parity lattice r == s (mod 2).
assert all((r - s) % 2 == 0 for r, s in cyclic_rows)
assert determinant(cyclic_rows[0], cyclic_rows[1]) != 0
assert (-1 * cyclic_rows[0][0] + 3 * cyclic_rows[1][0]
        + 4 * cyclic_rows[2][0],
        -1 * cyclic_rows[0][1] + 3 * cyclic_rows[1][1]
        + 4 * cyclic_rows[2][1]) == (0, 2)
assert (5 * cyclic_rows[0][0] - 11 * cyclic_rows[1][0]
        - 14 * cyclic_rows[2][0],
        5 * cyclic_rows[0][1] - 11 * cyclic_rows[1][1]
        - 14 * cyclic_rows[2][1]) == (2, 0)

# The original target has a simple zero after subtracting its endpoint value:
# F'(1)=(5 log 2+3 log 3)/3=log(864)/3, which is nonzero.
assert integral_derivatives[0] == (5, 3)

print("endpoint boundary has cyclic Smith factors (1,2) and F'(1)=log(864)/3")
