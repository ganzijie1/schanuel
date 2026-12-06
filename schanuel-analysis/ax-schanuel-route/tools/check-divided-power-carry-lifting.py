#!/usr/bin/env python3
"""Finite exact audit for Note 1835."""

from math import comb, factorial


def digits(n, p):
    answer = []
    while n:
        answer.append(n % p)
        n //= p
    return answer or [0]


def carry_free(a, b, p):
    aa, bb = digits(a, p), digits(b, p)
    width = max(len(aa), len(bb))
    aa += [0] * (width - len(aa))
    bb += [0] * (width - len(bb))
    return all(x + y < p for x, y in zip(aa, bb))


def mod_inverse(a, p):
    return pow(a, -1, p)


def stirling_second(nmax):
    table = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    table[0][0] = 1
    for n in range(nmax):
        for k in range(nmax):
            table[n + 1][k] += k * table[n][k]
            table[n + 1][k + 1] += table[n][k]
    return table


def stirling_first_unsigned(nmax):
    table = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    table[0][0] = 1
    for n in range(nmax):
        for k in range(nmax):
            table[n + 1][k] += n * table[n][k]
            table[n + 1][k + 1] += table[n][k]
    return table


def main():
    for p in (2, 3, 5, 7, 11):
        # Divided-power multiplication and Lucas' no-carry criterion.
        for a in range(4 * p):
            for b in range(4 * p):
                coefficient = comb(a + b, a) % p
                assert (coefficient != 0) == carry_free(a, b, p)

        # x_r^k = k! e_{k p^r} for k<p, and x_r^p=0.
        for r in range(3):
            step = p**r
            coefficient = 1
            for k in range(1, p + 1):
                coefficient = coefficient * comb(k * step, step) % p
                if k < p:
                    assert coefficient == factorial(k) % p
                else:
                    assert coefficient == 0

        # Product of digit generators equals (product n_r!) e_n.
        for n in range(p**3):
            ds = digits(n, p)
            coefficient = 1
            subtotal = 0
            for r, digit in enumerate(ds):
                block = digit * p**r
                coefficient = coefficient * factorial(digit) % p
                coefficient = coefficient * comb(subtotal + block, block) % p
                subtotal += block
            expected = 1
            for digit in ds:
                expected = expected * factorial(digit) % p
            assert coefficient == expected
            assert expected != 0
            assert expected * mod_inverse(expected, p) % p == 1

        # The normalized U^i V^j column begins with 2^i C(i+j,i).
        cutoff = 6 * p
        second = stirling_second(cutoff)
        first = stirling_first_unsigned(cutoff)
        for i in range(3 * p):
            for j in range(3 * p):
                # Leibniz convolution of U^i/i! and V^j/j! in
                # derivative coordinates.
                entries = []
                for n in range(cutoff + 1):
                    entries.append(sum(
                        comb(n, a) * (2**a) * second[a][i]
                        * first[n - a][j]
                        for a in range(n + 1)
                    ))
                assert all(entries[n] == 0 for n in range(i + j))
                assert entries[i + j] == 2**i * comb(i + j, i)
                leading = pow(2, i, p) * comb(i + j, i) % p
                if p != 2:
                    assert (leading != 0) == carry_free(i, j, p)

    print("PASS: divided powers, digit decomposition, and carry pivots agree")


if __name__ == "__main__":
    main()
