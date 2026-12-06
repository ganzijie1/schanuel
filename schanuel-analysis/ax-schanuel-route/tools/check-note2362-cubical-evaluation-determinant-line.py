"""Check the one- and two-axis determinant-line cancellation of evaluation lattices."""

from fractions import Fraction

import sympy as sp


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def evaluation_zero(base, size):
    return sp.Matrix([
        [base ** (node * degree) for degree in range(size + 1)]
        for node in range(1, size + 2)
    ])


def evaluation_one(base, size):
    return sp.Matrix([
        [base ** (node * degree) for degree in range(1, size + 1)]
        for node in range(1, size + 1)
    ])


def main():
    for base in (2, 3, 5):
        for size in range(1, 8):
            v0 = evaluation_zero(base, size)
            v1 = evaluation_one(base, size)
            returns = sp.diag(*(base**degree - 1 for degree in range(1, size + 1)))
            expected = sp.zeros(size, size + 1)
            expected[:, 1:] = v1 * returns
            assert difference(size) * v0 == expected
            assert v0.det() == v1.det() * returns.det()

    for left_size, right_size in ((2, 2), (3, 2), (4, 3)):
        a0, a1 = evaluation_zero(2, left_size), evaluation_one(2, left_size)
        b0, b1 = evaluation_zero(3, right_size), evaluation_one(3, right_size)
        # Determinants of tensor evaluations, using det(A tensor B).
        det00 = a0.det() ** b0.rows * b0.det() ** a0.rows
        det11 = a1.det() ** b1.rows * b1.det() ** a1.rows
        det10 = a1.det() ** b0.rows * b0.det() ** a1.rows
        det01 = a0.det() ** b1.rows * b1.det() ** a0.rows
        alternating = Fraction(int(det00 * det11), int(det10 * det01))
        boundary = Fraction(
            math_product(2**k - 1 for k in range(1, left_size + 1))
            * math_product(3**k - 1 for k in range(1, right_size + 1)),
            1,
        )
        assert alternating == boundary

    print("one-axis commuting evaluation square checked through size 7")
    print("two-axis alternating determinant line checked on three rectangles")
    print("PASS: all bulk tensor Vandermonde factors cancel, leaving only axis return products")


def math_product(values):
    result = 1
    for value in values:
        result *= value
    return result


if __name__ == "__main__":
    main()
