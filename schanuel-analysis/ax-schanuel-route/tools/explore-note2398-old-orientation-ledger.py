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


def radial_factors(size):
    answer = []
    for i, j in (
        [(size, j) for j in range(1, size + 1)]
        + [(i, size) for i in range(1, size)]
    ):
        divisor = math.gcd(i, j)
        base = 2 ** (i // divisor) * 3 ** (j // divisor)
        value = int(sp.cyclotomic_poly(divisor, X).subs(X, base))
        answer.append((i, j, value))
    return answer


def multiplication_matrix(f, g):
    size = f.degree()
    matrix = sp.zeros(size)
    for power in range(size):
        remainder = sp.rem(sp.Poly(T**power, T) * g, f)
        for row in range(size):
            matrix[row, power] = remainder.nth(row)
    return matrix


def second_smith(size):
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
    return abs(int(smith[size - 2, size - 2]))


def main(limit=20):
    old_cells = [(1, 1, 5)]
    previous_second = None

    for size in range(2, limit + 1):
        current_second = second_smith(size)
        new = radial_factors(size)

        if size >= 3:
            primitive = math.prod(value for _, _, value in new)
            old_box = math.prod(value for _, _, value in old_cells)
            overlap = math.gcd(primitive, old_box)
            simple = 1
            for _, _, new_value in new:
                for _, _, old_value in old_cells:
                    simple = math.lcm(
                        simple, math.gcd(new_value, old_value)
                    )
            multiplicity = overlap // simple

            row_arm = math.prod(
                2**size * 3**j - 1 for j in range(1, size)
            )
            column_arm = math.prod(
                2**i * 3**size - 1 for i in range(1, size)
            )

            for prime, exponent in sp.factorint(multiplicity).items():
                prime = int(prime)
                exponent = int(exponent)
                new_values = [
                    valuation(value, prime) for _, _, value in new
                ]
                old_values = [
                    valuation(value, prime)
                    for _, _, value in old_cells
                ]
                total_new = sum(new_values)
                total_old = sum(old_values)
                largest_new = max(new_values)
                largest_old = max(old_values)
                if largest_old >= largest_new:
                    continue

                row_radial = sum(
                    valuation(value, prime)
                    for i, _, value in new
                    if i == size
                )
                column_radial = sum(
                    valuation(value, prime)
                    for i, _, value in new
                    if i < size
                )
                kernel = min(
                    valuation(row_arm, prime),
                    valuation(column_arm, prime),
                )
                old_second = valuation(previous_second, prime)
                print(
                    f"M={size:2d} p={prime:4d} r={exponent:2d} "
                    f"A={total_new:2d} B={total_old:3d} "
                    f"u={largest_new:2d} v={largest_old:2d} "
                    f"rad=({row_radial},{column_radial}) "
                    f"dold={old_second:2d} k1={kernel:2d} "
                    f"slack={old_second + kernel - exponent:2d}"
                )

        old_cells.extend(
            [(size, j, 2**size * 3**j - 1) for j in range(1, size + 1)]
            + [(i, size, 2**i * 3**size - 1) for i in range(1, size)]
        )
        previous_second = current_second


if __name__ == "__main__":
    main()
