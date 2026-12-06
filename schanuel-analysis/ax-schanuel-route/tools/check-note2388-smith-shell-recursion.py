import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")


def multiplication_matrix(f, g):
    size = f.degree()
    matrix = sp.zeros(size)
    for power in range(size):
        remainder = sp.rem(sp.Poly(T**power, T) * g, f)
        for row in range(size):
            matrix[row, power] = remainder.nth(row)
    return matrix


def smith_data(size):
    f = sp.Poly(
        sp.prod(T - 2**i for i in range(1, size + 1)),
        T,
        domain=ZZ,
    )
    g = sp.Poly(
        sp.prod(1 - 3**j * T for j in range(1, size + 1)),
        T,
        domain=ZZ,
    )
    smith = smith_normal_form(multiplication_matrix(f, g), domain=ZZ)
    factors = [abs(int(smith[i, i])) for i in range(size)]
    return math.prod(factors[:-2]), math.prod(factors[-2:])


def main():
    previous_bottom, previous_top = smith_data(2)
    for size in range(3, 17):
        bottom, top = smith_data(size)
        assert bottom % previous_bottom == 0
        assert top % previous_top == 0

        bottom_step = bottom // previous_bottom
        top_step = top // previous_top
        new_row = math.prod(
            2**size * 3**j - 1 for j in range(1, size + 1)
        )
        new_column = math.prod(
            2**i * 3**size - 1 for i in range(1, size)
        )
        shell = new_row * new_column

        assert shell == bottom_step * top_step
        assert shell % bottom_step == 0
        assert previous_top % bottom_step == 0
        assert math.gcd(previous_top, shell) % bottom_step == 0

        v2_boundary = math.prod(
            2**size - 2**i for i in range(1, size)
        )
        v3_boundary = math.prod(
            3**size - 3**j for j in range(1, size)
        )

        # These attractive stronger divisibilities already fail at every
        # checked size and therefore cannot be used as lemmas.
        assert (shell * v2_boundary) % bottom_step**2 != 0
        assert (shell * v3_boundary) % bottom_step**2 != 0
        assert (
            shell * v2_boundary * v3_boundary
        ) % bottom_step**2 != 0

        print(
            f"M={size:2d} log(bottom-step)/log(shell)="
            f"{math.log(bottom_step) / math.log(shell):.6f}"
        )
        previous_bottom = bottom
        previous_top = top

    print("note 2388 checks passed")


if __name__ == "__main__":
    main()
