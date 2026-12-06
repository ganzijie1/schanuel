#!/usr/bin/env python3
"""Exact finite-order audit for the mixed exp/log packet in Note 1808."""

from math import factorial

import sympy as sp


def coeff(r: int, i: int, j: int, k: int = 0) -> sp.Rational:
    """[z^r] z^k exp(i z) log(1+z)^j, using the Stirling formula."""
    if r < k:
        return sp.Rational(0)
    m = r - k
    total = 0
    for n in range(j, m + 1):
        total += (
            sp.binomial(m, n)
            * sp.functions.combinatorial.numbers.stirling(n, j, kind=1, signed=True)
            * i ** (m - n)
        )
    return sp.Rational(factorial(j) * total, factorial(m))


def main() -> None:
    z = sp.symbols("z")

    # Compare the exact formula with direct series at small orders.
    for i in range(3):
        for j in range(3):
            direct = sp.series(sp.exp(i * z) * sp.log(1 + z) ** j, z, 0, 10).removeO()
            for r in range(10):
                assert sp.expand(direct).coeff(z, r) == coeff(r, i, j)
                assert sp.Rational(coeff(r, i, j) * factorial(r)).q == 1

    # Verify the closed logarithmic derivative module symbolically.
    alpha, gamma = sp.symbols("alpha gamma", nonzero=True)
    x = 1 + gamma * z
    E = sp.exp(alpha * z)
    G = sp.log(x)
    for i in range(3):
        for j in range(3):
            lhs = sp.simplify(x * sp.diff(E**i * G**j, z))
            rhs = i * alpha * x * E**i * G**j
            if j:
                rhs += j * gamma * E**i * G ** (j - 1)
            assert sp.simplify(lhs - rhs) == 0

    # Minimal finite packet: I=J=1, polynomial degree <2, M=N-1=7.
    I = J = 1
    D = 2
    columns = [(i, j, k) for i in range(I + 1) for j in range(J + 1) for k in range(D)]
    N = len(columns)
    M = N - 1
    matrix = sp.Matrix([[coeff(r, *column) for column in columns] for r in range(M)])
    assert N == 8 and matrix.rank() == 7
    kernel = matrix.nullspace()
    assert len(kernel) == 1
    vector = kernel[0]
    values = [sp.simplify(sum(vector[t] * coeff(r, *columns[t]) for t in range(N))) for r in range(16)]
    assert values[:M] == [0] * M
    assert values[M] != 0

    # The conformal target coordinate is exactly 3-2 sqrt(2).
    w1 = sp.simplify((sp.sqrt(2) - 1) / (sp.sqrt(2) + 1))
    assert sp.simplify(w1 - (3 - 2 * sp.sqrt(2))) == 0
    assert 0 < float(w1) < 1

    integer_vector = [sp.expand(v * sp.ilcm(*[term.q for term in vector])) for v in vector]
    common = sp.gcd_list(integer_vector)
    integer_vector = [sp.simplify(v / common) for v in integer_vector]

    print("Note 1808 mixed exp/log finite audit: PASS")
    print("packet (I,J,D,N,M):", (I, J, D, N, M))
    print("rank/order:", matrix.rank(), M)
    print("primitive kernel vector:", integer_vector)
    print("conformal target w(1):", w1, "=", float(w1))
    print("Warning: the asymptotic slope inequality (7.2) is not proved.")


if __name__ == "__main__":
    main()
