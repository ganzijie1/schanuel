import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")
X = sp.symbols("X")


def multiplication_matrix(f, g):
    size = f.degree()
    matrix = sp.zeros(size)
    for power in range(size):
        remainder = sp.rem(sp.Poly(T**power, T) * g, f)
        for row in range(size):
            matrix[row, power] = remainder.nth(row)
    return matrix


def radial_factors(size):
    answer = []
    for i, j in (
        [(size, j) for j in range(1, size + 1)]
        + [(i, size) for i in range(1, size)]
    ):
        divisor = math.gcd(i, j)
        base = 2 ** (i // divisor) * 3 ** (j // divisor)
        answer.append(
            int(sp.cyclotomic_poly(divisor, X).subs(X, base))
        )
    return answer


def main():
    for size in range(3, 21):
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
        smith = smith_normal_form(
            multiplication_matrix(f, g), domain=ZZ
        )
        second_largest = abs(int(smith[size - 2, size - 2]))

        simple_lcm = 1
        for new_factor in radial_factors(size):
            for i in range(1, size):
                for j in range(1, size):
                    old_factor = 2**i * 3**j - 1
                    simple_lcm = math.lcm(
                        simple_lcm,
                        math.gcd(new_factor, old_factor),
                    )

        d2 = math.prod(
            (2**difference - 1) ** (size - difference)
            for difference in range(1, size)
        )
        d3 = math.prod(
            (3**difference - 1) ** (size - difference)
            for difference in range(1, size)
        )

        assert (second_largest * d2 * d3) % simple_lcm == 0
        collision_free = simple_lcm // math.gcd(simple_lcm, d2 * d3)
        assert second_largest % collision_free == 0

    print("note 2395 checks passed")


if __name__ == "__main__":
    main()
