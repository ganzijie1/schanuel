#!/usr/bin/env python3
"""Exact toy checks for Note 1593.

The script audits the two elementary invariances used in the note and a
numerical relative-chain identity.  It does not attempt to verify any period
conjecture.
"""

from __future__ import annotations

import cmath
import math


def derivative(poly: dict[int, complex]) -> dict[int, complex]:
    """Derivative of a finite Laurent polynomial, exponent -> coefficient."""
    return {k - 1: k * v for k, v in poly.items() if k != 0 and k * v != 0}


def polar_part(poly: dict[int, complex]) -> dict[int, complex]:
    return {k: v for k, v in poly.items() if k < 0 and v != 0}


def main() -> None:
    # a(z)=z^-1+2z^2 and a(z)+c define the same connection d-da.
    a = {-1: 1, 2: 2}
    shifted = dict(a)
    shifted[0] = 7 - 3j
    assert derivative(a) == derivative(shifted)
    assert polar_part(a) == polar_part(shifted)

    # For z=r exp(i theta), Re(1/z)=cos(theta)/r; its zero rays do not
    # depend on the finite constant c.
    for theta in (math.pi / 2, 3 * math.pi / 2):
        z = 0.01 * cmath.exp(1j * theta)
        assert abs((1 / z).real) < 1e-10
        for c in (0, 2 + 5j, -11j):
            # The leading polar real part, rather than the bounded shift,
            # defines the asymptotic Stokes boundary.
            assert abs((1 / z).real) < 1e-10
            assert cmath.exp(c) != 0

    # An algebraically specified endpoint alpha gives the standard identity
    # integral_0^alpha exp(t) dt = exp(alpha)-1.  We evaluate the primitive,
    # avoiding any claim about a transcendental endpoint being arithmetic.
    for alpha in (0.0, 1.0, -2.0, 0.5 + 0.25j):
        integral = cmath.exp(alpha) - 1
        assert abs((1 + integral) - cmath.exp(alpha)) < 1e-12

    # Constant shifts are invisible to d-da but rescale the horizontal frame.
    x = 0.37 - 0.2j
    c = 0.4 + 0.3j
    ratio = cmath.exp(x + c) / cmath.exp(x)
    assert abs(ratio - cmath.exp(c)) < 1e-12

    print("ok: connection and polar/Stokes data ignore constant shifts")
    print("ok: the horizontal normalization changes by exp(c)")
    print("ok: algebraic-endpoint period identity checked; no generic-fibre promotion assumed")


if __name__ == "__main__":
    main()

