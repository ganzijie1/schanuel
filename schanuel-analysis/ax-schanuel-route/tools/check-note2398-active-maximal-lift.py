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
        answer.append(
            int(sp.cyclotomic_poly(divisor, X).subs(X, base))
        )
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


def shell_factors(size):
    return (
        [2**size * 3**j - 1 for j in range(1, size + 1)]
        + [2**i * 3**size - 1 for i in range(1, size)]
    )


def packets(size, new_factors, old_cells):
    primitive = math.prod(new_factors)
    old_box = math.prod(old_cells)
    overlap = math.gcd(primitive, old_box)
    simple = 1
    for new_factor in new_factors:
        for old_factor in old_cells:
            simple = math.lcm(
                simple, math.gcd(new_factor, old_factor)
            )
    multiplicity = overlap // simple
    new_repetition = primitive // math.lcm(*new_factors)
    active_lift = multiplicity // math.gcd(
        multiplicity, new_repetition
    )
    return multiplicity, new_repetition, active_lift


def main():
    old_cells = [5]
    largest = (0.0, None, None)

    for size in range(2, 51):
        new_factors = radial_factors(size)
        if size >= 3:
            multiplicity, new_repetition, active_lift = packets(
                size, new_factors, old_cells
            )
            assert (new_repetition * active_lift) % multiplicity == 0

            for prime, exponent in sp.factorint(active_lift).items():
                prime = int(prime)
                exponent = int(exponent)
                new_values = [
                    valuation(value, prime) for value in new_factors
                ]
                old_values = [
                    valuation(value, prime) for value in old_cells
                ]
                total_new = sum(new_values)
                total_old = sum(old_values)
                largest_new = max(new_values)
                largest_old = max(old_values)
                expected = max(
                    0,
                    largest_new
                    - largest_old
                    - max(total_new - total_old, 0),
                )
                assert exponent == expected
                assert exponent <= largest_new - 1

            normalized = math.log(active_lift) / size**2
            if normalized > largest[0]:
                largest = (normalized, size, active_lift)

        old_cells.extend(shell_factors(size))

    assert largest[1:] == (6, 49)

    size = 22
    new_factors = radial_factors(size)
    old_cells = [
        2**i * 3**j - 1
        for i in range(1, size)
        for j in range(1, size)
    ]
    multiplicity, new_repetition, active_lift = packets(
        size, new_factors, old_cells
    )
    old_oriented = 1
    for prime, exponent in sp.factorint(multiplicity).items():
        prime = int(prime)
        if max(valuation(value, prime) for value in new_factors) > max(
            valuation(value, prime) for value in old_cells
        ):
            old_oriented *= prime ** int(exponent)

    row_arm = math.prod(
        2**size * 3**j - 1 for j in range(1, size)
    )
    column_arm = math.prod(
        2**i * 3**size - 1 for i in range(1, size)
    )
    kernel_small = math.gcd(row_arm, column_arm)
    old_second = second_smith(size - 1)

    assert sp.factorint(old_oriented) == {11: 9, 19: 2}
    assert sp.factorint(active_lift) == {11: 1, 19: 1}
    covered = math.gcd(
        old_oriented, old_second * kernel_small
    )
    assert old_oriented // covered == 11**2
    assert old_second % active_lift == 0

    print("largest active lift: M=6, Z=7^2")
    print("first one-step old-packet counterexample: M=22, missing 11^2")
    print("note 2398 checks passed")


if __name__ == "__main__":
    main()
