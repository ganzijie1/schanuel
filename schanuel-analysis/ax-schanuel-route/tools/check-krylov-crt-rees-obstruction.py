#!/usr/bin/env python3
"""Exact CRT and height audit for synchronized Krylov Rees states (Note 1516)."""

from __future__ import annotations

from math import prod


def primes_upto(n: int) -> list[int]:
    return [p for p in range(2, n + 1)
            if all(p % q for q in range(2, int(p**0.5) + 1))]


def balanced(a: int, modulus: int) -> int:
    a %= modulus
    return a - modulus if 2 * a > modulus else a


def crt_idempotents(primes: list[int]) -> tuple[int, dict[int, int]]:
    modulus = prod(primes)
    ids = {}
    for p in primes:
        cofactor = modulus // p
        ids[p] = cofactor * pow(cofactor, -1, p) % modulus
        assert ids[p] % p == 1
        assert all(ids[p] % q == 0 for q in primes if q != p)
    assert sum(ids.values()) % modulus == 1 % modulus
    return modulus, ids


def crt(prime_residues: dict[int, int]) -> tuple[int, int]:
    modulus, ids = crt_idempotents(list(prime_residues))
    value = balanced(sum(ids[p] * a for p, a in prime_residues.items()), modulus)
    assert all(value % p == a % p for p, a in prime_residues.items())
    assert abs(value) <= modulus // 2
    return value, modulus


def check_cohomology_obstruction() -> None:
    residues = {p: pow(7, -1, p) for p in (3, 5)}
    h0, modulus = crt(residues)
    assert (7 * h0 - 1) % modulus == 0
    E = (7 * h0 - 1) // modulus
    assert E % 7 != 0
    for z in range(-5, 6):
        shifted_E = (7 * (h0 + modulus * z) - 1) // modulus
        assert (shifted_E - E) % 7 == 0


def layer_modulus(D: int, T: int, r: int) -> int:
    return prod(p for p in primes_upto(T - 1) if p > D and p * r < T)


def check_layer_ledger() -> None:
    for D in range(3, 40):
        T, R = D * D, D
        layers = [layer_modulus(D, T, r) for r in range(1, R + 1)]
        total = prod(layers)
        for p in primes_upto(T - 1):
            expected = min(R, (T - 1) // p) if p > D else 0
            exponent, n = 0, total
            while n and n % p == 0:
                exponent += 1
                n //= p
            assert exponent == expected
        for r, modulus in enumerate(layers, 1):
            ps = [p for p in primes_upto(T - 1) if p > D and p * r < T]
            if ps:
                checked_modulus, _ = crt_idempotents(ps)
                assert checked_modulus == modulus


def main() -> None:
    check_cohomology_obstruction()
    check_layer_ledger()
    print("PASS: Krylov CRT classes, exact-homotopy obstruction, and height ledger")


if __name__ == "__main__":
    main()
