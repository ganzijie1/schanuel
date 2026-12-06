#!/usr/bin/env python3
"""Finite checks for Note 1391: exterior initials and local isolation."""

from __future__ import annotations

import sympy as sp


def exterior_examples() -> None:
    t = sp.symbols("t")
    collision = sp.Matrix([[t, t], [t**2, t**2]])
    delayed = sp.Matrix([[t, 2 * t], [t**2, 3 * t**2]])
    assert sp.expand(collision.det()) == 0
    assert sp.expand(delayed.det()) == t**3

    # Formula (1.2), specialized to 2 by 2, gives the same coefficient.
    determinant = sp.Poly(sp.expand(delayed[0, 0] * delayed[1, 1]
                                    - delayed[0, 1] * delayed[1, 0]), t)
    assert determinant.coeff_monomial(t**3) == 1
    assert determinant.coeff_monomial(t**2) == 0


def local_ideal_examples() -> None:
    x, y = sp.symbols("x y")

    # (y, y-x^2)=(y,x^2): basis {1,x}, hence local length two.
    tangent = sp.groebner([y, y - x**2], y, x, order="lex")
    assert tangent.reduce(y)[1] == 0
    assert tangent.reduce(x**2)[1] == 0
    assert tangent.reduce(x)[1] == x
    jacobian = sp.Matrix([y, y - x**2]).jacobian([x, y]).subs({x: 0, y: 0})
    assert jacobian.rank() == 1

    # (x,x^2)=(x), so y survives to every power: the common zero set is a line.
    curve = sp.groebner([x, x**2], x, y, order="lex")
    for power in range(1, 7):
        assert curve.reduce(y**power)[1] == y**power

    eps = sp.symbols("eps", nonzero=True)
    values = [q.subs({x: eps, y: 0}) for q in (x, x**2)]
    assert values == [eps, eps**2]


def quantitative_injectivity_toy() -> None:
    # Q(x,y)=(x, y+x^2), zeta=0.  In the infinity norm on |x|<=rho,
    # ||DQ(z)-DQ(w)|| <= 2||z-w||, so B=1 and M=2.
    # The sufficient condition is 2*rho<1.
    rho = sp.Rational(1, 4)
    B = sp.Integer(1)
    M = sp.Integer(2)
    assert B * M * rho < 1

    x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2")
    q1 = sp.Matrix([x1, y1 + x1**2])
    q2 = sp.Matrix([x2, y2 + x2**2])
    difference = sp.expand(q1[1] - q2[1] - (y1 - y2))
    assert sp.factor(difference) == (x1 - x2) * (x1 + x2)
    # Therefore Q(z1)=Q(z2) first gives x1=x2, then y1=y2.
    assert sp.solve(list(q1 - q2), [x1, y1], dict=True) == [{x1: x2, y1: y2}]


def main() -> None:
    exterior_examples()
    local_ideal_examples()
    quantitative_injectivity_toy()
    print("Gate C checks passed:")
    print("  - individual leading remainders need not have nonzero exterior wedge")
    print("  - isolated length-two intersections need not be transverse")
    print("  - small simultaneous values need not give a finite local zero set")
    print("  - the quantitative inverse-function toy satisfies B*M*rho < 1")


if __name__ == "__main__":
    main()
