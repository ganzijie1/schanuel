"""Check the variable-prime Legendre resonance family for log(2)log(3)."""

import math

import sympy as sp


def best_relation(prime):
    powers_two = {}
    value = 1
    for m in range(1, prime):
        value = 2 * value % prime
        if value not in (1, prime - 1):
            powers_two.setdefault(value, m)
    best = None
    value = 1
    for n in range(1, prime):
        value = 3 * value % prime
        if value in (1, prime - 1):
            continue
        target = pow(value, -1, prime)
        if target in powers_two:
            m = powers_two[target]
            candidate = (m * math.log(2) + n * math.log(3), m, n)
            if best is None or candidate < best:
                best = candidate
    return best


def main():
    A, B = sp.symbols("A B")
    a = (A + 1) / (A - 1)
    b = (B + 1) / (B - 1)
    assert sp.cancel(a + b - 2 * (A * B - 1) / ((A - 1) * (B - 1))) == 0
    assert sp.cancel((a + 1) / (a - 1)) == A
    assert sp.cancel((b + 1) / (b - 1)) == B

    rows = []
    exceptions = []
    for prime in list(sp.primerange(5, 1000)):
        if prime % 24 not in (7, 11):
            continue
        relation = best_relation(prime)
        if relation is None:
            exceptions.append(prime)
            continue
        cost, m, n = relation
        residue_two = pow(2, m, prime)
        residue_three = pow(3, n, prime)
        assert residue_two * residue_three % prime == 1
        assert residue_two not in (1, prime - 1)
        assert residue_three not in (1, prime - 1)
        rows.append((prime, m, n, cost / math.sqrt(prime)))

    assert exceptions == [683]
    expected_start = [(7, 2, 2), (11, 2, 1), (31, 1, 6), (59, 8, 1)]
    assert [(p, m, n) for p, m, n, _ in rows[:4]] == expected_start

    print("symbolic resonance: a_m+b_n = 2(2^m3^n-1)/((2^m-1)(3^n-1))")
    print("first resonant selected primes:", rows[:10])
    print("selected-prime exceptions below 1000:", exceptions)
    print("PASS: the target has a variable-prime Legendre resonance family")


if __name__ == "__main__":
    main()
