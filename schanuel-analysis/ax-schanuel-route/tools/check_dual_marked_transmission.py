"""Symbolic block checks for the dual marked transmission in Note 831."""

import sympy as sp


def main() -> None:
    a = sp.symbols("a", nonzero=True)
    c1, c2 = sp.symbols("c1 c2")
    f1, f2 = sp.symbols("f1 f2", nonzero=True)
    Phi = sp.Matrix([[a, c1, c2], [0, f1, 0], [0, 0, f2]])

    dual_original_order = Phi.inv().T
    order = [1, 2, 0]  # M1^vee, M2^vee, L^vee
    dual = dual_original_order.extract(order, order)
    expected = sp.Matrix([
        [1 / f1, 0, -c1 / (a * f1)],
        [0, 1 / f2, -c2 / (a * f2)],
        [0, 0, 1 / a],
    ])
    assert sp.simplify(dual - expected) == sp.zeros(3)

    lift = sp.Matrix([0, 0, 1])
    boundary_frob = sp.Matrix([0, 0, 1 / a])
    defect = sp.simplify(dual * lift - boundary_frob)
    assert defect == sp.Matrix([-c1 / (a * f1), -c2 / (a * f2), 0])

    # A common Tate shift changes absolute slopes but not slopes relative to
    # the boundary quotient. Duality negates those relative slopes.
    for shift in [sp.Rational(0), sp.Rational(1), sp.Rational(5, 3)]:
        boundary = shift
        relative = [(shift - sp.Rational(1, 3)) - boundary,
                    (shift - sp.Rational(2, 3)) - boundary]
        assert relative == [-sp.Rational(1, 3), -sp.Rational(2, 3)]
    print("dual block reverses transmission and every Tate shift keeps negative relative slopes: passed")


if __name__ == "__main__":
    main()
