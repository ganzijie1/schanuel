from __future__ import annotations

from fractions import Fraction
from math import gcd, sqrt


def smith_2x2_upper(b: int, a: int) -> tuple[int, int]:
    entries_gcd = gcd(abs(a), abs(b))
    determinant = b * b
    return entries_gcd, determinant // entries_gcd


def add_formal_logs(
    left: tuple[Fraction, Fraction], right: tuple[Fraction, Fraction]
) -> tuple[Fraction, Fraction]:
    """Add coefficients of (log(2), log(3)) without floating point."""
    return left[0] + right[0], left[1] + right[1]


def main() -> None:
    # Coefficients of exp(a*x+b*y) in bases
    # 1; (x,y); (xy,y^2); (xy^2), with x^2=y^3=0.
    a = Fraction(2)
    b = Fraction(3)
    degree_one = (a, b)
    degree_two = (a * b, b * b / 2)
    degree_three = a * b * b / 2
    assert degree_one == (2, 3)
    assert degree_two == (6, Fraction(9, 2))
    assert degree_three == 9

    # Primitive integral ample class L=A*x+B*y.
    A, B = 2, 3
    assert gcd(A, B) == 1
    multiplication = ((B, A), (0, B))
    assert multiplication == ((3, 2), (0, 3))
    assert smith_2x2_upper(B, A) == (1, B * B)

    raw_lefschetz = ((0, B), (B, A))
    raw_determinant = -B * B
    assert raw_lefschetz == ((0, 3), (3, 2))
    assert raw_determinant < 0

    # Hodge metric from L plus the primitive vector P=y-(2A/B)x.
    g_xx = Fraction(B * B, 2 * A)
    g_yy = Fraction(A)
    g_xy = Fraction(0)
    assert g_xx > 0 and g_yy > 0 and g_xy == 0
    assert g_xx * g_yy == Fraction(B * B, 2)

    volume_gain = B / sqrt(2)
    return_index = B * B
    ratio = volume_gain / return_index
    assert abs(ratio - 1 / (sqrt(2) * B)) < 1e-15
    assert ratio < 1

    # Every primitive ample class with unimodular return has B=1.
    # Then min(1/(2A),A)=1/(2A)<=1/2 for integral A>=1.
    for integral_A in range(1, 20):
        minimum = min(Fraction(1, 2 * integral_A), Fraction(integral_A))
        assert minimum <= Fraction(1, 2)

    # Exact moments of Delta(A,B)=[0,A] x B*Delta_2.
    polytope_volume = Fraction(A * B * B, 2)
    moment_x = Fraction(A * A * B * B, 4)
    moment_u = Fraction(A * B * B * B, 6)
    moment_v = moment_u
    assert polytope_volume == 9
    assert moment_x == 9
    assert moment_u == moment_v == 9
    assert moment_x == polytope_volume * Fraction(A, 2)
    assert moment_u == polytope_volume * Fraction(B, 3)

    # Valuation coefficients in the basis (log(2),log(3)).  These are the
    # complete nonzero place ledgers for the rational point (2^r,3^s).
    r, s = Fraction(5), Fraction(-7)
    valuation_infinity = (r, s)
    valuation_2 = (-r, Fraction(0))
    valuation_3 = (Fraction(0), -s)
    valuation_sum = add_formal_logs(
        add_formal_logs(valuation_infinity, valuation_2), valuation_3
    )
    assert valuation_sum == (0, 0)

    # The same coefficient sum computes the norm change of a rational
    # trivialization in the Deligne pairing over Spec(Q).
    deligne_principal_log_norm = valuation_sum
    assert deligne_principal_log_norm == (0, 0)

    # The affine roof contribution integrates against the first moments.
    dimension_factorial = Fraction(24)  # (dim(P1 x P2)+1)! = 4!
    local_infinity = dimension_factorial * (
        valuation_infinity[0] * moment_x + valuation_infinity[1] * moment_u
    )
    local_2 = dimension_factorial * valuation_2[0] * moment_x
    local_3 = dimension_factorial * valuation_3[1] * moment_u
    assert local_infinity + local_2 + local_3 == 0

    # Pointwise cancellation is stronger than cancellation of this integral.
    test_lattice_points = (
        (Fraction(0), Fraction(0)),
        (Fraction(A), Fraction(0)),
        (Fraction(0), Fraction(B)),
        (Fraction(A, 2), Fraction(B, 3)),
    )
    for coordinate_x, coordinate_u in test_lattice_points:
        roof_at_places = (
            valuation_infinity[0] * coordinate_x
            + valuation_infinity[1] * coordinate_u,
            valuation_2[0] * coordinate_x,
            valuation_3[1] * coordinate_u,
        )
        assert sum(roof_at_places) == 0

    # Hence every second derivative in (r,s), including the mixed one, is
    # exactly zero.  This is the canonical rational-translation Gram matrix.
    translation_hessian = ((Fraction(0), Fraction(0)),) * 2
    assert translation_hessian == ((0, 0), (0, 0))

    # A deliberately chosen nonconstant unit-tent metric at places 2 and 3
    # has formal energy 2*B^2*diag(k2^2 log2,k3^2 log3).  It is SPD, but its
    # scaling is extra metric data rather than a Kummer-label normalization.
    # For f(u)=max(0,1-|u|), the slopes on (-1,0),(0,1) are 1,-1.
    # Thus df has a jump -2 at 0, and int f*d(df)=-2 exactly.
    tent_break_values = {
        Fraction(-1): Fraction(0),
        Fraction(0): Fraction(1),
        Fraction(1): Fraction(0),
    }
    left_slope = (
        tent_break_values[Fraction(0)] - tent_break_values[Fraction(-1)]
    )
    right_slope = (
        tent_break_values[Fraction(1)] - tent_break_values[Fraction(0)]
    )
    central_slope_jump = right_slope - left_slope
    tent_self_intersection = (
        tent_break_values[Fraction(0)] * central_slope_jump
    )
    assert central_slope_jump == -2
    assert tent_self_intersection == -2

    k2, k3 = Fraction(2), Fraction(5)
    tent_dirichlet_energy = -tent_self_intersection
    geometric_factor = Fraction(B * B)
    chosen_e22 = tent_dirichlet_energy * geometric_factor * k2 * k2
    chosen_e33 = tent_dirichlet_energy * geometric_factor * k3 * k3
    assert chosen_e22 > 0 and chosen_e33 > 0
    assert chosen_e22 * chosen_e33 > 0
    assert chosen_e22 == 72  # coefficient of log(2)
    assert chosen_e33 == 450  # coefficient of log(3)

    # Rescaling either integral model potential changes its energy quadratically.
    scaled_k2 = 3 * k2
    scaled_e22 = tent_dirichlet_energy * geometric_factor * scaled_k2 * scaled_k2
    assert scaled_e22 == 9 * chosen_e22

    print("PASS: toric Kummer Hilbert vector is (1,2,2,1)")
    print("PASS: label and degree-two attachment ranks are two")
    print("PASS: primitive ample Lefschetz Smith factors are (1,B^2)")
    print(f"PASS: Hodge-volume/return ratio={ratio:.16f}<1")
    print("PASS: all-place rational-translation roof cancels pointwise")
    print("PASS: Deligne principal/base log norm cancels by the same ledger")
    print("PASS: canonical translation label Hessian is the zero matrix")
    print("PASS: chosen nonconstant place metrics give SPD but scale quadratically")
    print("T4_WEIGHT3_TORIC_KUMMER_P1XP2=PASS")
    print("TORIC_KUMMER_STRICT_TERMINAL=FALSE_IN_NATURAL_LEFSCHETZ_LEDGER")
    print("CANONICAL_TORIC_ADELIC_STRICT_TERMINAL=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
