import itertools
import math
import random

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")


def companion_matrix(coefficients):
    """The reversed-basis companion convention used in Note 2380."""
    degree = len(coefficients) - 1
    assert coefficients[-1] == 1
    matrix = sp.zeros(degree)
    for column in range(degree):
        matrix[0, column] = -coefficients[degree - 1 - column]
    for row in range(1, degree):
        matrix[row, row - 1] = 1
    return matrix


def determinantal_divisor(matrix, order, row_subset=None):
    rows = list(itertools.combinations(range(matrix.rows), order))
    if row_subset is not None:
        rows = [tuple(row_subset)]
    answer = 0
    for chosen_rows in rows:
        for chosen_columns in itertools.combinations(range(matrix.cols), order):
            minor = abs(int(matrix.extract(chosen_rows, chosen_columns).det()))
            answer = math.gcd(answer, minor)
    return answer


def reduced_matrix(size):
    f = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=ZZ)
    g = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=ZZ)
    matrix = sp.zeros(size)
    for k in range(size):
        remainder = sp.rem(sp.Poly(T**k, T) * g, f)
        for i in range(size):
            matrix[i, k] = remainder.nth(i)
    return matrix


def main():
    random.seed(2380)

    # Random companion-ring tests of (2380.3).
    for degree in range(2, 8):
        for _ in range(30):
            f = [random.randint(-7, 7) for _ in range(degree)] + [1]
            c = companion_matrix(f)
            q = [random.randint(-9, 9) for _ in range(degree)]
            b = sp.zeros(degree)
            power = sp.eye(degree)
            for coefficient in q:
                b += coefficient * power
                power *= c
            full = determinantal_divisor(b, 2)
            last_two = determinantal_divisor(b, 2, [degree - 2, degree - 1])
            assert full == last_two

    # Exact resonance identity (2380.6) in the accessible exact range.
    for size in range(3, 9):
        ascending_basis_matrix = reduced_matrix(size)
        reversal = sp.zeros(size)
        for i in range(size):
            reversal[i, size - 1 - i] = 1
        # Convert the column/ascending-basis multiplication matrix to the
        # reversed-basis companion convention of the note.
        a = reversal * ascending_basis_matrix.T * reversal
        resultant = abs(int(a.det()))
        adjugate = a.adjugate()
        row_gcd = determinantal_divisor(
            adjugate, 2, [size - 2, size - 1]
        )
        assert row_gcd % resultant == 0

        smith = smith_normal_form(a, domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(size)]
        bottom = math.prod(factors[:-2])
        assert row_gcd // resultant == bottom

    print("note 2380 checks passed")


if __name__ == "__main__":
    main()
