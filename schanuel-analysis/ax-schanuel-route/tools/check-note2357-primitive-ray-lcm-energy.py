"""Compute the formal primitive-ray LCM energy constant."""

import math


def ray_sum(size):
    result = 0.0
    for r in range(1, size + 1):
        for s in range(1, size + 1):
            if math.gcd(r, s) != 1:
                continue
            length = size // max(r, s)
            result += length**2 * (r * math.log(2) + s * math.log(3))
    return 3 / math.pi**2 * result


def main():
    cutoff = 1_000_000
    integral = sum(
        k * k / 3 * (1 / k**3 - 1 / (k + 1) ** 3)
        for k in range(1, cutoff + 1)
    )
    constant = 27 * math.log(6) / math.pi**4 * integral
    deficit = math.log(6) / 6
    assert constant > deficit
    assert abs(constant - 0.3456315) < 1e-5

    records = []
    for size in (50, 100, 200, 500, 1000):
        normalized = ray_sum(size) / size**3
        records.append((size, normalized))
    assert abs(records[-1][1] - constant) < 0.001

    print("integral I =", integral)
    print("formal ray constant =", constant)
    print("Cauchy deficit =", deficit)
    print("finite normalized ray sums =", records)
    print("PASS: pre-overlap primitive-ray LCM energy has a positive but narrow margin")


if __name__ == "__main__":
    main()
