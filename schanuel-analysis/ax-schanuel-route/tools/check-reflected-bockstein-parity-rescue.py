#!/usr/bin/env python3
"""Exact finite-field checks for Note 1518's reflected endpoint lemma."""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt


def primes_through(bound: int) -> list[int]:
    answer = []
    for value in range(3, bound + 1, 2):
        if all(value % q for q in range(2, isqrt(value) + 1)):
            answer.append(value)
    return answer


def add(left: list[int], right: list[int], p: int) -> list[int]:
    return [(a + b) % p for a, b in zip(left, right)]


def sub(left: list[int], right: list[int], p: int) -> list[int]:
    return [(a - b) % p for a, b in zip(left, right)]


def reflect(poly: list[int], p: int) -> list[int]:
    return [coefficient * (-1 if degree % 2 else 1) % p
            for degree, coefficient in enumerate(poly)]


def local_log(node: int, length: int, p: int) -> list[int]:
    """Positive-degree part of k log(1+N/k), with L_0=0."""
    result = [0] * length
    node %= p
    if node == 0:
        return result
    for degree in range(1, length):
        result[degree] = (
            (-1 if (degree - 1) % 2 else 1)
            * pow(degree, -1, p)
            * pow(node, 1 - degree, p)
        ) % p
    return result


def scale_q(poly: list[int], power: int, p: int) -> list[int]:
    """Multiply by Q^power=(-N)^power in the truncated algebra."""
    result = [0] * len(poly)
    sign = -1 if power % 2 else 1
    for degree, coefficient in enumerate(poly):
        if degree + power < len(poly):
            result[degree + power] = sign * coefficient % p
    return result


def audit(through_D: int, prime_bound: int) -> None:
    blocks = 0
    even_only = 0
    fixed = 0
    central_exceptions = 0
    for D in range(2, through_D + 1):
        for p in primes_through(prime_bound):
            if p <= D:
                continue
            for s in range(D + 1):
                length = D - s + 1
                if length <= 1:
                    continue
                for k in range(s + 1):
                    direct = local_log(k, length, p)
                    reflected = reflect(local_log(s - k, length, p), p)
                    odd_part = sub(direct, reflected, p)
                    even_part = add(direct, reflected, p)

                    # Conjugation characters on the paired block.
                    odd_partner = sub(
                        local_log(s - k, length, p),
                        reflect(local_log(k, length, p), p), p)
                    assert reflect(odd_part, p) == [(-x) % p for x in odd_partner]
                    assert reflect(even_part, p) == add(
                        local_log(s - k, length, p),
                        reflect(local_log(k, length, p), p), p)

                    e_direct = direct[-1]
                    e_reflected = reflected[-1]
                    expected_direct = (
                        0 if k == 0 else
                        (-1 if (length - 2) % 2 else 1)
                        * pow(length - 1, -1, p)
                        * pow(k, 2 - length, p)
                    ) % p
                    expected_reflected = (
                        0 if s - k == 0 else
                        -pow(length - 1, -1, p)
                        * pow(s - k, 2 - length, p)
                    ) % p
                    assert e_direct == expected_direct
                    assert e_reflected == expected_reflected
                    assert odd_part[-1] == (e_direct - e_reflected) % p
                    assert even_part[-1] == (e_direct + e_reflected) % p

                    if s == 0:
                        assert odd_part[-1] == even_part[-1] == 0
                        central_exceptions += 1
                    else:
                        assert odd_part[-1] or even_part[-1]
                        if not odd_part[-1]:
                            even_only += 1

                    # Multiplication by Q flips reflection character, so
                    # odd*Q^(r-1) and even*Q^r have the same (-1)^r character.
                    for r in range(1, min(length, D) + 1):
                        odd_row = scale_q(odd_part, r - 1, p)
                        even_row = scale_q(even_part, r, p)
                        sign = -1 if r % 2 else 1
                        # On one component, conjugation also exchanges k and s-k.
                        odd_partner = scale_q(
                            sub(local_log(s - k, length, p),
                                reflect(local_log(k, length, p), p), p),
                            r - 1, p)
                        even_partner = scale_q(
                            add(local_log(s - k, length, p),
                                reflect(local_log(k, length, p), p), p),
                            r, p)
                        assert reflect(odd_row, p) == [sign * x % p for x in odd_partner]
                        assert reflect(even_row, p) == [sign * x % p for x in even_partner]

                    if s > 0 and 2 * k == s:
                        fixed += 1
                        if (length - 1) % 2:
                            assert odd_part[-1] and not even_part[-1], (
                                D, p, s, k, length, odd_part[-1], even_part[-1])
                        else:
                            assert even_part[-1] and not odd_part[-1], (
                                D, p, s, k, length, odd_part[-1], even_part[-1])
                    blocks += 1

    print(
        "PASS: unshifted reflected endpoint complementarity",
        f"({blocks} blocks, {even_only} unshifted even-only endpoints,",
        f"{fixed} fixed nodes, {central_exceptions} s=0 exceptions)",
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=16)
    parser.add_argument("--prime-bound", type=int, default=43)
    args = parser.parse_args()
    audit(args.through_D, args.prime_bound)


if __name__ == "__main__":
    main()
