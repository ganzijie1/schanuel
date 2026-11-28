"""Audit the Chebotarev residue directions and their saddle growth."""

from __future__ import annotations

from fractions import Fraction

import mpmath as mp


def multiply(left: list[Fraction], right: list[Fraction], limit: int) -> list[Fraction]:
    result = [Fraction(0)] * (limit + 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j <= limit:
                result[i + j] += a * b
    return result


def binomial_series(alpha: Fraction, scale: Fraction, limit: int) -> list[Fraction]:
    result = [Fraction(1)]
    for degree in range(1, limit + 1):
        result.append(
            result[-1]
            * (alpha - degree + 1)
            * scale
            / degree
        )
    return result


def coefficient(alpha: Fraction, scales: tuple[Fraction, ...], degree: int) -> Fraction:
    result = [Fraction(1)] + [Fraction(0)] * degree
    for scale in scales:
        result = multiply(result, binomial_series(alpha, scale, degree), degree)
    return result[degree]


def direction(index: int) -> tuple[Fraction, Fraction]:
    k = 3 * index + 1
    alpha = Fraction(2 * (k + 1), 3)
    c_k = coefficient(alpha, (Fraction(1), Fraction(3, 2), Fraction(2)), k)
    d_k = coefficient(
        alpha,
        (Fraction(1), Fraction(2, 3), Fraction(1, 2)),
        k + 2,
    )
    z = Fraction(3 ** (2 * ((k + 2) // 3))) * d_k / c_k
    slope = (5 * z + 9) / (3 * z + 6)
    return z, slope


def convolve_mod(left: list[int], right: list[int], prime: int) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = (result[i + j] + a * b) % prime
    return result


def power_mod(base: list[int], exponent: int, prime: int) -> list[int]:
    result = [1]
    current = [value % prime for value in base]
    while exponent:
        if exponent & 1:
            result = convolve_mod(result, current, prime)
        exponent //= 2
        if exponent:
            current = convolve_mod(current, current, prime)
    return result


def reduce_fraction(value: Fraction, prime: int) -> int:
    return value.numerator * pow(value.denominator, -1, prime) % prime


def main() -> None:
    seen: set[Fraction] = set()
    print("j k z_j slope_j")
    for index in range(12):
        z, slope = direction(index)
        assert slope not in seen
        seen.add(slope)
        print(
            f"{index:2d} {3 * index + 1:2d} "
            f"{float(z):16.10f} {float(slope):16.12f}"
        )

    mp.mp.dps = 60
    limit = mp.power(3, mp.mpf(2) / 3)
    last_z = mp.mpf(direction(11)[0].numerator) / direction(11)[0].denominator
    assert abs(last_z - limit) < mp.mpf("1e-12")
    print()
    print(f"irrational limit 3^(2/3)={mp.nstr(limit, 30)}")
    print(f"j=11 error={mp.nstr(abs(last_z-limit), 12)}")

    # R(u)^2 has coefficients below.  Verify (4) at completely split primes.
    base = [4, 36, 133, 258, 277, 156, 36]
    for prime in (103, 151, 193, 271, 307):
        assert prime % 3 == 1 and pow(3, (prime - 1) // 3, prime) == 1
        for index in range(3):
            k = 3 * index + 1
            n = (prime + k + 1) // 3
            coefficients = power_mod(base, n, prime)
            c_plus = coefficients[3 * n + prime - 1]
            c_minus = coefficients[3 * n - prime - 1]
            r_2 = (c_plus * pow(2, -1, prime) + c_minus) % prime
            r_3 = (
                c_plus * 5 * pow(6, -1, prime)
                + c_minus * 3 * pow(2, -1, prime)
            ) % prime
            observed = r_3 * pow(r_2, -1, prime) % prime
            expected = reduce_fraction(direction(index)[1], prime)
            assert observed == expected
    print("split-prime residue identities: verified")


if __name__ == "__main__":
    main()
