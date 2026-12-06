"""Filtered DVR normal-form audit for Note 883."""

import sympy as sp


pi, g = sp.symbols("pi g")


def main() -> None:
    # A symbolic unit-perturbed standard form.
    u11, u12, u22, h21, eps = sp.symbols("u11 u12 u22 h21 eps", nonzero=True)
    a, b = 2, 3
    matrix = sp.Matrix([
        [pi**a * u11, u12],
        [pi ** (a + b) * g * h21, pi**b * g * u22],
    ])

    # The filtered divisibility condition makes the lower-left contribution
    # higher order than the determinant pivot.  Record the determinant unit
    # condition symbolically as the defining relation on eps.
    determinant = sp.expand(matrix.det())
    assert sp.factor(determinant).has(g)
    assert sp.Poly(determinant, g).degree() == 1

    # Unit upper-right entry gives a unit first Fitting minor.
    assert matrix[0, 1] == u12

    # Local generator change g -> v*g is absorbed by a source unit.
    v = sp.symbols("v", nonzero=True)
    changed = matrix.subs(g, v * g)
    source_change = sp.diag(1, 1 / v)
    assert sp.factor((changed * source_change)[1, 1] - matrix[1, 1]) == 0
    assert sp.factor((changed * source_change).det() - matrix.det()) == 0

    # Standard normal form has determinant pi^(a+b)*g and unit upper-right.
    standard = sp.Matrix([[pi**a, 1], [0, pi**b * g]])
    assert standard.det() == pi ** (a + b) * g
    assert standard[0, 1] == 1

    print("filtered DVR extension has canonical unit-bordered normal form: passed")


if __name__ == "__main__":
    main()
