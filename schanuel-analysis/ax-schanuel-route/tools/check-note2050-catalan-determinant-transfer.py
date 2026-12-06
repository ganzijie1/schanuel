from __future__ import annotations

from fractions import Fraction
from math import factorial


P = 101


def inv(x: int) -> int:
    return pow(x % P, P - 2, P)


def div(a: int, b: int) -> int:
    return (a % P) * inv(b) % P


def poly_shift_down(poly: list[int]) -> list[int]:
    assert poly[0] == 0
    return poly[1:] + [0]


def poly_sub(a: list[int], b: list[int]) -> list[int]:
    return [(x - y) % P for x, y in zip(a, b)]


def poly_scale(a: list[int], scalar: int) -> list[int]:
    return [(scalar * x) % P for x in a]


def multiply_one_minus_t_squared(a: list[int]) -> list[int]:
    out = [0] * len(a)
    for degree, coefficient in enumerate(a):
        out[degree] = (out[degree] + coefficient) % P
        if degree + 1 < len(a):
            out[degree + 1] = (out[degree + 1] - 2 * coefficient) % P
        if degree + 2 < len(a):
            out[degree + 2] = (out[degree + 2] + coefficient) % P
    return out


def build_fixed_matrices() -> tuple[list[list[int]], list[list[int]]]:
    # Exact construction in the paper, all arithmetic reduced modulo 101.
    m = [0] * 65
    m[0] = 2
    for i in range(2, 65, 2):
        m[i] = div(i * m[i - 2], i + 1)

    kminus = [0] * 65
    kminus[1] = 2
    for d in range(2, 65):
        kminus[d] = div(
            (d - 1) * kminus[d - 2] + m[d - 2] + m[d - 1], d
        )

    kplus = [0] * 59
    for d in range(2, 59):
        kplus[d] = div((d - 2) * kplus[d - 2] + div(2, d - 1), d - 1)

    y = [[0] * 59 for _ in range(65)]
    for i in range(65):
        y[i][0] = kminus[i]
    for j in range(59):
        y[0][j] = kplus[j]
    for i in range(1, 65):
        for j in range(1, 59):
            y[i][j] = (y[i - 1][j - 1] - div(m[i - 1], j)) % P

    harmonic1 = [0] * 65
    harmonic2 = [0] * 65
    for i in range(1, 65):
        harmonic1[i] = (harmonic1[i - 1] + inv(i)) % P
        harmonic2[i] = (harmonic2[i - 1] + inv(i) ** 2) % P

    three_halves = div(3, 2)
    jarray = [[0] * 59 for _ in range(65)]
    for i in range(65):
        for j in range(59):
            if i == j:
                z0 = -harmonic2[i]
            else:
                z0 = div(harmonic1[i] - harmonic1[j], i - j)
            jarray[i][j] = three_halves * z0 % P

    # Coefficient lists have room through degree 64.
    e = [[0] * 65 for _ in range(45)]
    u = [[0] * 65 for _ in range(45)]
    e[0][62] = 1
    e[1][61] = 1
    u[1][62] = 1
    for degree in range(2, 45):
        e[degree] = poly_sub(poly_scale(poly_shift_down(e[degree - 1]), 2), e[degree - 2])
        u[degree] = poly_sub(poly_scale(poly_shift_down(u[degree - 1]), 2), u[degree - 2])

    base = []
    for row in range(49):
        degree = abs(row - 4)
        py = multiply_one_minus_t_squared(e[degree])
        sign = 0 if row == 4 else (1 if row > 4 else -1)
        pz = poly_scale(multiply_one_minus_t_squared(u[degree]), sign)
        raw = []
        for column in range(7, 59):
            value = sum(
                py[i] * y[i][column] - pz[i] * jarray[i][column]
                for i in range(65)
            )
            raw.append(value % P)
        for _ in range(4):
            raw = [(raw[index] - raw[index + 1]) % P for index in range(len(raw) - 1)]
        assert len(raw) == 48
        base.append(raw)
    return base[:48], base[1:49]


def elimination_pivots(matrix: list[list[int]]) -> list[int]:
    a = [row[:] for row in matrix]
    pivots: list[int] = []
    size = len(a)
    for i in range(size):
        pivot_row = next(row for row in range(i, size) if a[row][i] % P)
        if pivot_row != i:
            a[i], a[pivot_row] = a[pivot_row], a[i]
        pivot = a[i][i] % P
        pivots.append(pivot)
        pivot_inverse = inv(pivot)
        for row in range(i + 1, size):
            scalar = a[row][i] * pivot_inverse % P
            if scalar:
                a[row] = [
                    (a[row][column] - scalar * a[i][column]) % P
                    for column in range(size)
                ]
    return pivots


def check_fixed_nonvanishing_certificate() -> None:
    b0, b1 = build_fixed_matrices()
    expected = {
        0: [
            60,68,62,79,47,32,69,57,30,72,35,66,43,20,85,48,
            88,4,77,54,60,79,26,68,83,39,40,65,1,68,78,24,
            15,98,32,22,94,9,99,10,15,75,4,2,25,53,90,79,
        ],
        1: [
            38,51,90,70,5,21,88,55,45,20,35,41,77,10,18,25,
            76,14,38,72,6,66,56,35,83,58,56,11,17,20,30,24,
            28,11,25,70,79,99,66,38,4,41,63,91,63,17,90,98,
        ],
        -1: [
            82,92,26,87,21,74,87,88,88,3,14,23,38,58,36,20,
            26,33,94,74,78,45,93,86,73,66,45,30,61,3,88,27,
            20,58,69,48,78,39,48,1,66,18,86,93,52,92,39,77,
        ],
    }
    for sigma in (0, 1, -1):
        matrix = [
            [(b0[i][j] + sigma * b1[i][j]) % P for j in range(48)]
            for i in range(48)
        ]
        pivots = elimination_pivots(matrix)
        assert pivots == expected[sigma]
        assert all(pivots)


def check_parameter_and_valuation_ledger() -> None:
    n, a, b, q, g, h = 48, 11, 7, 4, 4, 2
    L = n + a
    C = L + g
    H = C + h
    A = a + 2 * g
    assert (L, C, H, A) == (59, 63, 65, 19)
    assert L == n + b + q
    delta = Fraction(q + g + h, n)
    assert delta == Fraction(5, 24)
    assert delta / 2 + delta * delta / 8 == Fraction(505, 4608)

    pieces = [
        (Fraction(0), Fraction(25), lambda x: Fraction(96)),
        (Fraction(25), Fraction(29), lambda x: 146 - 2 * x),
        (Fraction(29), Fraction(65, 2), lambda x: Fraction(88)),
        (Fraction(65, 2), Fraction(69, 2), lambda x: 153 - 2 * x),
        (Fraction(69, 2), Fraction(40), lambda x: 222 - 4 * x),
        (Fraction(40), Fraction(58), lambda x: 182 - 3 * x),
        (Fraction(58), Fraction(59), lambda x: 124 - 2 * x),
        (Fraction(59), Fraction(65), lambda x: 65 - x),
    ]
    area = Fraction(0)
    for left, right, function in pieces:
        area += (right - left) * (function(left) + function(right)) / 2
    assert area == Fraction(8609, 2)


def central_binomial_c(index: int) -> Fraction:
    if index < 0:
        return Fraction(0)
    return Fraction(factorial(2 * index), 4**index * factorial(index) ** 2)


def integer_poly_add(a: list[int], b: list[int], scale: int = 1) -> list[int]:
    size = max(len(a), len(b))
    out = [0] * size
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += scale * value
    while out and out[-1] == 0:
        out.pop()
    return out or [0]


def integer_poly_shift_down(a: list[int]) -> list[int]:
    assert a[0] == 0
    return a[1:] or [0]


def integer_poly_mul_one_minus_t(a: list[int], power: int) -> list[int]:
    out = a[:]
    for _ in range(power):
        out = integer_poly_add(out + [0], [0] + out, scale=-1)
    return out


def check_taylor_contact_at_base_scale() -> None:
    # N=1 is the fixed row packet used in the nonvanishing certificate.
    C, h, g, L = 63, 2, 4, 59
    t_cheb = [[0] * 63 + [1], [0] * 62 + [1]]
    u_cheb = [[0], [0] * 63 + [1]]
    for degree in range(2, 45):
        next_t = integer_poly_add(
            [2 * value for value in integer_poly_shift_down(t_cheb[-1])],
            t_cheb[-2],
            scale=-1,
        )
        next_u = integer_poly_add(
            [2 * value for value in integer_poly_shift_down(u_cheb[-1])],
            u_cheb[-2],
            scale=-1,
        )
        t_cheb.append(next_t)
        u_cheb.append(next_u)

    for row in range(48):
        degree = abs(row - g)
        p_row = integer_poly_mul_one_minus_t(t_cheb[degree], h)
        sign = 0 if row == g else (1 if row > g else -1)
        d_row = [sign * value for value in integer_poly_mul_one_minus_t(u_cheb[degree], h)]
        for column in range(7, L):
            zeta_coefficient = Fraction(
                d_row[column] if column < len(d_row) else 0
            )
            series_coefficient = sum(
                Fraction(coefficient) * central_binomial_c((column - i - 1) // 2)
                for i, coefficient in enumerate(p_row)
                if column - i - 1 >= 0 and (column - i - 1) % 2 == 0
            )
            assert series_coefficient == zeta_coefficient


def derangement(n: int) -> int:
    if n == 0:
        return 1
    if n == 1:
        return 0
    previous_previous, previous = 1, 0
    for k in range(2, n + 1):
        previous_previous, previous = previous, (k - 1) * (
            previous + previous_previous
        )
    return previous


def check_e_plus_pi_residue_candidate() -> None:
    # New transferable fact: at high base-p digits the factorial term dies
    # and the derangement moment reduces to a residue-only S-channel.
    for prime in (3, 5, 7, 11, 13):
        for block in range(1, prime):
            for residue in range(prime):
                index = block * prime + residue
                assert derangement(index) % prime == (
                    (-1) ** block * derangement(residue)
                ) % prime
                signed_derangement = (-1) ** index * derangement(index)
                assert signed_derangement % prime == (
                    (-1) ** residue * derangement(residue)
                ) % prime
                assert factorial(index) % prime == 0


if __name__ == "__main__":
    check_parameter_and_valuation_ledger()
    check_taylor_contact_at_base_scale()
    check_fixed_nonvanishing_certificate()
    check_e_plus_pi_residue_candidate()
    print("PASS: Note 2050 Catalan determinant extraction")
    print("  parameter ratios and finite-place constants are exact")
    print("  all base-scale Taylor-contact cancellations hold")
    print("  the three 48 by 48 fixed matrices reproduce every mod-101 pivot")
    print("  the e+pi derangement moment has a residue-only high-digit reduction")
