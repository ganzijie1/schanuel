#!/usr/bin/env python3
"""Exact checks for the Ferrers/Hilbert interpretation of delta_n.

This also records a negative sign cycle in the second compound of the
smallest honest polynomial matrix relevant to the proposed LGV shortcut.
"""

from itertools import combinations

import sympy as sp


def width(r: int) -> int:
    return (3*r+1)//2


def delta(n: int) -> int:
    return sum(width(r) for r in range(1, n+1))


def weighted_monomials(degree: int, shift: int):
    """Monomials x^a y^b e with deg(x,y,e)=(1,2,shift)."""
    remaining = degree-shift
    if remaining < 0:
        return []
    return [(remaining-2*b, b) for b in range(remaining//2+1)]


def hilbert_audit(limit: int = 40):
    # M=A(-1)e_1 + A(-1)e_2 + A(-2)e_3, deg x=1, deg y=2.
    layers = []
    for r in range(1, limit+1):
        basis = [(0, a, b) for a, b in weighted_monomials(r, 1)]
        basis += [(1, a, b) for a, b in weighted_monomials(r, 1)]
        basis += [(2, a, b) for a, b in weighted_monomials(r, 2)]
        assert len(basis) == width(r)
        layers.append(basis)
        assert sum(map(len, layers)) == delta(r)
    t = sp.symbols("t")
    series = (2*t+t**2)/((1-t)*(1-t**2))
    assert sp.series(series, t, 0, limit+1).removeO() == sum(
        width(r)*t**r for r in range(1, limit+1))
    return [len(layer) for layer in layers]


def honest_polynomial_matrix(n: int):
    x = sp.symbols("x")
    columns = [(a, r) for a in range(n+1) for r in range(a+1)
               if a+r <= n]
    matrix = sp.Matrix([
        [sp.expand(x**(a+r)*(x+2)**r*(x+1)**(n-a)).coeff(x, k)
         for a, r in columns]
        for k in range(2*n)
    ])
    return columns, matrix


def closed_chart_basis(n: int):
    """The decreasing-a 2n-column basis and its coefficient matrix."""
    assert n % 2 == 1
    x = sp.symbols("x")
    s = (n-1)//2
    kinds = ([(a, 0) for a in range(n+1)]
             + [(a, r) for r in range(1, s+1)
                for a in (n-r, n-r-1)])
    polynomials = [sp.expand(x**(a+r)*(x+2)**r*(x+1)**(n-a))
                   for a, r in kinds]
    matrix = sp.Matrix(2*n, 2*n,
                       lambda i, j: polynomials[j].coeff(x, i))
    return kinds, polynomials, matrix


def chart_basis_audit(limit: int = 25):
    determinants = {}
    x = sp.symbols("x")
    for n in range(1, limit+1, 2):
        s = (n-1)//2
        kinds, polynomials, matrix = closed_chart_basis(n)
        assert matrix.det() == (-1)**s
        for r in range(1, s+1):
            left = polynomials[kinds.index((n-r, r))]
            right = polynomials[kinds.index((n-r-1, r))]
            assert sp.degree(left, x) == n+2*r
            assert sp.LC(sp.Poly(left, x)) == 1
            difference = sp.Poly(right-left, x)
            assert difference.degree() == n+2*r-1
            assert difference.LC() == 1
            c = (x+1)*(x+2)
            assert sp.expand(left-x**n*c**r) == 0
            assert sp.expand(difference.as_expr()-x**(n-1)*c**r) == 0
        determinants[n] = (-1)**s
    return determinants


def compound_negative_cycle():
    """A sign-invariant negative four-cycle in the second compound."""
    columns, matrix = honest_polynomial_matrix(3)
    row_pairs = ((2, 3), (3, 4))
    kind_pairs = (((0, 0), (1, 1)), ((1, 1), (3, 0)))
    column_pairs = [tuple(columns.index(kind) for kind in kinds)
                    for kinds in kind_pairs]
    values = [[int(matrix.extract(rows, cols).det())
               for cols in column_pairs] for rows in row_pairs]
    assert values == [[13, 2], [4, -4]]
    assert sp.prod(value for row in values for value in row) == -416
    # Every independent compound-row or compound-column sign occurs twice
    # in this product, so its negative sign cannot be changed by signing.
    return row_pairs, kind_pairs, values


if __name__ == "__main__":
    layers = hilbert_audit()
    determinants = chart_basis_audit()
    rows, columns, cycle = compound_negative_cycle()
    print({"hilbert_layer_widths": layers[:12],
           "delta_12": sum(layers[:12]),
           "closed_chart_basis_determinants": determinants,
           "second_compound_negative_cycle": {
               "row_pairs": rows, "column_kind_pairs": columns,
               "entries": cycle, "product": -416}})
    print("PASS: delta is a weighted Ferrers Hilbert function, the odd chart "
          "has an explicit unimodular basis, and the natural second "
          "compound has an unsignable negative four-cycle")
