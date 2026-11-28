"""Low-memory checks for the generic-LCI integral-descent boundary."""

from __future__ import annotations

from math import factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def main() -> None:
    x, y = sp.symbols("x y")

    # P=(x), J=(xy), s=y.  Localizing at y identifies P and J, whereas
    # before localization their quotients differ.  J:y^k=(x) for every k>=1
    # follows from cancellation in the domain Z[x,y].
    p_generator = x
    j_generator = x * y
    assert sp.cancel(j_generator / y) == p_generator
    assert sp.expand(j_generator.subs(x, 1)) == y
    assert sp.expand(p_generator.subs(x, 1)) == 1
    for power in range(1, 9):
        witness = sp.expand(p_generator * y**power)
        assert sp.cancel(witness / j_generator) == y ** (power - 1)

    # Repeated differentiation of a localized comparison genuinely raises
    # the polynomial denominator once at every order.
    inverse = 1 / x
    for order in range(13):
        derivative = sp.diff(inverse, x, order)
        expected = (-1) ** order * factorial(order) / x ** (order + 1)
        assert sp.simplify(derivative - expected) == 0

    # A fixed inverted integer prime set does not mean fixed total lattice
    # index.  The maximum Smith factor stays D while determinant is D^q.
    integer_denominator = 6
    for rank in range(1, 9):
        matrix = integer_denominator * sp.eye(rank)
        smith = smith_normal_form(matrix, domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(rank)]
        assert factors == [integer_denominator] * rank
        assert max(factors) == integer_denominator
        assert abs(int(matrix.det())) == integer_denominator**rank

    t0 = sp.Rational(6, 5)
    s0 = sp.Rational(32, 25)
    u = sp.Rational(27, 20)
    assert s0 < u
    assert s0 > t0
    assert u - s0 == sp.Rational(7, 100)
    assert s0 - t0 == sp.Rational(2, 25)

    result = {
        "localized_ideal_can_differ_before_saturation": True,
        "example": "(xy)[1/y]=(x)[1/y], but (xy)!=(x)",
        "base_saturation": "(xy):y^infinity=(x)",
        "fixed_base_saturation_exponent_exists": True,
        "prolonged_localized_denominator_can_grow": "x^(-1-r)",
        "ordinary_derivative_numerator": "r!",
        "fixed_integer_prime_set_implies_fixed_index": False,
        "largest_smith_factor_for_D_identity": integer_denominator,
        "determinant_for_rank_q": "D^q",
        "evaluated_height_exponent_below_roy": True,
        "height_margin": "7/100",
        "naive_support_fits_T_window": False,
        "support_excess": "2/25",
        "integral_augmented_resolution_closed": False,
        "crc1_closed": False,
        "T4_GENERIC_LCI_INTEGRAL_DESCENT_AUDIT": "PASS",
    }
    print(result)


if __name__ == "__main__":
    main()
