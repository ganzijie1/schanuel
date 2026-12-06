"""Exact first Fitting data for the four rational CDT Hadamard germs."""

from fractions import Fraction
from itertools import combinations
import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def uv(a: int, count: int):
    u = [Fraction(1), Fraction(a)]
    v = [Fraction(0), Fraction(1)]
    for n in range(1, count - 1):
        u.append((a * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((a * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def main():
    count = 18
    u3, v3 = uv(3, count)
    u2, v2 = uv(2, count)
    rational_rows = []
    integral_rows = []
    row_scales = []
    for n in range(count):
        row = [u3[n] * u2[n], v3[n] * u2[n], u3[n] * v2[n], v3[n] * v2[n]]
        scale = math.lcm(*(entry.denominator for entry in row))
        rational_rows.append(row)
        integral_rows.append([int(scale * entry) for entry in row])
        row_scales.append(scale)

    first = sp.Matrix(rational_rows[:4])
    assert first.det() == sp.Rational(-25, 12)
    assert row_scales[:4] == [1, 1, 4, 18]
    first_integral = sp.Matrix(integral_rows[:4])
    assert first_integral.det() == -150
    snf = smith_normal_form(first_integral, domain=ZZ)
    assert snf == sp.diag(1, 1, 1, 150)

    expected_gcd = {4: 150, 5: 150, 6: 30, 7: 10, 8: 10, 9: 10,
                    10: 10, 11: 10, 12: 10, 13: 10, 14: 10, 15: 10,
                    16: 10, 17: 10, 18: 10}
    observed = {}
    for prefix in range(4, count + 1):
        fitting_gcd = 0
        for indices in combinations(range(prefix), 4):
            determinant = abs(int(sp.Matrix([integral_rows[i] for i in indices]).det(method="domain-ge")))
            fitting_gcd = math.gcd(fitting_gcd, determinant)
        observed[prefix] = fitting_gcd
    assert observed == expected_gcd

    # The empirical edge relation in the minimally cleared rows.
    assert all((row[1] + row[2]) % 5 == 0 for row in integral_rows)

    print("first rational determinant =", first.det())
    print("first row scales =", row_scales[:4])
    print("first Smith form =", snf.diagonal())
    print("prefix Fitting gcds =", observed)
    print("mod 5 edge kernel: X + Y = 0 (checked through n=17)")
    print("PASS: a genuine 5-primary two-edge Fitting class survives the tested prefixes")


if __name__ == "__main__":
    main()
