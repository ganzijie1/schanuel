#!/usr/bin/env python3
"""Checks for Note 1962's base-row principal-angle audit."""

import mpmath as mp
import sympy as sp


def exact_grams(scale, order):
    L, M, s = 59 * scale, 59 * scale - 1, 7 * scale
    rho = [sp.Integer(1)]
    for k in range(M):
        rho.append(rho[-1] * sp.Rational(
            2 * L - k, (L + s - k) * (2 * L - k - 1)))
    E, O = sp.zeros(order), sp.zeros(order)
    for k, weight in enumerate(rho):
        y = sp.Rational(M - k, M)
        v = sp.Matrix([y ** j for j in range(order)])
        if k % 2:
            O += weight * v * v.T
        else:
            E += weight * v * v.T
    return E, O


def check_exact_obstructions():
    # Exact Lagrange/Cauchy factorization of the tail graph.
    for m in range(1, 7):
        for k in range(m, m + 6):
            for j in range(m):
                lhs = sp.binomial(k, j) * sp.binomial(k - j - 1, m - 1 - j)
                rhs = (m * sp.binomial(k, m) * sp.binomial(m - 1, j)
                       / sp.Rational(k - j))
                assert sp.factor(lhs - rhs) == 0

    # The Cauchy kernel has the strict sign-regular minor orientation.
    rows = [7, 8, 10]
    columns = [0, 2, 4]
    for size in range(1, 4):
        minor = sp.Matrix(size, size,
                          lambda i, j: sp.Rational(1, rows[i] - columns[j]))
        assert sp.sign(minor.det(method="domain-ge")) == (-1) ** (size * (size - 1) // 2)

    # Both positive pieces have positive leading minors.
    for order in range(1, 5):
        E, O = exact_grams(1, order)
        assert all(E[:j, :j].det(method="domain-ge") > 0
                   for j in range(1, order + 1))
        assert all(O[:j, :j].det(method="domain-ge") > 0
                   for j in range(1, order + 1))

    # The obvious quotient is not an oscillatory/nonnegative matrix.
    E2, O2 = exact_grams(1, 2)
    T2 = E2.inv() * O2
    assert T2[1, 1] < 0
    E3, O3 = exact_grams(1, 3)
    T3 = E3.inv() * O3
    assert T3.extract([0, 2], [0, 1]).det(method="domain-ge") < 0

    # Strict TP alone cannot fix the threshold: positive odd row
    # rescaling preserves all Vandermonde signs but flips the m=1 count.
    even_mass = E2[0, 0]
    odd_mass = O2[0, 0]
    assert odd_mass / (even_mass + odd_mass) < sp.Rational(1, 2)
    factor = sp.ceiling(even_mass / odd_mass) + 1
    assert factor * odd_mass / (even_mass + factor * odd_mass) > sp.Rational(1, 2)


def numerical_grams(scale, order, rho):
    M = 59 * scale - 1
    E, O = mp.matrix(order), mp.matrix(order)
    for k, weight in enumerate(rho):
        y = mp.mpf(M - k) / M
        powers = [y ** j for j in range(order)]
        target = O if k % 2 else E
        for i in range(order):
            for j in range(i, order):
                target[i, j] += weight * powers[i] * powers[j]
    for target in (E, O):
        for i in range(order):
            for j in range(i):
                target[i, j] = target[j, i]
    return E, O


def check_complete_scans():
    mp.mp.dps = 140
    expected_margins = [
        mp.mpf("0.3004685"), mp.mpf("0.1835039"),
        mp.mpf("0.1155937"), mp.mpf("0.0752689")]
    for scale in range(1, 5):
        L, M, s = 59 * scale, 59 * scale - 1, 7 * scale
        rho = [mp.mpf(1)]
        for k in range(M):
            ratio = mp.mpf(2 * L - k) / (
                (L + s - k) * (2 * L - k - 1))
            rho.append(rho[-1] * ratio)
        closest = mp.inf
        previous = None
        for order in range(1, 4 * scale + 1):
            E, O = numerical_grams(scale, order, rho)
            chol = mp.cholesky(E + O)
            inverse = chol ** -1
            C = inverse * O * inverse.T
            values = list(mp.eigsy(C, eigvals_only=True))
            assert all(0 < value < 1 for value in values)
            assert sum(value > mp.mpf("0.5") for value in values) == order // 2
            closest = min(closest, min(abs(value - mp.mpf("0.5"))
                                       for value in values))
            if previous is not None:
                # Ritz interlacing for nested polynomial spaces.
                assert all(values[j] <= previous[j] <= values[j + 1]
                           for j in range(order - 1))
            previous = values
        assert closest > expected_margins[scale - 1]
        print("N=%d closest threshold margin: %s" %
              (scale, mp.nstr(closest, 12)))


def check_truncated_krein_pivots():
    """The stronger graph-inertia path passes throughout N<=4."""
    mp.mp.dps = 100
    for scale in range(1, 5):
        L, M, s = 59 * scale, 59 * scale - 1, 7 * scale
        rho = [mp.mpf(1)]
        for k in range(M):
            rho.append(rho[-1] * mp.mpf(2 * L - k) /
                       ((L + s - k) * (2 * L - k - 1)))
        minimum = mp.inf
        for order in range(1, 4 * scale + 1):
            K = mp.matrix(order)
            for k in range(order):
                y = mp.mpf(k) / M
                v = mp.matrix([y ** j for j in range(order)])
                K += (-1) ** k * rho[k] * (v * v.T)
            inverse = K ** -1
            for k in range(order, M + 1):
                y = mp.mpf(k) / M
                v = mp.matrix([y ** j for j in range(order)])
                signed_weight = (-1) ** k * rho[k]
                pivot = 1 + signed_weight * (v.T * inverse * v)[0]
                assert pivot > 0
                minimum = min(minimum, pivot)
                inverse -= (signed_weight / pivot) * (
                    inverse * v * v.T * inverse)
        print("N=%d minimum truncated Krein pivot: %s" %
              (scale, mp.nstr(minimum, 12)))


if __name__ == "__main__":
    check_exact_obstructions()
    check_complete_scans()
    check_truncated_krein_pivots()
    print("Note 1962 principal-angle checks: PASS")
