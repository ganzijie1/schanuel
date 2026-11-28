#!/usr/bin/env python3
"""Exact checks for the semiabelian/elliptic Kummer-height bridge audit."""

from fractions import Fraction
import math

import sympy as sp


def main() -> None:
    # Riemann--Hurwitz for a hypothetical nonconstant P1 -> genus-one curve.
    degree = sp.symbols("d", integer=True, positive=True)
    ramification = -2 - degree * 0
    assert ramification == -2
    assert ramification < 0

    # A reduced three-point modulus on P1 has torus rank r-1 and Jac rank g.
    genus = 0
    modulus_points = 3
    torus_rank = modulus_points - 1
    abelian_rank = genus
    assert (torus_rank, abelian_rank) == (2, 0)

    # Poincare duality on torus plus character lattice is hyperbolic.
    identity = sp.eye(2)
    zero = sp.zeros(2)
    hyperbolic = zero.row_join(identity).col_join(identity.row_join(zero))
    assert hyperbolic.det() == 1
    assert hyperbolic * hyperbolic == sp.eye(4)
    eigenvalues = hyperbolic.eigenvals()
    assert eigenvalues == {sp.Integer(-1): 2, sp.Integer(1): 2}

    # Product formula for alpha=2^m 3^n in logarithmic normalization.
    m, n = sp.symbols("m n", integer=True)
    arch = m * sp.log(2) + n * sp.log(3)
    at_2 = -m * sp.log(2)
    at_3 = -n * sp.log(3)
    assert sp.simplify(arch + at_2 + at_3) == 0
    bad_exponent_matrix = sp.eye(2)
    assert bad_exponent_matrix.det() == 1

    # The standard multiplicative height is not quadratic.
    h2 = sp.log(2)
    h3 = sp.log(3)
    h6 = sp.log(6)
    h_two_thirds = sp.log(3)
    parallelogram_defect = sp.expand_log(
        h6 + h_two_thirds - 2 * h2 - 2 * h3, force=True
    )
    assert sp.simplify(parallelogram_defect + sp.log(2)) == 0

    # Tate test q=p^5.  B2(1/5)=1/150 and lambda_2(phi(2))=1/60.
    t = Fraction(1, 5)
    b2 = t * t - t + Fraction(1, 6)
    assert b2 == Fraction(1, 150)
    lambda_two_at_2 = Fraction(1, 2) * b2 * 5
    lambda_three_at_2 = 1 + Fraction(5, 12)  # v_2(1-3)+v_2(q)/12
    assert lambda_two_at_2 == Fraction(1, 60)
    assert lambda_three_at_2 == Fraction(17, 12)

    # Lifted tropical forms at 2 and 3 are separately rank one.
    c2 = sp.Matrix([1, 0])
    c3 = sp.Matrix([0, 1])
    q2 = c2 * c2.T / 5
    q3 = c3 * c3.T / 5
    assert q2 == sp.diag(sp.Rational(1, 5), 0)
    assert q3 == sp.diag(0, sp.Rational(1, 5))
    assert q2.rank() == q3.rank() == 1
    artificial_sum = q2 + q3
    assert artificial_sum == sp.eye(2) / 5
    assert artificial_sum.det() == sp.Rational(1, 25)

    # Degeneration length N: coefficient 1/N, discriminant exponent N.
    for length in (2, 5, 17, 101):
        coefficient = Fraction(1, length)
        discriminant_exponent = length
        assert coefficient * discriminant_exponent == 1

    assert math.isclose(float(min(artificial_sum.eigenvals())), 0.2)

    print("ALGEBRAIC_GM_TO_ELLIPTIC_NONTRIVIAL: FALSE")
    print("P1_THREE_POINT_GENERALIZED_JACOBIAN_RANKS: torus=2 abelian=0")
    print("TORUS_DUAL_HYPERBOLIC_SIGNATURE: (2,2)")
    print("KUMMER_BAD_PRIME_EXPONENT_DETERMINANT: 1")
    print("TORIC_HEIGHT_PARALLELOGRAM_DEFECT: -log(2)")
    print("TATE_Q2_32_LOCAL_VALUES: lambda(2)=1/60 lambda(3)=17/12")
    print("SINGLE_TATE_PLACE_TROPICAL_GRAM_RANK: 1")
    print("TWO_LOCAL_HOST_ARTIFICIAL_SUM: (1/5)I_2")
    print("GLOBAL_CANONICAL_RANK2_SPD_KUMMER_OWNER: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
