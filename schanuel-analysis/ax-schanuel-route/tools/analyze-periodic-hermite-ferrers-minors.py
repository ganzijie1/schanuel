#!/usr/bin/env python3
"""Fast Newton--CRT analysis of Note 1509's periodic Hermite minors.

Unlike the dense inverse checker, this constructs only the top Ferrers
coefficients.  Modular scans reach D=40 quickly.  Selected cases can be
recomputed over Q to certify ranks, determinant signs, and numerator factors.
"""

from __future__ import annotations

from argparse import ArgumentParser
from fractions import Fraction
from math import comb, factorial

from flint import fmpq, fmpq_mat, fmpq_poly, nmod_mat, nmod_poly
from sympy import factorint


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def lengths(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        top = (d + 1) ** 2
        answer = [top]
        for j in range(1, d + 1):
            answer += [top - j * j] * 2
        return answer
    d = (D - 1) // 2
    top = (d + 1) * (d + 2)
    answer = []
    for j in range(d + 1):
        answer += [top - j * (j + 1)] * 2
    return answer


def central_order(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        answer = [d]
        for j in range(1, d + 1):
            answer += [d - j, d + j]
        return answer
    d = (D - 1) // 2
    answer = []
    for j in range(d + 1):
        answer += [d - j, d + 1 + j]
    return answer


def capacity(D: int, h: int) -> int:
    T = tau(D) - h
    return sum(max(0, width + v - T) for v, width in enumerate(lengths(D)))


def target_rank(D: int, h: int) -> int:
    return (tau(D) - h - 1) // (D + 1)


def minimum_capacity_depth(D: int) -> int:
    # R depends on h, as in Note 1509.
    return next(h for h in range(tau(D)) if capacity(D, h) >= target_rank(D, h))


def poly_product(D: int, s: int, x, one):
    m = D - s + 1
    answer = one
    for k in range(s + 1):
        answer *= (x - k) ** m
    return answer


def periodic_hermite(
    D: int, s: int, r: int, x, zero, one, scalar,
    modulus: int | None,
):
    """The local interpolant H_(s,r) from Note 1509, equation (4.2)."""
    m = D - s + 1
    if r >= m:
        return zero
    factors = [(x - k) ** m for k in range(s + 1)]
    Q = one
    for f in factors:
        Q *= f
    answer = zero
    inverse_factorial = scalar(Fraction(1, factorial(r)))
    for k, f in enumerate(factors):
        quotient = Q // f
        # Expand quotient^(-1) directly in z=x-k.  Besides being faster
        # over Q than a polynomial xgcd, this works over Z/p^2, where a
        # field-normalized nmod_poly gcd need not exist.
        inverse_series = [scalar(Fraction(1))] + [scalar(Fraction(0))] * (m - 1)
        for ell in range(s + 1):
            if ell == k:
                continue
            if modulus is None:
                delta = k - ell
                factor = [
                    scalar(Fraction(
                        (-1) ** degree * comb(m + degree - 1, degree),
                        delta ** (m + degree),
                    ))
                    for degree in range(m)
                ]
            else:
                delta = (k - ell) % modulus
                delta_inverse = pow(delta, -1, modulus)
                factor = [
                    ((-1) ** degree * comb(m + degree - 1, degree)
                     * pow(delta_inverse, m + degree, modulus)) % modulus
                    for degree in range(m)
                ]
            following = [scalar(Fraction(0))] * m
            for i, left in enumerate(inverse_series):
                for j, right in enumerate(factor[:m - i]):
                    following[i + j] += left * right
                    if modulus is not None:
                        following[i + j] %= modulus
            inverse_series = following
        shifted = [scalar(Fraction(0))] * r + [
            value * inverse_factorial
            for value in inverse_series[:m - r]
        ]
        # Compose sum shifted[j] z^j explicitly; nmod_poly composition
        # is avoided because its API differs across python-flint builds.
        residue = zero
        z = x - k
        power = one
        for value in shifted:
            residue += power * value
            power *= z
        residue %= f
        answer += quotient * residue
    return answer % Q


def top_matrix(
    D: int,
    h: int,
    modulus: int | None,
    row_limit: int | None = None,
):
    """Construct U B^(-1)|_high by central Newton interpolation."""
    if modulus is None:
        Poly = fmpq_poly
        x = Poly([0, 1])
        zero, one = Poly([]), Poly([1])

        def scalar(value):
            return fmpq(value.numerator, value.denominator)

    else:
        Poly = lambda values: nmod_poly(values, modulus)
        x = Poly([0, 1])
        zero, one = Poly([]), Poly([1])

        def scalar(value):
            return (value.numerator % modulus) * pow(value.denominator, -1, modulus) % modulus

    sigma = central_order(D)
    row_lengths = lengths(D)
    T = tau(D) - h
    R = target_rank(D, h)
    if row_limit is not None:
        # An explicit row request is also used at T=0 to reconstruct U_1 in
        # the complete interpolation quotient, where target_rank is not the
        # relevant prefix count.
        assert row_limit >= 0
        R = row_limit

    # Newton polynomials C_v(S), recorded by their monomial coefficients.
    newton_coefficients: list[list] = []
    current = [scalar(Fraction(1))]
    for v in range(D + 1):
        newton_coefficients.append(current)
        node = sigma[v]
        following = [scalar(Fraction(0))] * (len(current) + 1)
        for j, value in enumerate(current):
            following[j] += -node * value
            following[j + 1] += value
        current = following

    local_cache = {}
    rows = []
    high = [
        (q, v)
        for v, width in enumerate(row_lengths)
        for q in range(width)
        if q + v >= T
    ]
    for r in range(1, R + 1):
        coefficients = []
        for v, s in enumerate(sigma):
            Q = poly_product(D, s, x, one)
            previous_value = zero
            for q, coefficient in enumerate(coefficients):
                value = 1
                for u in range(q):
                    value *= s - sigma[u]
                previous_value = (previous_value + coefficient * value) % Q
            denominator = 1
            for u in range(v):
                denominator *= s - sigma[u]
            key = (s, r)
            if key not in local_cache:
                local_cache[key] = periodic_hermite(
                    D, s, r, x, zero, one, scalar, modulus
                )
            correction = (local_cache[key] - previous_value) % Q
            if modulus is None:
                correction *= fmpq(1, denominator)
            else:
                correction *= pow(denominator % modulus, -1, modulus)
            coefficients.append(correction % Q)

        values = {label: scalar(Fraction(0)) for label in high}
        for j, coefficient in enumerate(coefficients):
            polynomial = list(coefficient)
            for v, value in enumerate(newton_coefficients[j]):
                if not value:
                    continue
                q0 = max(0, T - v)
                for q in range(q0, min(len(polynomial), row_lengths[v])):
                    values[q, v] += value * polynomial[q]
        rows.append([values[label] for label in high])

    if modulus is None:
        matrix = fmpq_mat(rows)
    else:
        matrix = nmod_mat(rows, modulus)
    return high, matrix


def canonical_pivots(matrix) -> list[int]:
    pivots = []
    old_rank = 0
    for j in range(matrix.ncols()):
        candidate = select_columns(matrix, pivots + [j])
        new_rank = candidate.rank()
        if new_rank > old_rank:
            pivots.append(j)
            old_rank = new_rank
        if old_rank == matrix.nrows():
            break
    return pivots


def select_columns(matrix, selected: list[int]):
    rows = [
        [matrix[i, j] for j in selected]
        for i in range(matrix.nrows())
    ]
    if isinstance(matrix, nmod_mat):
        return nmod_mat(rows, matrix.modulus())
    return fmpq_mat(rows)


def exact_record(D: int, h: int):
    high, matrix = top_matrix(D, h, None)
    pivots = canonical_pivots(matrix)
    rank = matrix.rank()
    if rank == matrix.nrows():
        determinant = select_columns(matrix, pivots).det()
        numerator = int(determinant.p)
        denominator = int(determinant.q)
        factors = factorint(abs(numerator))
        sign = 1 if numerator > 0 else -1
    else:
        determinant = None
        denominator = None
        factors = None
        sign = 0
    return {
        "D": D,
        "h": h,
        "R": matrix.nrows(),
        "capacity": matrix.ncols(),
        "rank": rank,
        "pivots": [high[j] for j in pivots],
        "determinant": determinant,
        "sign": sign,
        "numerator_factors": factors,
        "denominator": denominator,
    }


def modular_scan(through: int, primes: list[int]):
    records = []
    for D in range(3, through + 1):
        h = minimum_capacity_depth(D)
        ranks = []
        first_high = first_matrix = None
        for prime in primes:
            high, matrix = top_matrix(D, h, prime)
            ranks.append(matrix.rank())
            if first_matrix is None:
                first_high, first_matrix = high, matrix
        pivots = canonical_pivots(first_matrix)
        record = (
            D,
            h,
            first_matrix.nrows(),
            first_matrix.ncols(),
            tuple(ranks),
            tuple(first_high[j] for j in pivots),
        )
        records.append(record)
        print(record)
    return records


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through", type=int, default=40)
    parser.add_argument("--primes", type=int, nargs="+", default=[1_000_003, 1_000_033])
    parser.add_argument("--exact", type=int, nargs="*", default=[20, 23, 25])
    args = parser.parse_args()
    modular_scan(args.through, args.primes)
    for D in args.exact:
        record = exact_record(D, minimum_capacity_depth(D))
        print("EXACT", record)


if __name__ == "__main__":
    main()
