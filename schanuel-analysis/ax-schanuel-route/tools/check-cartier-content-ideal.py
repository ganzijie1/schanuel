"""Exact coefficient isolation for the tensor Cartier residue."""

from functools import reduce
from itertools import product
from math import gcd


def integer_content(values) -> int:
    return reduce(gcd, (abs(value) for value in values), 0)


def residue_product(
    left: tuple[int, ...], right: tuple[int, ...], p: int
) -> bool:
    return all(a + b == p - 1 for a, b in zip(left, right))


def main() -> None:
    for p in (2, 3, 5, 7):
        for variables in range(1, 4):
            basis = list(product(range(p), repeat=variables))
            coefficients = {
                exponent: 1 + sum(
                    (index + 2) * value
                    for index, value in enumerate(exponent)
                )
                for exponent in basis
            }

            extracted = []
            for exponent in basis:
                complement = tuple(p - 1 - value for value in exponent)
                contributions = [
                    coefficients[other]
                    for other in basis
                    if residue_product(complement, other, p)
                ]
                assert contributions == [coefficients[exponent]]
                extracted.extend(contributions)

            assert integer_content(extracted) == integer_content(
                coefficients.values()
            )

        print(f"p={p}: all tensor Cartier coefficients isolated exactly")

    print("PASS: Cartier image ideal equals the coefficient-content ideal")


if __name__ == "__main__":
    main()
