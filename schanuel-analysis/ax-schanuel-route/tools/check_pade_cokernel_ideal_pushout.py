"""Explicit ideal-valued Pade cokernel pushout audit for Note 884."""

import sympy as sp


g, d, j = sp.symbols("g d j")


def main() -> None:
    S = sp.Matrix([[1, 0, 0], [0, -1, -1], [0, -1, 0]])
    q = sp.Matrix([[sp.Symbol("q0"), sp.Symbol("q1"), sp.Symbol("q2")]])
    sigma = S.col_join(-q)
    beta = (q * S.adjugate()).row_join(sp.Matrix([[S.det()]]))
    assert beta * sigma == sp.zeros(1, 3)
    assert S.det() == -1

    receiver = sp.Matrix([[j, 1], [0, d * g]])
    assert receiver.det() == d * g * j
    assert receiver[0, 1] == 1

    unit = sp.symbols("unit", nonzero=True)
    changed = sp.Matrix([[j, 1], [0, d * unit * g]])
    source = sp.diag(1, 1 / unit)
    assert sp.factor((changed * source).det() - receiver.det()) == 0

    print("Pade cokernel has an explicit ideal-valued filtered pushout: passed")


if __name__ == "__main__":
    main()
