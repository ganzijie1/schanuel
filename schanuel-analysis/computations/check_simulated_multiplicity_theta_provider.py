#!/usr/bin/env python3
"""Exact finite model for filtered theta simulated multiplicity."""

from fractions import Fraction
from math import gcd
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "SIMULATED-MULTIPLICITY-THETA-PROVIDER.md"


def det(a):
    a = [[Fraction(x) for x in row] for row in a]
    n = len(a)
    sign = 1
    out = Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign *= -1
        p = a[col][col]
        out *= p
        for j in range(col, n):
            a[col][j] /= p
        for r in range(col + 1, n):
            q = a[r][col]
            if q:
                for j in range(col, n):
                    a[r][j] -= q * a[col][j]
    value = sign * out
    assert value.denominator == 1
    return value.numerator


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def valuation(n, p):
    assert n
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def main():
    p = 5
    blocks = [
        [[5, 5], [0, 25]],
        [[125]],
        [[25, 5], [0, 5]],
    ]
    layer_gains = [valuation(det(b), p) for b in blocks]
    assert layer_gains == [3, 3, 3]

    # A lower block-triangular returned map with the declared diagonal blocks.
    t = [
        [5, 5, 0, 0, 0],
        [0, 25, 0, 0, 0],
        [2, -1, 125, 0, 0],
        [1, 0, 3, 25, 5],
        [0, 4, -2, 0, 5],
    ]
    total_gain = valuation(det(t), p)
    assert total_gain == sum(layer_gains) == 9
    max_entry_gain = max(valuation(x, p) for row in t for x in row if x)
    assert max_entry_gain == 3 < total_gain

    # Add the primitive constant line.  Only the first column meets Q*E.
    phi = [[3] + [0] * 5]
    phi += [[0] + row for row in t]
    assert det(phi) == 3 * det(t)
    constant_image_ideal = gcd(*(abs(x) for x in phi[0]))
    assert constant_image_ideal == 3

    # Integral, filtration-preserving return shears.  They fix the constant
    # basis vector and therefore preserve both the oriented certificate and
    # the determinant-line valuation.
    returns = [
        [
            [1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, 2, 1, 0, 0, 0],
            [0, -1, 3, 1, 0, 0],
            [0, 0, 0, 4, 1, 0],
            [0, 0, 0, -2, 1, 1],
        ],
        [
            [1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 5, -3, 1, 0, 0],
            [0, 0, 2, -1, 1, 0],
            [0, 0, 0, 7, -4, 1],
        ],
    ]
    for u in returns:
        assert det(u) == 1
        returned = matmul(u, phi)
        assert returned[0] == phi[0]
        assert gcd(*(abs(x) for x in returned[0])) == 3
        assert valuation(det(returned), p) == total_gain

    # Layer-owned losses are summed; endpoint-owned costs occur exactly once.
    collision = [1, 0, 1]
    local_denominator = [0, 1, 0]
    exchange = [0, 0, 1]
    net_layers = sum(
        g - c - d - x
        for g, c, d, x in zip(layer_gains, collision, local_denominator, exchange)
    )
    one_time = {"smith": 1, "terminal_gram": 1, "return_clear": 1}
    margin = net_layers - sum(one_time.values())
    assert net_layers == 5
    assert margin == 2
    assert total_gain - sum(collision + local_denominator + exchange) - sum(one_time.values()) == margin

    # Direct common-integer corollary.  Corrected exponents at distinct
    # primes divide the same a, so their prime powers multiply.  At p=5 the
    # cumulative exponent 3 with v_5(c_5)=1 leaves exponent 2; at p=7 the
    # cumulative exponent 2 with v_7(c_7)=1 leaves exponent 1.
    common_a = 3 * 5**2 * 7
    d_fin = common_a * 11
    cumulative = {5: (3, 5), 7: (2, 7)}
    corrected = {
        prime: max(gain - valuation(correction, prime), 0)
        for prime, (gain, correction) in cumulative.items()
    }
    required_factor = 1
    for prime, exponent in corrected.items():
        required_factor *= prime**exponent
    assert corrected == {5: 2, 7: 1}
    assert common_a % required_factor == 0
    assert d_fin % common_a == 0
    assert required_factor <= common_a <= d_fin

    # Two independent scalar inequalities at the same prime only imply the
    # maximum.  The sum needs the determinant/prefix cumulative identity.
    separate_same_prime = [2, 1]
    assert max(separate_same_prime) == 2
    assert sum(separate_same_prime) == 3
    assert 5**max(separate_same_prime) <= common_a
    hypothetical_required = 5**4 * 7**3
    assert hypothetical_required > d_fin  # exact form of the strict log test

    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "Filtered simulated-multiplicity theorem",
        "a_N^m",
        "SIMULATED_MULTIPLICITY_ABSTRACT_THEOREM: PROVED",
        "SINGLE_JET_CEILING_BYPASS: CONDITIONAL",
        "Direct common-integer corollary",
        "sum_(p in P_N) r_(p,N) log p",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text

    print(f"layer determinant valuations: {layer_gains}")
    print(f"global determinant valuation: {total_gain}")
    print(f"largest single-entry valuation: {max_entry_gain}")
    print(f"oriented constant certificate: a={constant_image_ideal}")
    print(f"net finite-model margin after one-time costs: {margin}")
    print(f"multiprime required factor: {required_factor} | {common_a} | {d_fin}")
    print("SIMULATED_MULTIPLICITY_FINITE_MODEL: PASS")


if __name__ == "__main__":
    main()
