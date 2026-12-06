#!/usr/bin/env python3
"""Checks for Note 1430's true-log mixed-radix endpoint determinant."""

from math import comb, factorial, lgamma, log

import sympy as sp


def pairs_and_degrees(D):
    L = D + 1
    pairs = sorted(
        ((i, j) for i in range(D + 1) for j in range(D + 1 - i)),
        key=lambda z: z[0] * L + z[1],
    )
    return pairs, [i * L + j for i, j in pairs]


def falling_derivative(k, p, q, modulus=None):
    """p-th derivative of (x)_k at q, by expansion around q."""
    c = [1] + [0] * p
    for r in range(k):
        a = q - r
        for z in range(p, 0, -1):
            c[z] = a * c[z] + c[z - 1]
            if modulus:
                c[z] %= modulus
        c[0] *= a
        if modulus:
            c[0] %= modulus
    ans = c[p] * factorial(p)
    return ans % modulus if modulus else ans


def integer_matrix(D, modulus=None):
    pairs, degrees = pairs_and_degrees(D)
    return [
        [falling_derivative(k, p, q, modulus) for p, q in pairs]
        for k in degrees
    ]


def vandermonde_factor(D):
    value = 1
    for q in range(D + 1):
        m = D - q + 1
        for p in range(m):
            value *= factorial(p)
    for q in range(D + 1):
        for r in range(q + 1, D + 1):
            value *= (r - q) ** ((D - q + 1) * (D - r + 1))
    return value


def det_mod(matrix, prime):
    a = [[x % prime for x in row] for row in matrix]
    n, ans = len(a), 1
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            ans = -ans
        value = a[col][col]
        ans = ans * value % prime
        inverse = pow(value, -1, prime)
        for r in range(col + 1, n):
            multiple = a[r][col] * inverse % prime
            for j in range(col, n):
                a[r][j] = (a[r][j] - multiple * a[col][j]) % prime
    return ans % prime


def vprime(n, prime):
    ans = 0
    while n and n % prime == 0:
        n //= prime
        ans += 1
    return ans


def log_K_V(D):
    pairs, degrees = pairs_and_degrees(D)
    log_k = sum(lgamma(k + 1) for k in degrees)
    log_v = 0.0
    for q in range(D + 1):
        for p in range(D - q + 1):
            log_v += lgamma(p + 1)
    for q in range(D + 1):
        for r in range(q + 1, D + 1):
            log_v += (D - q + 1) * (D - r + 1) * log(r - q)
    return log_k, log_v


def main():
    x = sp.symbols("x")
    # Derivative and signed-Stirling identities.
    for k in range(9):
        polynomial = sp.prod(x - r for r in range(k))
        for p in range(k + 1):
            for q in range(5):
                direct = int(sp.diff(polynomial, x, p).subs(x, q))
                assert direct == falling_derivative(k, p, q)
                stirling = factorial(p) * sum(
                    int(sp.functions.combinatorial.numbers.stirling(
                        k, r, kind=1, signed=True
                    ))
                    * comb(r, p) * q ** (r - p)
                    for r in range(p, k + 1)
                )
                assert direct == stirling

    expected_psi = {1: 1, 2: 11, 3: 2030316}
    prime = 1_000_000_007
    for D in range(1, 13):
        pairs, degrees = pairs_and_degrees(D)
        n = len(degrees)
        lam = [degrees[n - 1 - r] - (n - 1 - r) for r in range(n)]
        expected_lam = []
        for k in range(D, 1, -1):
            expected_lam.extend([comb(k, 2)] * (D - k + 1))
        expected_lam.extend([0] * (n - len(expected_lam)))
        assert lam == expected_lam
        size = comb(D + 2, 4)
        inversions = D * (D + 1) ** 2 * (D + 2) // 12
        assert sum(lam) == size

        matrix_mod = integer_matrix(D, prime)
        determinant_mod = det_mod(matrix_mod, prime)
        assert determinant_mod != 0

        if D <= 6:
            matrix = integer_matrix(D)
            determinant = int(
                sp.polys.matrices.DomainMatrix.from_list_sympy(n, n, matrix).det()
            )
            predicted_sign = -1 if (inversions + size) % 2 else 1
            assert (1 if determinant > 0 else -1) == predicted_sign
            V = vandermonde_factor(D)
            psi = abs(determinant) // V
            assert abs(determinant) == V * psi and psi > 0
            if D in expected_psi:
                assert psi == expected_psi[D]

            K = 1
            for degree in degrees:
                K *= factorial(degree)
            assert K % V == 0
            rational_det = sp.Rational(determinant, K)
            for ell in list(sp.factorint(K)):
                lhs = max(0, vprime(K, ell) - vprime(abs(determinant), ell))
                rhs = vprime(sp.denom(rational_det), ell)
                assert lhs == rhs

    # Leading constants: log K -> 1/3 and log V -> 1/8.
    for D, tolerance in ((100, 0.22), (300, 0.12)):
        log_k, log_v = log_K_V(D)
        scale = D**4 * log(D)
        assert abs(log_k / scale - 1 / 3) < tolerance
        assert abs(log_v / scale - 1 / 8) < tolerance
        assert abs((log_k - log_v) / scale - 5 / 24) < tolerance

    print("PASS: true-log endpoint factorial-Schur checks and ledger")


if __name__ == "__main__":
    main()
