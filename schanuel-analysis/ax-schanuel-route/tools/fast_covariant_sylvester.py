"""FLINT backend for exact corrected covariant Sylvester propagation."""

from __future__ import annotations

import sympy as sp
from flint import fmpz_mpoly, fmpz_mpoly_ctx

try:
    from .explore_reciprocal_ferrers_lambda3 import x, y
except ImportError:
    from explore_reciprocal_ferrers_lambda3 import x, y


CTX = fmpz_mpoly_ctx.get(["x", "y"])
FX, FY = CTX.gens()


def to_flint(polynomial: sp.Poly) -> fmpz_mpoly:
    integral = sp.Poly(polynomial, x, y, domain=sp.ZZ)
    return CTX.from_dict(
        {monomial: int(coefficient) for monomial, coefficient in integral.terms()}
    )


def to_sympy(polynomial: fmpz_mpoly) -> sp.Poly:
    data = {
        tuple(int(exponent) for exponent in monomial): int(coefficient)
        for monomial, coefficient in polynomial.terms()
    }
    return sp.Poly.from_dict(data, (x, y), domain=sp.ZZ)


def delta(polynomial: fmpz_mpoly) -> fmpz_mpoly:
    return FX * polynomial.derivative(0) - FY * polynomial.derivative(1)


def sylvester_quotient(
    a: sp.Poly,
    b: sp.Poly,
    c: sp.Poly,
    correction_x: int,
    correction_y: int,
) -> sp.Poly:
    """Compute `(b delta(c)-c delta(b)+(ux+vy)bc)/a` exactly."""
    fa, fb, fc = map(to_flint, (a, b, c))
    correction = correction_x * FX + correction_y * FY
    numerator = fb * delta(fc) - fc * delta(fb) + correction * fb * fc
    quotient, remainder = divmod(numerator, fa)
    assert remainder == 0
    return to_sympy(quotient)

