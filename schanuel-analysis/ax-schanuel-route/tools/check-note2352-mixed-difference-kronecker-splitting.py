"""Check the Kronecker splitting of the naive mixed-difference Hadamard block."""

from fractions import Fraction

import sympy as sp


def uv(a, count):
    u = [Fraction(1), Fraction(a)]
    v = [Fraction(0), Fraction(1)]
    for n in range(1, count - 1):
        u.append((a * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((a * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def parameter(base, exponent):
    power = base**exponent
    return Fraction(power + 1, power - 1)


def axis_differences(base, level):
    values = []
    for exponent in range(1, 4):
        u, v = uv(parameter(base, exponent), level + 1)
        values.append((u[level], v[level]))
    return [
        (values[i + 1][0] - values[i][0], values[i + 1][1] - values[i][1])
        for i in range(2)
    ]


def main():
    a11, a12, a21, a22, b11, b12, b21, b22 = sp.symbols(
        "a11 a12 a21 a22 b11 b12 b21 b22"
    )
    a = sp.Matrix([[a11, a12], [a21, a22]])
    b = sp.Matrix([[b11, b12], [b21, b22]])
    block = sp.kronecker_product(a, b)
    assert sp.factor(block.det() - a.det() ** 2 * b.det() ** 2) == 0

    for level in range(2, 9):
        left = sp.Matrix(axis_differences(2, level))
        right = sp.Matrix(axis_differences(3, level))
        cell_block = sp.kronecker_product(left, right)
        assert cell_block.det() == left.det() ** 2 * right.det() ** 2

    left = sp.Matrix(axis_differences(2, 2))
    right = sp.Matrix(axis_differences(3, 2))
    assert left.det() == sp.Rational(96, 49)
    assert right.det() == sp.Rational(729, 2704)

    print("symbolic determinant = det(A)^2 det(B)^2")
    print("level-2 axis determinants:", left.det(), right.det())
    print("checked exact power-parameter blocks through coefficient level 8")
    print("PASS: naive mixed differencing separates the two axes and loses cross-resonance factors")


if __name__ == "__main__":
    main()
