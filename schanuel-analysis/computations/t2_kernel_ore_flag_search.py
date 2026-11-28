"""Modular obstruction search for low-degree rational kernel flags.

For the exact eight-dimensional kernel block N_e=Num_e/Den_e, search for
polynomial column or row solutions of

    N_e v(e) = mu v(e-2),
    l(e-2) N_e = mu l(e).

Full column rank after reduction modulo a prime proves that no corresponding
solution exists over Q.  Only a modular rank defect would be a candidate and
would require a subsequent exact symbolic verification.
"""

from __future__ import annotations

import argparse
from math import comb

import sympy as sp

from t2_defect_exterior_module import IncrementalRank, PRIME, residue
from t2_weighted_kernel_block import polynomial_kernel_solution


def polynomial_coefficients(polynomial, variable, maximum):
    value = sp.Poly(polynomial, variable)
    return [residue(value.nth(i)) for i in range(maximum + 1)]


def shifted_monomial(degree):
    """Coefficients of (e-2)^degree, in increasing order."""
    return [comb(degree, i) * pow(-2, degree - i, PRIME) % PRIME
            for i in range(degree + 1)]


def convolution(left, right, maximum):
    result = [0] * (maximum + 1)
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right):
            if i + j > maximum:
                break
            result[i + j] = (result[i + j] + a * b) % PRIME
    return result


def search_matrix(kind, mu, degree, numerator_coefficients,
                  denominator_coefficients, maximum):
    unknowns = 8 * (degree + 1)
    rows = [[0] * unknowns for _ in range(8 * (maximum + 1))]
    for coordinate in range(8):
        for power in range(degree + 1):
            column = coordinate * (degree + 1) + power
            monomial = [0] * (power + 1)
            monomial[power] = 1
            shifted = shifted_monomial(power)
            if kind == "column":
                for output in range(8):
                    coefficients = convolution(
                        numerator_coefficients[output][coordinate],
                        monomial,
                        maximum,
                    )
                    if output == coordinate:
                        correction = convolution(
                            denominator_coefficients, shifted, maximum
                        )
                        coefficients = [
                            (left - mu * right) % PRIME
                            for left, right in zip(coefficients, correction)
                        ]
                    for exponent, value in enumerate(coefficients):
                        rows[output * (maximum + 1) + exponent][column] = value
            else:
                for output in range(8):
                    coefficients = convolution(
                        shifted,
                        numerator_coefficients[coordinate][output],
                        maximum,
                    )
                    if output == coordinate:
                        correction = convolution(
                            denominator_coefficients, monomial, maximum
                        )
                        coefficients = [
                            (left - mu * right) % PRIME
                            for left, right in zip(coefficients, correction)
                        ]
                    for exponent, value in enumerate(coefficients):
                        rows[output * (maximum + 1) + exponent][column] = value
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=6)
    args = parser.parse_args()
    variable, _, _, numerator, denominator = polynomial_kernel_solution()
    numerator_degree = max(
        sp.Poly(value, variable).degree() if value else -1
        for value in numerator
    )
    denominator_degree = sp.Poly(denominator, variable).degree()
    maximum = max(numerator_degree, denominator_degree) + args.max_degree
    numerator_coefficients = [[
        polynomial_coefficients(numerator[i, j], variable, numerator_degree)
        for j in range(8)
    ] for i in range(8)]
    denominator_coefficients = polynomial_coefficients(
        denominator, variable, denominator_degree
    )
    results = []
    for kind in ("column", "row"):
        for mu_integer in (1, -1, -5, 5):
            mu = mu_integer % PRIME
            for degree in range(args.max_degree + 1):
                rows = search_matrix(
                    kind, mu, degree, numerator_coefficients,
                    denominator_coefficients, maximum,
                )
                rank = IncrementalRank(8 * (degree + 1))
                for row in rows:
                    rank.add(row)
                unknowns = 8 * (degree + 1)
                results.append({
                    "kind": kind,
                    "mu": mu_integer,
                    "degree": degree,
                    "unknowns": unknowns,
                    "rank_mod_prime": rank.rank,
                    "candidate_kernel_dimension": unknowns - rank.rank,
                })
    print({
        "prime": PRIME,
        "kernel_numerator_degree": numerator_degree,
        "kernel_denominator_degree": denominator_degree,
        "results": results,
        "all_candidates_excluded": all(
            item["candidate_kernel_dimension"] == 0 for item in results
        ),
    })


if __name__ == "__main__":
    main()
