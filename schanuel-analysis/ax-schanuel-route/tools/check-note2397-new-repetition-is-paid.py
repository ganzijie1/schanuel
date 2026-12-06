import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")
X = sp.symbols("X")


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        answer += 1
        number //= prime
    return answer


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
    old_cells = [5]
    previous_second_largest = None
    for size in range(2, 21):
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

        factors = radial_factors(size)
        repetition = math.prod(factors) // math.lcm(*factors)
        d2 = math.prod(
            (2**difference - 1) ** (size - difference)
            for difference in range(1, size)
        )
        d3 = math.prod(
            (3**difference - 1) ** (size - difference)
            for difference in range(1, size)
        )
        assert (second_largest * d2 * d3) % repetition == 0

        if size >= 3:
            old_box = math.prod(old_cells)
            overlap = math.gcd(math.prod(factors), old_box)
            simple = 1
            for new_factor in factors:
                for old_factor in old_cells:
                    simple = math.lcm(
                        simple, math.gcd(new_factor, old_factor)
                    )
            multiplicity = overlap // simple
            old_oriented = 1
            for prime, exponent in sp.factorint(multiplicity).items():
                prime = int(prime)
                largest_new = max(
                    valuation(value, prime) for value in factors
                )
                largest_old = max(
                    valuation(value, prime) for value in old_cells
                )
                if largest_old < largest_new:
                    old_oriented *= prime ** int(exponent)
            row_arm = math.prod(
                2**size * 3**j - 1 for j in range(1, size)
            )
            column_arm = math.prod(
                2**i * 3**size - 1 for i in range(1, size)
            )
            kernel_small = math.gcd(row_arm, column_arm)
            assert (
                previous_second_largest * kernel_small
            ) % old_oriented == 0, (
                size,
                old_oriented,
                math.gcd(
                    previous_second_largest * kernel_small,
                    old_oriented,
                ),
            )

        old_cells.extend(
            [2**size * 3**j - 1 for j in range(1, size + 1)]
            + [2**i * 3**size - 1 for i in range(1, size)]
        )
        previous_second_largest = second_largest

    print("note 2397 checks passed")


if __name__ == "__main__":
    main()
