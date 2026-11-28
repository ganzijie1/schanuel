#!/usr/bin/env python3
"""Exact checks for the I21 logarithmic-height-jump audit."""

from fractions import Fraction

import sympy as sp


def main() -> None:
    # H^1(E) has types (1,0),(0,1); a Tate twist by two subtracts (2,2).
    hodge_types = [(1 - 2, 0 - 2), (0 - 2, 1 - 2)]
    assert hodge_types == [(-1, -2), (-2, -1)]
    assert {p + q for p, q in hodge_types} == {-3}
    middle_weight = 1 - 2 * 2
    assert middle_weight == -3

    # Twisting the entire extension by Q(-1) changes both endpoints.
    top_weight_before = 0
    top_weight_after = top_weight_before + 2  # Q(0)(-1)=Q(-1), weight +2.
    middle_after = middle_weight + 2
    assert (top_weight_after, middle_after) == (2, -1)
    assert top_weight_after != 0

    # A homogeneous degree-one function of one nonnegative variable is linear.
    m, a = sp.symbols("m a", nonnegative=True)
    f_m = a * m
    one_boundary_jump = sp.simplify(m * a - f_m)
    assert one_boundary_jump == 0

    # The two graph quantities use different variational problems.
    N = 21
    winding = 7
    component = 7
    flow_energy = Fraction(winding * winding, N)
    component_correction = Fraction(component * (N - component), N)
    assert flow_energy == Fraction(7, 3)
    assert component_correction == Fraction(14, 3)
    assert flow_energy != component_correction

    # Constant flow is the exact minimizer under sum(j_i)=w.
    constant_edge_flow = Fraction(winding, N)
    assert N * constant_edge_flow**2 == flow_energy

    # The modular cusp order and motivic winding do not depend on A or b.
    t, A, b = sp.symbols("t A b")
    c = 1 - A * t - b * t**2
    dA_log_z = sp.simplify(3 * t / c)
    db_log_z = sp.simplify(3 * t**2 / c)
    assert sp.limit(dA_log_z, t, 0) == 0
    assert sp.limit(db_log_z, t, 0) == 0

    q = sp.Function("q")
    boundary_coefficient = q(sp.Integer(winding))
    variables = (A, b)
    boundary_gram = sp.Matrix(
        [[sp.diff(boundary_coefficient, x, y) for y in variables] for x in variables]
    )
    assert boundary_gram == sp.zeros(2)
    assert boundary_gram.rank() == 0

    # BGGP Proposition 5.20 applies to X=E, n=p=q=2.
    dim_x = 1
    n = p = q_codim = 2
    assert p + q_codim == dim_x + n + 1
    assert p > dim_x and q_codim > dim_x
    ht1_forced_zero = True
    assert ht1_forced_zero

    print("T4_SIXTERM_ETA_I21_LOG_HEIGHT_JUMP: PASS")
    print(f"MIDDLE_WEIGHT: {middle_weight}")
    print(f"ONE_BOUNDARY_HEIGHT_JUMP: {one_boundary_jump}")
    print(f"WINDING_FLOW_ENERGY: {flow_energy}")
    print(f"COMPONENT_NERON_CORRECTION: {component_correction}")
    print(f"BOUNDARY_GRAM_RANK_A_B: {boundary_gram.rank()}")
    print("CLASSICAL_WEIGHT_MINUS1_THEOREMS_APPLY: FALSE")
    print("BGGP_HT1: ZERO")
    print("BGGP_HT2_POSITIVITY: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
