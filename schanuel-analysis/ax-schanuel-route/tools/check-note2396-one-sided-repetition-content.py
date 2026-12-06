import math

import sympy as sp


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


def shell_factors(size):
    return (
        [2**size * 3**j - 1 for j in range(1, size + 1)]
        + [2**i * 3**size - 1 for i in range(1, size)]
    )


def main():
    old_cells = [
        2**i * 3**j - 1
        for i in range(1, 3)
        for j in range(1, 3)
    ]
    old_box = math.prod(old_cells)

    for size in range(3, 41):
        new_factors = radial_factors(size)
        primitive = math.prod(new_factors)
        exact_overlap = math.gcd(primitive, old_box)

        simple = 1
        for new_factor in new_factors:
            for old_factor in old_cells:
                simple = math.lcm(
                    simple, math.gcd(new_factor, old_factor)
                )
        assert exact_overlap % simple == 0
        multiplicity = exact_overlap // simple

        new_lcm = math.lcm(*new_factors)
        old_lcm = math.lcm(*old_cells)
        new_repetition = primitive // new_lcm
        old_repetition = old_box // old_lcm
        assert (
            math.lcm(new_repetition, old_repetition)
            % multiplicity
            == 0
        )

        for prime, exponent in sp.factorint(multiplicity).items():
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
            assert exponent == (
                min(total_new, total_old)
                - min(largest_new, largest_old)
            )
            if largest_new <= largest_old:
                assert exponent <= total_new - largest_new
            else:
                assert exponent <= total_old - largest_old

        old_cells.extend(shell_factors(size))
        old_box = math.prod(old_cells)

    print("note 2396 checks passed")


if __name__ == "__main__":
    main()
