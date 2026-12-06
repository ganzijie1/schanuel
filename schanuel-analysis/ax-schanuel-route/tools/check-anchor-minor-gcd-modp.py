#!/usr/bin/env python3
"""Reconstruct two fixed anchor minors as polynomials and take their gcd.

The reconstruction is deterministic: a rowwise exponent bound gives the
degree, values at 0,...,D determine the polynomial by finite differences,
and two extra values audit the reconstruction.  A monomial gcd proves that
the two minors have no common nonzero root over the chosen finite field.
"""

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import nmod_mat, nmod_poly


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "endpoint", HERE / "check-general-endpoint-reflection-blocks.py")
ENDPOINT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ENDPOINT)


def audit(s, L, sign, prime):
    _Q, labels, staircase = ENDPOINT.COUPLED.data(L)
    current_q = 2 * L + 1 + s
    old_rows = [row for row in labels if row[0] < current_q]
    positive = [(current_q, n)
                for n in range(3 * L - s, 3 * L + s)]
    columns = [column for column in staircase
               if ENDPOINT.COUPLED.valuation(column) < current_q]
    orbits = ENDPOINT.source_orbits(columns)[0 if sign == 1 else 1]
    rows = ENDPOINT.parity_rows(old_rows, sign) + positive

    stirling = ENDPOINT.NEWTON.stirling2_table(current_q)
    factorials = [factorial(k) for k in range(current_q + 1)]
    amplitudes = {
        column: ENDPOINT.NEWTON.amplitude_coefficients(
            abs(column[0] - column[1]), min(column[0], column[1]))
        for column in columns
    }

    def terms(column, q, n):
        i, j, u, v = column
        e, r = i - j, min(i, j)
        answer = []
        for h, amplitude in enumerate(amplitudes[column]):
            remaining = q - r - h
            numerator = remaining + n - e
            if remaining < 0 or numerator & 1:
                continue
            p = numerator // 2
            zeta = remaining - p
            if p < u or zeta < v:
                continue
            base = (factorials[q] * amplitude * factorials[u]
                    * stirling[p][u] * factorials[v] * stirling[zeta][v]
                    // (factorials[p] * factorials[zeta]))
            answer.append((j + zeta, base))
        return answer

    def entry(column, q, n, alpha):
        return sum(pow(alpha, exponent, prime) * (base % prime)
                   for exponent, base in terms(column, q, n)) % prime

    def combined(column, q, n, alpha):
        return (entry(column, q, n, alpha)
                + sign * entry(ENDPOINT.reflect(column), q, n, alpha)) % prime

    def anchor(column, alpha):
        def value(item):
            i, j, u, v = item
            if i != j:
                return 0
            return (pow(-alpha, i, prime)
                    * pow(-pow(2, -1, prime), u, prime)
                    * pow(-2 * pow(3, -1, prime), v, prime)) % prime

        return (value(column)
                + sign * value(ENDPOINT.reflect(column))) % prime

    at_one = nmod_mat([
        [combined(column, q, n, 1) for column in orbits]
        for q, n in rows
    ], prime)
    reduced, pivots = ENDPOINT.pivot_columns(at_one)
    pivot_set = set(pivots)
    anchor_one = ENDPOINT.anchor_row(orbits, sign, prime, 1)
    free = []
    for column in range(len(orbits)):
        if column in pivot_set:
            continue
        residual = int(anchor_one[0, column])
        for row, pivot in enumerate(pivots):
            residual -= int(anchor_one[0, pivot]) * int(
                reduced[row, column])
        if residual % prime:
            free.append(column)
        if len(free) == 2:
            break
    assert len(free) == 2

    def degree_bound(extra):
        selected = pivots + [extra]
        bound = 0
        for q, n in rows:
            exponents = []
            for index in selected:
                column = orbits[index]
                exponents.extend(exponent for exponent, base
                                 in terms(column, q, n) if base)
                exponents.extend(exponent for exponent, base
                                 in terms(ENDPOINT.reflect(column), q, n)
                                 if base)
            assert exponents
            bound += max(exponents)
        bound += max(
            [orbits[index][0] for index in selected
             if orbits[index][0] == orbits[index][1]] + [0])
        assert bound + 3 < prime
        return bound

    def determinant(extra, alpha):
        selected = pivots + [extra]
        matrix = [
            [combined(orbits[index], q, n, alpha)
             for index in selected]
            for q, n in rows
        ]
        matrix.append([anchor(orbits[index], alpha)
                       for index in selected])
        return int(nmod_mat(matrix, prime).det())

    def reconstruct(values):
        differences = [value % prime for value in values]
        coefficients = []
        fact = 1
        for k in range(len(values)):
            coefficients.append(
                differences[0] * pow(fact, -1, prime) % prime)
            differences = [
                (differences[index + 1] - differences[index]) % prime
                for index in range(len(differences) - 1)
            ]
            fact = fact * (k + 1) % prime
        x = nmod_poly([0, 1], prime)
        polynomial = nmod_poly([], prime)
        basis = nmod_poly([1], prime)
        for k, coefficient in enumerate(coefficients):
            polynomial += coefficient * basis
            basis *= x - k
        return polynomial

    polynomials = []
    descriptions = []
    for extra in free:
        bound = degree_bound(extra)
        values = [determinant(extra, alpha)
                  for alpha in range(bound + 1)]
        polynomial = reconstruct(values)
        assert int(polynomial(bound + 1)) == determinant(extra, bound + 1)
        assert int(polynomial(bound + 2)) == determinant(extra, bound + 2)
        coefficients = polynomial.coeffs()
        valuation = next(index for index, coefficient
                         in enumerate(coefficients) if coefficient)
        polynomials.append(polynomial)
        descriptions.append({
            "orbit": orbits[extra],
            "degree_bound": bound,
            "degree": polynomial.degree(),
            "alpha_valuation": valuation,
            "normalized_minor": str(
                nmod_poly(coefficients[valuation:], prime)),
        })

    common = polynomials[0].gcd(polynomials[1])
    common_coefficients = common.coeffs()
    nonzero = [index for index, coefficient
               in enumerate(common_coefficients) if coefficient]
    assert len(nonzero) == 1, common
    return {
        "s": s,
        "L": L,
        "sign": sign,
        "prime": prime,
        "matrix_order": len(rows) + 1,
        "minors": descriptions,
        "gcd": str(common),
        "gcd_is_monomial": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("L", type=int)
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--signs", type=int, nargs="*", default=[1, -1])
    args = parser.parse_args()
    for parity_sign in args.signs:
        print(audit(args.s, args.L, parity_sign, args.prime), flush=True)
    print("PASS: two fixed anchor minors have only a monomial gcd")
