#!/usr/bin/env python3
"""Check the local first-Bockstein endpoint formula and observability minors.

On the length-m local block K=k+N, N^m=0, with p>D and m<=D+1,
the excess derivative is N.  Hence

    C=((K^p-K)+N)/p=((k+N)^p-k)/p.

The possible N^p term is zero because m<=p.  This script checks the
integral coefficients, their reductions modulo p, and the anti-triangular
Krylov minors furnished by every nonzero residue k.
"""

from __future__ import annotations

from argparse import ArgumentParser
from math import comb, isqrt


def primes_through(bound: int) -> list[int]:
    sieve = bytearray(b"\x01") * (bound + 1)
    if bound >= 0:
        sieve[0] = 0
    if bound >= 1:
        sieve[1] = 0
    for q in range(2, isqrt(bound) + 1):
        if sieve[q]:
            sieve[q * q:bound + 1:q] = b"\x00" * (((bound - q * q) // q) + 1)
    return [q for q in range(2, bound + 1) if sieve[q]]


def local_coefficients(k: int, m: int, p: int) -> list[int]:
    """Coefficients of C_k(N), modulo p, through N^(m-1)."""
    answer = [((pow(k, p) - k) // p) % p]
    for j in range(1, m):
        numerator = comb(p, j) * pow(k, p - j)
        assert numerator % p == 0
        answer.append((numerator // p) % p)
    return answer


def krylov_tail_minor(coefficients: list[int], ell: int) -> list[list[int]]:
    """Rows C N^r on the last ell states of a length-m Jordan block."""
    m = len(coefficients)
    first_column = m - ell
    return [
        [coefficients[i + r] if i + r < m else 0
         for i in range(first_column, m)]
        for r in range(ell)
    ]


def audit(through_D: int, prime_bound: int) -> None:
    cases = 0
    for D in range(1, through_D + 1):
        for p in primes_through(prime_bound):
            if p <= D:
                continue
            for m in range(1, D + 2):
                assert m <= p
                for k in range(p):
                    coefficients = local_coefficients(k, m, p)
                    for j in range(1, m):
                        expected = ((-1) ** (j - 1) * pow(j, -1, p)
                                    * pow(k, p - j, p)) % p
                        assert coefficients[j] == expected
                        assert (coefficients[j] != 0) == (k != 0)
                    if k != 0 and m > 1:
                        endpoint = coefficients[m - 1]
                        assert endpoint != 0
                        for ell in range(1, m + 1):
                            minor = krylov_tail_minor(coefficients, ell)
                            # Entries beyond the anti-diagonal vanish, while
                            # every anti-diagonal entry is the endpoint unit.
                            for row in range(ell):
                                for column in range(ell):
                                    if row + column == ell - 1:
                                        assert minor[row][column] == endpoint
                                    elif row + column >= ell:
                                        assert minor[row][column] == 0
                    if k == 0:
                        assert not any(coefficients)
                    cases += 1
    print(
        "PASS: local C coefficients and all nonzero-node Jordan-tail minors",
        f"({cases} local blocks, D<={through_D}, p<={prime_bound})",
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=20)
    parser.add_argument("--prime-bound", type=int, default=47)
    args = parser.parse_args()
    audit(args.through_D, args.prime_bound)


if __name__ == "__main__":
    main()
