#!/usr/bin/env python3
"""Exact and asymptotic checks for the anchored Hermite--Pade literature audit."""

from fractions import Fraction
from math import comb, factorial, gcd, log


def determinant(matrix):
    """Fraction-free enough for the small exact matrices used here."""
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    det = Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        value = a[col][col]
        det *= value
        for j in range(col, n):
            a[col][j] /= value
        for r in range(col + 1, n):
            value = a[r][col]
            if value:
                for j in range(col, n):
                    a[r][j] -= value * a[col][j]
    assert det.denominator == 1
    return det.numerator


def falling(h, r):
    if r > h:
        return 0
    answer = 1
    for k in range(r):
        answer *= h - k
    return answer


def balanced_matrix(s):
    assert s % 2 == 0
    m = s // 2
    size = s * m
    return [
        [falling(h, r) * (j ** (h - r)) if h >= r else 0
         for j in range(s) for r in range(m)]
        for h in range(size)
    ]


def balanced_formula(s):
    m = s // 2
    answer = 1
    for _j in range(s):
        for r in range(m):
            answer *= factorial(r)
    for i in range(s):
        for j in range(i + 1, s):
            answer *= (j - i) ** (m * m)
    return answer


def exact_determinant_checks():
    for s in (2, 4, 6):
        actual = abs(determinant(balanced_matrix(s)))
        expected = balanced_formula(s)
        assert actual == expected
        print(f"s={s}: balanced determinant formula PASS, digits={len(str(actual))}")


def log_vandermonde_factor(s):
    m = s // 2
    return m * m * sum((s - d) * log(d) for d in range(1, s))


def matala_surrogate_logs(s):
    """Favorable formal substitution; not an identification with the target matrix."""
    assert s % 2 == 0
    m = s // 2
    total_constraints = s * m
    L = s * s
    log_divisor = sum(comb(m, 2) * log(a) for a in range(1, s + 1))
    log_divisor += log_vandermonde_factor(s)
    # From sum_h binom(L+i,h)a^(L-h) <= (a+1)^(L+i).
    log_row_product_upper = sum(
        (L + i) * log(a + 1)
        for a in range(1, s + 1)
        for i in range(1, m + 1)
    )
    nullity = L + 1 - total_constraints
    log_height_upper = (log_row_product_upper - log_divisor) / nullity
    return log_divisor, log_height_upper


def lcm_upto(n):
    answer = 1
    for k in range(1, n + 1):
        answer = answer * k // gcd(answer, k)
    return answer


def scale_checks():
    print("s  logD/(s^4 log s)  surrogate_logH/(s^2 log s)  central/s^2  logLCM/s^2")
    for s in (10, 20, 40, 80):
        log_d, surrogate = matala_surrogate_logs(s)
        central = (s // 2) * log(comb(s, s // 2))
        T = s * s // 2
        log_lcm = log(lcm_upto(T))
        print(
            f"{s:2d} {log_d/(s**4*log(s)):.6f} "
            f"{surrogate/(s**2*log(s)):.6f} "
            f"{central/s**2:.6f} {log_lcm/s**2:.6f}"
        )
        assert central >= (log(2) / 2) * s * s - 2 * s * log(s)
        assert log_lcm >= (T - 1) * log(2)


if __name__ == "__main__":
    exact_determinant_checks()
    scale_checks()
    print("ALL_HERMITE_PADE_MINOR_GCD_LITERATURE_CHECKS_PASS")
