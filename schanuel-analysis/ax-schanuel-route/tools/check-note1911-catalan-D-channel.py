#!/usr/bin/env python3
"""Exact audit of Note 1911's reflection-reduced Catalan D channel."""

from math import comb, factorial

import sympy as sp


def vp_integer(value, prime=2):
    value = abs(int(value))
    answer = 0
    while value and value % prime == 0:
        value //= prime
        answer += 1
    return answer


def b_monomial_times_one_minus(exponent, h):
    """B(t^exponent (1-t)^h), evaluated by the gamma integral."""
    return (-1) ** exponent * sum(
        comb(h, ell) * factorial(exponent + ell)
        for ell in range(h + 1)
    )


def d_entry(d, m, h, c_parameter):
    """B(D_d t^m), using the exact Chebyshev-U expansion."""
    return sum(
        (-1) ** j
        * comb(d - 1 - j, j)
        * 2 ** (d - 1 - 2 * j)
        * b_monomial_times_one_minus(
            m + c_parameter - d + 2 * j, h
        )
        for j in range((d - 1) // 2 + 1)
    )


def f_polynomial_value(k, m, h, c_parameter, g):
    z = m + c_parameter - g
    return sum(
        comb(h, ell) * sp.rf(z + 1, k + ell)
        for ell in range(h + 1)
    )


def vandermonde(nodes):
    return sp.prod(
        nodes[j] - nodes[i]
        for i in range(len(nodes))
        for j in range(i + 1, len(nodes))
    )


def main():
    # Formula (2.4), nonvanishing, integrality of the Ferrers quotient and
    # the two-adic bound are checked over a broad exact finite window.
    for g in range(1, 8):
        triangular_power = g * (g - 1) // 2
        for h in range(5):
            for c_parameter in range(g, g + 4):
                node_sets = [
                    list(range(g)),
                    [2 * j + (j % 2) for j in range(g)],
                    [j * j + j for j in range(g)],
                ]
                for nodes in node_sets:
                    direct = sp.Matrix(
                        [
                            [
                                d_entry(d, m, h, c_parameter)
                                for m in nodes
                            ]
                            for d in range(1, g + 1)
                        ]
                    ).det()
                    f_det = sp.Matrix(
                        [
                            [
                                f_polynomial_value(
                                    k, m, h, c_parameter, g
                                )
                                for m in nodes
                            ]
                            for k in range(g)
                        ]
                    ).det()
                    predicted = (
                        (-1) ** (sum(nodes) + g * (c_parameter + 1))
                        * 2**triangular_power
                        * sp.prod(
                            factorial(m + c_parameter - g)
                            for m in nodes
                        )
                        * f_det
                    )
                    assert direct == predicted

                    delta = vandermonde(nodes)
                    assert f_det % delta == 0
                    ferrers_quotient = f_det // delta
                    assert ferrers_quotient > 0

                    lower_bound = (
                        triangular_power
                        + sum(
                            vp_integer(
                                factorial(m + c_parameter - g)
                            )
                            for m in nodes
                        )
                        + sum(
                            vp_integer(factorial(r)) for r in range(g)
                        )
                    )
                    assert vp_integer(direct) >= lower_bound

    # Symbolic alternating divisibility and the rectangular leading term.
    for g in range(1, 5):
        nodes = sp.symbols(f"m0:{g}")
        for h in range(4):
            c_parameter = g + 2
            matrix = sp.Matrix(
                [
                    [
                        f_polynomial_value(
                            k, node, h, c_parameter, g
                        )
                        for node in nodes
                    ]
                    for k in range(g)
                ]
            )
            determinant = sp.expand(matrix.det())
            delta = vandermonde(nodes)
            quotient = sp.Poly(
                sp.cancel(determinant / delta), *nodes, domain=sp.ZZ
            )
            assert quotient.total_degree() == g * h
            top_monomial = sp.prod(node**h for node in nodes)
            assert quotient.coeff_monomial(top_monomial) == 1

    print("Note 1911 Catalan D-channel factorization: PASS")


if __name__ == "__main__":
    main()
