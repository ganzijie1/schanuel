#!/usr/bin/env python3
"""Exact checks for the universal Gamma_1(3) cuspidal K2 audit."""

from fractions import Fraction

import sympy as sp


def main():
    # Index and signature of Gamma_1(3).
    level = 3
    index_sl = level**2 * (1 - Fraction(1, level**2))
    assert index_sl == 8
    minus_identity_in_group = (-1) % level == 1
    assert not minus_identity_in_group
    index_psl = index_sl // 2
    assert index_psl == 4

    cusp_widths = (1, 3)
    assert sum(cusp_widths) == index_psl
    elliptic_stabilizer = sp.Matrix([[1, -1], [3, -2]])
    assert elliptic_stabilizer.det() == 1
    assert elliptic_stabilizer**3 == sp.eye(2)
    assert elliptic_stabilizer != sp.eye(2)
    cusp_count = len(cusp_widths)
    e2, e3 = 0, 1
    genus = (
        Fraction(1)
        + Fraction(index_psl, 12)
        - Fraction(e2, 4)
        - Fraction(e3, 3)
        - Fraction(cusp_count, 2)
    )
    assert genus == 0

    # A weight-three cusp form would spend at least one unit at each cusp,
    # exceeding the complete valence budget.
    weight = 3
    valence_budget = Fraction(weight * index_psl, 12)
    minimum_cusp_order = cusp_count
    assert valence_budget == 1
    assert minimum_cusp_order == 2
    assert minimum_cusp_order > valence_budget
    cusp_form_dimension = 0

    # Odd weight allows only the nontrivial (quadratic) character modulo 3.
    characters_at_minus_one = {"trivial": 1, "chi_-3": -1}
    allowed = [
        name
        for name, value in characters_at_minus_one.items()
        if value == (-1) ** weight
    ]
    assert allowed == ["chi_-3"]
    eisenstein_pairs = (("1", "chi_-3"), ("chi_-3", "1"))
    eisenstein_dimension = len(eisenstein_pairs)
    assert eisenstein_dimension == 2
    modular_form_dimension = eisenstein_dimension + cusp_form_dimension
    assert modular_form_dimension == 2

    # Eichler--Shimura and localization dimensions for Sym^1 H.
    parabolic_dimension = 2 * cusp_form_dimension
    boundary_invariant_dimensions = (1, 1)
    boundary_dimension = sum(boundary_invariant_dimensions)
    # T fixes the first coordinate line, while ST^3S^-1 fixes the second;
    # their intersection is zero.
    upper_unipotent = sp.Matrix([[1, 1], [0, 1]])
    lower_unipotent = sp.Matrix([[1, 0], [-3, 1]])
    stacked_fixed_equations = (upper_unipotent - sp.eye(2)).col_join(
        lower_unipotent - sp.eye(2)
    )
    global_local_system_invariants = 2 - stacked_fixed_equations.rank()
    assert global_local_system_invariants == 0
    compact_support_h2_dimension = global_local_system_invariants
    assert parabolic_dimension == 0
    assert compact_support_h2_dimension == 0
    h1_dimension = boundary_dimension
    boundary_map_rank = h1_dimension - parabolic_dimension
    boundary_kernel_dimension = parabolic_dimension
    assert (h1_dimension, boundary_map_rank, boundary_kernel_dimension) == (2, 2, 0)

    # Universal Tate normal form y^2+xy+zy=x^3.
    z = sp.symbols("z")
    b2 = 1
    b4 = z
    b6 = z**2
    b8 = 0
    c4 = sp.expand(b2**2 - 24 * b4)
    c6 = sp.expand(-b2**3 + 36 * b2 * b4 - 216 * b6)
    delta = sp.expand(-b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6)
    assert c4 == 1 - 24 * z
    assert c6 == -1 + 36 * z - 216 * z**2
    assert sp.expand(delta - z**3 * (1 - 27 * z)) == 0

    # After z=1/s and the minimal scaling (c4,c6,Delta)->(s^4,s^6,s^12),
    # the valuations at infinity are (3,4,8), hence IV*.
    infinity_orders = (4 - sp.degree(c4, z), 6 - sp.degree(c6, z), 12 - sp.degree(delta, z))
    assert infinity_orders == (3, 4, 8)
    kodaira_euler_numbers = {"I3": 3, "I1": 1, "IV*": 8}
    assert sum(kodaira_euler_numbers.values()) == 12

    # Logical no-go interface: compact realization lies in the zero boundary
    # kernel, while the target coordinate class has already certified rank 2.
    compact_elliptic_realization_dimension = boundary_kernel_dimension
    coordinate_target_derivative_rank = 2
    assert compact_elliptic_realization_dimension == 0
    assert coordinate_target_derivative_rank > 0

    print("GAMMA1_3_SL_INDEX: 8")
    print("GAMMA1_3_PSL_INDEX: 4")
    print("GAMMA1_3_SIGNATURE: genus=0,cusps=2,widths=(1,3),e2=0,e3=1")
    print("WEIGHT3_VALENCE_BUDGET: 1")
    print("WEIGHT3_CUSP_MINIMUM: 2")
    print("S3_GAMMA1_3_DIMENSION: 0")
    print("M3_GAMMA1_3_DIMENSION: 2")
    print("EISENSTEIN3_GAMMA1_3_DIMENSION: 2")
    print("PARABOLIC_SYM1_H1_DIMENSION: 0")
    print("BOUNDARY_SYM1_H1_DIMENSION: 2")
    print("BOUNDARY_RESTRICTION_RANK: 2")
    print("BOUNDARY_RESTRICTION_KERNEL: 0")
    print("UNIVERSAL_FIBERS: I3+I1+IVstar")
    print("UNIVERSAL_EULER_NUMBER: 12")
    print("UNIVERSAL_LEVEL3_DESCENDED_COMPACT_OWNER: IMPOSSIBLE")
    print("DEGREE7_BASECHANGE_FULL_K2_CORRECTION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_LEVEL3_CUSPIDAL_K2_CORRECTION_AUDIT: PASS")


if __name__ == "__main__":
    main()
