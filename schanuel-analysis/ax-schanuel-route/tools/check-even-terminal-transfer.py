#!/usr/bin/env python3
"""Exact block audit for even-degree terminal restricted logarithmic kernels.

In homogeneous coordinates x=1+b, y=1+c and leaf coordinates
    a=z, x=exp(w), y=exp(w+z),
a degree-D polynomial restricts as sum_s exp(s*w) R_s(z), where
    R_s(z)=sum_{k=0}^s sum_{i=0}^{D-s} h[s,k,i] z^i exp(k*z).
The raw (p,q) jet is sum_s s^p R_s^(q)(0).  All computations below are
over Z and Q; finite rank patterns are explicitly labelled as experiments.
"""

import argparse
from fractions import Fraction
from math import comb, factorial, gcd, log

from flint import fmpz_mat


def lcm(a, b):
    return a // gcd(a, b) * b


def local_inverse_series(s, m, k):
    """Coefficients below u^m of prod_(ell!=k)(k-ell+u)^(-m)."""
    ans = [Fraction(1)] + [Fraction(0)] * (m - 1)
    for ell in range(s + 1):
        if ell == k:
            continue
        delta = k - ell
        factor = [Fraction((-1) ** r * comb(m + r - 1, r),
                           delta ** (m + r))
                  for r in range(m)]
        nxt = [Fraction(0)] * m
        for i, x in enumerate(ans):
            for j, y in enumerate(factor[:m - i]):
                nxt[i + j] += x * y
        ans = nxt
    return ans


def rational_remainder(s, m, numerator):
    """Inverse Laplace coefficients for P(t)/prod_(k=0)^s(t-k)^m.

    numerator is a function returning the local coefficients of P(k+u).
    The result maps (k,i) to the coefficient of z^i exp(kz).
    """
    result = {}
    for k in range(s + 1):
        inverse = local_inverse_series(s, m, k)
        local_num = numerator(k)
        local = [Fraction(0)] * m
        for i, x in enumerate(inverse):
            for j, y in enumerate(local_num):
                if i + j < m:
                    local[i + j] += x * y
        for pole_order in range(1, m + 1):
            power = pole_order - 1
            partial = local[m - pole_order]
            if partial:
                result[k, power] = partial / factorial(power)
    return result


def primitive_fraction_vector(values):
    denominator = 1
    for value in values:
        denominator = lcm(denominator, value.denominator)
    integers = [value.numerator * (denominator // value.denominator)
                for value in values]
    content = gcd_many(integers)
    integers = [x // content for x in integers]
    first = next(x for x in integers if x)
    if first < 0:
        integers = [-x for x in integers]
    return integers


def explicit_transfer_vector(D, cols):
    """The three-block (1,-2,1) Mahler transfer for D=2d."""
    d = D // 2
    left = rational_remainder(d - 1, d + 2, lambda k: [Fraction(1)])
    centre = rational_remainder(
        d, d + 1, lambda k: [Fraction(k) - Fraction(d, 2), Fraction(1)])
    right = rational_remainder(d + 1, d, lambda k: [Fraction(1)])
    qvector = []
    for s, k, i in cols:
        if s == d - 1:
            qvector.append(left.get((k, i), Fraction(0)))
        elif s == d:
            qvector.append(-2 * centre.get((k, i), Fraction(0)))
        elif s == d + 1:
            qvector.append(right.get((k, i), Fraction(0)))
        else:
            qvector.append(Fraction(0))
    return primitive_fraction_vector(qvector)


def columns(D):
    return [(s, k, i)
            for s in range(D + 1)
            for k in range(s + 1)
            for i in range(D - s + 1)]


def exp_poly_derivative(k, i, q):
    if q < i:
        return 0
    return factorial(q) // factorial(q - i) * k ** (q - i)


def jet_matrix(D, T):
    cols = columns(D)
    rows = []
    labels = []
    for total in range(T):
        for p in range(total + 1):
            q = total - p
            rows.append([s ** p * exp_poly_derivative(k, i, q)
                         for s, k, i in cols])
            labels.append((p, q))
    return cols, labels, fmpz_mat(rows)


def primitive_terminal_vector(A):
    Z, nullity = A.nullspace()
    assert nullity == 1
    vector = [int(Z[j, 0]) for j in range(Z.nrows())]
    content = gcd_many(vector)
    vector = [x // content for x in vector]
    first = next(x for x in vector if x)
    if first < 0:
        vector = [-x for x in vector]
    assert gcd_many(vector) == 1
    return vector


def gcd_many(values):
    ans = 0
    for x in values:
        ans = gcd(ans, abs(int(x)))
    return ans


def block_derivatives(D, cols, vector, s, cutoff):
    block = {(k, i): vector[j]
             for j, (ss, k, i) in enumerate(cols) if ss == s and vector[j]}
    return [sum(value * exp_poly_derivative(k, i, q)
                for (k, i), value in block.items())
            for q in range(cutoff)], block


def first_nonzero(values):
    for i, value in enumerate(values):
        if value:
            return i
    return None


def next_raw_jet(D, cols, vector, T):
    block_cache = {}
    for s in range(D + 1):
        block_cache[s], _ = block_derivatives(D, cols, vector, s, T + 1)
    values = []
    for p in range(T + 1):
        q = T - p
        values.append(sum(s ** p * block_cache[s][q]
                          for s in range(D + 1)))
    return values


def rational_content(values):
    denominator = 1
    for value in values:
        denominator = lcm(denominator, value.denominator)
    ints = [value.numerator * (denominator // value.denominator)
            for value in values]
    return Fraction(gcd_many(ints), denominator)


def factor_integer(n):
    ans = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            ans.append((p, exponent))
        p += 1 if p == 2 else 2
    if n > 1:
        ans.append((n, 1))
    return ans


def translated_height(D, cols, vector):
    coeff = {}
    for value, (s, k, i) in zip(vector, cols):
        if not value:
            continue
        for pb in range(s - k + 1):
            for pc in range(k + 1):
                key = (i, pb, pc)
                coeff[key] = coeff.get(key, 0) + (
                    value * comb(s - k, pb) * comb(k, pc))
    return max(abs(x) for x in coeff.values()), coeff


def audit(D, verbose=True):
    assert D % 2 == 0
    d = D // 2
    T = (d + 1) ** 2
    cols, labels, A = jet_matrix(D, T)
    assert A.rank() == len(cols) - 1
    vector = primitive_terminal_vector(A)
    transfer_vector = explicit_transfer_vector(D, cols)
    assert transfer_vector == vector
    _, _, A_next = jet_matrix(D, T + 1)
    assert A_next.rank() == len(cols)

    profiles = []
    for s in range(D + 1):
        dimension = (s + 1) * (D - s + 1)
        assert dimension == T - (s - d) ** 2
        derivatives, block = block_derivatives(D, cols, vector, s,
                                               max(T + 1, dimension))
        order = first_nonzero(derivatives)
        # Coordinates in the jet-normalized confluent Mahler basis Phi_(s,r),
        # characterized by Phi_(s,r)^(q)(0)=delta_(r,q), q<dimension.
        mahler_coordinates = derivatives[:dimension]
        profiles.append((s, dimension, order, len(block), mahler_coordinates,
                         derivatives))

    raw = next_raw_jet(D, cols, vector, T)
    raw_content = gcd_many(raw)
    benchmark = Fraction(raw_content, factorial(T))
    hasse = [Fraction(value, factorial(p) * factorial(T - p))
             for p, value in enumerate(raw)]
    hasse_content = rational_content(hasse)
    factors = factor_integer(raw_content)
    large_factors = [(p, e) for p, e in factors if p > D]
    height, translated = translated_height(D, cols, vector)

    # Exact transfer-coordinate identities.  If C is the leading derivative
    # in either side block, the three leading coordinates are C,-2C,C.
    # The next side-block coordinates come from the first elementary
    # symmetric sum of the roots of their denominator polynomials.
    left_derivatives = profiles[d - 1][5]
    centre_derivatives = profiles[d][5]
    right_derivatives = profiles[d + 1][5]
    C = left_derivatives[T - 2]
    assert [left_derivatives[T - 2], centre_derivatives[T - 2],
            right_derivatives[T - 2]] == [C, -2 * C, C]
    left_ratio = Fraction(left_derivatives[T - 1], C)
    centre_ratio = Fraction(centre_derivatives[T - 1], -2 * C)
    right_ratio = Fraction(right_derivatives[T - 1], C)
    assert left_ratio == Fraction(d * (d - 1) * (d + 2), 2)
    assert centre_ratio == Fraction(d * d * (d + 2), 2)
    assert right_ratio == Fraction(d * (d + 1) * (d + 2), 2)
    expected_raw_over_C = [Fraction(d * (d + 2) * (d + 1) ** 2, 4),
                           Fraction(d * (d + 2)), Fraction(2)]
    assert [Fraction(raw[p], C) for p in range(3)] == expected_raw_over_C
    assert all(raw[p] == 0 for p in range(3, T + 1))
    assert C > 0 and all(p <= d + 1 for p, e in factor_integer(C))
    A_integer = expected_raw_over_C[0].numerator
    assert expected_raw_over_C[0].denominator == 1
    B_integer = d * (d + 2)
    epsilon = gcd_many([A_integer, B_integer, 2])
    assert epsilon == (2 if d % 2 == 0 else 1)
    assert raw_content == C * epsilon
    eta = gcd_many([A_integer, B_integer * T, T * (T - 1)])
    assert hasse_content == Fraction(C * eta, factorial(T))

    if verbose:
        print(f"D={D} d={d} columns={len(cols)} T={T} "
              f"logH={log(height):.6f}")
        print(" block_profile: s dimension order nonzero_terms "
              "first_Mahler_coordinates")
        for s, dimension, order, terms, coordinates, derivatives in profiles:
            nz = [(r, x) for r, x in enumerate(coordinates) if x]
            print(" ", s, dimension, order, terms, nz[:8])
        print(" raw_content=", raw_content)
        print(" raw_factors=", factors)
        print(" factors_gt_D=", large_factors)
        print(" raw_content/T!=", benchmark)
        print(" Hasse_content=", hasse_content)
        print(" log_normalized_height=",
              log(max(benchmark.numerator, benchmark.denominator)))
        print(" next_raw_jet=", raw)
        print(" transfer_coordinates=", {
            "leading": [1, -2, 1],
            "next": [left_ratio, -2 * centre_ratio, right_ratio],
            "next_jet_over_C": expected_raw_over_C,
            "epsilon": epsilon, "eta": eta,
        })
    return {
        "D": D, "T": T, "cols": cols, "vector": vector,
        "profiles": profiles, "raw": raw, "raw_content": raw_content,
        "factors": factors, "large_factors": large_factors,
        "benchmark": benchmark, "hasse_content": hasse_content,
        "height": height,
        "C": C, "epsilon": epsilon, "eta": eta,
        "transfer_coordinates": (left_ratio, centre_ratio, right_ratio),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degrees", nargs="*", type=int,
                        default=[2, 4, 6, 8, 10])
    args = parser.parse_args()
    for D in args.degrees:
        audit(D)


if __name__ == "__main__":
    main()
