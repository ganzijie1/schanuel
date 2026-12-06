"""Exact first divided-Kummer audit for Note 858."""

from math import comb


def primes(limit: int):
    for n in range(2, limit + 1):
        if all(n % d for d in range(2, int(n**0.5) + 1)):
            yield n


def main() -> None:
    for p in primes(97):
        coefficients = [comb(p, k) // p for k in range(1, p)]
        assert all(comb(p, k) % p == 0 for k in range(1, p))
        assert coefficients[0] == 1
        assert coefficients[-1] == 1

        for k, coefficient in enumerate(coefficients, start=1):
            expected = ((-1) ** (k - 1) * pow(k, -1, p)) % p
            assert coefficient % p == expected

    print("first divided Kummer polynomial is unitriangular: passed")


if __name__ == "__main__":
    main()
