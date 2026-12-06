import math

import sympy as sp


X = sp.symbols("X")


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        answer += 1
        number //= prime
    return answer


def primitive_factors(size):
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


def shell(size):
    return math.prod(
        2**size * 3**j - 1 for j in range(1, size + 1)
    ) * math.prod(
        2**i * 3**size - 1 for i in range(1, size)
    )


def main():
    old_shells = [shell(1)]
    old_box = shell(1)
    first_three_source_failure = None

    for size in range(2, 101):
        factors = primitive_factors(size)
        primitive = math.prod(value for _, _, value in factors)

        if size >= 3:
            layer_lcm = 1
            for old_shell in old_shells:
                layer_lcm = math.lcm(
                    layer_lcm, math.gcd(primitive, old_shell)
                )
            residual = math.gcd(primitive, old_box) // layer_lcm

            row = math.prod(
                2**size * 3**j - 1 for j in range(1, size)
            )
            column = math.prod(
                2**i * 3**size - 1 for i in range(1, size)
            )
            kernel_small = math.gcd(row, column)
            v2 = math.prod(
                2**size - 2**i for i in range(1, size)
            )
            v3 = math.prod(
                3**size - 3**j for j in range(1, size)
            )
            three_source = kernel_small * v2 * v3

            uncovered = residual // math.gcd(residual, three_source)
            if uncovered > 1 and first_three_source_failure is None:
                first_three_source_failure = size

            for prime, exponent in sp.factorint(uncovered).items():
                prime = int(prime)
                exponent = int(exponent)
                powerful_exponent = sum(
                    max(valuation(value, prime) - 1, 0)
                    for _, _, value in factors
                )
                assert exponent <= powerful_exponent

        new_shell = shell(size)
        old_shells.append(new_shell)
        old_box *= new_shell

    assert first_three_source_failure == 92
    print("first three-source failure: M=92")
    print("four-source multiplicity bound passed through M=100")
    print("note 2393 checks passed")


if __name__ == "__main__":
    main()
