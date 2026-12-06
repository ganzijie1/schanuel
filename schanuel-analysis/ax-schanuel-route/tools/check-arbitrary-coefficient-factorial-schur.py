#!/usr/bin/env python3
"""Exact checks for Note 1456's arbitrary coefficient-row theorem."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, gcd, log

import sympy as sp


def convolve(a, b, cutoff):
    out = [Fraction(0) for _ in range(cutoff + 1)]
    for r, x in enumerate(a):
        if x:
            for s, y in enumerate(b[: cutoff + 1 - r]):
                if y:
                    out[r + s] += x * y
    return out


def coefficient_det(D, rows):
    cutoff = max(rows)
    ell = [Fraction(0)] + [Fraction((-1) ** (r + 1), r)
                           for r in range(1, cutoff + 1)]
    powers = [[Fraction(1)] + [Fraction(0)] * cutoff]
    for _ in range(D):
        powers.append(convolve(powers[-1], ell, cutoff))
    columns = [(i, j) for j in range(D + 1)
               for i in range(D - j + 1)]
    matrix = []
    for s in rows:
        line = []
        for i, j in columns:
            value = sum(Fraction(comb(j, q)) * powers[i][s - q]
                        for q in range(min(j, s) + 1))
            line.append(sp.Rational(value.numerator, value.denominator))
        matrix.append(line)
    return sp.factor(sp.Matrix(matrix).det(method="domain-ge"))


def falling_alternant(D, rows):
    z = sp.symbols("z")
    columns = [(i, j) for j in range(D + 1)
               for i in range(D - j + 1)]
    falling = []
    for s in rows:
        polynomial = sp.prod(z - r for r in range(s))
        falling.append([sp.diff(polynomial, z, i).subs(z, j)
                        for i, j in columns])
    return int(sp.Matrix(falling).det(method="domain-ge"))


def partition_of(rows):
    N = len(rows)
    return tuple(rows[N - i] - (N - i) for i in range(1, N + 1))


def maximal_rows(D):
    N = comb(D + 2, 2)
    return tuple(range(D + 1)) + tuple(range(D + 2, 2 * N - D - 1, 2))


reports = {}
for D in range(1, 4):
    N = comb(D + 2, 2)
    base = tuple(range(N))
    # Three exact shapes: consecutive, one-row lift, and maximal cone shape.
    families = [base, base[:-1] + (N,), maximal_rows(D)]
    base_alt = falling_alternant(D, base)
    base_det = coefficient_det(D, base)
    assert base_det == sp.Rational(base_alt,
                                   sp.prod(factorial(s) for s in base))
    for rows in families:
        lam = partition_of(rows)
        assert all(lam[i] >= lam[i + 1] >= 0
                   for i in range(len(lam) - 1))
        mass = sum(rows) - N * (N - 1) // 2
        assert sum(lam) == mass
        alt = falling_alternant(D, rows)
        determinant = coefficient_det(D, rows)
        assert determinant == sp.Rational(
            alt, sp.prod(factorial(s) for s in rows))
        schur = sp.Rational(alt, base_alt)
        assert schur.q == 1
        assert determinant == base_det * schur * sp.Rational(
            sp.prod(factorial(s) for s in base),
            sp.prod(factorial(s) for s in rows))
        positive_cone = max((i + lam[i - 1]
                             for i in range(1, N + 1) if lam[i - 1]),
                            default=0) <= N - D
        assert positive_cone
        assert ((-1) ** mass) * int(schur) > 0
        q0 = int(sp.denom(base_det))
        q = int(sp.denom(determinant))
        assert q >= q0 // gcd(q0, abs(int(schur)))
        assert abs(int(schur)) <= (2 * N * N) ** mass

    maximum = families[-1]
    max_det = coefficient_det(D, maximum)
    reports[D] = {
        "max_rows_tail": maximum[-min(5, N):],
        "partition_mass": sum(partition_of(maximum)),
        "log_reduced_denominator": float(sp.log(sp.denom(max_det))),
        "D3_log_Dplus1": D ** 3 * log(D + 1),
    }

# Two additional exact maximal-family values, without the slower alternant.
for D in (4, 5):
    maximum = maximal_rows(D)
    max_det = coefficient_det(D, maximum)
    reports[D] = {
        "max_rows_tail": maximum[-5:],
        "partition_mass": sum(partition_of(maximum)),
        "log_reduced_denominator": float(sp.log(sp.denom(max_det))),
        "D3_log_Dplus1": D ** 3 * log(D + 1),
    }

# Exhaust the termwise collision inequality for small arbitrary row sets.
for N in range(1, 5):
    for rows in combinations(range(6), N):
        for T in range(1, 5):
            caps = [s // T for s in rows]
            for labels in product(*(range(c + 1) for c in caps)):
                residual = [s - T * a for s, a in zip(rows, labels)]
                surviving = True
                collision = 0
                for a in set(labels):
                    values = [residual[r] for r in range(N)
                              if labels[r] == a]
                    if len(values) != len(set(values)):
                        surviving = False
                        break
                    collision += len(values) * (len(values) - 1) // 2
                    assert sum(values) >= len(values) * (len(values) - 1) // 2
                if surviving:
                    W = T * sum(labels) + collision
                    assert W <= sum(rows)

print(reports)
print("PASS")
