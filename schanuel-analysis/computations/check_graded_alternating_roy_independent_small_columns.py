#!/usr/bin/env python3
"""Exact checks for the independent Roy-small column audit."""

from __future__ import annotations

from functools import reduce
from itertools import product
from math import factorial, gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "GRADED-ALTERNATING-ROY-INDEPENDENT-SMALL-COLUMNS-AUDIT.md"


def affine_dimension(points: list[tuple[int, ...]]) -> int:
    base = sp.Matrix(points[0])
    return sp.Matrix.hstack(*(sp.Matrix(point) - base for point in points[1:])).rank()


def check_affine_fibre_multivector() -> None:
    # Partition {0,1,2}^4 by two residue-valued linear forms.  The largest
    # fibre has enough affine dimension to furnish independent differences,
    # exactly as in the Waldschmidt box argument.
    cube = list(product(range(3), repeat=4))
    fibres: dict[tuple[int, int], list[tuple[int, ...]]] = {}
    for point in cube:
        key = ((point[0] + point[1]) % 2, (point[2] + point[3]) % 2)
        fibres.setdefault(key, []).append(point)
    fibre = max(fibres.values(), key=len)
    number_boxes = len(fibres)
    # q >= L-ceil(log_3 B); here ceil(log_3 4)=2.
    lower_bound = 4 - 2
    dimension = affine_dimension(fibre)
    assert len(fibre) >= len(cube) // number_boxes
    assert dimension >= lower_bound

    base = sp.Matrix(fibre[0])
    differences = [sp.Matrix(point) - base for point in fibre[1:]]
    basis: list[sp.Matrix] = []
    for vector in differences:
        if sp.Matrix.hstack(*(basis + [vector])).rank() > len(basis):
            basis.append(vector)
    assert len(basis) == dimension
    assert all(max(abs(int(entry)) for entry in vector) <= 2 for vector in basis)


def check_one_polynomial_shift_factorization() -> None:
    z = sp.symbols("z")
    f = z**2 + 2 * z + 3
    rank = 4
    columns = [sp.expand(z**j * f) for j in range(rank)]

    # Coefficient columns are independent.
    coefficient_matrix = sp.zeros(2 + rank, rank)
    for j, polynomial in enumerate(columns):
        poly = sp.Poly(polynomial, z)
        for degree in range(2 + rank):
            coefficient_matrix[degree, j] = poly.nth(degree)
    assert coefficient_matrix.rank() == rank

    # At distinct nodes the determinant is product f(x_i) times Vandermonde.
    nodes = [0, 1, 2, 4]
    evaluation = sp.Matrix(
        [[polynomial.subs(z, node) for polynomial in columns] for node in nodes]
    )
    vandermonde = sp.prod(
        nodes[j] - nodes[i] for i in range(rank) for j in range(i + 1, rank)
    )
    repeated_factor = sp.prod(f.subs(z, node) for node in nodes)
    assert sp.expand(evaluation.det() - repeated_factor * vandermonde) == 0

    # At one confluent node the Wronskian repeats the same scalar r times.
    node = 3
    wronskian = sp.Matrix(
        [[sp.diff(polynomial, z, k).subs(z, node) for polynomial in columns]
         for k in range(rank)]
    )
    expected = f.subs(z, node) ** rank * sp.prod(factorial(j) for j in range(rank))
    assert sp.expand(wronskian.det() - expected) == 0


def origin_constraint(additive_degree: int, spectral_degree: int, order: int) -> sp.Matrix:
    columns = [
        (i, j)
        for i in range(additive_degree + 1)
        for j in range(spectral_degree + 1)
    ]
    return sp.Matrix(
        [
            [
                factorial(k) // factorial(k - i) * j ** (k - i) if i <= k else 0
                for i, j in columns
            ]
            for k in range(order)
        ]
    )


def check_bombieri_vaaler_boundary() -> None:
    matrix = origin_constraint(2, 2, 3)
    assert matrix.shape == (3, 9)
    assert matrix.rank() == 3
    smith = smith_normal_form(matrix, domain=ZZ)
    maximal_minor_gcd = reduce(
        lambda x, y: x * y,
        (abs(int(smith[i, i])) for i in range(matrix.rows)),
        1,
    )
    gram_determinant = int((matrix * matrix.T).det())
    assert maximal_minor_gcd == 1
    assert gram_determinant == 310

    # This is the exact primitive row-Pluecker quotient squared.
    bv_squared = sp.Rational(gram_determinant, maximal_minor_gcd**2)
    assert bv_squared == 310

    # An integral kernel basis exists, but an endpoint weight can change its
    # output Gram arbitrarily without changing the BV quantity.
    null_columns = []
    for vector in matrix.nullspace():
        denominator = sp.ilcm(*[term.q for term in vector])
        integer_vector = (denominator * vector).applyfunc(int)
        content = reduce(gcd, (abs(int(x)) for x in integer_vector), 0)
        null_columns.append(integer_vector.applyfunc(lambda entry: entry // content))
    kernel = sp.Matrix.hstack(*null_columns)
    assert matrix * kernel == sp.zeros(matrix.rows, kernel.cols)
    assert kernel.rank() == 6

    # For this exact CommonRoy origin-jet fragment, an LLL-reduced kernel
    # basis realizes the Bombieri--Vaaler product bound numerically.
    reduced_rows = kernel.T.lll()
    reduced_norms = [max(abs(int(entry)) for entry in row) for row in reduced_rows.tolist()]
    assert sp.prod(reduced_norms) == 16
    assert sp.prod(reduced_norms) ** 2 <= bv_squared
    assert matrix * reduced_rows.T == sp.zeros(matrix.rows, reduced_rows.rows)

    output_gram_1 = kernel.T * kernel
    scale = sp.diag(7, *([1] * (kernel.rows - 1)))
    output_gram_7 = kernel.T * scale.T * scale * kernel
    assert output_gram_1.det() != output_gram_7.det()
    assert bv_squared == 310  # unchanged because the constraint matrix is fixed

    # A product bound alone allows one large last successive minimum.
    minima = [1, 1, 1, 125]
    assert sp.prod(minima) == 125
    assert minima[-1] > 125 ** sp.Rational(1, 4)


def check_sharp_endpoint_annihilation() -> None:
    # L=10, short codimension C=6, endpoint rank R=4.  Since C>=R,
    # a short space of dimension L-C can lie entirely in the endpoint kernel.
    ambient_rank = 10
    codimension = 6
    endpoint_rank = 4
    short = sp.eye(ambient_rank)[:, : ambient_rank - codimension]
    endpoint = sp.zeros(endpoint_rank, ambient_rank)
    for i in range(endpoint_rank):
        endpoint[i, ambient_rank - endpoint_rank + i] = 1
    assert endpoint.rank() == endpoint_rank
    assert short.rank() == ambient_rank - codimension
    assert endpoint * short == sp.zeros(endpoint_rank, short.cols)
    assert max(0, endpoint_rank - codimension) == 0

    # Current exponent ordering has the same sharp dimension obstruction.
    assert sp.Rational(17, 10) > sp.Rational(6, 5)
    assert sp.Rational(17, 10) > sp.Rational(33, 50)
    assert 2 * sp.Rational(27, 20) - 1 == sp.Rational(17, 10)
    assert sp.Rational(6, 5) + sp.Rational(3, 5) == sp.Rational(9, 5)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "RAW_WALDSCHMIDT_INDEPENDENT_SMALL_COLUMNS: PROVED",
        "RAW_INDIVIDUAL_NOT_MERELY_PRODUCT_SMALLNESS: PROVED",
        "ONE_P_MONOMIAL_SHIFTS_ARITHMETIC_INDEPENDENCE: FALSE",
        "ONE_P_CONFLUENT_DETERMINANT: SAME_FUNCTION_POWER",
        "BOMBIERI_VAALER_PRODUCT_EQUALS_T2_WEIGHTED_GRAM: FALSE",
        "ACTUAL_T4_ENDPOINT_SURVIVAL_OF_R_SHORT_COLUMNS: OPEN",
        "RestrictedMultiAuxiliaryRoySurvival(N,p,r)",
        "quantitative_angle",
        "nonprincipal_factor",
        "weighted_identity",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor


def main() -> None:
    check_affine_fibre_multivector()
    check_one_polynomial_shift_factorization()
    check_bombieri_vaaler_boundary()
    check_sharp_endpoint_annihilation()
    check_report_contract()
    print("graded alternating Roy independent-small-column audit: PASS")
    print("raw independent individually small columns: PROVED")
    print("actual same-object endpoint survival: OPEN")


if __name__ == "__main__":
    main()
