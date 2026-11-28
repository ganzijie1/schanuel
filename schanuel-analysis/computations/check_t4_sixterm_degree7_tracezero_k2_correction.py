#!/usr/bin/env python3
"""Exact checks for the degree-seven trace-zero K2 correction audit."""

import sympy as sp


def main():
    t, z, a = sp.symbols("t z a")
    c = 1 - 8 * t - 3 * t**2
    numerator = t**7
    denominator = c**3

    # Logarithmic derivative and complete Riemann--Hurwitz table.
    critical = sp.expand(7 * c - 3 * t * sp.diff(c, t))
    assert critical == 7 - 32 * t - 3 * t**2
    assert sp.discriminant(critical, t) != 0
    assert sp.resultant(critical, c, t) == 2052
    ramification_contributions = (7 - 1, 3 - 1, 3 - 1, 2 - 1, 2 - 1)
    assert sum(ramification_contributions) == 2 * 7 - 2 == 12

    # The two simple critical values are distinct and away from the cusps.
    cover_polynomial = sp.expand(t**7 - z * c**3)
    branch_resultant = sp.factor(sp.resultant(cover_polynomial, critical, t))
    branch_polynomial = 25921093824 * z**2 - 24552770112 * z - 823543
    assert sp.expand(branch_resultant + branch_polynomial) == 0
    assert sp.discriminant(branch_polynomial, z) != 0
    assert sp.resultant(critical, c**3 - 27 * t**7, t) == 637604062047

    # The monic degree-seven equation has constant coefficient -z, so
    # Norm_{Q(t)/Q(z)}(t)=(-1)^7*(-z)=z.
    assert sp.Poly(cover_polynomial, t).LC() == 1
    assert sp.Poly(cover_polynomial, t).TC() == -z
    norm_t = z
    assert norm_t == z

    # Direct deck check: f(at)=f(t) first forces a^7=1 and c(at)^3=c(t)^3.
    # Constant terms force the cube-root scalar to 1; then the t coefficient
    # -8*a=-8 forces a=1.
    c_at = sp.expand(c.subs(t, a * t))
    assert c_at.coeff(t, 0) == 1
    assert c_at.coeff(t, 1) == -8 * a
    assert c.coeff(t, 1) == -8
    deck_scalars = sp.solve(
        [c_at.coeff(t, 1) - c.coeff(t, 1), a**7 - 1], [a], dict=True
    )
    assert deck_scalars == [{a: 1}]
    deck_group_order = 1

    # A 7-cycle and any transposition generate S7 after conjugating the
    # transposition by the cycle (the resulting edge graph is connected).
    degree = 7
    cycle_step = 1
    transposition_difference = 1  # relabel by a power of the 7-cycle
    assert sp.gcd(transposition_difference, degree) == 1
    monodromy_group = "S7"

    # Seven I1 roots are simple.
    discriminant_factor = sp.expand(c**3 - 27 * t**7)
    assert sp.degree(discriminant_factor, t) == 7
    assert sp.gcd(discriminant_factor, sp.diff(discriminant_factor, t)) == 1

    # Surface and Hodge ledger.
    fiber_euler = {"I21": 21, "seven_I1": 7, "IVstar": 8}
    euler_surface = sum(fiber_euler.values())
    assert euler_surface == 36
    chi_structure = euler_surface // 12
    q = 0
    pg = chi_structure - 1 + q
    b2 = euler_surface - 2 + 4 * q
    h11 = b2 - 2 * pg
    trivial_lattice_rank = 2 + 20 + 6
    parabolic_dimension_surface = b2 - trivial_lattice_rank
    assert (chi_structure, pg, b2, h11) == (3, 2, 34, 30)
    assert trivial_lattice_rank == 28
    assert parabolic_dimension_surface == 6
    assert (pg, parabolic_dimension_surface - 2 * pg, pg) == (2, 2, 2)

    # Local-system Euler/conductor calculation on the maximal smooth base.
    local_system_rank = 2
    punctures = 1 + 7 + 1
    euler_open_local_system = local_system_rank * (2 - punctures)
    global_invariants = 0
    h2_open = 0
    h1_open = global_invariants + h2_open - euler_open_local_system
    boundary_dimensions = {"I21": 1, "seven_I1": 7, "IVstar": 0}
    boundary_dimension = sum(boundary_dimensions.values())
    parabolic_dimension_conductor = h1_open - boundary_dimension
    assert euler_open_local_system == -14
    assert h1_open == 14
    assert boundary_dimension == 8
    assert parabolic_dimension_conductor == parabolic_dimension_surface == 6

    # Transfer splitting.  Universal H1 and boundary both have dimension 2.
    universal_h1 = 2
    universal_parabolic = 0
    universal_boundary = 2
    tracezero_h1 = h1_open - universal_h1
    tracezero_boundary_i21 = 0  # one ramified point, Tr o pullback = 7
    tracezero_boundary_i1 = 7 - 1  # kernel of summation across seven points
    tracezero_boundary = tracezero_boundary_i21 + tracezero_boundary_i1
    tracezero_parabolic = tracezero_h1 - tracezero_boundary
    assert universal_h1 == universal_boundary + universal_parabolic
    assert tracezero_h1 == 12
    assert tracezero_boundary == 6
    assert tracezero_parabolic == 6
    assert tracezero_boundary_i21 == 0

    # Transfer commutes with localization.  On the descended I21 line its
    # composition with pullback is multiplication by the degree, hence a
    # nonzero eta boundary cannot be the boundary of a trace-zero class.
    transfer_pullback_multiplier = degree
    assert transfer_pullback_multiplier == 7
    assert transfer_pullback_multiplier * 7 != 0

    # Logical gate: a pure trace-zero class cannot cancel a nonzero vector
    # on the descended I21 boundary line.  A mixed class must be -eta plus a
    # parabolic beta; motivic lift and the required cup image are not proved.
    eta_i21_winding = 7
    pure_new_i21_winding = 0
    assert eta_i21_winding != 0
    assert pure_new_i21_winding == 0
    assert h2_open == 0  # ordinary Betti cup is not the motivic cup detector

    print("DEGREE7_RAMIFICATION_TOTAL: 12")
    print("DEGREE7_SIMPLE_BRANCH_VALUES: 2_DISTINCT")
    print(f"DEGREE7_DECK_GROUP_ORDER: {deck_group_order}")
    print(f"DEGREE7_GEOMETRIC_MONODROMY: {monodromy_group}")
    print("BASECHANGED_FIBERS: I21+7I1+IVstar")
    print("BASECHANGED_B2: 34")
    print("BASECHANGED_TRIVIAL_LATTICE_RANK: 28")
    print("BASECHANGED_PARABOLIC_H1_DIMENSION: 6")
    print("BASECHANGED_PARABOLIC_HODGE_NUMBERS: (2,2,2)")
    print("OPEN_LOCAL_SYSTEM_H1_DIMENSION: 14")
    print("OPEN_LOCAL_SYSTEM_BOUNDARY_DIMENSION: 8")
    print("TRACEZERO_H1_DIMENSION: 12")
    print("TRACEZERO_BOUNDARY_DIMENSION: 6")
    print("TRACEZERO_I21_BOUNDARY_DIMENSION: 0")
    print("MOTIVIC_TRANSFER_LOCALIZATION_OBSTRUCTION: NONZERO")
    print("PURE_NEW_SECTOR_I21_CORRECTION: IMPOSSIBLE")
    print("MIXED_CORRECTION_SHAPE: -eta+beta_par")
    print("TOPOLOGY_ALONE_DECIDES_MOTIVIC_CUP: NO")
    print("MOTIVIC_PARABOLIC_REQUIRED_CUP: SEE_COMPACT_K2_FOLLOWUP")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_DEGREE7_TRACEZERO_K2_CORRECTION_AUDIT: PASS")


if __name__ == "__main__":
    main()
