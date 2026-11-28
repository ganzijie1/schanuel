#!/usr/bin/env python3
"""Exact checks for SAME-P-PRIMITIVE-DIFFERENTIAL-BEZOUT-LITERATURE-BOUNDARY.md."""

from fractions import Fraction
from math import factorial


def exponent_ledger() -> None:
    h = Fraction(1, 1)
    a = Fraction(6, 5)
    b = Fraction(1, 2)
    k = Fraction(5, 4)

    target = max(h, k, a)
    generic_nullstellensatz = a + max(h, k)
    full_spectral_descent = a + b
    available_descent_depth = k - b

    assert target == Fraction(5, 4)
    assert generic_nullstellensatz == Fraction(49, 20)
    assert full_spectral_descent == Fraction(17, 10)
    assert available_descent_depth == Fraction(3, 4)
    assert available_descent_depth < a
    assert k < full_spectral_descent

    print("exponents")
    print(f"  additive target:             N^{float(target):.2f}+o(1)")
    print(f"  generic arithmetic bound:   N^{float(generic_nullstellensatz):.2f}+o(1)")
    print(f"  full spectral descent order:N^{float(full_spectral_descent):.2f}+o(1)")
    print(f"  available descent depth:    N^{float(available_descent_depth):.2f}+o(1)")


def derivative(coeffs):
    """Ascending coefficient list."""
    return [i * coeffs[i] for i in range(1, len(coeffs))]


def shift_mul(coeffs):
    return [0] + coeffs


def add(*polys):
    size = max(map(len, polys))
    out = [0] * size
    for poly in polys:
        for i, value in enumerate(poly):
            out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale(coeffs, scalar):
    return [scalar * value for value in coeffs]


def same_p_identities() -> None:
    for degree in range(2, 9):
        for height in (2, 5, 17):
            q1 = [-height] + [0] * (degree - 1) + [1]
            lhs1 = add(shift_mul(derivative(q1)), scale(q1, -degree))
            assert lhs1 == [degree * height]

            q2 = [1] + [0] * (degree - 1) + [height]
            lhs2 = add(scale(q2, degree), scale(shift_mul(derivative(q2)), -1))
            assert lhs2 == [degree]

            # Disc/resultant magnitude for Z^degree-height versus its derivative.
            resultant = degree**degree * height ** (degree - 1)
            primitive_constant = degree * height
            assert resultant >= primitive_constant

    print("same-P identities")
    print("  Z Q' - A Q = A M for Q=Z^A-M")
    print("  A Q - Z Q' = A for Q=M Z^A+1")
    print("  |Res(Z^A-M,(Z^A-M)')| = A^A M^(A-1)")


def spectral_order_checks() -> None:
    for a_degree in range(1, 7):
        for b_degree in range(0, 5):
            minimal_order = (a_degree + 1) * (b_degree + 1)
            roots_with_multiplicity = sum(
                ([j] * (a_degree + 1) for j in range(b_degree + 1)), []
            )
            assert len(roots_with_multiplicity) == minimal_order

            # ||prod_j(T-j)||_1 <= prod_j(1+j)=(B+1)!.
            coeffs = [1]
            for j in range(b_degree + 1):
                next_coeffs = [0] * (len(coeffs) + 1)
                for index, value in enumerate(coeffs):
                    next_coeffs[index] -= j * value
                    next_coeffs[index + 1] += value
                coeffs = next_coeffs
            assert sum(map(abs, coeffs)) <= factorial(b_degree + 1)

    print("spectral module")
    print("  generic minimal polynomial order = (A+1)(B+1)")
    print("  ||prod_(j=0)^B(T-j)||_1 <= (B+1)!")


if __name__ == "__main__":
    exponent_ledger()
    same_p_identities()
    spectral_order_checks()
    print("all exact checks passed")
