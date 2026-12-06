"""Mixed divided coefficient audit for Note 863."""

from math import comb


def primes(limit: int):
    for value in range(2, limit + 1):
        if all(value % divisor for divisor in range(2, int(value**0.5) + 1)):
            yield value


def main() -> None:
    for p in primes(97):
        airy_hasse_coefficient = 1
        for k in range(1, p):
            normalized_kummer = comb(p, k) // p
            assert normalized_kummer % p != 0
            mixed = airy_hasse_coefficient * normalized_kummer
            assert mixed % p != 0

        assert comb(p, p) == 1

    print("product Airy-Kummer mixed divided page is unit: passed")


if __name__ == "__main__":
    main()
