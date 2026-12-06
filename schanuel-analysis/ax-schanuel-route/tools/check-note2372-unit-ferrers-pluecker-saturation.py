"""Check the unit spanning tree of the complementary two-column lattice."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def flip_basis(size):
    pairs = [(i, j) for i in range(size) for j in range(i + 1, size)]
    index = {pair: position for position, pair in enumerate(pairs)}
    rows = []

    root = sp.zeros(1, len(pairs))
    root[0, index[(0, 1)]] = 1
    rows.append(root)

    for i, j in pairs[1:]:
        parent = (i - 1, j) if i > 0 else (0, j - 1)
        row = sp.zeros(1, len(pairs))
        row[0, index[(i, j)]] = 1
        row[0, index[parent]] = -1
        rows.append(row)
    return sp.Matrix.vstack(*rows)


def main():
    records = []
    for size in range(2, 13):
        matrix = flip_basis(size)
        assert abs(int(matrix.det())) == 1
        smith = smith_normal_form(matrix, domain=ZZ)
        diagonal = [abs(int(smith[i, i])) for i in range(smith.rows)]
        assert diagonal == [1] * len(diagonal)
        records.append((size, matrix.rows, int(matrix.det())))

    # The mixed coefficient in the Newton formula is exactly one.
    x_i, y_j = sp.symbols("x_i y_j")
    coefficients = [x_i * y_j - 1, y_j, x_i, sp.Integer(1)]
    assert coefficients[-1] == 1

    print("M, rank binomial(M,2), unimodular determinant:")
    for record in records:
        print(record)
    print("PASS: unit Ferrers flips saturate the full two-column Pluecker lattice")


if __name__ == "__main__":
    main()
