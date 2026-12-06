"""Check exact contraction of the weighted mixed-difference saddle cone."""

import sympy as sp


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def kernel_basis(size):
    vertex_count = (size + 1) ** 2
    columns = []
    for row in range(size + 1):
        columns.append([1 if index // (size + 1) == row else 0 for index in range(vertex_count)])
    for column in range(1, size + 1):
        columns.append([1 if index % (size + 1) == column else 0 for index in range(vertex_count)])
    return sp.Matrix(vertex_count, 2 * size + 1, lambda i, j: columns[j][i])


def main():
    records = []
    for size in range(1, 7):
        delta = difference(size)
        mixed = sp.kronecker_product(delta, delta)
        kernel = kernel_basis(size)
        assert mixed * kernel == sp.zeros(size**2, 2 * size + 1)
        assert kernel.rank() == 2 * size + 1
        assert (kernel.T * kernel).det() == (mixed * mixed.T).det()

        weights = [
            2**(i + 1) * 3**(j + 1) - 1
            for i in range(size + 1) for j in range(size + 1)
        ]
        diagonal = sp.diag(*weights)
        boundary = kernel.T * diagonal * kernel
        saddle = diagonal.row_join(mixed.T).col_join(
            mixed.row_join(sp.zeros(size**2))
        )
        assert saddle.det(method="domain-ge") == (-1) ** (size**2) * boundary.det(method="domain-ge")
        records.append((size, saddle.rows, boundary.rows, len(str(abs(int(boundary.det()))))))

    print("M, saddle size, boundary size, decimal digits of determinant")
    for record in records:
        print(*record)
    print("PASS: the full-area saddle cone contracts exactly to the row-plus-column boundary pairing")


if __name__ == "__main__":
    main()
