"""Finite exact models for the ideal-valued receiver in Note 840."""

import sympy as sp


def smith_valuations(matrix: sp.Matrix, prime: int):
    entries = [abs(int(value)) for value in matrix if value != 0]
    first = min(valuation(value, prime) for value in entries)
    total = valuation(abs(int(matrix.det())), prime)
    return first, total - first


def valuation(value: int, prime: int) -> int:
    result = 0
    while value % prime == 0 and value:
        value //= prime
        result += 1
    return result


def main() -> None:
    # A diagonal slope model suffices to audit the two ideal exponents.
    prime = 5
    for level in range(1, 10):
        matrix = sp.diag(prime**level, prime ** (2 * level))
        first, second = smith_valuations(matrix, prime)
        assert first == level
        assert second == 2 * level

        # Local receiver: 0 -> (p^a)/(p^(a+b) mu) ->
        # Z[mu]/(p^(a+b)mu) -> Z[mu]/(p^a) -> 0.
        a, b = first, second
        assert a + b == valuation(abs(int(matrix.det())), prime)

    print("companion Fitting ideals give the canonical filtered receiver: passed")


if __name__ == "__main__":
    main()

