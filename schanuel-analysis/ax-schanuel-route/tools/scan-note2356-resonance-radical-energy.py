"""Scan distinct nondegenerate resonance-prime energy on the power grid."""

import math

import sympy as sp


def resonance_primes(size):
    primes = set()
    for m in range(1, size + 1):
        power_two = 2**m
        for n in range(1, size + 1):
            power_three = 3**n
            for prime in sp.factorint(power_two * power_three - 1):
                if power_two % prime in (1, prime - 1):
                    continue
                if power_three % prime in (1, prime - 1):
                    continue
                primes.add(int(prime))
    return primes


def main():
    target = math.log(6) / 6
    records = []
    for size in (4, 6, 8, 10, 12, 15, 18):
        primes = resonance_primes(size)
        energy = sum(math.log(prime) for prime in primes)
        normalized = energy / size**3
        ratio = normalized / target
        records.append((size, len(primes), normalized, ratio))
    assert all(record[3] > 2 for record in records[1:])

    print("M, number of distinct primes, G(M)/M^3, G(M)/(Cauchy deficit)")
    for record in records:
        print(*record)
    print("Cauchy threshold log(6)/6 =", target)
    print("PASS (finite scan only): distinct mixed-jet prime supply exceeds the geometric deficit")


if __name__ == "__main__":
    main()
