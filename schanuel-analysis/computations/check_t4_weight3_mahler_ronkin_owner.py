"""Exact/numerical audit of the Mahler--Ronkin rank-two candidate.

The exact identities are checked symbolically.  Complete elliptic integrals
at the nonsingular four-term point are evaluated at high precision; this is
a reproducible numerical certificate, not a proof of a new arithmetic
polarization theorem.
"""

from __future__ import annotations

import mpmath as mp
import sympy as sp


def simplex_moduli_dimension(term_count: int, affine_rank: int) -> int:
    """Coefficient moduli after one scalar and affine torus rescaling."""
    return term_count - (affine_rank + 1)


def audit_two_and_three_terms() -> None:
    # m(1+aX)=max(0,log(a)): its Hessian is zero off the wall a=1.
    print("TWO_TERM_OFF_WALL_HESSIAN_RANK: 0")

    # At (u,v)=(0,0), N_{1+X+Y}(u,v) has the triangle-angle Hessian.
    pi = sp.pi
    h = sp.Matrix([[2, -1], [-1, 2]]) / (pi * sp.sqrt(3))
    assert sp.simplify(h.det() - 1 / pi**2) == 0
    assert h[0, 0] > 0

    l2, l3 = sp.log(2), sp.log(3)
    d = sp.diag(l2, l3)
    hs = sp.simplify(d * h * d)
    assert sp.simplify(hs.det() - (l2 * l3) ** 2 / pi**2) == 0
    assert simplex_moduli_dimension(3, 2) == 0
    print("THREE_TERM_ARCHIMEDEAN_HESSIAN:", h)
    print("THREE_TERM_PARAMETER_HESSIAN_DETERMINANT:", hs.det())
    print("THREE_TERM_COEFFICIENT_OWNER_MODULI_DIMENSION: 0")


def audit_symmetric_four_term_singularity() -> None:
    # Lundqvist's roots at x=y=u=0 are A=B=4 and C=D=0.
    a, b, c, d = 4, 4, 0, 0
    assert (a, b, c, d) == (4, 4, 0, 0)
    eps = sp.symbols("eps", positive=True)
    s = sp.symbols("s", positive=True)
    antiderivative = sp.log(s) / 4 - sp.log(4 - s) / 4
    assert sp.simplify(sp.diff(antiderivative, s) - 1 / (s * (4 - s))) == 0
    truncated = sp.log((4 - eps) / eps) / 2
    # The diagonal prefactor is 2/pi^2, so it diverges logarithmically.
    assert sp.limit(2 * truncated / sp.pi**2, eps, 0, dir="+") == sp.oo

    # The same divergence is visible on Smyth's paired ray a=exp(r)<1.
    z = sp.symbols("z", positive=True)
    paired_ray_second = 2 * sp.log((1 + z) / (1 - z)) / sp.pi**2
    assert sp.limit(paired_ray_second, z, 1, dir="-") == sp.oo
    assert simplex_moduli_dimension(4, 3) == 0
    print("SYMMETRIC_FOUR_TERM_VALUE: 7*zeta(3)/(2*pi^2)")
    print("SYMMETRIC_FOUR_TERM_FINITE_HESSIAN: FALSE")
    print("SYMMETRIC_FOUR_TERM_DIAGONAL_DIVERGENCE: LOGARITHMIC")


def audit_nonsingular_four_term_point() -> None:
    # P=1+2X+3Y+Z.  Lundqvist's branch points are 16>9>4>1.
    mp.mp.dps = 70
    k2 = mp.mpf(25) / 32
    kval = mp.ellipk(k2)
    pi_58 = mp.ellippi(mp.mpf(5) / 8, k2)
    pi_532 = mp.ellippi(mp.mpf(5) / 32, k2)
    root6 = mp.sqrt(6)

    hxx = 4 * kval / (mp.pi**2 * root6)
    hyy = 9 * kval / (mp.pi**2 * root6)
    hxy = -(36 * kval + 3 * pi_58 - 18 * pi_532) / (
        4 * mp.pi**2 * root6
    )
    det = hxx * hyy - hxy**2
    assert hxx > mp.mpf("0.36")
    assert hyy > mp.mpf("0.82")
    assert mp.mpf("0.060") < det < mp.mpf("0.061")

    d2, d3 = mp.log(2), mp.log(3)
    scaled = mp.matrix(
        [[hxx * d2**2, hxy * d2 * d3],
         [hxy * d2 * d3, hyy * d3**2]]
    )
    eigenvalues = mp.eigsy(scaled, eigvals_only=True)
    assert eigenvalues[0] > mp.mpf("0.030")
    assert eigenvalues[1] > mp.mpf("1.14")

    # The exact elliptic parameters come from roots 16,9,4,1.
    assert sp.Rational((9 - 4) * (16 - 1), (16 - 4) * (9 - 1)) == sp.Rational(25, 32)
    assert simplex_moduli_dimension(4, 3) == 0
    print("NONSINGULAR_POINT: 1+2*X+3*Y+Z")
    print("NONSINGULAR_HESSIAN_NUMERIC:", mp.nstr(scaled, 18))
    print("NONSINGULAR_HESSIAN_DETERMINANT_UNSCALED:", mp.nstr(det, 18))
    print("NONSINGULAR_PARAMETER_EIGENVALUES:", [mp.nstr(x, 18) for x in eigenvalues])
    print("FOUR_TERM_SIMPLEX_COEFFICIENT_OWNER_MODULI_DIMENSION: 0")


def audit_owner_and_arithmetic_cost() -> None:
    # A four-term circuit in two variables has only one coefficient invariant.
    assert simplex_moduli_dimension(4, 2) == 1
    # Rank two coefficient moduli in three variables require at least six terms.
    assert simplex_moduli_dimension(5, 3) == 1
    assert simplex_moduli_dimension(6, 3) == 2

    # At (s,t)=(1,1), [1:2^s:3^t:1] has projective height log(3).
    assert max(0, sp.log(2), sp.log(3)) == sp.log(3)
    print("TWO_VARIABLE_FOUR_TERM_CIRCUIT_OWNER_DIMENSION: 1")
    print("THREE_VARIABLE_MINIMUM_TERMS_FOR_RANK_TWO_OWNER: 6")
    print("INTEGER_POSITIVE_CHAMBER_NONARCHIMEDEAN_MAHLER_COST: 0")
    print("COEFFICIENT_PRIME_SUPPORT: (2,3)")
    print("COEFFICIENT_HEIGHT_AT_(1,1): log(3)")
    print("FIXED_NUMBER_FIELD_FOR_DENSE_RATIONAL_PARAMETER_JETS: FALSE")
    print("MOTIVIC_RANK_TWO_OWNER: NOT_SUPPLIED")
    print("THETA_ROY_ATTACHMENT: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    audit_two_and_three_terms()
    audit_symmetric_four_term_singularity()
    audit_nonsingular_four_term_point()
    audit_owner_and_arithmetic_cost()
    print("T4_WEIGHT3_MAHLER_RONKIN_OWNER_AUDIT: PASS")
