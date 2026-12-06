"""Exact audit of the radial correction W=x/(2+x) in the Z chart.

Here Z=(3*x+x**2)/2.  The checker verifies the all-order coefficient
recurrence for W(Z), composition back to x, the normalized unitriangular
radial coordinate R=3*W, and the unitriangular bivariate shear
Qhat=Q+W(Z) on finite total-degree packets.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb


def add(a: list[Fraction], b: list[Fraction], length: int) -> list[Fraction]:
    return [
        (a[i] if i < len(a) else Fraction(0))
        + (b[i] if i < len(b) else Fraction(0))
        for i in range(length)
    ]


def mul(a: list[Fraction], b: list[Fraction], length: int) -> list[Fraction]:
    out = [Fraction(0) for _ in range(length)]
    for i, ai in enumerate(a[:length]):
        for j, bj in enumerate(b[: length - i]):
            out[i + j] += ai * bj
    return out


def power(a: list[Fraction], exponent: int, length: int) -> list[Fraction]:
    out = [Fraction(1)] + [Fraction(0)] * (length - 1)
    base = a[:length]
    n = exponent
    while n:
        if n & 1:
            out = mul(out, base, length)
        base = mul(base, base, length)
        n //= 2
    return out


def compose(f: list[Fraction], g: list[Fraction], length: int) -> list[Fraction]:
    out = [Fraction(0)] * length
    for coefficient in reversed(f[:length]):
        out = mul(out, g, length)
        out[0] += coefficient
    return out


def w_coefficients(length: int) -> list[Fraction]:
    """Return [Z^n]W through n=length-1 from the quadratic recurrence."""
    a = [Fraction(0)] * length
    if length <= 1:
        return a
    a[1] = Fraction(1, 3)
    for n in range(2, length):
        convolution_n = sum(a[i] * a[n - i] for i in range(1, n))
        convolution_previous = sum(
            a[i] * a[n - 1 - i] for i in range(1, n - 1)
        )
        a[n] = (-2 * a[n - 1] + convolution_n + convolution_previous) / 3
    return a


def lagrange_coefficient(n: int) -> Fraction:
    """Lagrange-inversion formula for [Z^n] x(Z)/(2+x(Z))."""
    assert n >= 1
    total = Fraction(0)
    for i in range(n):
        j = n - 1 - i
        total += Fraction((i + 1) * comb(n + j - 1, j), 2**i * 3**j)
    return Fraction((-1) ** (n - 1) * 2 ** (n - 1), n * 3**n) * total


def radial_power_matrix(w: list[Fraction], wall: int) -> list[list[Fraction]]:
    """Columns are (3W)^j in the Z^i basis, modulo Z^wall."""
    r = [3 * value for value in w[:wall]]
    return [[power(r, j, wall)[i] for j in range(wall)] for i in range(wall)]


def packet_order(maximum_degree: int) -> list[tuple[int, int]]:
    """Total degree first; within a degree, radial exponent increases."""
    return [
        (j, degree - j)
        for degree in range(maximum_degree + 1)
        for j in range(degree + 1)
    ]


def shear_matrix(w: list[Fraction], maximum_degree: int) -> list[list[Fraction]]:
    """Columns are Z^j(Q+W)^k in the ordered Z^a Q^b packet."""
    basis = packet_order(maximum_degree)
    index = {monomial: position for position, monomial in enumerate(basis)}
    size = len(basis)
    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for column, (j, k) in enumerate(basis):
        for ell in range(k + 1):
            wpow = power(w, ell, maximum_degree + 1)
            for radial, coefficient in enumerate(wpow):
                monomial = (j + radial, k - ell)
                if sum(monomial) <= maximum_degree and monomial in index:
                    matrix[index[monomial]][column] += comb(k, ell) * coefficient
    return matrix


def assert_upper_unitriangular(matrix: list[list[Fraction]]) -> None:
    size = len(matrix)
    for row in range(size):
        assert matrix[row][row] == 1, (row, matrix[row][row])
        for column in range(row):
            assert matrix[row][column] == 0, (row, column, matrix[row][column])


def assert_lower_unitriangular(matrix: list[list[Fraction]]) -> None:
    size = len(matrix)
    for row in range(size):
        assert matrix[row][row] == 1, (row, matrix[row][row])
        for column in range(row + 1, size):
            assert matrix[row][column] == 0, (row, column, matrix[row][column])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=16)
    parser.add_argument("--wall", type=int, default=12)
    parser.add_argument("--packet-degree", type=int, default=8)
    args = parser.parse_args()

    length = max(args.order + 1, args.wall, args.packet_degree + 1)
    w = w_coefficients(length)

    # Quadratic identity: (1+Z)W^2-(3+2Z)W+Z=0.
    z = [Fraction(0), Fraction(1)] + [Fraction(0)] * (length - 2)
    one_plus_z = z[:]
    one_plus_z[0] = 1
    left = mul(one_plus_z, mul(w, w, length), length)
    left = add(left, [-3 * value for value in w], length)
    left = add(left, [-2 * value for value in mul(z, w, length)], length)
    left = add(left, z, length)
    assert not any(left)

    for n in range(1, args.order + 1):
        assert w[n] == lagrange_coefficient(n), (n, w[n], lagrange_coefficient(n))
        assert (-1) ** (n - 1) * w[n] > 0

    # Substitute Z=(3x+x^2)/2 and compare with x/(2+x) modulo x^length.
    z_of_x = [Fraction(0), Fraction(3, 2), Fraction(1, 2)] + [
        Fraction(0)
    ] * (length - 3)
    composed = compose(w, z_of_x, length)
    expected = [Fraction(0)] + [Fraction((-1) ** (n - 1), 2**n) for n in range(1, length)]
    assert composed == expected

    # R=3W=Z+O(Z^2): every finite radial change is unitriangular.
    assert_lower_unitriangular(radial_power_matrix(w, args.wall))

    # Qhat=Q+W is a unitriangular shear on each finite total-degree packet.
    assert_lower_unitriangular(shear_matrix(w, args.packet_degree))

    shown = ", ".join(f"{w[n]}" for n in range(1, min(args.order, 8) + 1))
    print(f"W(Z) coefficients: {shown}")
    print(
        f"radial wall B={args.wall}: normalized R=3W power change unitriangular"
    )
    print(
        "bivariate packet degree "
        f"{args.packet_degree}: Qhat=Q+W shear unitriangular"
    )
    print("radial Z transport certificate: accepted")


if __name__ == "__main__":
    main()
