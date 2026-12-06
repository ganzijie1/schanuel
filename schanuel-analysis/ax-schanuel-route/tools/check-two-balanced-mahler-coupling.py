#!/usr/bin/env python3
"""Exact audit of the odd-degree two-balanced-block cancellation.

For D=2d+1 the two central pairs (d,d+2) and (d+1,d+1) have the
same N=(d+1)(d+2).  Their normalized inverse-Laplace remainders both
start with a^(N-1)/(N-1)!, so

    x^d R_(d,d+2)(a) - x^(d+1) R_(d+1,d+1)(a)

has exact total order N at (a,x-1)=(0,0).  The script also expands the
lift in (a,b,c), primitive-normalizes it, and checks that its scale is
D-smooth, leaving the >D part of (N-1)! in the Hasse denominator.
"""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial, gcd, log
from pathlib import Path
import argparse


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location(
    "central_mahler", HERE / "check-central-block-mahler-height.py")
CENTRAL = module_from_spec(SPEC)
SPEC.loader.exec_module(CENTRAL)


def falling(s, v):
    if v > s:
        return 0
    out = 1
    for j in range(v):
        out *= s - j
    return out


def add_scaled(target, source, scalar):
    for key, value in source.items():
        target[key] = target.get(key, Fraction(0)) + scalar * value
        if target[key] == 0:
            del target[key]


def prime_support_at_most(value, bound):
    remainder = abs(value)
    for p in range(2, bound + 1):
        is_prime = all(p % q for q in range(2, int(p ** 0.5) + 1))
        if not is_prime:
            continue
        while remainder % p == 0:
            remainder //= p
    return remainder == 1


def audit(D):
    assert D >= 1 and D % 2 == 1
    d = (D - 1) // 2
    pairs = [(d, d + 2), (d + 1, d + 1)]
    blocks = []
    for s, m in pairs:
        coeff = CENTRAL.partial_fractions(s, m)
        qcoeff = CENTRAL.translated_coefficients(coeff, s, m)
        blocks.append((s, m, coeff, qcoeff))

    N = (d + 1) * (d + 2)
    assert all((s + 1) * m == N for s, m, _, _ in blocks)

    # Check every mixed derivative below total order N on the leaf.
    for total in range(N):
        for v in range(total + 1):
            u = total - v
            value = Fraction(0)
            for sign, (s, m, coeff, _) in zip((1, -1), blocks):
                value += sign * falling(s, v) * CENTRAL.derivative_moment(
                    coeff, s, m, u)
            assert value == 0, (D, u, v, value)

    # This derivative makes exactness of order N immediate.
    u, v = N - 1, 1
    witness = Fraction(0)
    for sign, (s, m, coeff, _) in zip((1, -1), blocks):
        witness += sign * falling(s, v) * CENTRAL.derivative_moment(
            coeff, s, m, u)
    assert witness == -1, (D, witness)

    combined = {}
    add_scaled(combined, blocks[0][3], 1)
    add_scaled(combined, blocks[1][3], -1)
    scale, height, integers = CENTRAL.primitive_data(combined)
    assert isinstance(scale, int) and scale >= 1
    assert prime_support_at_most(scale, D), (D, scale)

    # In the primitive lift the witnessing raw derivative is -scale.
    ratio = Fraction(scale, factorial(N - 1))
    large_prime_part = 1
    fact = factorial(N - 1)
    for p in range(D + 1, N):
        is_prime = all(p % q for q in range(2, int(p ** 0.5) + 1))
        if not is_prime:
            continue
        exponent = 0
        power = p
        while power <= N - 1:
            exponent += (N - 1) // power
            power *= p
        large_prime_part *= p ** exponent
    assert ratio.denominator % large_prime_part == 0
    return {
        "D": D,
        "N": N,
        "terms": len(integers),
        "height": height,
        "scale": scale,
        "ratio": ratio,
        "large_prime_part": large_prime_part,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-D", type=int, default=19)
    args = parser.parse_args()
    print("D N terms logH logScale logDen/D2 logLargePrimePart/D2")
    for D in range(1, args.max_D + 1, 2):
        row = audit(D)
        print(
            D,
            row["N"],
            row["terms"],
            f'{log(row["height"]):.6f}',
            f'{log(row["scale"]):.6f}',
            f'{log(row["ratio"].denominator)/(D*D):.6f}',
            f'{log(row["large_prime_part"])/(D*D):.6f}',
        )
    print("PASS: odd two-balanced-block theorem checked exactly")


if __name__ == "__main__":
    main()
