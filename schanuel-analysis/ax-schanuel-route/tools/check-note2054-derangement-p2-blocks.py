#!/usr/bin/env python3
"""Exact audit for Note 2054's derangement p^2 block expansion."""

from math import factorial


def primes_through(limit):
    answer = []
    for n in range(2, limit + 1):
        if all(n % q for q in range(2, int(n ** 0.5) + 1)):
            answer.append(n)
    return answer


def derangements(limit):
    values = [1]
    for n in range(1, limit + 1):
        values.append(n * values[-1] + (-1) ** n)
    return values


def correction_sequence(p, der):
    values = [(-der[p - 1]) % p]
    for r in range(1, p):
        values.append((der[r - 1] + r * values[-1]) % p)
    return values


def harmonic_formula(p, r, der):
    harmonic = [0]
    for j in range(1, r + 1):
        harmonic.append((harmonic[-1] + pow(j, -1, p)) % p)
    tail = 0
    for t in range(1, r + 1):
        tail += ((-1) ** t) * harmonic[t] * pow(factorial(t), -1, p)
    return (harmonic[r] * der[r] - factorial(r) * der[p - 1]
            - factorial(r) * tail) % p


def main():
    maximum = 43
    der = derangements(maximum * maximum)
    tested = 0
    for p in primes_through(maximum):
        if p == 2:
            continue
        correction = correction_sequence(p, der)
        assert (correction[1] - correction[0]) % p == 1
        for s_value in range(p):
            block = [
                [correction[0] * s_value - 1,
                 1 - correction[1] * s_value],
                [2 * correction[0] * s_value,
                 -2 * correction[1] * s_value],
            ]
            determinant = (
                block[0][0] * block[1][1]
                - block[0][1] * block[1][0]
            ) % p
            assert determinant == (2 * s_value) % p
        for r in range(p):
            assert correction[r] == harmonic_formula(p, r, der)
        for m in range(1, p):
            for r in range(p):
                n = m * p + r
                modulus = p * p
                predicted_derangement = (
                    (-1) ** m * (der[r] + m * p * correction[r])
                ) % modulus
                assert der[n] % modulus == predicted_derangement

                # Polynomial coefficients of mu_n(S):
                # constant = -(-1)^n n!, linear = (-1)^n D_n.
                actual_constant = (-(-1) ** n * factorial(n)) % modulus
                actual_linear = ((-1) ** n * der[n]) % modulus
                predicted_constant = (
                    (-1) ** r * (-p * factorial(r) if m == 1 else 0)
                ) % modulus
                predicted_linear = (
                    (-1) ** r * (der[r] + m * p * correction[r])
                ) % modulus
                assert actual_constant == predicted_constant
                assert actual_linear == predicted_linear

                quotient_constant = (
                    (actual_constant - 0) // p
                ) % p
                quotient_linear = (
                    (actual_linear - ((-1) ** r * der[r]) % modulus)
                    // p
                ) % p
                assert quotient_constant == (
                    (-1) ** r * (-factorial(r) if m == 1 else 0)
                ) % p
                assert quotient_linear == (
                    (-1) ** r * m * correction[r]
                ) % p
                tested += 1

    print("PASS: Note 2054 derangement p^2 blocks", tested)


if __name__ == "__main__":
    main()
