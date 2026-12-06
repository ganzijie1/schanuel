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


def active_lift(new_factors, old_cells):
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
    return multiplicity // math.gcd(multiplicity, new_repetition)


def main():
    old_cells = [5]
    cumulative = {}

    for size in range(2, 51):
        new_factors = radial_factors(size)
        shell = shell_factors(size)

        if size >= 3:
            lift = active_lift(new_factors, old_cells)
            for prime, exponent in sp.factorint(lift).items():
                prime = int(prime)
                exponent = int(exponent)
                old_record = max(
                    valuation(value, prime) for value in old_cells
                )
                new_record = max(
                    valuation(value, prime) for value in shell
                )
                assert exponent <= max(new_record - old_record, 0)
                cumulative[prime] = cumulative.get(prime, 0) + exponent

        old_cells.extend(shell)

        for prime, exponent in cumulative.items():
            box_record = max(
                valuation(value, prime) for value in old_cells
            )
            assert exponent <= box_record - 1

    print("record-lift telescoping passed through M=50")
    print("note 2399 checks passed")


if __name__ == "__main__":
    main()
