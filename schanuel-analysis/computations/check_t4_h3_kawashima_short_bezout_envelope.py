"""Low-memory checks for the Kawashima k=1 valuation envelopes.

This verifies the new termwise upper envelopes against exact primitive grades,
checks prime-full vanishing of the sharp envelope, and records a scalar
Bezout family showing that gcd one alone gives no short coefficients.
"""

from __future__ import annotations

from math import comb, factorial, gcd, log2

from check_t4_h3_kawashima_fraction_free_local_content import (
    cutoff_layer,
    primitive_k1_row,
    valuation,
)


MAX_S = 10


def primes_up_to(bound: int) -> list[int]:
    primes: list[int] = []
    for candidate in range(2, bound + 1):
        if all(candidate % prime for prime in primes if prime * prime <= candidate):
            primes.append(candidate)
    return primes


def floor_log(number: int, prime: int) -> int:
    exponent = 0
    power = prime
    while power <= number:
        exponent += 1
        power *= prime
    return exponent


def sharp_envelope(s: int, q: int, prime: int) -> int:
    distance_exponent = floor_log(q, prime)
    result = 0
    for h in range(q):
        t = valuation(q - h, prime)
        positive = s * valuation(comb(q, h), prime) + (s - 1) * t
        for j in range(s):
            m = s - j - 1
            loss = distance_exponent * m + valuation(factorial(j), prime)
            result = max(result, loss - positive)
    return max(0, result)


def coarse_envelope(s: int, q: int, prime: int) -> int:
    distance_exponent = floor_log(q, prime)
    return max(
        distance_exponent * (s - 1 - j) + valuation(factorial(j), prime)
        for j in range(s)
    )


def prime_full_layer(s: int, prime: int) -> int:
    power = prime
    while power * prime <= s - 1:
        power *= prime
    return (s - 1) // power * power


def check_scalar_no_go() -> None:
    for exponent in range(3, 16):
        left = 2**exponent + 1
        right = 2 ** (exponent + 1)
        assert gcd(left, right) == 1
        # In u*left+v*right=1, reduction modulo left gives
        # v=(left-1)/2 mod left, whose least absolute representative has
        # magnitude (left-1)/2=2^(exponent-1).
        residue = (left - 1) // 2
        assert (residue * right - 1) % left == 0
        assert min(residue, left - residue) == 2 ** (exponent - 1)


def main() -> None:
    worst_ratios: dict[int, float] = {}
    for s in range(3, MAX_S + 1):
        primes = primes_up_to(s - 1)
        largest_ratio = 0.0
        for q in range(cutoff_layer(s), s):
            _, grade = primitive_k1_row(s, q)
            bound = 1
            for prime in primes:
                actual = valuation(grade, prime)
                sharp = sharp_envelope(s, q, prime)
                coarse = coarse_envelope(s, q, prime)
                assert actual <= sharp <= coarse
                bound *= prime**coarse
            assert bound % grade == 0
            largest_ratio = max(largest_ratio, log2(bound) / (s * s))

        for prime in primes:
            q = prime_full_layer(s, prime)
            assert cutoff_layer(s) <= q < s
            assert sharp_envelope(s, q, prime) == 0
        worst_ratios[s] = largest_ratio

    # The known sharp counterexample reaches the new coarse envelope.
    _, grade = primitive_k1_row(12, 6)
    assert valuation(grade, 5) == 11
    assert coarse_envelope(12, 6, 5) == 11

    check_scalar_no_go()
    print("KAWASHIMA_SHORT_BEZOUT_ENVELOPE_CHECK: PASS")
    print(f"exact_grade_range: 3 <= s <= {MAX_S}")
    print("max_single_row_coarse_bound_log2_over_s2:", worst_ratios)
    print("sharp counterexample: v_5(g_(12,6)) = U_5(12,6) = 11")
    print("scalar no-go: (2^A+1,2^(A+1)) forces a Bezout coefficient >=2^(A-1)")


if __name__ == "__main__":
    main()

