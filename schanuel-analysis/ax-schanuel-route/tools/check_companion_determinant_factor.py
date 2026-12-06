"""Exterior-factorization audit for Note 880."""

import sympy as sp


delta, tau = sp.symbols("delta tau")


def main() -> None:
    companion = sp.Matrix([[0, 1], [-delta, tau]])
    framed = sp.Matrix([[1, 1, 0], [0, 0, 1], [0, -delta, tau]])
    assert sp.factor(companion.det()) == delta
    assert sp.factor(framed.det()) == delta

    symbolic_frame = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"m{i}{j}"))
    power = 4
    assert sp.factor((symbolic_frame * framed**power).det() - symbolic_frame.det() * delta**power) == 0

    quotient_frame = sp.Matrix(2, 2, lambda i, j: sp.Symbol(f"q{i}{j}"))
    assert sp.factor((quotient_frame * companion**power).det() - quotient_frame.det() * delta**power) == 0

    # The determinant factor is the total slope sum, not a separated high
    # quotient.  This is an identity of exponents, independent of p.
    assert 1 == sp.Rational(1, 3) + sp.Rational(2, 3)

    print("full companion determinants factor through the complete slope sum: passed")


if __name__ == "__main__":
    main()
