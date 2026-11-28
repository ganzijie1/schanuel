"""Exact checks for the same-P two-node joint-elimination barrier."""

from __future__ import annotations

from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-SAME-P-TWO-NODE-JOINT-ELIMINATION-NOGO.md"
Z, W, U, V = sp.symbols("Z W U V")


def derivation(polynomial: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(polynomial, Z) + W * sp.diff(polynomial, W))


def primitive_vector(vector: sp.Matrix) -> list[int]:
    denominator = sp.ilcm(*(entry.q for entry in vector))
    values = [int(entry * denominator) for entry in vector]
    content = reduce(gcd, (abs(value) for value in values))
    return [value // content for value in values]


def divisibility_matrix(
    a_degree: int,
    b_degree: int,
    jet_count: int,
    factors: dict[int, sp.Poly],
) -> tuple[list[sp.Expr], sp.Matrix]:
    monomials = [
        Z**i * W**j
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ]
    derivative_rows = [monomials]
    for _ in range(1, jet_count):
        derivative_rows.append([derivation(item) for item in derivative_rows[-1]])

    rows: list[list[sp.Expr]] = []
    for center, factor in factors.items():
        for order in range(jet_count):
            remainders = [
                sp.Poly(item.subs(W, center), Z).rem(factor)
                for item in derivative_rows[order]
            ]
            for power in range(factor.degree()):
                rows.append([remainder.nth(power) for remainder in remainders])
    return monomials, sp.Matrix(rows)


def construct_same_p(
    a_degree: int,
    b_degree: int,
    jet_count: int,
    factor_2: sp.Expr,
    factor_3: sp.Expr,
) -> tuple[sp.Expr, sp.Matrix]:
    factors = {2: sp.Poly(factor_2, Z), 3: sp.Poly(factor_3, Z)}
    monomials, matrix = divisibility_matrix(
        a_degree, b_degree, jet_count, factors
    )
    nullspace = matrix.nullspace()
    assert nullspace
    vector = sp.zeros(len(monomials), 1)
    for index, basis_vector in enumerate(nullspace):
        vector += (index + 2) * basis_vector
    coefficients = primitive_vector(vector)
    polynomial = sp.expand(sum(
        coefficient * monomial
        for coefficient, monomial in zip(coefficients, monomials)
    ))
    return polynomial, matrix


def derivative_gcd(polynomial: sp.Expr, center: int, jet_count: int) -> sp.Poly:
    derivatives: list[sp.Poly] = []
    current = polynomial
    for order in range(jet_count):
        if order:
            current = derivation(current)
        derivatives.append(sp.Poly(current.subs(W, center), Z))
    return reduce(sp.gcd, derivatives).monic()


def check_arbitrary_two_divisors() -> None:
    cases = [
        (Z**2 + 5 * Z + 7, (Z - 4) ** 2),
        (Z * (Z - 2), (Z - 5) * (Z - 7)),
    ]
    for factor_2, factor_3 in cases:
        polynomial, matrix = construct_same_p(5, 3, 3, factor_2, factor_3)
        expected_conditions = 3 * (
            sp.degree(factor_2, Z) + sp.degree(factor_3, Z)
        )
        dimension = (5 + 1) * (3 + 1)
        assert matrix.rows == expected_conditions
        assert matrix.rank() == expected_conditions
        assert expected_conditions < dimension
        assert derivative_gcd(polynomial, 2, 3).as_expr() == sp.Poly(
            factor_2, Z
        ).monic().as_expr()
        assert derivative_gcd(polynomial, 3, 3).as_expr() == sp.Poly(
            factor_3, Z
        ).monic().as_expr()


def check_curve_dependent_resultant_and_scaling() -> None:
    s, t, c = sp.symbols("s t c")
    roots_2 = [1, 3]
    roots_3 = [2, 4, 7]
    h2 = sp.prod(U - root for root in roots_2)
    h3 = sp.prod(V - root for root in roots_3)
    relation = U + V + c

    inner = sp.resultant(relation, h3, V)
    endpoint = sp.factor(sp.resultant(h2, inner, U))
    root_product = sp.prod(
        left + right + c for left in roots_2 for right in roots_3
    )
    assert sp.expand(endpoint - root_product) == 0 or sp.expand(
        endpoint + root_product
    ) == 0

    scaled_inner = sp.resultant(relation, t * h3, V)
    scaled = sp.factor(sp.resultant(s * h2, scaled_inner, U))
    assert sp.expand(scaled - s**3 * t**2 * endpoint) == 0


def check_height_forcing_family() -> None:
    parameter = sp.symbols("M")
    relation = V**2 - U - 1

    for q3 in (1, 2, 3, 4):
        centers = list(range(2, 2 + q3))
        h3 = sp.prod(V - center for center in centers)
        section_product = sp.prod(
            sp.expand(relation.subs(V, center)) for center in centers
        )
        section_product = sp.Poly(section_product, U).primitive()[1].as_expr()
        section_degree = sp.degree(section_product, U)
        assert section_degree == q3
        q2 = section_degree + 2
        h2 = U ** (q2 - section_degree) * section_product + parameter
        assert sp.Poly(h2, U).content() == 1
        assert sp.Poly(h3, V).content() == 1
        assert sp.discriminant(h3, V) != 0
        inner = sp.factor(sp.resultant(relation, h3, V))
        endpoint = sp.factor(sp.resultant(h2, inner, U))
        inner_primitive = sp.Poly(inner, U).primitive()[1].as_expr()
        assert sp.expand(inner_primitive - section_product) == 0 or sp.expand(
            inner_primitive + section_product
        ) == 0
        endpoint_polynomial = sp.Poly(endpoint, parameter)
        assert endpoint_polynomial.degree() == section_degree
        assert len(endpoint_polynomial.terms()) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SAME_P_ARBITRARY_TWO_DIVISORS_BELOW_CAPACITY:       PROVED",
        "EXACT_TWO_NODE_GCD_REALIZATION_SMALL_CASES:         PROVED",
        "CURVE_G_USED_ESSENTIALLY_IN_JOINT_SCALAR:           YES",
        "G_CHANGES_INCIDENCE_NOT_PRIMITIVE_MULTIDEGREE:      PROVED_ORDINARY_CONE",
        "ROY_GRID_TWO_TRANSVERSE_DIRECTIONS:                 FALSE_AT_TARGET",
        "JOINT_RESULTANT_MULTIDEGREE_LINEAR_IN_RESIDUAL:     PROVED",
        "PRIMITIVE_SATURATION_REMOVES_RESIDUAL_MULTIDEGREE:  FALSE",
        "SAME_P_FIXED_NODE_SECOND_GATE:                      NO_GO_FORMAL_ONLY",
        "ROY_SMALLNESS_CONDITIONED_G_MAPPING_CONE:           OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_arbitrary_two_divisors()
    check_curve_dependent_resultant_and_scaling()
    check_height_forcing_family()
    check_report_contract()
    print("T4_H3_SAME_P_TWO_NODE_JOINT_ELIMINATION_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
