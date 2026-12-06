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


def smith_factors(size):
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
    return [abs(int(smith[i, i])) for i in range(size)]


def main():
    previous = smith_factors(2)
    previous_bottom = 1

    for size in range(3, 17):
        current = smith_factors(size)
        bottom = math.prod(current[:-2])
        bottom_step = bottom // previous_bottom

        row = math.prod(
            2**size * 3**j - 1 for j in range(1, size)
        )
        column = math.prod(
            2**i * 3**size - 1 for i in range(1, size)
        )
        corner = 2**size * 3**size - 1
        shell = row * column * corner
        kernel_small = math.gcd(row, column)
        kernel_large = shell // kernel_small

        assert kernel_small * kernel_large == shell
        assert kernel_large % kernel_small == 0

        previous_second_largest = previous[-2]
        horn_bound = previous_second_largest * kernel_small
        assert horn_bound % bottom_step == 0

        print(
            f"M={size:2d} kernel-small/M^2="
            f"{math.log(kernel_small) / size**2:.9f}"
        )
        previous = current
        previous_bottom = bottom

    print("note 2391 checks passed")


if __name__ == "__main__":
    main()
