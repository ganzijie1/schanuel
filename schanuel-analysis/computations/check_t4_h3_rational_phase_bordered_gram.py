"""Exact fixed-denominator formula for the marked corner phase."""

from __future__ import annotations

from math import factorial, prod

import sympy as sp


z = sp.symbols("z")


def jet_row(s: int, h: int) -> sp.Matrix:
    return sp.Matrix([[
        0 if h < r else factorial(h) // factorial(h - r) * j ** (h - r)
        for j in range(s)
        for r in range(s)
    ]])


def principal_vector(s: int, rational) -> sp.Matrix:
    """Map sum a_(j,m)/(z-j)^m to coordinates a_(j,m)/(m-1)!."""
    entries = []
    for j in range(s):
        regularized = sp.cancel((z - j) ** s * rational)
        for r in range(s):
            # Coordinate r uses pole order m=r+1.  Extract its coefficient.
            order = s - r - 1
            a = sp.diff(regularized, z, order).subs(z, j) / factorial(order)
            entries.append(sp.cancel(a / factorial(r)))
    return sp.Matrix(entries)


def data(s: int):
    size = s * s
    order = size // 2
    low_dimension = size - order
    Q = sp.prod((z - j) ** s for j in range(s))

    # Full Hermite evaluation at the adjacent point s.
    D = sp.cancel((Q - Q.subs(z, s)) / ((z - s) * Q))
    d = principal_vector(s, D)

    # Unit vector at the marked highest derivative at node s-1.
    E = sp.factorial(s - 1) / (z - (s - 1)) ** s
    e = principal_vector(s, E)

    basis = sp.Matrix.hstack(*[
        principal_vector(s, z**k / Q) for k in range(low_dimension)
    ])
    gram = basis.T * basis
    projection = basis * gram.inv() * basis.T
    xi = projection * e
    residual = e - xi

    A = sp.Matrix.vstack(*[jet_row(s, h) for h in range(order)])
    b = sp.Matrix([s**h for h in range(order)])
    row_projection = A.T * (A * A.T).inv() * A
    w_direct = sp.cancel((e.T * A.T * (A * A.T).inv() * b)[0])
    w_rational = sp.cancel((d.T * residual)[0])

    u = basis.T * e
    v = basis.T * d
    beta = (d.T * e)[0]
    bordered = gram.row_join(u).col_join(v.T.row_join(sp.Matrix([[beta]])))
    w_bordered = sp.cancel(bordered.det() / gram.det())

    return {
        "Q": Q,
        "D": D,
        "E": E,
        "d": d,
        "e": e,
        "basis": basis,
        "gram": gram,
        "u": u,
        "v": v,
        "beta": beta,
        "xi": xi,
        "residual": residual,
        "A": A,
        "b": b,
        "row_projection": row_projection,
        "w_direct": w_direct,
        "w_rational": w_rational,
        "w_bordered": w_bordered,
    }


def check() -> None:
    # The bordered symbolic determinant grows quickly; s<=4 already checks
    # every indexing convention and the nontrivial half-degree projection.
    for s in range(2, 5):
        item = data(s)
        size = s * s
        A_full = sp.Matrix.vstack(*[jet_row(s, h) for h in range(size)])
        b_full = sp.Matrix([s**h for h in range(size)])

        assert A_full * item["d"] == b_full
        assert item["e"] == sp.eye(size)[:, -1]
        assert item["A"] * item["basis"] == sp.zeros(item["A"].rows, item["basis"].cols)
        assert item["xi"] == (sp.eye(size) - item["row_projection"]) * item["e"]
        assert item["residual"] == item["row_projection"] * item["e"]
        assert item["w_direct"] == item["w_rational"] == item["w_bordered"]

        expected_u = sp.Matrix([
            sp.Rational((s - 1) ** k, factorial(s - 1) ** (s + 1))
            for k in range(size - size // 2)
        ])
        assert item["u"] == expected_u
        assert item["beta"] == sp.Rational(s**s, factorial(s - 1))

    print("PASS: fixed-denominator marked phase and bordered-Gram identity")


if __name__ == "__main__":
    check()
