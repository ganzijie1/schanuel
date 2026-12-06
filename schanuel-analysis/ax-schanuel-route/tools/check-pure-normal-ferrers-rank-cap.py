#!/usr/bin/env python3
from fractions import Fraction
from math import comb, gcd, lcm

from flint import fmpz_mat


def tau(D):
    return (D + 2) ** 2 // 4


def R_value(D):
    T = tau(D) - 1
    return (T - 1) // (D + 1)


def ferrers_lengths(D):
    t = tau(D)
    out = []
    if D % 2 == 0:
        out.append(t)
        j = 1
        while len(out) < D + 1:
            out.extend([t - j * j, t - j * j])
            j += 1
    else:
        j = 0
        while len(out) < D + 1:
            out.extend([t - j * (j + 1), t - j * (j + 1)])
            j += 1
    return out[: D + 1]


def high_box_count(D):
    T = tau(D) - 1
    return sum(max(0, length - max(0, T - v))
               for v, length in enumerate(ferrers_lengths(D)))


def expected_cap(D):
    if D == 1:
        return 3
    if D == 2:
        return 4
    return 5 if D % 2 == 0 else 6


def source_monomials(D):
    return [(i, j, n - i - j)
            for n in range(D + 1)
            for i in range(n + 1)
            for j in range(n - i + 1)]


def poly_mul(x, y, T):
    out = [Fraction(0) for _ in range(T)]
    for i, a in enumerate(x):
        if not a:
            continue
        for j, b in enumerate(y[: T - i]):
            if b:
                out[i + j] += a * b
    return out


def log_powers(D, T):
    L = [Fraction(0)] * T
    for q in range(1, T):
        L[q] = Fraction(1 if q % 2 else -1, q)
    powers = [[Fraction(0)] * T for _ in range(D + 1)]
    powers[0][0] = Fraction(1)
    for i in range(1, D + 1):
        powers[i] = poly_mul(powers[i - 1], L, T)
    return powers


def primitive_integer_row(row):
    den = 1
    for x in row:
        den = lcm(den, x.denominator)
    vals = [x.numerator * (den // x.denominator) for x in row]
    content = 0
    for x in vals:
        content = gcd(content, abs(x))
    if content:
        vals = [x // content for x in vals]
    return vals


def contact_matrix(D):
    T = tau(D) - 1
    mons = source_monomials(D)
    powers = log_powers(D, T)
    rows = []
    for total in range(T):
        for u in range(total + 1):
            v = total - u
            row = []
            for i, j, k in mons:
                value = Fraction(0)
                for split in range(i + 1):
                    ub = u - j
                    vc = v - k
                    if ub < 0 or vc < 0:
                        continue
                    if ub >= T or vc >= T:
                        continue
                    value += (comb(i, split)
                              * (-1 if (i - split) % 2 else 1)
                              * powers[i - split][ub]
                              * powers[split][vc])
                row.append(value)
            if any(row):
                rows.append(primitive_integer_row(row))
    return mons, fmpz_mat(rows)


def finite_rank_check(D):
    mons, A = contact_matrix(D)
    R = R_value(D)
    normal_rows = []
    for r in range(1, R + 1):
        normal_rows.append([1 if mon == (r, 0, 0) else 0
                            for mon in mons])
    augmented = fmpz_mat(list(A.table()) + normal_rows)
    return len(mons) - A.rank(), augmented.rank() - A.rank()


def main():
    for D in range(1, 501):
        assert high_box_count(D) == expected_cap(D), D

    even_fail = next(D for D in range(2, 501, 2)
                     if R_value(D) > high_box_count(D))
    odd_fail = next(D for D in range(3, 501, 2)
                    if R_value(D) > high_box_count(D))
    assert even_fail == 22
    assert odd_fail == 27

    print("Ferrers cap verified for D=1..500")
    print("first even failure:", even_fail, "R=", R_value(even_fail),
          "cap=", high_box_count(even_fail))
    print("first odd failure:", odd_fail, "R=", R_value(odd_fail),
          "cap=", high_box_count(odd_fail))

    for D in range(2, 11):
        kernel, increment = finite_rank_check(D)
        target = min(R_value(D), high_box_count(D))
        assert kernel == high_box_count(D), (D, kernel, high_box_count(D))
        assert increment == target, (D, increment, target)
        print("D=", D, "R=", R_value(D), "kernel=", kernel,
              "normal increment=", increment)


if __name__ == "__main__":
    main()
