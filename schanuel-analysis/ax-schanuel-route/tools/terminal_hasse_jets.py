"""Finite Jacobian/Hasse-jet diagnostics for a terminal exponential fibre.

This is a local algebra checker, not a Schanuel prover.  It takes polynomial
relations in X,Y over a rational function field and imposes the exponential
arc X=c+u(t), Y=gamma*exp(u(t)).  Vanishing of coefficients through order N
is the finite Hasse-jet system used in Note 687.
"""

from __future__ import annotations

import sympy as sp


def exponential_arc_jet(relations, c, gamma, order):
    """Return coefficient equations for an arc through (c,gamma).

    The arc is parameterized by
        X(t)=c + sum_{j=1}^N u_j t^j,
        Y(t)=gamma*exp(sum u_j t^j).
    A nonzero solution of the coefficient equations is a formal compatible
    deformation.  The returned equations are exact SymPy expressions.
    """
    X, Y, t = sp.symbols("X Y t")
    coeffs = sp.symbols("u1:%d" % (order + 1))
    u = sum(coeffs[j - 1] * t**j for j in range(1, order + 1))
    x_arc = c + u
    y_arc = gamma * sp.exp(u)
    equations = []
    for f in relations:
        series = sp.series(f.subs({X: x_arc, Y: y_arc}), t, 0, order + 1)
        poly = sp.expand(series.removeO())
        equations.append([sp.expand(poly).coeff(t, j) for j in range(order + 1)])
    return X, Y, coeffs, equations


def first_order_matrix(relations, c, gamma):
    """Return the Jacobian rows together with the exponential tangent row."""
    X, Y = sp.symbols("X Y")
    rows = []
    for f in relations:
        rows.append((sp.diff(f, X).subs({X: c, Y: gamma}),
                     sp.diff(f, Y).subs({X: c, Y: gamma})))
    # The graph tangent constraint is v-gamma*u=0.
    rows.append((-gamma, 1))
    return sp.Matrix(rows)


if __name__ == "__main__":
    X, Y = sp.symbols("X Y")
    # A smooth graph relation: the first-order system detects the branch.
    smooth = [Y - 2 * X]
    print("smooth Jacobian rank:", first_order_matrix(smooth, 1, 2).rank())
    # A zero-dimensional relation fibre: all first-order graph directions die.
    isolated = [X - 1, Y - 2]
    print("isolated Jacobian rank:", first_order_matrix(isolated, 1, 2).rank())
    print("isolated order-2 equations:", exponential_arc_jet(isolated, 1, 2, 2)[-1])
