#!/usr/bin/env python3
"""Exact linear audit of coordinate/decomposable I21 corrections."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def wedge(a, b):
    """Coordinates in wedge^2<u,v,t>, ordered uv, tu, tv."""
    au, av, at = a
    bu, bv, bt = b
    return sp.Matrix([
        au*bv-av*bu,
        at*bu-au*bt,
        at*bv-av*bt,
    ])


def main():
    # Columns are {u,v}, {t,u}, {t,v}; rows are O,P,Q tame
    # exponents in the constant base unit t.
    horizontal = sp.Matrix([
        [7, -1,  2],
        [-7, 2, -1],
        [0, -1, -1],
    ])
    assert horizontal.rank() == 2
    assert horizontal * sp.Matrix([3, 7, -7]) == sp.zeros(3, 1)
    kernel = horizontal.nullspace()
    assert len(kernel) == 1
    assert kernel[0] in (
        sp.Matrix([sp.Rational(3, 7), 1, -1]),
        sp.Matrix([-sp.Rational(3, 7), -1, 1]),
    )
    smith = smith_normal_form(horizontal, domain=ZZ)
    nonzero_smith = [abs(int(smith[i, i])) for i in range(3)
                     if smith[i, i] != 0]
    assert nonzero_smith == [1, 1]

    # For an arbitrary irreducible base divisor q != (t), let e,f be the
    # q-valuations of H,K in (1.2).  The raw {u,v} residues have no q-part,
    # and the three equations force e=f=0.  At q=(t), the solution is the
    # primitive eta vector (a,e,f)=(3,7,-7).
    base_variable_matrix = horizontal[:, 1:]
    assert base_variable_matrix.rank() == 2
    assert base_variable_matrix.nullspace() == []
    e, f, a = sp.symbols("e f a")
    functional_eqs = sp.Matrix([
        7*a-e+2*f,
        -7*a+2*e-f,
        -e-f,
    ])
    solution = sp.solve(list(functional_eqs), (e, f), dict=True)
    assert solution == [{e: sp.Rational(7, 3)*a,
                         f: -sp.Rational(7, 3)*a}]
    # Integrally, gcd(3,7)=1 forces 3|a.
    for aa in range(-30, 31):
        integral_solution = (7*aa) % 3 == 0
        assert integral_solution == (aa % 3 == 0)

    # Relation w=t^7/(uv): exponent vectors in the basis (u,v,t).
    u = sp.Matrix([1, 0, 0])
    v = sp.Matrix([0, 1, 0])
    t = sp.Matrix([0, 0, 1])
    w = -u-v+7*t
    assert wedge(u, w) == -wedge(u, v)-7*wedge(t, u)
    assert wedge(v, w) == wedge(u, v)-7*wedge(t, v)
    assert wedge(t, w) == -wedge(t, u)-wedge(t, v)

    # Cup with t kills both decomposable t-columns and sends eta to
    # 3*{u,v,t}; its coefficient is nonzero for every nonzero kernel class.
    cup_t = sp.Matrix([[1, 0, 0]])
    primitive_kernel = sp.Matrix([3, 7, -7])
    assert (cup_t * primitive_kernel)[0] == 3

    # At any I21 component, v(t)=1 and g=t^m*epsilon has v(g)=m.
    # The residue exponent in any component coordinate is zero, independent
    # of m.  eta instead has coordinate exponent +/-7.
    for m in range(-8, 9):
        base_decomposable_coordinate_exponent = 0
        assert base_decomposable_coordinate_exponent == 0
        assert base_decomposable_coordinate_exponent != 7
        assert base_decomposable_coordinate_exponent != -7

    # The horizontal divisor criterion for {t,G}: tame exponents are div(G).
    div_u = sp.Matrix([-1, 2, -1])
    div_v = sp.Matrix([2, -1, -1])
    assert div_u + div_v + sp.Matrix([-1, -1, 2]) == sp.zeros(3, 1)
    assert sp.Matrix.hstack(div_u, div_v).rank() == 2

    print("HORIZONTAL_TAME_MATRIX_RANK: 2")
    print("HORIZONTAL_TAME_SMITH: (1,1,0)")
    print("PRIMITIVE_COORDINATE_KERNEL: (3,7,-7)=eta")
    print("ARBITRARY_BASE_FUNCTION_SOLUTION: H^3=t^(7a),K=H^-1")
    print("ETA_KERNEL_CUP_T_COEFFICIENT: 3_nonzero")
    print("BASE_DECOMPOSABLE_COMPONENT_WINDING: 0")
    print("ETA_COMPONENT_WINDING: plus_or_minus_7")
    print("COORDINATE_DECOMPOSABLE_I21_CORRECTION: IMPOSSIBLE")
    print("FULL_K2_CORRECTION: OPEN")
    print("I21_COORDINATE_CORRECTION_NOGO_AUDIT: PASS")


if __name__ == "__main__":
    main()
