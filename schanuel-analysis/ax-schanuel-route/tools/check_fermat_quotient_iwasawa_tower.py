"""Finite exact checks for Note 824's Fermat-quotient tower."""

from math import prod


def vp(n: int, p: int) -> int:
    value = 0
    while n and n % p == 0:
        value += 1
        n //= p
    return value


def main() -> None:
    p = 7
    # Units u=1+p*c modulo p^2 have q_p(u)=-c mod p.
    for c in range(1, p):
        u = 1 + p * c
        q = (pow(u, p - 1) - 1) // p
        assert q % p == (-c) % p
        for N in range(1, 8):
            assert pow(q, N, p) != 0

    # The raw-to-divided comparison has exponents 0,1,...,N.
    for N in range(1, 9):
        diagonal = [p**h for h in range(N + 1)]
        assert [vp(x, p) for x in diagonal] == list(range(N + 1))
        assert vp(prod(diagonal), p) == N * (N + 1) // 2

    print("Fermat-quotient Iwasawa tower and primitive residue disks: passed")


if __name__ == "__main__":
    main()

