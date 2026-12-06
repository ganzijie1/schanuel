"""Compute the exact simple-resonance energy and gcd-degree layers at M=24."""

import collections
import math

import sympy as sp


def main():
    size = 24
    resultant_valuations = collections.Counter()
    for m in range(1, size + 1):
        for n in range(1, size + 1):
            for prime, exponent in sp.factorint(2**m * 3**n - 1).items():
                resultant_valuations[int(prime)] += int(exponent)

    layers = collections.Counter()
    for prime, total_valuation in resultant_valuations.items():
        left = collections.Counter(pow(2, m, prime) for m in range(1, size + 1))
        right = collections.Counter(
            pow(pow(3, n, prime), -1, prime) for n in range(1, size + 1)
        )
        gcd_degree = sum(
            min(left[residue], right[residue])
            for residue in left.keys() & right.keys()
        )
        layers[gcd_degree] += total_valuation * math.log(prime)

    normalized = {degree: energy / size**3 for degree, energy in layers.items()}
    threshold = math.log(6) / 6
    assert normalized[1] > threshold
    assert normalized[1] / threshold > 1.86
    assert abs(normalized[1] - 0.5558052531866648) < 1e-12
    assert abs(normalized[2] - 0.11211824279593692) < 1e-12
    assert abs(normalized[3] - 0.049539258101955704) < 1e-12
    assert abs(sum(normalized.values()) - 0.9331702310769328) < 1e-12

    print("simple energy/M^3:", normalized[1])
    print("threshold and ratio:", threshold, normalized[1] / threshold)
    print("r=2 and r=3 layers:", normalized[2], normalized[3])
    print("PASS: simple resonance primes alone exceed the Cauchy threshold at M=24")


if __name__ == "__main__":
    main()
