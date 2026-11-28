"""Exact low-memory checks for prescribed-residue Roy approximation."""

from fractions import Fraction
from math import comb, factorial


def falling_factorial(n: int, k: int) -> int:
    out = 1
    for a in range(k):
        out *= n - a
    return out


def origin_row(A: int, B: int, h: int) -> list[int]:
    """Coefficient row of (D^h P)(0,1), ordered by (j,i)."""
    return [
        comb(h, i) * factorial(i) * j ** (h - i) if i <= h else 0
        for j in range(B + 1)
        for i in range(A + 1)
    ]


def output_constant_row(A: int, B: int, h: int) -> list[int]:
    """Coefficient row of the constant term of (D^h P)(V,3)."""
    return [
        3**j * comb(h, i) * factorial(i) * j ** (h - i) if i <= h else 0
        for j in range(B + 1)
        for i in range(A + 1)
    ]


def valuation_factorial(n: int, prime: int) -> int:
    total = 0
    power = prime
    while power <= n:
        total += n // power
        power *= prime
    return total


def check_origin_output_collision() -> None:
    for A in range(1, 5):
        for B in range(1, 6):
            for h in range(0, 8):
                origin = origin_row(A, B, h)
                returned = output_constant_row(A, B, h)
                assert all((a - b) % 2 == 0 for a, b in zip(origin, returned))


def check_residue_no_go() -> None:
    A, B, T = 3, 4, 7
    # e_Z is coefficient (j=0,i=1).
    e_z = [0] * ((A + 1) * (B + 1))
    e_z[1] = 1
    jets = [sum(a * b for a, b in zip(origin_row(A, B, h), e_z)) for h in range(T)]
    assert jets == [0, 1] + [0] * (T - 2)
    # 0 = 1 + M*a has no integral solution for M>1.
    for modulus in range(2, 30):
        assert (-1) % modulus != 0


def check_translated_box_barrier() -> None:
    dimension, missing = 6, 2
    modulus = 2
    small = Fraction(1, 3)
    large = 100
    half_widths = [small] * missing + [large] * (dimension - missing)
    volume = 1
    for width in half_widths:
        volume *= 2 * width
    assert volume > (2 * modulus) ** dimension
    # e_1 + M Z^L has first coordinate an odd integer, outside [-1/3,1/3].
    for k in range(-10, 11):
        assert abs(1 + modulus * k) > small
    # Yet the last L-C coordinate unit vectors lie in the box.
    assert all(half_widths[i] >= 1 for i in range(missing, dimension))


def check_volume_scaling() -> None:
    widths = [Fraction(2, 3), Fraction(5, 2), Fraction(7, 4), Fraction(9, 5)]
    modulus = 30
    before = 1
    after = 1
    for width in widths:
        before *= 2 * width
        after *= 2 * width / modulus
    assert after == before / modulus ** len(widths)


def check_factorial_isogeny() -> None:
    for H in range(3, 16):
        d_h = factorial(H - 1)
        assert d_h % 2 == 0
        for prime in (2, 3, 5, 7, 11, 13):
            direct = 0
            value = d_h
            while value % prime == 0:
                direct += 1
                value //= prime
            assert direct == valuation_factorial(H - 1, prime)
    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(33, 25)
    assert 2 * rho < u


def main() -> None:
    check_origin_output_collision()
    check_residue_no_go()
    check_translated_box_barrier()
    check_volume_scaling()
    check_factorial_isogeny()
    print("T4_PRESCRIBED_RESIDUE_ROY_APPROXIMATION=PASS")


if __name__ == "__main__":
    main()
