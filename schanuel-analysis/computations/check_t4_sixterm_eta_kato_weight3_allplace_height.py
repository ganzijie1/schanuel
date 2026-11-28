#!/usr/bin/env python3
"""Exact checks for the eta/Kato weight-three all-place height audit."""

import sympy as sp


def main() -> None:
    # H^1(E)(2) is the d=3 lower graded piece for Kato's (w,d)=(0,3).
    hodge_types = [(1 - 2, 0 - 2), (0 - 2, 1 - 2)]
    assert hodge_types == [(-1, -2), (-2, -1)]
    assert {p + q for p, q in hodge_types} == {-3}
    w_index, d_index = 0, 3
    assert w_index - d_index == -3

    # Standard I_n logarithm with extension winding w.
    n = sp.Integer(21)
    winding = sp.Integer(7)
    # Basis order: e_0, b, a.  Matrix columns are images of basis vectors.
    N = sp.Matrix(
        [
            [0, 0, 0],
            [winding, 0, 0],
            [0, n, 0],
        ]
    )
    e0 = sp.Matrix([1, 0, 0])
    a = sp.Matrix([0, 0, 1])
    assert N * e0 == sp.Matrix([0, winding, 0])
    assert N**2 * e0 == n * winding * a
    assert n * winding == 147
    assert N**3 == sp.zeros(3)

    # Conditional standard primitive norm and its cube-root base-change law.
    primitive_norm = n * winding**2
    assert primitive_norm == 1029
    h_cubed = primitive_norm
    # I_3,w=1 pulled back with ramification e=7.
    e = sp.Integer(7)
    n0, winding0 = sp.Integer(3), sp.Integer(1)
    assert n == e * n0 and winding == e * winding0
    assert h_cubed == e**3 * (n0 * winding0**2)

    # Any cusp coefficient depending only on the locally constant (n,w) has
    # zero smooth Hessian in the two coefficient variables.
    A, b = sp.symbols("A b")
    F = sp.Function("F")
    cusp = F(n, winding)
    hessian = sp.hessian(cusp, (A, b))
    assert hessian == sp.zeros(2)
    assert hessian.rank() == 0

    # The cusp order is unchanged for c(t)=1-A*t-b*t^2.
    t = sp.symbols("t")
    c = 1 - A * t - b * t**2
    assert c.subs(t, 0) == 1
    assert sp.limit(sp.diff(sp.log(t**7 / c**3), A), t, 0) == 0
    assert sp.limit(sp.diff(sp.log(t**7 / c**3), b), t, 0) == 0

    print("T4_SIXTERM_ETA_KATO_WEIGHT3_ALLPLACE_HEIGHT: PASS")
    print("KATO_INDICES: (w,d)=(0,3)")
    print(f"N_SQUARED_TOP_COEFFICIENT: {n * winding}")
    print(f"CONDITIONAL_PRIMITIVE_NORM: {primitive_norm}")
    print("BASE_CHANGE_CUBIC_SCALING: PASS")
    print(f"I21_CUSP_HESSIAN_RANK_A_B: {hessian.rank()}")
    print("FINITE_ALLPLACE_POSITIVITY_GENERAL: CONDITIONAL")
    print("RANK2_ADELIC_HEIGHT_TERMINAL: OPEN")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
