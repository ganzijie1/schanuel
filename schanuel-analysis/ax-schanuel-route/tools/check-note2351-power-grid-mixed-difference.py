"""Exact rank, Smith, and target checks for the power-grid mixed difference."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def main():
    c = sp.symbols("c")
    for size in range(1, 8):
        delta = difference(size)
        mixed = sp.kronecker_product(delta, delta)
        assert mixed.shape == (size**2, (size + 1) ** 2)
        assert mixed.rank() == size**2
        assert (size + 1) ** 2 - mixed.rank() == 2 * size + 1

        smith = smith_normal_form(mixed, domain=ZZ)
        diagonal = [smith[i, i] for i in range(min(smith.shape)) if smith[i, i]]
        assert all(abs(value) == 1 for value in diagonal)
        assert len(diagonal) == size**2

        target = sp.Matrix([
            i * j * c
            for i in range(size + 1)
            for j in range(size + 1)
        ])
        image = mixed * target
        assert image == sp.ones(size**2, 1) * c

        # Every row-plus-column function lies in the kernel.
        row_parameters = list(range(size + 1))
        column_parameters = [2 * j + 1 for j in range(size + 1)]
        boundary_mode = sp.Matrix([
            row_parameters[i] + column_parameters[j]
            for i in range(size + 1)
            for j in range(size + 1)
        ])
        assert mixed * boundary_mode == sp.zeros(size**2, 1)

    print("checked sizes M=1,...,7")
    print("rank(D_M)=M^2; kernel dimension=2M+1; all nonzero Smith invariants are units")
    print("D_M(i*j*c) is the constant M-by-M array c")
    print("PASS: the mixed-difference quotient contracts positive area and retains only axis modes")


if __name__ == "__main__":
    main()
