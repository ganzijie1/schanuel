#!/usr/bin/env python3
"""Symbolic toy checks for Note 1398."""

from __future__ import annotations

import sympy as sp


def standard_monomials(gbasis: sp.GroebnerBasis, variables, max_degree=8):
    """Return distinct normal forms of monomials through a safe degree."""
    forms = set()
    for total in range(max_degree + 1):
        for i in range(total + 1):
            monomial = variables[0] ** i * variables[1] ** (total - i)
            forms.add(sp.expand(gbasis.reduce(monomial)[1]))
    return forms


def nonreduced_isolated_zero() -> None:
    x, y = sp.symbols("x y")
    gb = sp.groebner([y, x**3], y, x, order="lex")
    assert gb.reduce(y)[1] == 0
    assert gb.reduce(x**3)[1] == 0
    assert [gb.reduce(x**i)[1] for i in range(4)] == [1, x, x**2, 0]
    jac = sp.Matrix([y, x**3]).jacobian([x, y]).subs({x: 0, y: 0})
    assert jac.det() == 0


def reduction_multiplicity_differs_from_colength() -> None:
    x, y = sp.symbols("x y")
    original = sp.groebner([x**2, x * y, y**2], x, y, order="lex")
    # R/m^2 has basis 1,x,y and hence length 3.
    original_basis = [sp.Integer(1), x, y]
    assert all(original.reduce(b)[1] == b for b in original_basis)
    assert all(original.reduce(b)[1] == 0 for b in [x**2, x * y, y**2])

    reduction = sp.groebner([x**2 + y**2, x * y], x, y, order="lex")
    # A basis is 1,x,y,y^2; all monomials of degree >=3 reduce to zero.
    reduction_basis = [sp.Integer(1), x, y, y**2]
    assert all(reduction.reduce(b)[1] == b for b in reduction_basis)
    for total in range(3, 7):
        for i in range(total + 1):
            assert reduction.reduce(x**i * y ** (total - i))[1] == 0
    assert len(original_basis) == 3
    assert len(reduction_basis) == 4


def jacobian_does_not_detect_zero_dimension() -> None:
    x, y = sp.symbols("x y")
    f = x
    gradient = [sp.diff(f, x), sp.diff(f, y)]
    assert gradient == [1, 0]  # empty singular locus
    # Yet every y^k survives modulo (x), so V(x) is positive-dimensional.
    gb = sp.groebner([x], x, y, order="lex")
    for k in range(1, 7):
        assert gb.reduce(y**k)[1] == y**k


def polar_milnor_toy() -> None:
    x, y = sp.symbols("x y")
    f = x**2 + y**3
    jacobian_ideal = [sp.diff(f, x), sp.diff(f, y)]
    gb = sp.groebner(jacobian_ideal, x, y, order="lex")
    assert gb.reduce(x)[1] == 0
    assert gb.reduce(y**2)[1] == 0
    assert gb.reduce(y)[1] == y
    # Jacobian algebra basis {1,y}: Milnor number two.
    assert [gb.reduce(y**i)[1] for i in range(3)] == [1, y, 0]


def shrinking_radius_family() -> None:
    z = sp.symbols("z")
    N = sp.symbols("N", positive=True)
    f = N * z**2 - z
    roots = sp.solve(f, z)
    assert roots == [0, 1 / N]
    assert sp.diff(f, z).subs(z, 0) == -1  # simple zero for every N
    # The midpoint circle radius 1/(2N) isolates zero; any radius >1/N does not.
    isolation_radius = sp.Rational(1, 2) / N
    assert sp.simplify(isolation_radius < 1 / N) is sp.S.true


def main() -> None:
    nonreduced_isolated_zero()
    reduction_multiplicity_differs_from_colength()
    jacobian_does_not_detect_zero_dimension()
    polar_milnor_toy()
    shrinking_radius_family()
    print("Singularity-isolation ledger checks passed:")
    print("  - finite local length permits a singular Jacobian")
    print("  - colength 3 and reduction multiplicity 4 are distinguished")
    print("  - a smooth hypersurface can have a positive-dimensional zero set")
    print("  - the polar/Jacobian toy has Milnor number 2")
    print("  - fixed local multiplicity does not bound the isolation radius")


if __name__ == "__main__":
    main()
