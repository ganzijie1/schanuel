#!/usr/bin/env python3
"""Symbolic regression checks for Note 507.

Ordinary differential prolongations are monic in the next y derivative.
Integral Hasse--Schmidt equations are different at small primes, but remain
homogeneous under simultaneous scaling of every y coefficient and admit the
zero-positive-jet section for arbitrary x_0 and invertible y_0.
"""

import sympy as sp


ORDER = 8


def ordinary_prolongations():
    x = sp.symbols(f"x0:{ORDER + 1}")
    y = sp.symbols(f"y0:{ORDER + 1}")
    solved = {y[0]: y[0]}
    equations = []
    for r in range(ORDER):
        rhs = sum(sp.binomial(r, a) * y[a] * x[r - a + 1]
                  for a in range(r + 1))
        equation = sp.expand(y[r + 1] - rhs)
        assert sp.Poly(equation, y[r + 1]).LC() == 1
        equations.append(equation)
        solved[y[r + 1]] = sp.expand(rhs.subs(solved, simultaneous=True))

    # Recursive substitution eliminates every equation identically.
    for equation in equations:
        assert sp.expand(equation.subs(solved, simultaneous=True)) == 0
    return x, y, equations, solved


def hasse_schmidt_equations():
    x = sp.symbols(f"X0:{ORDER + 1}")
    y = sp.symbols(f"Y0:{ORDER + 1}")
    u = sp.symbols("u")
    equations = []
    zero_section = {x[j]: 0 for j in range(1, ORDER + 1)}
    zero_section.update({y[j]: 0 for j in range(1, ORDER + 1)})
    scaling = {entry: u * entry for entry in y}

    for r in range(ORDER):
        equation = (r + 1) * y[r + 1] - sum(
            (a + 1) * x[a + 1] * y[r - a] for a in range(r + 1)
        )
        equation = sp.expand(equation)
        equations.append(equation)
        assert sp.expand(equation.subs(scaling, simultaneous=True) - u * equation) == 0
        assert sp.expand(equation.subs(zero_section, simultaneous=True)) == 0

    # The leading coefficients expose the non-unimodular small-prime issue.
    assert [sp.Poly(equations[r], y[r + 1]).LC() for r in range(ORDER)] == list(
        range(1, ORDER + 1)
    )
    return equations


def main():
    _, _, ordinary, solved = ordinary_prolongations()
    hasse = hasse_schmidt_equations()
    print(f"ordinary equations checked: {len(ordinary)}")
    print(f"eliminated y derivatives: {len(solved) - 1}")
    print(f"Hasse--Schmidt equations checked: {len(hasse)}")
    print("G_m homogeneity and the arbitrary zero-jet section are exact.")


if __name__ == "__main__":
    main()
