"""Exact checks for distinct-center exponential-polynomial contact."""

from __future__ import annotations

from math import factorial, lgamma, log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-DISTINCT-CENTER-MULTIPOINT-CONTACT-AUDIT.md"


def falling(n: int, order: int) -> int:
    result = 1
    for k in range(order):
        result *= n - k
    return result


def wronskian(functions: list[sp.Expr], z: sp.Symbol) -> sp.Expr:
    size = len(functions)
    return sp.factor(sp.det(sp.Matrix([
        [sp.diff(function, z, order) for function in functions]
        for order in range(size)
    ])))


def vandermonde(nodes: list[int]) -> int:
    result = 1
    for i, left in enumerate(nodes):
        for right in nodes[i + 1:]:
            result *= right - left
    return result


def check_frequency_jet_triangularity() -> None:
    # The values ((D+j)^h P)(a) are obtained from ordinary jets by a unit
    # lower-triangular matrix.  Thus their simultaneous vanishing is exactly
    # ordinary order-h vanishing once Lindemann--Weierstrass separates j.
    for frequency in (0, 1, 3, 7):
        for order in (1, 2, 5, 8):
            transform = sp.Matrix([
                [
                    sp.binomial(h, k) * frequency ** (h - k)
                    if k <= h else 0
                    for k in range(order)
                ]
                for h in range(order)
            ])
            assert transform.det() == 1


def check_log_algebraic_center_triangularity() -> None:
    # U_r(u)=sum_h s_(r,h)u^h.  The coefficient equations for
    # T_k=sum_(r>=k) binom(r,k)u^(r-k)U_r form a square unit-triangular
    # transform after ordering k and r from high to low.
    for degree_count, contact in ((2, 3), (3, 4), (5, 3)):
        variables = [
            (r, h)
            for r in reversed(range(degree_count))
            for h in range(contact)
        ]
        equations = [
            (k, h)
            for k in reversed(range(degree_count))
            for h in range(contact)
        ]
        matrix = sp.zeros(len(equations), len(variables))
        for row, (k, h) in enumerate(equations):
            for column, (r, jet) in enumerate(variables):
                shift = r - k
                if r >= k and h == shift + jet:
                    matrix[row, column] = sp.binomial(r, k)
        assert matrix.det() == 1


def root_multiplicity(polynomial: sp.Expr, root: int, z: sp.Symbol) -> int:
    order = 0
    current = sp.expand(polynomial)
    while current.subs(z, root) == 0 and current != 0:
        order += 1
        current = sp.diff(current, z)
    return order


def check_exact_distinct_center_wronskian() -> None:
    z = sp.symbols("z")
    for size, contact, frequency in ((2, 4, 0), (3, 5, 0), (4, 6, 2)):
        nodes = list(range(1, size + 1))
        polynomials = [(z - node) ** contact for node in nodes]
        functions = [p * sp.exp(frequency * z) for p in polynomials]

        assert sp.gcd_list(polynomials) == 1
        for index, node in enumerate(nodes):
            assert root_multiplicity(polynomials[index], node, z) == contact
            assert all(
                polynomial.subs(z, node) != 0
                for other, polynomial in enumerate(polynomials)
                if other != index
            )

        confluent = sp.prod(falling(contact, i) for i in range(size))
        expected_polynomial = sp.factor(
            confluent
            * vandermonde(nodes)
            * sp.prod((z - node) ** (contact - size + 1) for node in nodes)
        )
        raw = wronskian(functions, z)
        normalized = sp.factor(raw / sp.exp(size * frequency * z))
        # The determinant convention can contribute a global sign.
        assert sp.expand(normalized - expected_polynomial) == 0 or sp.expand(
            normalized + expected_polynomial
        ) == 0

        for node in nodes:
            assert root_multiplicity(normalized, node, z) == (
                contact - size + 1
            )


def check_log_integer_height_model() -> None:
    y = sp.symbols("y")
    for beta in (2, 3, 5):
        for contact in (2, 5, 9):
            spectral = sp.Poly((y - beta) ** contact, y)
            coefficient_height = max(abs(int(value)) for value in spectral.all_coeffs())
            assert spectral.degree() == contact
            assert coefficient_height >= beta**contact
            assert log(coefficient_height) >= contact * log(beta)


def log_factorial(n: int) -> float:
    return lgamma(n + 1)


def check_target_scale_ledger() -> None:
    print("t Q accumulated_contact center_height_lower ratio")
    prior_ratio = 0.0
    for size in (4, 8, 16, 32, 64, 128):
        contact = size**3
        ambient_dimension = size * (contact + 1)
        accumulated = size * (contact - size + 1)
        center_height = (contact - size + 1) * log_factorial(size)
        ratio = center_height / accumulated
        assert ambient_dimension == size**4 + size
        assert accumulated == size**4 - size**2 + size
        assert ratio > prior_ratio
        prior_ratio = ratio
        print(
            size,
            ambient_dimension,
            accumulated,
            f"{center_height:.9g}",
            f"{ratio:.9g}",
        )
    assert prior_ratio > 3.0


def check_integer_center_counting_cost() -> None:
    # Among L distinct integers, at most 2R+1 have absolute value <=R.
    # The centered sample realizes the resulting Omega(L log L) scale.
    for size in (8, 16, 32, 64):
        nodes = list(range(-(size // 2), size - size // 2))
        cost = sum(log(max(1, abs(node))) for node in nodes)
        assert cost >= log_factorial(size // 2 - 1)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "NONZERO_ALGEBRAIC_CENTER_FREQUENCY_SEPARATION:      PROVED",
        "HIGH_CONTACT_FORCES_MINIMAL_POLYNOMIAL_POWER:      PROVED",
        "LOG_ALGEBRAIC_CENTER_SPECTRAL_POWER_DIVISIBILITY:   PROVED",
        "LOG_INTEGER_CENTER_oN_HEIGHT:                       FALSE",
        "DISTINCT_CENTER_NO_COMMON_LOCAL_FACTOR_FAMILY:      CONSTRUCTED",
        "ADDITIVE_NORMALIZED_WRONSKIAN:                      PROVED",
        "TARGET_WINDOW_DETERMINANT_HEIGHT_SUBCONTACT:        FALSE",
        "CROSS_FREQUENCY_INTEGER_CANCELLATION_AT_a_NE_0:     IMPOSSIBLE",
        "ORIGIN_CROSS_FREQUENCY_CANCELLATION:                STILL_POSSIBLE",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_frequency_jet_triangularity()
    check_log_algebraic_center_triangularity()
    check_exact_distinct_center_wronskian()
    check_log_integer_height_model()
    check_target_scale_ledger()
    check_integer_center_counting_cost()
    check_report_contract()
    print("T4_H3_DISTINCT_CENTER_MULTIPOINT_CONTACT_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
