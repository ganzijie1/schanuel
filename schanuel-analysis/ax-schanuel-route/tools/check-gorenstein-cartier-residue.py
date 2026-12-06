"""Exact checks for the primitive top-coefficient Cartier pairing."""

from itertools import product


def permutation_sign(permutation: list[int]) -> int:
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation))
        for j in range(i + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def encoded(exponents: tuple[int, ...], p: int) -> int:
    value = 0
    for exponent in exponents:
        value = p * value + exponent
    return value


def main() -> None:
    for p in (2, 3, 5, 7):
        expected_one_variable_sign = (-1) ** (p * (p - 1) // 2)
        complement = [p - 1 - exponent for exponent in range(p)]
        assert permutation_sign(complement) == expected_one_variable_sign

        for variables in range(1, 4):
            basis = list(product(range(p), repeat=variables))
            dual_permutation = [
                encoded(tuple(p - 1 - exponent for exponent in item), p)
                for item in basis
            ]
            assert sorted(dual_permutation) == list(range(p**variables))
            assert all(
                tuple(left + right for left, right in zip(item, dual))
                == (p - 1,) * variables
                for item, dual in zip(
                    basis,
                    (
                        tuple(p - 1 - exponent for exponent in item)
                        for item in basis
                    ),
                )
            )

        print(
            f"p={p}: primitive vertical pairing and tensor dual bases verified"
        )

    print("PASS: Gorenstein-Cartier residue determinant is a unit")


if __name__ == "__main__":
    main()
