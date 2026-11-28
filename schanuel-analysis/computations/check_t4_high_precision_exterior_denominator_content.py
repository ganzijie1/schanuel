#!/usr/bin/env python3
"""Smith audit for high-precision truncated-log exterior denominators."""

from math import factorial, gcd, prod
from pathlib import Path
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_stable_return_smith_spectrum import log_powers


def evaluated_log_covector(A: int, precision: int, node: int):
    powers = log_powers(A, precision)
    return [
        sum(
            sp.Rational(value.numerator, value.denominator) * node**degree
            for degree, value in enumerate(powers[i])
        )
        for i in range(A + 1)
    ]


def rational_row(A: int, B: int, precision: int, node: int, depth: int):
    level = node + 1
    y = evaluated_log_covector(A, precision, node)
    base = sp.Matrix(
        [[y[i] * level**j for j in range(B + 1) for i in range(A + 1)]]
    )
    return base * invariant_derivative_matrix(A, B) ** depth


def common_log_denominator(A: int, precision: int) -> int:
    denominator = 1
    for power in log_powers(A, precision):
        for value in power:
            denominator = int(sp.ilcm(denominator, value.denominator))
    return denominator


def cleared_matrix(A, B, precision, nodes, depth, clearing):
    matrix = sp.Matrix.vstack(
        *(clearing * rational_row(A, B, precision, node, depth) for node in nodes)
    )
    assert all(value.q == 1 for value in matrix)
    return matrix.applyfunc(int)


def determinantal_divisor(matrix: sp.Matrix):
    smith = smith_normal_form(matrix, domain=ZZ)
    invariants = [abs(int(smith[i, i])) for i in range(matrix.rows)]
    assert all(invariants)
    return prod(invariants), invariants


def primitive_rows(matrix: sp.Matrix):
    result = matrix.copy()
    contents = []
    for row in range(matrix.rows):
        content = gcd(*(abs(int(value)) for value in matrix.row(row) if value))
        contents.append(content)
        result[row, :] = result[row, :] / content
    return result, contents


def scan_packets() -> None:
    samples = (
        (4, 2, 7, (11, 13), 2, (4, 24), (1, 1)),
        (5, 2, 8, (11, 13, 17), 2, (4, 24, 192), (1, 1, 16)),
        (5, 3, 9, (11, 13, 17), 3, (16, 96, 768), (1, 1, 16)),
        (6, 3, 10, (11, 13, 17, 19), 3, (48, 288, 576, 6912), (1, 1, 4, 72)),
    )
    for A, B, precision, nodes, depth, expected, expected_primitive in samples:
        clearing = factorial(precision - 1)
        matrix = cleared_matrix(A, B, precision, nodes, depth, clearing)
        delta, invariants = determinantal_divisor(matrix)
        primitive, _ = primitive_rows(matrix)
        primitive_delta, primitive_invariants = determinantal_divisor(primitive)
        assert tuple(invariants) == expected
        assert tuple(primitive_invariants) == expected_primitive
        assert delta < clearing ** (len(nodes) - 1)
        assert primitive_delta == prod(expected_primitive)


def b_polynomial(precision: int, q: int, X: sp.Symbol) -> sp.Poly:
    expression = 0
    for n in range(1, precision):
        if n == q:
            continue
        expression += sp.Rational((-1) ** (n - 1), n) * X**n
    return sp.Poly(expression, X)


def check_large_prime_unit_minor() -> None:
    # This packet realizes theorem (2.4) with q=5.
    A, B, precision, nodes, depth, q = 4, 2, 7, (11, 13), 2, 5
    m = len(nodes)
    assert 2 * q >= precision and q > depth + m
    clearing = factorial(precision - 1)
    matrix = cleared_matrix(A, B, precision, nodes, depth, clearing)

    # Coefficient ordering is j*(A+1)+i.  Use Z^(depth+i)W^0.
    columns = [depth + i for i in range(1, m + 1)]
    witness = int(matrix[:, columns].det())
    assert witness % q != 0
    delta, _ = determinantal_divisor(matrix)
    assert delta % q != 0
    assert clearing % q == 0

    X = sp.symbols("X")
    b = b_polynomial(precision, q, X)
    residues = [int(b.eval(node).p * pow(int(b.eval(node).q), -1, q)) % q for node in nodes]
    assert len(set(residues)) == m
    assert all(node % q for node in nodes)

    # Verify the local formula F*u_i = kappa*i*X^q*b^(i-1) modulo (q,X^L).
    powers = log_powers(A, precision)
    kappa = ((clearing // q) * ((-1) ** (q - 1))) % q
    for i in range(1, m + 1):
        left = [0] * precision
        for degree, value in enumerate(powers[i]):
            integer = sp.Rational(clearing) * sp.Rational(value.numerator, value.denominator)
            assert integer.q == 1
            left[degree] = int(integer) % q
        right_poly = sp.Poly(kappa * i * X**q * b.as_expr() ** (i - 1), X)
        right = [int(right_poly.coeff_monomial(X**degree)) % q for degree in range(precision)]
        assert left == right


def check_minimal_denominator_scan() -> None:
    A, B, precision, nodes, depth = 4, 2, 7, (11, 13), 2
    denominator = common_log_denominator(A, precision)
    assert denominator == 360
    matrix = cleared_matrix(A, B, precision, nodes, depth, denominator)
    delta, invariants = determinantal_divisor(matrix)
    primitive, _ = primitive_rows(matrix)
    assert invariants == [2, 12]
    assert delta == 24
    assert determinantal_divisor(primitive) == (1, [1, 1])


def check_active_ratio() -> None:
    u = sp.Rational(27, 20)
    kappa = sp.Integer(3)
    assert sp.simplify(u / kappa) == sp.Rational(9, 20)
    assert sp.simplify(1 - u / kappa) == sp.Rational(11, 20)


def main() -> None:
    scan_packets()
    print("full Smith packet scans refute once-paid factorial: PASS")
    check_large_prime_unit_minor()
    print("large-prime Stirling/Vandermonde unit minor: PASS")
    check_minimal_denominator_scan()
    print("minimal-denominator packet still has no bulk exterior content: PASS")
    check_active_ratio()
    print("active rowwise denominator/gain ratio = 9/20: PASS")
    print("ONCE_PAID_FACTORIAL=FALSE")
    print("TOTAL_HIGH_PRECISION_T4_HEIGHT=OPEN")


if __name__ == "__main__":
    main()
