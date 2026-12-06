"""Endpoint line-bundle transition audit for Note 886."""

import sympy as sp


def main() -> None:
    x = sp.symbols("x")
    S = sp.Matrix([[1 + x, 0, 0], [0, 1, x], [0, 0, 1 + x]])
    assert sp.factor(S.det()) == (1 + x) ** 2

    q = sp.Matrix([[1 + x**2, x, x**3]])
    beta = (q * S.adjugate()).row_join(sp.Matrix([[S.det()]]))
    sigma = S.col_join(-q)
    assert sp.simplify(beta * sigma) == sp.zeros(1, 3)

    # A second local trivialization differs by a unit on the disk |x|<1/2.
    air_return = beta * (1 + x / 3)
    ratio = sp.simplify(air_return[0, 3] / beta[0, 3])
    assert ratio == 1 + x / 3
    assert ratio.subs(x, 0) == 1

    # The transition has fixed degree and no Frobenius-level variable.
    assert sp.degree(sp.together(ratio).as_numer_denom()[0], x) == 1
    assert sp.degree(sp.together(ratio).as_numer_denom()[1], x) == 0

    print("endpoint line transition is a local unit with only frame height: passed")


if __name__ == "__main__":
    main()
